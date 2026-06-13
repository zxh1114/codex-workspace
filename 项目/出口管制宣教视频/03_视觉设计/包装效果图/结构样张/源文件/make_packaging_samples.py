from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math
import random


ROOT = Path(__file__).resolve().parents[1]
W, H = 1920, 1080

FONT_REG = r"C:\Windows\Fonts\Noto Sans SC (TrueType).otf"
FONT_MED = r"C:\Windows\Fonts\Noto Sans SC Medium (TrueType).otf"
FONT_BOLD = r"C:\Windows\Fonts\Noto Sans SC Bold (TrueType).otf"


def font(size, bold=False, medium=False):
    path = FONT_BOLD if bold else FONT_MED if medium else FONT_REG
    return ImageFont.truetype(path, size)


def make_canvas(top, bottom):
    img = Image.new("RGB", (W, H), bottom)
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        r = int(top[0] * (1 - t) + bottom[0] * t)
        g = int(top[1] * (1 - t) + bottom[1] * t)
        b = int(top[2] * (1 - t) + bottom[2] * t)
        for x in range(W):
            px[x, y] = (r, g, b)
    return img.convert("RGBA")


def glow_line(draw, xy, color, width=2, glow=10):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.line(xy, fill=color, width=width)
    blur = layer.filter(ImageFilter.GaussianBlur(glow))
    return blur, layer


def rounded_panel(draw, box, fill, outline, radius=18, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text(draw, xy, value, size, fill=(255, 255, 255, 255), bold=False, medium=False, anchor=None):
    draw.text(xy, value, font=font(size, bold=bold, medium=medium), fill=fill, anchor=anchor)


def draw_corner_ticks(draw, box, color=(77, 222, 255, 210), l=36, w=3):
    x1, y1, x2, y2 = box
    pts = [
        ((x1, y1 + l), (x1, y1), (x1 + l, y1)),
        ((x2 - l, y1), (x2, y1), (x2, y1 + l)),
        ((x2, y2 - l), (x2, y2), (x2 - l, y2)),
        ((x1 + l, y2), (x1, y2), (x1, y2 - l)),
    ]
    for p in pts:
        draw.line(p, fill=color, width=w, joint="curve")


def add_noise(img, amount=18):
    random.seed(7)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = overlay.load()
    for _ in range(6500):
        x = random.randrange(W)
        y = random.randrange(H)
        v = random.randrange(amount)
        px[x, y] = (255, 255, 255, v)
    return Image.alpha_composite(img, overlay)


def sample_s3_blueprint():
    img = make_canvas((4, 20, 43), (4, 50, 82))
    draw = ImageDraw.Draw(img)

    # Grid
    for x in range(0, W, 64):
        draw.line((x, 0, x, H), fill=(70, 150, 190, 32), width=1)
    for y in range(0, H, 64):
        draw.line((0, y, W, y), fill=(70, 150, 190, 32), width=1)
    for x in range(0, W, 256):
        draw.line((x, 0, x, H), fill=(120, 220, 255, 45), width=1)
    for y in range(0, H, 256):
        draw.line((0, y, W, y), fill=(120, 220, 255, 45), width=1)

    # Container wireframe
    c = (110, 395, 900, 730)
    ox, oy = 140, -90
    edge = (232, 210, 142, 210)
    cyan = (79, 242, 255, 190)
    draw.rectangle(c, outline=edge, width=4)
    draw.rectangle((c[0] + ox, c[1] + oy, c[2] + ox, c[3] + oy), outline=edge, width=3)
    for p in [(c[0], c[1]), (c[2], c[1]), (c[2], c[3]), (c[0], c[3])]:
        draw.line((p[0], p[1], p[0] + ox, p[1] + oy), fill=edge, width=3)
    for x in range(c[0] + 60, c[2], 80):
        draw.line((x, c[1], x, c[3]), fill=(232, 210, 142, 90), width=2)

    # Exploded components
    comps = [
        (360, 420, 120, 68),
        (565, 535, 170, 84),
        (310, 610, 95, 95),
        (720, 445, 130, 130),
    ]
    for x, y, ww, hh in comps:
        rounded_panel(draw, (x, y, x + ww, y + hh), (8, 45, 70, 70), cyan, 10, 2)
        draw.line((x - 24, y + hh // 2, x - 82, y + hh // 2 - 35), fill=cyan, width=2)
        draw.ellipse((x + 18, y + 18, x + 48, y + 48), outline=(232, 210, 142, 190), width=2)

    # Right text package
    panel = (1110, 188, 1745, 835)
    rounded_panel(draw, panel, (2, 21, 38, 185), (85, 226, 255, 210), 24, 2)
    draw_corner_ticks(draw, panel)
    text(draw, (1152, 248), "第五部分", 36, (125, 234, 255, 255), medium=True)
    text(draw, (1152, 308), "管什么", 82, (255, 255, 255, 255), bold=True)
    draw.line((1152, 414, 1675, 414), fill=(232, 210, 142, 190), width=3)
    text(draw, (1152, 472), "管制物项", 52, (232, 210, 142, 255), bold=True)
    text(draw, (1152, 548), "两用物项  /  军品  /  核  /  其他", 31, (220, 245, 255, 245), medium=True)
    rounded_panel(draw, (1152, 625, 1685, 765), (14, 76, 92, 165), (88, 240, 255, 190), 14, 2)
    text(draw, (1184, 662), "特别提醒", 30, (255, 229, 152, 255), bold=True)
    text(draw, (1184, 718), "技术、服务、数据", 29, (255, 255, 255, 245), medium=True)
    text(draw, (1184, 752), "也可能纳入审查", 29, (255, 255, 255, 245), medium=True)

    img = add_noise(img)
    out = ROOT / "S3_蓝图包装结构样张.png"
    img.convert("RGB").save(out, quality=95)
    return out


def sample_s6_hud():
    img = make_canvas((9, 18, 28), (18, 44, 58))
    draw = ImageDraw.Draw(img)

    # Abstract inspection tunnel and containers
    for i in range(7):
        x = 120 + i * 190
        y = 620 - i * 18
        draw.polygon([(x, y), (x + 150, y - 18), (x + 150, y + 82), (x, y + 105)], fill=(40, 70, 82, 205), outline=(95, 130, 140, 140))
    draw.rectangle((0, 760, W, H), fill=(5, 14, 20, 140))
    draw.rectangle((210, 260, 870, 735), outline=(80, 220, 255, 120), width=3)
    for y in range(320, 700, 55):
        draw.line((210, y, 870, y), fill=(80, 220, 255, 45), width=2)

    # HUD panels
    cyan = (76, 228, 255, 220)
    panel1 = (1010, 150, 1750, 420)
    panel2 = (1010, 465, 1750, 810)
    rounded_panel(draw, panel1, (4, 29, 43, 190), cyan, 18, 2)
    rounded_panel(draw, panel2, (4, 29, 43, 190), cyan, 18, 2)
    draw_corner_ticks(draw, panel1)
    draw_corner_ticks(draw, panel2)

    text(draw, (1048, 205), "第六部分  怎么管", 38, (126, 236, 255, 255), bold=True)
    text(draw, (1048, 284), "全面管控原则", 56, (255, 255, 255, 255), bold=True)
    text(draw, (1048, 368), "不在清单内 ≠ 没有风险", 31, (255, 226, 150, 255), medium=True)

    # Radar
    cx, cy = 1182, 600
    for r in [50, 95, 140]:
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(78, 229, 255, 95), width=2)
    for a in range(0, 360, 45):
        x = cx + math.cos(math.radians(a)) * 145
        y = cy + math.sin(math.radians(a)) * 145
        draw.line((cx, cy, x, y), fill=(78, 229, 255, 55), width=1)
    draw.pieslice((cx - 145, cy - 145, cx + 145, cy + 145), start=300, end=345, fill=(78, 229, 255, 45))
    draw.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(255, 64, 64, 255))

    # Alert copy
    alert = (1375, 520, 1695, 705)
    rounded_panel(draw, alert, (94, 12, 19, 185), (255, 74, 82, 230), 14, 3)
    text(draw, (1408, 562), "风险触发", 34, (255, 226, 226, 255), bold=True)
    text(draw, (1408, 622), "知道或应当知道", 30, (255, 255, 255, 250), medium=True)
    text(draw, (1408, 668), "必须申请许可", 30, (255, 255, 255, 250), medium=True)

    # Bottom labels
    labels = ["清单管理", "出口许可", "最终用户", "全面管控"]
    for i, label in enumerate(labels):
        x = 180 + i * 360
        rounded_panel(draw, (x, 885, x + 260, 960), (8, 45, 62, 180), (82, 231, 255, 180), 12, 2)
        text(draw, (x + 130, 922), label, 30, (235, 252, 255, 255), bold=True, anchor="mm")

    img = add_noise(img)
    out = ROOT / "S6_HUD包装结构样张.png"
    img.convert("RGB").save(out, quality=95)
    return out


def sample_title():
    img = make_canvas((9, 25, 38), (11, 53, 62))
    draw = ImageDraw.Draw(img)

    # Port-like abstract geometry
    horizon = 655
    draw.rectangle((0, horizon, W, H), fill=(5, 20, 25, 220))
    for i in range(12):
        x = 80 + i * 150
        h = 90 + (i % 4) * 28
        draw.rectangle((x, horizon - h, x + 96, horizon), fill=(38, 76, 82, 210), outline=(105, 145, 138, 150))
    for x in [240, 560, 930, 1280, 1600]:
        draw.line((x, 270, x, horizon), fill=(170, 190, 170, 115), width=5)
        draw.line((x, 270, x + 210, 350), fill=(170, 190, 170, 115), width=4)
        draw.line((x + 210, 350, x + 260, 410), fill=(170, 190, 170, 115), width=3)

    # Light beams
    for i in range(8):
        x = 220 + i * 220
        draw.line((x, 0, x - 260, H), fill=(82, 216, 255, 24), width=10)

    # Main title package
    box = (180, 250, 1500, 650)
    rounded_panel(draw, box, (3, 24, 34, 170), (230, 190, 92, 230), 26, 3)
    draw_corner_ticks(draw, box, color=(230, 190, 92, 230), l=48, w=4)
    text(draw, (238, 320), "出口管制宣教视频", 40, (137, 230, 245, 255), medium=True)
    text(draw, (238, 410), "筑牢合规防线", 78, (255, 255, 255, 255), bold=True)
    text(draw, (238, 525), "护航安全出口", 78, (255, 226, 148, 255), bold=True)

    # Side info
    rounded_panel(draw, (1540, 285, 1760, 555), (4, 40, 48, 165), (82, 220, 255, 190), 18, 2)
    text(draw, (1650, 342), "7-8分钟", 32, (255, 255, 255, 255), bold=True, anchor="mm")
    draw.line((1575, 385, 1725, 385), fill=(82, 220, 255, 150), width=2)
    text(draw, (1650, 440), "AI画面", 31, (212, 245, 255, 255), medium=True, anchor="mm")
    text(draw, (1650, 492), "信息包装", 31, (212, 245, 255, 255), medium=True, anchor="mm")

    # Lower subtitle
    rounded_panel(draw, (240, 775, 1180, 855), (5, 27, 34, 155), (255, 255, 255, 110), 12, 1)
    text(draw, (282, 812), "电影化场景  +  数据全息  +  法规信息层", 34, (235, 248, 250, 245), medium=True)

    img = add_noise(img)
    out = ROOT / "片头标题包装结构样张.png"
    img.convert("RGB").save(out, quality=95)
    return out


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    outputs = [sample_s3_blueprint(), sample_s6_hud(), sample_title()]
    for p in outputs:
        print(p)
