from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S006_R01_第一部分出台背景海面章节标题_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S006_R01_第一部分出台背景海面章节标题_成片参考.png"
FONT_REG = Path("C:/Windows/Fonts/msyh.ttc")
FONT_BOLD = Path("C:/Windows/Fonts/msyhbd.ttc")


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.96)
    img = ImageEnhance.Contrast(img).enhance(1.04)

    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    # Subtle right-side readability field, integrated with the sea/sky.
    panel_x = int(w * 0.59)
    panel_y = int(h * 0.29)
    panel_w = int(w * 0.30)
    panel_h = int(h * 0.26)
    for i in range(panel_w):
        alpha = int(115 * (1 - i / panel_w) ** 1.8)
        od.line([(panel_x + i, panel_y), (panel_x + i, panel_y + panel_h)], fill=(5, 15, 22, alpha))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=10))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    title_font = font(FONT_BOLD, 118)
    sub_font = font(FONT_REG, 48)
    small_font = font(FONT_REG, 34)

    x = panel_x + int(w * 0.025)
    y = panel_y + int(h * 0.045)
    accent = (214, 166, 86, 255)
    white = (242, 246, 248, 245)
    muted = (206, 219, 226, 205)

    draw.line([(x, y - 34), (x + 220, y - 34)], fill=accent, width=7)
    draw.text((x, y), "第一部分", font=sub_font, fill=muted)
    draw.text((x, y + 76), "出台背景", font=title_font, fill=white)
    draw.text((x, y + 226), "BACKGROUND", font=small_font, fill=(214, 166, 86, 185))

    # Very light vignette for frame continuity.
    vignette = Image.new("L", (w, h), 0)
    vd = ImageDraw.Draw(vignette)
    for i in range(90):
        alpha = int(55 * (1 - i / 90) ** 1.8)
        vd.rectangle([i, i, w - i - 1, h - i - 1], outline=alpha)
    vignette = vignette.filter(ImageFilter.GaussianBlur(radius=max(18, w // 140)))
    img = Image.composite(Image.new("RGBA", (w, h), (0, 0, 0, 255)), img, vignette)

    img.convert("RGB").save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
