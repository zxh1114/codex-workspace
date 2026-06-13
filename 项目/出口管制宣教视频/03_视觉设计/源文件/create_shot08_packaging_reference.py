from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S008_R05_单一纸面规定散见_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S008_R05_单一纸面规定散见_成片参考.png"
FONT_REG = Path("C:/Windows/Fonts/msyh.ttc")
FONT_BOLD = Path("C:/Windows/Fonts/msyhbd.ttc")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.95)
    img = ImageEnhance.Contrast(img).enhance(1.08)

    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    x0, y0 = int(w * 0.58), int(h * 0.34)
    panel_w, panel_h = int(w * 0.32), int(h * 0.24)
    for i in range(panel_w):
        alpha = int(104 * (1 - i / panel_w) ** 1.75)
        od.line([(x0 + i, y0), (x0 + i, y0 + panel_h)], fill=(7, 16, 22, alpha))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=8))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    title_font = ImageFont.truetype(str(FONT_BOLD), 78)
    sub_font = ImageFont.truetype(str(FONT_REG), 40)
    small_font = ImageFont.truetype(str(FONT_REG), 32)
    x, y = x0 + 70, y0 + 52
    accent = (214, 166, 86, 235)
    white = (242, 246, 248, 244)
    muted = (206, 219, 226, 205)

    draw.line([(x, y - 20), (x + 170, y - 20)], fill=accent, width=5)
    draw.text((x, y), "过去：", font=sub_font, fill=muted)
    draw.text((x, y + 62), "规定散见", font=title_font, fill=white)
    draw.text((x, y + 160), "于多部行政法规", font=sub_font, fill=white)
    draw.text((x, y + 228), "FRAGMENTED REGULATIONS", font=small_font, fill=(214, 166, 86, 178))

    img.convert("RGB").save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
