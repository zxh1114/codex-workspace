import hashlib
import json
import subprocess
import sys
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
FONT_BOLD = FONT_DIR / "NotoSansSC-Bold.otf"


TASK = {
    "asset_id": "E1-S030-R04-V01",
    "base_filename": "E1_S030_R04_集装箱沉浸镜头语言_即梦.png",
    "pack_filename": "E1_S030_R04_集装箱沉浸镜头语言_成片参考.png",
    "prompt_positive": (
        "沉浸式电影镜头语言，像高品质叙事游戏里的调查任务开场，不是普通展示照。"
        "镜头在人的视线高度，站在集装箱斜侧方稍微靠近箱门的位置，画面有一点第一人称进入现场的临场感，"
        "集装箱不是正面怼脸，而是沿画面对角线延伸，打开的一侧箱门和门框在前景形成自然取景框，"
        "视线从前景门框被引导到集装箱内部深处。集装箱一侧隐藏或剖开，内部是有真实物流逻辑的抽象待审查货物："
        "托盘、密封箱、金属模块、半透明防护箱、规整货架，前中后景层次明确，货物不是杂乱堆放。"
        "画面要有环境叙事和氛围：港口清晨或傍晚的柔和自然光从侧后方进入箱内，形成体积光、空气颗粒、金属边缘光，"
        "地面有轻微反光，远处港口吊机和海面虚化，整体像玩家刚打开目标货柜准备检查线索。"
        "色彩自然高级，中性灰、金属银、木托盘暖棕、少量琥珀暖光和极少量冷青扫描反光，"
        "不要单一冷蓝，不要廉价科技蓝。画面右侧或左下方保留干净暗部负空间，给后期中文字幕和关键信息层使用。"
        "电影级写实，浅景深，广角但不畸变，空间纵深强，精致、克制、稳重，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要正面怼脸，不要普通产品展示图，不要把集装箱正面填满画面，不要杂乱货物，不要武器或敏感设备，"
        "不要可读文字，不要品牌logo，不要人物正脸，不要过度霓虹蓝，不要密集HUD，不要夸张科幻 UI，"
        "不要海报排版，不要平面拼贴，不要低质感。"
    ),
}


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
    stdout = result.stdout.strip()
    try:
        data = json.loads(stdout)
    except json.JSONDecodeError:
        start = stdout.find("{")
        end = stdout.rfind("}")
        data = json.loads(stdout[start : end + 1])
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


def add_light_packaging(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Keep packaging lighter than previous versions; the shot should carry the immersion.
    for y in range(750, 1080):
        alpha = int(185 * ((y - 750) / 330))
        d.line([(0, y), (1920, y)], fill=(8, 12, 14, alpha))

    d.rounded_rectangle((90, 82, 414, 130), radius=12, fill=(12, 17, 19, 150), outline=(220, 178, 95, 120), width=1)
    d.rounded_rectangle((1390, 134, 1816, 382), radius=20, fill=(10, 15, 17, 142), outline=(128, 167, 168, 78), width=1)
    d.line((1428, 225, 1780, 225), fill=(226, 181, 96, 160), width=2)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    f28 = ImageFont.truetype(str(FONT_REGULAR), 28)
    f34 = ImageFont.truetype(str(FONT_REGULAR), 34)
    f52 = ImageFont.truetype(str(FONT_BOLD), 52)
    f38 = ImageFont.truetype(str(FONT_BOLD), 38)

    draw.text((114, 92), "线索进入 · 货物识别", font=f24, fill=(238, 232, 218, 238))
    draw.text((1428, 162), "任务线索", font=f28, fill=(202, 218, 216, 230))
    draw.text((1428, 198), "打开货柜", font=f38, fill=(250, 244, 232, 248))
    draw.text((1428, 248), "看见货物之后，", font=f28, fill=(222, 229, 225, 236))
    draw.text((1428, 288), "继续判断用途。", font=f34, fill=(246, 207, 129, 250))

    draw.text((150, 824), "真正要识别的，不只是箱子里的货物。", font=f52, fill=(255, 251, 240, 255))
    draw.text((150, 902), "还包括它可能抵达哪里、被谁使用、最终用于什么。", font=f34, fill=(230, 236, 232, 246))
    draw.text((150, 980), "货物识别  →  用途判断  →  清单比对", font=f28, fill=(237, 190, 102, 248))

    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S030",
        "scene_function": "集装箱剖面/沉浸式镜头语言/待审查货物",
        "asset_type": "packaging_ref",
        "version": "v1",
        "status": "downloaded",
        "decision": "待评审",
        "source_tool": "dreamina_cli+local_pil",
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
        "reference_assets": [],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "按用户反馈从镜头语言和氛围重做：临场机位、前景取景框、货柜纵深、体积光、空气颗粒、自然灰金色调，字幕只做轻包装。",
        "user_feedback": "用户说明沉浸感不是成片字幕版，而是画面本身的镜头语言和氛围营造。",
        "next_action": "提交用户审查，确认底图镜头语言是否进入后续模板。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--package-existing":
        base = STYLE_DIR / TASK["base_filename"]
        meta = {
            "submit_id": sys.argv[2],
            "platform_status": "success",
            "remote_image_url": "",
            "remote_image_url_hash": "",
            "image_width": 5404,
            "image_height": 3040,
            "base_path": base,
            "commerce_credit_count": 0,
            "commerce_benefit_type": "image_basic_v5_4k",
        }
    else:
        meta = run_dreamina()
    pack = add_light_packaging(meta["base_path"])
    update_tracking(meta, pack)
    print(json.dumps({"submit_id": meta["submit_id"], "base": str(meta["base_path"]), "packaging": str(pack)}, ensure_ascii=False))
