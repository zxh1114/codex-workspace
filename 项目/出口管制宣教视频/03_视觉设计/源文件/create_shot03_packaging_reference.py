from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "风格参考图" / "E1_S003_R01_港口大场面_即梦.png"
OUT_DIR = ROOT / "包装效果图"
OUT = OUT_DIR / "E1_S003_R01_港口大场面_成片参考.png"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGB")

    # Mild cinematic grade only. Shot 03 carries no title/subtitle overlay.
    img = ImageEnhance.Color(img).enhance(0.94)
    img = ImageEnhance.Contrast(img).enhance(1.06)
    img = ImageEnhance.Sharpness(img).enhance(1.04)

    w, h = img.size
    vignette = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(vignette)
    for i in range(80):
        alpha = int(95 * (1 - i / 80) ** 1.8)
        draw.rectangle([i, i, w - i - 1, h - i - 1], outline=alpha)
    vignette = vignette.filter(ImageFilter.GaussianBlur(radius=max(18, w // 130)))
    img = Image.composite(Image.new("RGB", (w, h), (0, 0, 0)), img, vignette)

    grad = Image.new("L", (1, h), 0)
    grad_draw = ImageDraw.Draw(grad)
    for y in range(h):
        if y < h * 0.72:
            alpha = 0
        else:
            alpha = int(38 * ((y - h * 0.72) / (h * 0.28)) ** 1.5)
        grad_draw.point((0, y), fill=alpha)
    grad = grad.resize((w, h))
    img = Image.composite(Image.new("RGB", (w, h), (0, 0, 0)), img, grad)

    img.save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
