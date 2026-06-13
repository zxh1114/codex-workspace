import hashlib
import json
import subprocess
import time
import urllib.request
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(r"D:\codex工作区\项目\出口管制宣教视频")
DREAMINA = Path.home() / ".dreamina_cli" / "dreamina" / "dreamina.exe"
STYLE_DIR = ROOT / "03_视觉设计" / "风格参考图"
PACK_DIR = ROOT / "03_视觉设计" / "包装效果图"
TRACK = STYLE_DIR / "即梦风格参考图_追踪台账_v3.json"
FONT_DIR = ROOT / "03_视觉设计" / "hyperframes包装样张" / "assets" / "fonts"
FONT_REGULAR = FONT_DIR / "NotoSansSC-Regular.otf"
FONT_BOLD = FONT_DIR / "NotoSansSC-Bold.otf"


TASK = {
    "asset_id": "E1-S002-R02-V01",
    "base_filename": "E1_S002_R02_片头港口背景_即梦.png",
    "pack_filename": "E1_S002_R02_片头标题港口元素构成_成片参考.png",
    "prompt_positive": (
        "高端画册杂志式政务宣教片片头背景，真实现代化集装箱港口清晨或黄昏，"
        "大型货轮、岸桥吊机、多排整齐集装箱堆场、地面标线、远处海面和港口道路，空间真实可信。"
        "画面不要出现任何文字，不要中心雕塑，不要单独堆一堆金色箱子。"
        "左侧和中下部预留大面积干净标题区域，背景低对比、低干扰，方便后期放置大型中文片名。"
        "港口元素丰富但不能穿过标题区：吊机在远处，集装箱堆场在中远景，车辆和工人只是极小剪影。"
        "色彩自然高级，暖金晨光、中性灰、金属银、少量深蓝港口色，白平衡自然，冷暖阈值小。"
        "电影级真实摄影，开篇大片感，稳重、可信、干净，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要生成中文或英文文字，不要logo，不要品牌，不要人物正脸，不要中心金色箱子雕塑，"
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


def draw_tiny_crane(draw, x, y, scale=1.0, color=(238, 190, 100, 230)):
    w = int(110 * scale)
    h = int(70 * scale)
    draw.line((x, y, x + w, y - int(20 * scale)), fill=color, width=max(1, int(3 * scale)))
    draw.line((x + int(8 * scale), y, x + int(22 * scale), y + h), fill=color, width=max(1, int(3 * scale)))
    draw.line((x + int(48 * scale), y - int(8 * scale), x + int(66 * scale), y + h), fill=color, width=max(1, int(3 * scale)))
    draw.line((x + w - int(18 * scale), y - int(17 * scale), x + w - int(18 * scale), y + int(36 * scale)), fill=color, width=max(1, int(2 * scale)))
    draw.rectangle((x + w - int(29 * scale), y + int(36 * scale), x + w - int(7 * scale), y + int(48 * scale)), outline=color, width=max(1, int(2 * scale)))


def draw_tiny_truck(draw, x, y, scale=1.0, color=(238, 190, 100, 220)):
    draw.rectangle((x, y, x + int(62 * scale), y + int(23 * scale)), fill=color)
    draw.rectangle((x + int(42 * scale), y - int(13 * scale), x + int(72 * scale), y + int(23 * scale)), fill=color)
    draw.ellipse((x + int(8 * scale), y + int(18 * scale), x + int(24 * scale), y + int(34 * scale)), fill=(30, 30, 28, 230))
    draw.ellipse((x + int(50 * scale), y + int(18 * scale), x + int(66 * scale), y + int(34 * scale)), fill=(30, 30, 28, 230))


def draw_worker(draw, x, y, scale=1.0, color=(245, 229, 190, 220)):
    r = int(5 * scale)
    draw.ellipse((x - r, y - int(34 * scale), x + r, y - int(24 * scale)), fill=color)
    draw.line((x, y - int(24 * scale), x, y), fill=color, width=max(1, int(3 * scale)))
    draw.line((x, y - int(16 * scale), x - int(12 * scale), y - int(6 * scale)), fill=color, width=max(1, int(2 * scale)))
    draw.line((x, y - int(16 * scale), x + int(12 * scale), y - int(8 * scale)), fill=color, width=max(1, int(2 * scale)))
    draw.line((x, y, x - int(8 * scale), y + int(18 * scale)), fill=color, width=max(1, int(2 * scale)))
    draw.line((x, y, x + int(8 * scale), y + int(18 * scale)), fill=color, width=max(1, int(2 * scale)))


def create_container_text(text: str, font_size: int, width: int, height: int):
    font = ImageFont.truetype(str(FONT_BOLD), font_size)
    mask = Image.new("L", (width, height), 0)
    md = ImageDraw.Draw(mask)
    bbox = md.textbbox((0, 0), text, font=font)
    x = -bbox[0]
    y = -bbox[1]
    md.text((x, y), text, font=font, fill=255)

    fill = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fill)
    for yy in range(height):
        warm = int(170 + 45 * (1 - yy / max(1, height)))
        fd.line((0, yy, width, yy), fill=(warm, 126 + yy // 18, 58, 255))

    # Container panel lines clipped by mask.
    panel = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    step = 58
    for xx in range(0, width, step):
        pd.line((xx, 0, xx, height), fill=(86, 58, 30, 120), width=3)
        pd.line((xx + 8, 0, xx + 8, height), fill=(255, 231, 172, 80), width=1)
    for yy in range(22, height, 46):
        pd.line((0, yy, width, yy), fill=(78, 54, 32, 90), width=2)
    fill = Image.alpha_composite(fill, panel)

    # Gold bevel outline.
    outline = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    od = ImageDraw.Draw(outline)
    for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, 2)]:
        od.bitmap((dx, dy), mask, fill=(255, 223, 151, 170))
    text_img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    text_img = Image.alpha_composite(text_img, outline)
    clipped = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    clipped.paste(fill, (0, 0), mask)
    text_img = Image.alpha_composite(text_img, clipped)

    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.bitmap((8, 10), mask, fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(5))
    return Image.alpha_composite(shadow, text_img), mask


def add_packaging(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    for y in range(540, 1080):
        alpha = int(145 * ((y - 540) / 540))
        d.line([(0, y), (1920, y)], fill=(8, 11, 12, alpha))
    for x in range(0, 850):
        alpha = int(76 * (1 - x / 850))
        d.line([(x, 0), (x, 1080)], fill=(8, 11, 12, alpha))

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)

    title_layer = Image.new("RGBA", composite.size, (0, 0, 0, 0))
    line1, _ = create_container_text("筑牢合规防线", 112, 860, 140)
    line2, _ = create_container_text("护航安全出口", 112, 860, 140)
    title_layer.alpha_composite(line1, (132, 570))
    title_layer.alpha_composite(line2, (132, 700))

    td = ImageDraw.Draw(title_layer)
    # Port elements are attached to title, making the title itself the visual object.
    draw_tiny_crane(td, 172, 548, 0.72)
    draw_tiny_crane(td, 558, 548, 0.58, color=(245, 225, 172, 210))
    draw_tiny_truck(td, 658, 838, 0.78)
    draw_worker(td, 222, 842, 0.9)
    draw_worker(td, 772, 842, 0.78)
    td.line((150, 838, 880, 838), fill=(229, 180, 91, 200), width=4)
    td.line((150, 838, 150, 870), fill=(229, 180, 91, 130), width=2)
    td.line((880, 838, 880, 870), fill=(229, 180, 91, 130), width=2)

    composite = Image.alpha_composite(composite, title_layer)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    f28 = ImageFont.truetype(str(FONT_REGULAR), 28)
    f34 = ImageFont.truetype(str(FONT_REGULAR), 34)
    f40 = ImageFont.truetype(str(FONT_BOLD), 40)

    draw.rounded_rectangle((92, 78, 430, 126), radius=10, fill=(22, 24, 24, 105), outline=(220, 176, 92, 82), width=1)
    draw.text((116, 90), "出口管制政策宣贯", font=f24, fill=(238, 232, 218, 238))
    draw.text((150, 868), "以制度边界守护开放通道", font=f34, fill=(226, 233, 230, 245))
    draw.text((150, 942), "安全  /  合规  /  发展", font=f28, fill=(235, 190, 101, 245))

    draw.rounded_rectangle((1392, 776, 1816, 936), radius=16, fill=(12, 15, 16, 96), outline=(220, 226, 220, 38), width=1)
    draw.text((1424, 812), "片头主视觉", font=f24, fill=(180, 198, 198, 220))
    draw.text((1424, 850), "标题即结构", font=f40, fill=(250, 246, 235, 248))
    draw.text((1424, 908), "港口元素构成片名", font=f28, fill=(224, 231, 226, 236))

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
        "scene_function": "片头主视觉/片名由港口元素构成",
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
        "visual_review": "根据用户反馈重做片头：片名本身由集装箱纹理、吊机、车辆、工人剪影等港口元素构成，不再只是中间堆箱子。",
        "user_feedback": "用户指出片头重点是片子名称，要用港口元素组成片名文字，而不是堆一堆箱子。",
        "next_action": "提交用户审查，确认标题构成方式和片头气势。",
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
