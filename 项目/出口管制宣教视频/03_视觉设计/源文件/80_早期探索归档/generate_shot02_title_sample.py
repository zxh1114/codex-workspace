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
FONT_BOLD = FONT_DIR / "NotoSansSC-Bold.otf"


TASK = {
    "asset_id": "E1-S002-R01-V01",
    "base_filename": "E1_S002_R01_片头主视觉港口_即梦.png",
    "pack_filename": "E1_S002_R01_片头主视觉_成片参考.png",
    "prompt_positive": (
        "高端画册杂志式政务宣教片片头主视觉，真实现代化集装箱港口清晨或黄昏，"
        "大型货轮、岸桥吊机、多排整齐集装箱堆场、地面标线和远处海面，空间真实可信。"
        "画面中部偏右有一组由金属货盒和集装箱模块构成的抽象金色纪念碑式结构，"
        "它只像标题承载装置和视觉锚点，不要生成任何可读文字。"
        "构图要为后期中文主标题预留位置：左侧约40%和下方约25%为干净低干扰阅读区，"
        "背景通过天空渐变、地面暗部和柔和景深自然形成文字承载区域，不要硬黑块。"
        "整体色彩自然高级，暖金晨光、中性灰、金属银、少量深蓝海港色，白平衡自然，冷暖阈值小，"
        "不要过冷、不要全蓝、不要廉价科技感。画面有少量克制的数据流光点和航线粒子作为出口管制主题暗示，"
        "但不能喧宾夺主。电影级真实摄影，开篇大片感，稳重、可信、干净，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要生成中文或英文文字，不要logo，不要品牌，不要人物正脸，不要乱堆集装箱，"
        "不要科幻城市，不要过度霓虹蓝，不要廉价科技风，不要硬黑块，不要卡通，不要低质感，"
        "不要让吊机或复杂线条穿过标题阅读区。"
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


def add_packaging(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Readability zones should feel like editorial grading, not pasted panels.
    for y in range(610, 1080):
        alpha = int(155 * ((y - 610) / 470))
        d.line([(0, y), (1920, y)], fill=(8, 11, 12, alpha))
    for x in range(0, 760):
        alpha = int(70 * (1 - x / 760))
        d.line([(x, 0), (x, 1080)], fill=(8, 11, 12, alpha))

    d.rounded_rectangle((92, 78, 430, 126), radius=10, fill=(22, 24, 24, 105), outline=(220, 176, 92, 82), width=1)
    d.rectangle((150, 752, 725, 756), fill=(219, 177, 96, 180))
    d.rounded_rectangle((1392, 776, 1816, 936), radius=16, fill=(12, 15, 16, 100), outline=(220, 226, 220, 38), width=1)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)

    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    f28 = ImageFont.truetype(str(FONT_REGULAR), 28)
    f34 = ImageFont.truetype(str(FONT_REGULAR), 34)
    f78 = ImageFont.truetype(str(FONT_BOLD), 78)
    f48 = ImageFont.truetype(str(FONT_BOLD), 48)

    draw.text((116, 90), "出口管制政策宣贯", font=f24, fill=(238, 232, 218, 238))

    # Main title: no punctuation in headline, line-broken as a title block.
    draw.text((150, 642), "筑牢合规防线", font=f78, fill=(255, 252, 242, 255))
    draw.text((150, 742), "护航安全出口", font=f78, fill=(255, 252, 242, 255))
    draw.text((150, 848), "以制度边界守护开放通道", font=f34, fill=(226, 233, 230, 245))
    draw.text((150, 930), "安全  /  合规  /  发展", font=f28, fill=(235, 190, 101, 245))

    draw.text((1424, 812), "片头主视觉", font=f24, fill=(180, 198, 198, 220))
    draw.text((1424, 850), "港口开篇", font=f48, fill=(250, 246, 235, 248))
    draw.text((1424, 908), "真实场景  ·  标题主导", font=f28, fill=(224, 231, 226, 236))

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
        "scene_function": "片头主视觉/全片标题/港口开篇",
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
        "visual_review": "镜头2片头主视觉首版：真实港口开篇、标题无标点分行排版、画册杂志式阅读区。",
        "user_feedback": "",
        "next_action": "提交用户审查，确认是否作为片头主视觉方向。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    meta = run_dreamina()
    pack = add_packaging(meta["base_path"])
    update_tracking(meta, pack)
    print(json.dumps({"submit_id": meta["submit_id"], "base": str(meta["base_path"]), "packaging": str(pack)}, ensure_ascii=False))
