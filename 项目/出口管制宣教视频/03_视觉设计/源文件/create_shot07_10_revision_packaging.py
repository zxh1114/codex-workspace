from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = Path(r"D:\codex工作区\项目\出口管制宣教视频\03_视觉设计")
SRC = BASE / "风格参考图"
OUT = BASE / "包装效果图"

FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def fit_cover(img, size=(1920, 1080)):
    img = img.convert("RGB")
    sw, sh = size
    iw, ih = img.size
    scale = max(sw / iw, sh / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    return img.crop(((nw - sw) // 2, (nh - sh) // 2, (nw + sw) // 2, (nh + sh) // 2))


def rect(draw, box, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=outline, width=width)


def add_panel(draw, x, y, w, h, title, subtitle, tags):
    rect(draw, (x, y, x + w, y + h), (8, 18, 28, 168), (214, 176, 92, 155), 2)
    draw.text((x + 34, y + 26), title, font=font(44, True), fill=(246, 239, 220))
    draw.text((x + 36, y + 86), subtitle, font=font(25), fill=(205, 216, 220))
    tx = x + 36
    ty = y + h - 54
    for tag in tags:
        tw = draw.textbbox((0, 0), tag, font=font(22))[2] + 34
        rect(draw, (tx, ty, tx + tw, ty + 34), (210, 172, 82, 55), (231, 196, 114, 125), 1)
        draw.text((tx + 16, ty + 3), tag, font=font(22), fill=(242, 224, 176))
        tx += tw + 12


def add_caption(draw, text, subtext):
    x, y, w, h = 92, 774, 760, 178
    rect(draw, (x, y, x + w, y + h), (5, 15, 24, 150), (218, 181, 93, 140), 2)
    draw.text((x + 34, y + 30), text, font=font(42, True), fill=(246, 239, 220))
    draw.text((x + 36, y + 92), subtext, font=font(25), fill=(210, 222, 226))


def add_hud(draw):
    c = (218, 181, 93, 150)
    draw.line((92, 116, 262, 116), fill=c, width=2)
    draw.line((92, 116, 92, 210), fill=c, width=2)
    draw.line((1828, 888, 1658, 888), fill=c, width=2)
    draw.line((1828, 888, 1828, 794), fill=c, width=2)


def compose(src_name, out_name, mode):
    img = fit_cover(Image.open(SRC / src_name))
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    add_hud(draw)

    if mode == "s07":
        add_caption(draw, "过去，规定散见于多部法规中", "海面转入法规纸面，叙事进入制度背景")
    elif mode == "s08":
        add_caption(draw, "规定散见于多部行政法规", "分散状态以书页纹理和航行路径呈现")
    elif mode == "s09":
        add_panel(
            draw,
            1110,
            176,
            650,
            242,
            "2020",
            "《中华人民共和国出口管制法》正式施行",
            ["填补法律空白", "制度基础"],
        )
    elif mode == "s10":
        add_panel(
            draw,
            1100,
            166,
            668,
            250,
            "2024",
            "《两用物项出口管制条例》出台",
            ["统一规范", "高效管制"],
        )

    vignette = Image.new("L", img.size, 0)
    vd = ImageDraw.Draw(vignette)
    vd.ellipse((-420, -260, 2340, 1420), fill=185)
    vignette = Image.eval(vignette.filter(ImageFilter.GaussianBlur(90)), lambda p: 130 - p // 3)
    shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
    shade.putalpha(vignette)
    result = Image.alpha_composite(img.convert("RGBA"), shade)
    result = Image.alpha_composite(result, overlay)
    result.convert("RGB").save(OUT / out_name, quality=95)


def main():
    compose("E1_S007_R07_垂直俯拍海面渐变纸面_即梦.png", "E1_S007_R07_垂直俯拍海面渐变纸面_成片参考.png", "s07")
    compose("E1_S007_R08_同船垂直俯拍海面纸面_即梦.png", "E1_S007_R08_同船垂直俯拍海面纸面_成片参考.png", "s07")
    compose("E1_S008_R08_正垂直俯拍打开书页局部_即梦.png", "E1_S008_R08_正垂直俯拍打开书页局部_成片参考.png", "s08")
    compose("E1_S008_R09_同船正垂直俯拍打开书页_即梦.png", "E1_S008_R09_同船正垂直俯拍打开书页_成片参考.png", "s08")
    compose("E1_S009_R05_高级桌案法规书_即梦.png", "E1_S009_R05_高级桌案法规书_成片参考.png", "s09")
    compose("E1_S010_R06_同一桌案条例推进_即梦.png", "E1_S010_R06_同一桌案条例推进_成片参考.png", "s10")


if __name__ == "__main__":
    main()
