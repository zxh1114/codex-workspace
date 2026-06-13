from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "包装效果图"
FONT_REG = Path("C:/Windows/Fonts/msyh.ttc")
FONT_BOLD = Path("C:/Windows/Fonts/msyhbd.ttc")


def f(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def grade(img: Image.Image, contrast: float = 1.06) -> Image.Image:
    img = ImageEnhance.Color(img).enhance(0.95)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    return img


def save_shot08() -> None:
    src = ROOT / "风格参考图" / "E1_S008_R06_打开书页规定散见中文质感_即梦.png"
    out = OUT_DIR / "E1_S008_R06_打开书页规定散见中文质感_成片参考.png"
    img = grade(Image.open(src).convert("RGB"))
    w, h = img.size

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    x0, y0 = int(w * 0.55), int(h * 0.33)
    panel_w, panel_h = int(w * 0.34), int(h * 0.24)
    od.rectangle([x0, y0, x0 + panel_w, y0 + panel_h], fill=(6, 15, 22, 96))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=8))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    title_font = f(FONT_BOLD, 78)
    sub_font = f(FONT_REG, 40)
    small_font = f(FONT_REG, 32)
    x, y = x0 + 68, y0 + 50
    accent = (214, 166, 86, 238)
    white = (242, 246, 248, 245)
    muted = (206, 219, 226, 210)
    draw.line([(x, y - 20), (x + 170, y - 20)], fill=accent, width=5)
    draw.text((x, y), "过去：", font=sub_font, fill=muted)
    draw.text((x, y + 62), "规定散见", font=title_font, fill=white)
    draw.text((x, y + 160), "于多部行政法规", font=sub_font, fill=white)
    draw.text((x, y + 228), "FRAGMENTED REGULATIONS", font=small_font, fill=(214, 166, 86, 178))
    img.convert("RGB").save(out, "PNG")


def save_shot09() -> None:
    src = ROOT / "风格参考图" / "E1_S009_R04_出口管制法施行沉浸光影_即梦.png"
    out = OUT_DIR / "E1_S009_R04_出口管制法施行沉浸光影_成片参考.png"
    img = grade(Image.open(src).convert("RGB"), contrast=1.08)
    w, h = img.size

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    x0, y0 = int(w * 0.50), int(h * 0.28)
    panel_w, panel_h = int(w * 0.38), int(h * 0.34)
    od.rectangle([x0, y0, x0 + panel_w, y0 + panel_h], fill=(7, 16, 22, 120))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=9))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    year_font = f(FONT_BOLD, 126)
    title_font = f(FONT_BOLD, 62)
    sub_font = f(FONT_REG, 42)
    x, y = x0 + 82, y0 + 58
    accent = (214, 166, 86, 240)
    white = (244, 247, 248, 246)
    muted = (205, 218, 225, 210)
    draw.line([(x, y - 26), (x + 210, y - 26)], fill=accent, width=6)
    draw.text((x, y), "2020", font=year_font, fill=accent)
    draw.text((x, y + 142), "《中华人民共和国出口管制法》", font=title_font, fill=white)
    draw.text((x, y + 230), "正式施行，填补法律空白", font=sub_font, fill=muted)
    img.convert("RGB").save(out, "PNG")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    save_shot08()
    save_shot09()
    print("ok")


if __name__ == "__main__":
    main()
