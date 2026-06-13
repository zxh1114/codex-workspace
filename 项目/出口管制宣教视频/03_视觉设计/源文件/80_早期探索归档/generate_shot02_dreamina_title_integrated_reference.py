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
FONT_DIR = ROOT / "03_视觉设计" / "hyperframes包装样张" / "assets" / "fonts"
FONT_REGULAR = FONT_DIR / "NotoSansSC-Regular.otf"


TASK = {
    "asset_id": "E1-S002-R04-V01",
    "base_filename": "E1_S002_R04_片名融入港口实景_即梦.png",
    "pack_filename": "E1_S002_R04_片名融入港口实景_成片参考.png",
    "prompt_positive": (
        "真实电影镜头，现代化集装箱港口清晨金色光线，超广角航拍略低视角，"
        "大型货轮、岸桥吊机、多排整齐集装箱堆场、港区道路、牵引车和少量工人剪影，真实噪音、真实质感、透视纵深感。"
        "港区道路与堆场中央搭建一组巨大的中文片名工程装置，片名与港口物流设施深度融合，"
        "像真实搭建在码头上的临时大型工程建筑，不是字幕，不是平面贴字。"
        "标题文字必须准确写成两行：第一行“筑牢合规防线”，第二行“护航安全出口”。"
        "每个汉字的笔画由标准海运集装箱、脚手架、吊机钢梁、货柜门框、港口车辆轨迹共同构筑，"
        "工人剪影在脚手架和字形边缘作业，体现真实尺度；字形端正清晰可读，标题扎根在真实地面，"
        "有投影、有金属反光、有集装箱板纹和脚手架结构。背景港口仍然真实可信，标题是画面主体。"
        "色彩自然高级，暖金晨光、中性灰、集装箱原色、金属银，少量蓝色数据流粒子只作出口管制主题点缀。"
        "画册杂志式高级影像，开篇大片感，稳重、可信、干净，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要错别字，不要乱码，不要英文，不要多余文字，不要把标题做成普通字幕，不要标题不可读，"
        "不要logo，不要品牌，不要人物正脸，不要科幻城市，不要过度霓虹蓝，不要廉价科技风，不要卡通。"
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
    d = ImageDraw.Draw(overlay)
    d.rounded_rectangle((92, 78, 470, 126), radius=10, fill=(22, 24, 24, 118), outline=(220, 176, 92, 82), width=1)
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "镜头2 · 片名融入实景测试", font=f24, fill=(238, 232, 218, 238))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S002",
        "scene_function": "片头主视觉/片名融入真实港口实景",
        "asset_type": "packaging_ref",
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
        "reference_assets": ["01_资料收集/参考提示词"],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "参考用户新增提示词重写：强调真实场景、深度融合、片名作为港口工程建筑。",
        "user_feedback": "用户要求理解文字融入实景，像真实建筑或物品堆积而成。",
        "next_action": "检查片名文字准确性、实景融合度、标题建筑真实感。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    meta = run_dreamina()
    pack = add_review_label(meta["base_path"])
    update_tracking(meta, pack)
    print(json.dumps({"submit_id": meta["submit_id"], "base": str(meta["base_path"]), "packaging": str(pack)}, ensure_ascii=False))
