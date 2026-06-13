import json
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(r"D:\codex工作区\项目\出口管制宣教视频")
STYLE_DIR = ROOT / "03_视觉设计" / "风格参考图"
PACK_DIR = ROOT / "03_视觉设计" / "包装效果图"
TRACK = STYLE_DIR / "即梦风格参考图_追踪台账_v3.json"
FONT_DIR = ROOT / "03_视觉设计" / "hyperframes包装样张" / "assets" / "fonts"
FONT_REGULAR = FONT_DIR / "NotoSansSC-Regular.otf"
FONT_BOLD = FONT_DIR / "NotoSansSC-Bold.otf"

BASE = STYLE_DIR / "E1_S030_R03_集装箱斜侧剖面_即梦.png"
OUT = PACK_DIR / "E1_S030_R03_集装箱剖面_沉浸引导包装样张.png"


def font(path: Path, size: int):
    return ImageFont.truetype(str(path), size)


def rounded(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def glow_line(layer, points, color, width=2, glow=8):
    glow_layer = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer)
    gd.line(points, fill=color[:3] + (80,), width=width + glow)
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(glow / 2))
    layer.alpha_composite(glow_layer)
    ImageDraw.Draw(layer).line(points, fill=color, width=width)


def main():
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(BASE).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Darken only where text lives, keeping the image immersive.
    bottom = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(bottom)
    for y in range(710, 1080):
        alpha = int(205 * ((y - 710) / 370))
        bd.line([(0, y), (1920, y)], fill=(9, 13, 15, alpha))
    overlay = Image.alpha_composite(overlay, bottom)
    d = ImageDraw.Draw(overlay)

    # Guided mission panel.
    rounded(d, (1290, 118, 1818, 754), 24, (9, 14, 17, 178), (228, 188, 112, 108), 1)
    d.line((1332, 232, 1778, 232), fill=(230, 184, 96, 185), width=2)
    d.line((1332, 612, 1778, 612), fill=(117, 165, 172, 110), width=1)

    # Top mission capsule and progress.
    rounded(d, (84, 78, 452, 128), 12, (13, 18, 20, 165), (230, 184, 96, 120), 1)
    rounded(d, (84, 146, 392, 184), 18, (13, 18, 20, 135), (125, 168, 172, 90), 1)
    d.line((122, 165, 340, 165), fill=(80, 112, 116, 190), width=3)
    for x, active in [(122, True), (232, True), (340, False)]:
        fill = (235, 190, 100, 240) if active else (80, 112, 116, 220)
        d.ellipse((x - 8, 157, x + 8, 173), fill=fill)

    # Interactive focus path.
    teal = (111, 188, 196, 168)
    amber = (231, 184, 96, 180)
    glow_line(overlay, [(495, 425), (765, 425), (965, 502), (1260, 502)], teal, 2, 8)
    glow_line(overlay, [(560, 633), (820, 694), (1165, 694), (1288, 650)], amber, 2, 8)
    d = ImageDraw.Draw(overlay)
    for xy, num, col in [
        ((470, 400, 522, 452), "1", teal),
        ((532, 608, 584, 660), "2", amber),
        ((1238, 476, 1290, 528), "3", teal),
    ]:
        d.ellipse(xy, fill=(11, 18, 20, 205), outline=col, width=2)
        tx = xy[0] + 18
        ty = xy[1] + 10
        d.text((tx, ty), num, font=font(FONT_BOLD, 24), fill=(246, 241, 225, 245))

    # Subtle scan bracket around cargo.
    d.rectangle((360, 322, 835, 760), outline=(229, 187, 105, 78), width=2)
    d.line((360, 322, 440, 322), fill=amber, width=3)
    d.line((360, 322, 360, 402), fill=amber, width=3)
    d.line((835, 760, 755, 760), fill=amber, width=3)
    d.line((835, 760, 835, 680), fill=amber, width=3)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)

    f24 = font(FONT_REGULAR, 24)
    f28 = font(FONT_REGULAR, 28)
    f30 = font(FONT_REGULAR, 30)
    f34 = font(FONT_REGULAR, 34)
    f38b = font(FONT_BOLD, 38)
    f48b = font(FONT_BOLD, 48)
    f56b = font(FONT_BOLD, 56)

    draw.text((112, 91), "任务引导 · 货物识别", font=f24, fill=(238, 232, 218, 238))
    draw.text((104, 154), "线索 01 / 03", font=f24, fill=(207, 222, 221, 226))

    draw.text((1332, 152), "线索 01", font=f28, fill=(214, 226, 224, 230))
    draw.text((1332, 186), "打开集装箱", font=f38b, fill=(250, 246, 235, 250))
    draw.text((1332, 258), "先看见货物", font=f34, fill=(222, 228, 224, 238))
    draw.text((1332, 309), "再判断用途", font=f56b, fill=(248, 209, 132, 255))
    draw.text((1332, 394), "物项属性  /  技术参数", font=f28, fill=(199, 214, 214, 228))
    draw.text((1332, 438), "最终用户  /  使用场景", font=f28, fill=(199, 214, 214, 228))
    draw.text((1332, 520), "下一步", font=f24, fill=(169, 195, 197, 230))
    draw.text((1332, 552), "进入清单比对", font=f34, fill=(245, 240, 226, 245))
    draw.text((1332, 640), "提示", font=f24, fill=(169, 195, 197, 225))
    draw.text((1332, 674), "名称不是结论，流向才是关键。", font=f28, fill=(239, 235, 222, 238))

    draw.text((150, 805), "你看到的是一个箱子，", font=f48b, fill=(255, 251, 240, 255))
    draw.text((150, 868), "系统要判断的是它可能抵达哪里、被谁使用、用于什么。", font=f34, fill=(230, 236, 232, 246))
    draw.text((150, 948), "货物识别  →  用途判断  →  清单比对", font=f30, fill=(237, 190, 102, 248))

    composite.convert("RGB").save(OUT, quality=96)
    update_tracking()
    print(OUT)


def update_tracking():
    now = datetime.now().isoformat(timespec="seconds")
    records = json.loads(TRACK.read_text(encoding="utf-8-sig"))
    base_record = next((r for r in records if r.get("asset_id") == "E1-S030-R03-V01"), {})
    record = dict(base_record)
    record.update(
        {
            "asset_id": "E1-S030-R03-V02",
            "asset_type": "packaging_ref",
            "version": "v2",
            "status": "downloaded",
            "decision": "待评审",
            "source_tool": "dreamina_cli+local_pil",
            "submit_id": base_record.get("submit_id", "e918ac5c-2dc5-4572-bd57-4f3ac2e77471"),
            "result_index": 0,
            "expected_filename": OUT.name,
            "output_path": str(BASE.relative_to(ROOT)).replace("\\", "/"),
            "absolute_path": str(BASE),
            "packaging_output_path": str(OUT.relative_to(ROOT)).replace("\\", "/"),
            "packaging_absolute_path": str(OUT),
            "download_status": "downloaded",
            "download_verified": OUT.exists(),
            "file_size_bytes": OUT.stat().st_size if OUT.exists() else None,
            "visual_review": "在用户认可的画风上增加沉浸式游戏引导感：任务胶囊、线索进度、节点编号、扫描框、下一步提示，保持字幕信息为主角。",
            "user_feedback": "用户认可画风，希望再多一些沉浸感，像游戏引导一样带着往下走。",
            "next_action": "提交用户审查，确认是否作为后续包装模板。",
            "updated_at": now,
            "created_at": now,
        }
    )
    records = [r for r in records if r.get("asset_id") != "E1-S030-R03-V02"]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
