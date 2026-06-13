from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "03_视觉设计" / "风格参考图" / "E1_S3_01_集装箱透视蓝图_即梦.png"
OUT_DIR = ROOT / "03_视觉设计" / "包装效果图"
OUT = OUT_DIR / "E1_S3_01_集装箱透视蓝图_包装效果.png"

FONT_REG = r"C:\Windows\Fonts\Noto Sans SC (TrueType).otf"
FONT_MED = r"C:\Windows\Fonts\Noto Sans SC Medium (TrueType).otf"
FONT_BOLD = r"C:\Windows\Fonts\Noto Sans SC Bold (TrueType).otf"


def font(size, bold=False, medium=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_MED if medium else FONT_REG, size)


def draw_panel(draw, box, fill, outline, radius=24, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_text(draw, xy, value, size, fill, bold=False, medium=False, anchor=None):
    draw.text(xy, value, font=font(size, bold=bold, medium=medium), fill=fill, anchor=anchor)


def corner_ticks(draw, box, color, length=40, width=3):
    x1, y1, x2, y2 = box
    points = [
        [(x1, y1 + length), (x1, y1), (x1 + length, y1)],
        [(x2 - length, y1), (x2, y1), (x2, y1 + length)],
        [(x2, y2 - length), (x2, y2), (x2 - length, y2)],
        [(x1 + length, y2), (x1, y2), (x1, y2 - length)],
    ]
    for p in points:
        draw.line(p, fill=color, width=width, joint="curve")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC).convert("RGBA")
    img = img.resize((1920, 1080), Image.LANCZOS)

    # Darken the far right to reserve a clean post-production information area.
    shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for x in range(1030, 1920):
        alpha = int(30 + (x - 1030) / 890 * 135)
        sd.line((x, 0, x, 1080), fill=(0, 12, 24, min(alpha, 165)))
    img = Image.alpha_composite(img, shade)

    draw = ImageDraw.Draw(img)
    cyan = (82, 231, 255, 230)
    gold = (239, 207, 132, 255)
    white = (255, 255, 255, 255)

    # Chapter ribbon
    draw_panel(draw, (80, 78, 520, 150), (3, 26, 42, 185), cyan, 14, 2)
    draw_text(draw, (112, 98), "第五部分  管什么", 34, (154, 241, 255, 255), bold=True)

    # Main information panel
    panel = (1115, 178, 1785, 850)
    draw_panel(draw, panel, (2, 18, 34, 205), cyan, 26, 2)
    corner_ticks(draw, panel, cyan, 52, 4)

    draw_text(draw, (1160, 255), "管制物项", 66, gold, bold=True)
    draw.line((1160, 350, 1725, 350), fill=(239, 207, 132, 190), width=3)

    labels = [
        ("两用物项", "民用 / 军用"),
        ("军品", "军事目的"),
        ("核", "核材料 / 核技术"),
        ("其他物项", "安全相关"),
    ]
    card_w, card_h = 252, 118
    for i, (title, desc) in enumerate(labels):
        col = i % 2
        row = i // 2
        x = 1160 + col * 292
        y = 405 + row * 152
        draw_panel(draw, (x, y, x + card_w, y + card_h), (5, 45, 62, 165), (82, 231, 255, 180), 14, 2)
        draw.ellipse((x + 24, y + 28, x + 52, y + 56), outline=cyan, width=3)
        draw_text(draw, (x + 72, y + 22), title, 32, white, bold=True)
        draw_text(draw, (x + 72, y + 70), desc, 24, (214, 239, 246, 245), medium=True)

    # Reminder box
    alert = (1160, 735, 1725, 815)
    draw_panel(draw, alert, (10, 80, 92, 190), (95, 244, 255, 230), 14, 2)
    draw_text(draw, (1190, 758), "特别提醒：技术、服务、数据", 27, white, medium=True)
    draw_text(draw, (1190, 792), "也可能纳入审查", 27, white, medium=True)

    # Small blueprint callouts
    callout_color = (98, 245, 255, 190)
    draw.line((865, 492, 1090, 402), fill=callout_color, width=2)
    draw.line((1090, 402, 1140, 402), fill=callout_color, width=2)
    draw_panel(draw, (628, 438, 918, 492), (2, 18, 34, 150), (98, 245, 255, 160), 10, 1)
    draw_text(draw, (652, 450), "X光透视 / 蓝图拆解", 26, (226, 250, 255, 245), medium=True)
    draw.line((650, 492, 530, 562), fill=callout_color, width=2)
    draw_panel(draw, (322, 562, 550, 616), (2, 18, 34, 150), (98, 245, 255, 160), 10, 1)
    draw_text(draw, (346, 574), "内部结构可视化", 26, (226, 250, 255, 245), medium=True)

    # Export
    img.convert("RGB").save(OUT, quality=95)
    print(OUT)


if __name__ == "__main__":
    main()
