from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S009_R03_出口管制法施行主信息区_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S009_R03_出口管制法施行主信息区_成片参考.png"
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

    x0, y0 = int(w * 0.36), int(h * 0.34)
    panel_w, panel_h = int(w * 0.36), int(h * 0.30)
    od.rounded_rectangle([x0, y0, x0 + panel_w, y0 + panel_h], radius=0, fill=(8, 17, 24, 112))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=6))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    year_font = ImageFont.truetype(str(FONT_BOLD), 126)
    title_font = ImageFont.truetype(str(FONT_BOLD), 64)
    sub_font = ImageFont.truetype(str(FONT_REG), 42)
    x, y = x0 + 90, y0 + 58
    accent = (214, 166, 86, 240)
    white = (244, 247, 248, 246)
    muted = (205, 218, 225, 210)

    draw.line([(x, y - 26), (x + 210, y - 26)], fill=accent, width=6)
    draw.text((x, y), "2020", font=year_font, fill=accent)
    draw.text((x, y + 142), "《中华人民共和国出口管制法》", font=title_font, fill=white)
    draw.text((x, y + 230), "正式施行，填补法律空白", font=sub_font, fill=muted)

    img.convert("RGB").save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
