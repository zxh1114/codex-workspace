from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S007_R06_海面渐变单一纸面_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S007_R06_海面渐变单一纸面_成片参考.png"
FONT_REG = Path("C:/Windows/Fonts/msyh.ttc")
FONT_BOLD = Path("C:/Windows/Fonts/msyhbd.ttc")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.96)
    img = ImageEnhance.Contrast(img).enhance(1.04)

    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    x0, y0 = int(w * 0.055), int(h * 0.68)
    panel_w, panel_h = int(w * 0.43), int(h * 0.14)
    for i in range(panel_h):
        alpha = int(92 * (1 - i / panel_h) ** 1.7)
        od.line([(x0, y0 + i), (x0 + panel_w, y0 + i)], fill=(4, 14, 20, alpha))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=7))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    title_font = ImageFont.truetype(str(FONT_BOLD), 64)
    small_font = ImageFont.truetype(str(FONT_REG), 34)
    accent = (214, 166, 86, 235)
    white = (242, 246, 248, 242)
    muted = (210, 222, 228, 205)

    tx, ty = x0 + 60, y0 + 34
    draw.line([(tx, ty - 18), (tx + 150, ty - 18)], fill=accent, width=5)
    draw.text((tx, ty), "过去，规定散见于多部法规中", font=title_font, fill=white)
    draw.text((tx, ty + 86), "从现实海面进入制度背景", font=small_font, fill=muted)

    vignette = Image.new("L", (w, h), 0)
    vd = ImageDraw.Draw(vignette)
    for i in range(90):
        alpha = int(58 * (1 - i / 90) ** 1.8)
        vd.rectangle([i, i, w - i - 1, h - i - 1], outline=alpha)
    vignette = vignette.filter(ImageFilter.GaussianBlur(radius=max(18, w // 140)))
    img = Image.composite(Image.new("RGBA", (w, h), (0, 0, 0, 255)), img, vignette)

    img.convert("RGB").save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
