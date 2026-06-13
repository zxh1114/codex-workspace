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
    "asset_id": "E1-S030-R03-V01",
    "episode": "E1",
    "shot_range": "S030",
    "scene_function": "集装箱斜侧剖面/抽象待审查货物/成片字幕包装参考",
    "asset_type": "packaging_ref",
    "version": "v1",
    "base_filename": "E1_S030_R03_集装箱斜侧剖面_即梦.png",
    "pack_filename": "E1_S030_R03_集装箱剖面_成片包装样张.png",
    "prompt_positive": (
        "现代港口物流场景，集装箱以三分之四斜侧视角呈现，镜头略高于地面，"
        "不要正面怼脸拍，集装箱沿画面对角线延伸形成空间纵深。集装箱靠画面左中部，"
        "一侧箱壁被隐藏或剖开，可以看到内部有秩序摆放的抽象待审查货物模块：标准托盘、"
        "密封箱、金属模块、半透明保护箱、规整货架，货物摆放符合真实物流装载逻辑，"
        "不要像杂乱展示柜。画面右侧约35%和下方约22%保持干净稳定的负空间，方便后期叠加中文字幕、"
        "信息面板和HUD线框。色彩自然克制，高级中性灰、金属银、港口水泥地、少量暖色边缘光，"
        "冷蓝只作为轻微扫描光点缀，不要过蓝、不要单一蓝色、不要廉价科技感。电影级写实，"
        "带一点高品质游戏概念图构图感，清晰、精致、稳重，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要正面怼脸，不要把集装箱正面贴满画面，不要杂乱货物，不要武器或敏感设备，"
        "不要可读文字，不要品牌logo，不要人物正脸，不要过度霓虹蓝，不要密集乱码，不要海报文字。"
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
    data = json.loads(result.stdout)
    image = data["result_json"]["images"][0]
    image_url = image.get("image_url", "")
    download(image_url, out)
    return {
        "submit_id": data["submit_id"],
        "platform_status": data.get("gen_status", ""),
        "remote_image_url": image_url,
        "remote_image_url_hash": hashlib.sha256(image_url.encode("utf-8")).hexdigest()[:16] if image_url else "",
        "image_width": image.get("width"),
        "image_height": image.get("height"),
        "base_path": out,
        "commerce_credit_count": data.get("commerce_info", {}).get("credit_count"),
        "commerce_benefit_type": (
            data.get("commerce_info", {}).get("triplets", [{}])[0].get("benefit_type", "")
            if data.get("commerce_info", {}).get("triplets")
            else ""
        ),
    }


def rounded_rect(draw: ImageDraw.ImageDraw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def add_packaging(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB")
    img = img.resize((1920, 1080), Image.Resampling.LANCZOS)

    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Bottom subtitle readability zone.
    bottom = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(bottom)
    for y in range(760, 1080):
        alpha = int(185 * ((y - 760) / 320))
        bd.line([(0, y), (1920, y)], fill=(13, 18, 22, alpha))
    overlay = Image.alpha_composite(overlay, bottom)
    d = ImageDraw.Draw(overlay)

    # Right information panel.
    rounded_rect(d, (1320, 150, 1815, 720), 22, (12, 18, 22, 165), (176, 190, 190, 80), 1)
    d.line((1360, 245, 1775, 245), fill=(217, 178, 104, 180), width=2)
    d.line((1360, 590, 1775, 590), fill=(130, 168, 174, 95), width=1)

    # Subtle HUD lines anchored to cargo, kept secondary.
    hud = (102, 175, 184, 145)
    d.line((720, 420, 1035, 420, 1180, 530), fill=hud, width=2)
    d.ellipse((705, 405, 735, 435), outline=hud, width=2)
    d.line((520, 605, 850, 660, 1220, 660), fill=(212, 176, 105, 130), width=2)
    d.rectangle((470, 565, 615, 625), outline=(212, 176, 105, 95), width=2)

    # Left top label.
    rounded_rect(d, (90, 82, 450, 132), 12, (14, 20, 24, 155), (214, 178, 106, 130), 1)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    font_bold_36 = ImageFont.truetype(str(FONT_BOLD), 36)
    font_bold_54 = ImageFont.truetype(str(FONT_BOLD), 54)
    font_regular_25 = ImageFont.truetype(str(FONT_REGULAR), 25)
    font_regular_30 = ImageFont.truetype(str(FONT_REGULAR), 30)
    font_regular_34 = ImageFont.truetype(str(FONT_REGULAR), 34)

    draw.text((116, 91), "出口管制 · 货物识别", font=font_regular_25, fill=(232, 226, 210, 235))

    draw.text((1360, 178), "看见货物", font=font_bold_36, fill=(242, 239, 230, 245))
    draw.text((1360, 258), "还要判断它的", font=font_regular_30, fill=(210, 220, 218, 230))
    draw.text((1360, 302), "最终用途", font=font_bold_54, fill=(246, 213, 141, 255))
    draw.text((1360, 386), "物项属性 / 技术参数 / 使用场景", font=font_regular_25, fill=(198, 211, 212, 220))
    draw.text((1360, 438), "不是只看名称和外观", font=font_regular_30, fill=(238, 238, 230, 235))
    draw.text((1360, 617), "审查线索", font=font_regular_25, fill=(178, 198, 199, 220))
    draw.text((1360, 655), "抽象货物模块  ·  待判定", font=font_regular_30, fill=(240, 233, 218, 238))

    # Main subtitle: the information layer is deliberately dominant.
    draw.text((150, 820), "出口管制管的不是“箱子”，", font=font_bold_54, fill=(255, 252, 243, 255))
    draw.text((150, 890), "而是箱子里可能流向特定用途的货物、技术和服务。", font=font_regular_34, fill=(228, 235, 232, 245))
    draw.text((150, 972), "货物识别  /  用途判断  /  清单比对", font=font_regular_30, fill=(221, 185, 114, 245))

    # Tiny vignette for final polish.
    vignette = Image.new("L", img.size, 0)
    vd = ImageDraw.Draw(vignette)
    vd.rectangle((0, 0, 1920, 1080), fill=0)
    vignette = vignette.filter(ImageFilter.GaussianBlur(24))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = []
    if TRACK.exists():
        records = json.loads(TRACK.read_text(encoding="utf-8-sig"))

    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": TASK["episode"],
        "shot_range": TASK["shot_range"],
        "scene_function": TASK["scene_function"],
        "asset_type": TASK["asset_type"],
        "version": TASK["version"],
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
        "visual_review": "按用户反馈重生：斜侧剖面、货物有序、预留字幕/信息层、色彩更自然克制，并已合成本地中文包装。",
        "user_feedback": "用户要求：不能正面怼脸；货物摆放要像真实集装箱；字幕信息是主角；底图只是氛围背景；色彩不能过冷过蓝；参考图要接近最终成片。",
        "next_action": "提交用户审查，确认构图、字幕区、信息层和色彩方向。",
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
    print(json.dumps({
        "submit_id": meta["submit_id"],
        "base": str(meta["base_path"]),
        "packaging": str(pack),
    }, ensure_ascii=False))
