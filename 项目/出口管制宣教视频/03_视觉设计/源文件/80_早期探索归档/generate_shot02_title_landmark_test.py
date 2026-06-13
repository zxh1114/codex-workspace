import hashlib
import json
import subprocess
import time
import urllib.request
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"D:\codex工作区\项目\出口管制宣教视频")
DREAMINA = Path.home() / ".dreamina_cli" / "dreamina" / "dreamina.exe"
STYLE_DIR = ROOT / "03_视觉设计" / "风格参考图"
PACK_DIR = ROOT / "03_视觉设计" / "包装效果图"
TRACK = STYLE_DIR / "即梦风格参考图_追踪台账_v3.json"
HUMAN_TRACK = ROOT / "03_视觉设计" / "即梦风格参考图_追踪版.md"
FONT_DIR = ROOT / "03_视觉设计" / "hyperframes包装样张" / "assets" / "fonts"
FONT_REGULAR = FONT_DIR / "NotoSansSC-Regular.otf"


TASK = {
    "asset_id": "E1-S002-R10-V01",
    "base_filename": "E1_S002_R10_片头标题地标_即梦.png",
    "pack_filename": "E1_S002_R10_片头标题地标_成片参考.png",
    "prompt_positive": (
        "真实现代化集装箱港口清晨，超广角电影镜头，低机位略微仰拍，港区堆场、岸桥吊机、"
        "集装箱、港口道路、拖车、脚手架和少量作业工人形成真实工业现场。"
        "画面中央是一组落地的巨型中文片名地标，标题内容尝试准确呈现为“筑牢合规防线 / 护航安全出口”，"
        "两行排布，像港口里的大型临时工程建筑，不是平面字幕，不悬空。"
        "每个汉字的主要笔画由少量清晰可辨的港口物件构成，包括标准海运集装箱、脚手架、吊机钢梁、"
        "货柜门框、港口车辆轨迹和金属支撑架。组成文字的物件符合真实尺度逻辑，工人和车辆显得很小，"
        "用于体现标题地标的巨大尺度。标题扎根在真实地面和集装箱堆场上，与港口环境深度融合，"
        "像好莱坞山体大招牌式的开场地标，但场景是现代中国港口。"
        "镜头感为局部特写拉出到完整标题，具有沉浸式游戏引导感和高端杂志画册质感。"
        "晨光暖金，中性灰金属，集装箱原色，少量克制蓝色数据流点缀。"
        "真实电影质感，空气透视，体积光，细节丰富，构图稳定，16:9横屏，4K，高级宣传片片头视觉。"
    ),
    "prompt_negative": (
        "不要悬浮文字，不要霓虹发光大字，不要纯平面字幕，不要普通海报排版，不要让标题像后期贴上去的字，"
        "不要密密麻麻堆满集装箱，不要让组成文字的物件糊成一团，不要正面呆板构图，不要廉价赛博蓝，"
        "不要过度科幻，不要卡通，不要二次元，不要真实品牌LOGO，不要水印，不要人物正脸，不要错误政治标语，"
        "不要多余文字。"
    ),
}


def parse_json(stdout: str) -> dict:
    stdout = stdout.strip()
    try:
        return json.loads(stdout)
    except json.JSONDecodeError:
        return json.loads(stdout[stdout.find("{") : stdout.rfind("}") + 1])


def download(url: str, out: Path) -> None:
    last_error = None
    for _ in range(4):
        try:
            urllib.request.urlretrieve(url, out)
            return
        except Exception as exc:
            last_error = exc
            time.sleep(3)
    raise RuntimeError(f"download failed: {last_error!r}")


def run_dreamina() -> dict:
    STYLE_DIR.mkdir(parents=True, exist_ok=True)
    out = STYLE_DIR / TASK["base_filename"]
    prompt = f"{TASK['prompt_positive']} 负向要求：{TASK['prompt_negative']}"
    cmd = [
        str(DREAMINA),
        "text2image",
        f"--prompt={prompt}",
        "--ratio=16:9",
        "--resolution_type=4k",
        "--model_version=5.0",
        "--poll",
        "180",
    ]
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=True)
    data = parse_json(result.stdout)
    image = data["result_json"]["images"][0]
    image_url = image.get("image_url", "")
    download(image_url, out)
    triplets = data.get("commerce_info", {}).get("triplets") or [{}]
    return {
        "submit_id": data["submit_id"],
        "platform_status": data.get("gen_status", ""),
        "remote_image_url": image_url,
        "remote_image_url_hash": hashlib.sha256(image_url.encode("utf-8")).hexdigest()[:16] if image_url else "",
        "image_width": image.get("width"),
        "image_height": image.get("height"),
        "base_path": out,
        "commerce_credit_count": data.get("commerce_info", {}).get("credit_count"),
        "commerce_benefit_type": triplets[0].get("benefit_type", ""),
    }


def add_review_label(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_overlay = ImageDraw.Draw(overlay)
    draw_overlay.rounded_rectangle(
        (92, 78, 520, 126),
        radius=10,
        fill=(22, 24, 24, 118),
        outline=(220, 176, 92, 82),
        width=1,
    )
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "镜头2 · 片头标题地标测试", font=f24, fill=(238, 232, 218, 238))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_json_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S002",
        "scene_function": "片头标题地标单张测试",
        "asset_type": "base_image",
        "version": "v1",
        "status": "downloaded",
        "decision": "待评审",
        "source_tool": "dreamina_cli",
        "platform": "dreamina",
        "platform_session": "default",
        "platform_task_type": "text2image",
        "platform_status": meta["platform_status"],
        "model_version": "5.0",
        "ratio": "16:9",
        "resolution_type": "4k",
        "submit_id": meta["submit_id"],
        "result_index": 0,
        "remote_image_url": meta["remote_image_url"],
        "remote_image_url_hash": meta["remote_image_url_hash"],
        "image_width": meta["image_width"],
        "image_height": meta["image_height"],
        "commerce_credit_count": meta["commerce_credit_count"],
        "commerce_benefit_type": meta["commerce_benefit_type"],
        "prompt_positive": TASK["prompt_positive"],
        "prompt_negative": TASK["prompt_negative"],
        "reference_assets": [
            "03_视觉设计/全片分镜头设计表_v2_导演修订.md",
            "03_视觉设计/提示词审查包/镜头02_片头标题地标_提示词审查包_v1.md",
        ],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "单张测试重点检查港口真实感、片名地标感、文字构件是否清楚、色彩是否克制。",
        "user_feedback": "标题要像港口中的实体地标，不悬空，物件组成清楚，色彩不要廉价科技蓝。",
        "next_action": "人工检查是否达到成功标准，必要时重生 v2。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    meta = run_dreamina()
    pack = add_review_label(meta["base_path"])
    update_json_tracking(meta, pack)
    print(
        json.dumps(
            {
                "asset_id": TASK["asset_id"],
                "submit_id": meta["submit_id"],
                "base": str(meta["base_path"]),
                "packaging": str(pack),
            },
            ensure_ascii=False,
        )
    )
