from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S004_R01_吊装作业细节_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S004_R01_吊装作业细节_成片参考.png"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGB")

    # Keep this shot as a clean action detail. No text or HUD overlay.
    img = ImageEnhance.Color(img).enhance(0.95)
    img = ImageEnhance.Contrast(img).enhance(1.07)
    img = ImageEnhance.Sharpness(img).enhance(1.05)

    w, h = img.size
    vignette = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(vignette)
    for i in range(90):
        alpha = int(80 * (1 - i / 90) ** 1.7)
        draw.rectangle([i, i, w - i - 1, h - i - 1], outline=alpha)
    vignette = vignette.filter(ImageFilter.GaussianBlur(radius=max(18, w // 130)))
    img = Image.composite(Image.new("RGB", (w, h), (0, 0, 0)), img, vignette)

    # Very light lower matte for continuity with shot 03; not a subtitle panel.
    grad = Image.new("L", (1, h), 0)
    gd = ImageDraw.Draw(grad)
    for y in range(h):
        if y < h * 0.76:
            alpha = 0
        else:
            alpha = int(30 * ((y - h * 0.76) / (h * 0.24)) ** 1.4)
        gd.point((0, y), fill=alpha)
    grad = grad.resize((w, h))
    img = Image.composite(Image.new("RGB", (w, h), (0, 0, 0)), img, grad)

    img.save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
