from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S010_R05_两用物项条例出台沉浸光影_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S010_R05_两用物项条例出台沉浸光影_成片参考.png"
FONT_REG = Path("C:/Windows/Fonts/msyh.ttc")
FONT_BOLD = Path("C:/Windows/Fonts/msyhbd.ttc")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.96)
    img = ImageEnhance.Contrast(img).enhance(1.08)

    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    x0, y0 = int(w * 0.51), int(h * 0.30)
    panel_w, panel_h = int(w * 0.39), int(h * 0.36)
    od.rectangle([x0, y0, x0 + panel_w, y0 + panel_h], fill=(6, 15, 22, 118))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=9))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    draw = ImageDraw.Draw(img)
    year_font = ImageFont.truetype(str(FONT_BOLD), 126)
    title_font = ImageFont.truetype(str(FONT_BOLD), 56)
    sub_font = ImageFont.truetype(str(FONT_REG), 42)
    small_font = ImageFont.truetype(str(FONT_REG), 32)

    x, y = x0 + 76, y0 + 56
    accent = (214, 166, 86, 240)
    white = (244, 247, 248, 246)
    muted = (205, 218, 225, 210)
    draw.line([(x, y - 26), (x + 210, y - 26)], fill=accent, width=6)
    draw.text((x, y), "2024", font=year_font, fill=accent)
    draw.text((x, y + 142), "《中华人民共和国", font=title_font, fill=white)
    draw.text((x, y + 214), "两用物项出口管制条例》", font=title_font, fill=white)
    draw.text((x, y + 300), "重磅出台", font=sub_font, fill=muted)
    draw.text((x, y + 358), "DUAL-USE ITEMS EXPORT CONTROL", font=small_font, fill=(214, 166, 86, 178))

    img.convert("RGB").save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
