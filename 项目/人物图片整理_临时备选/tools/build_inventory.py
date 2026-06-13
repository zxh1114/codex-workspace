from pathlib import Path
import csv
import hashlib
import re
import shutil

from PIL import Image, ImageDraw, ImageFont, ImageOps


SRC_ROOT = Path(r"E:\临时备选")
OUT_ROOT = Path(r"D:\codex工作区\项目\人物图片整理_临时备选")
RAW_DIR = OUT_ROOT / "00_raw"
SHEETS_DIR = OUT_ROOT / "01_contact_sheets"
TABLE_DIR = OUT_ROOT / "02_tables"

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif", ".tif", ".tiff"}
PERSON_DIRS = {"ybr", "txy", "tn", "zq", "mc", "bb"}


def is_image(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in IMAGE_EXTS


def safe_ext(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".jpeg":
        return ".jpg"
    return ext


def sha1_file(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def source_scope(path: Path) -> str:
    rel = path.relative_to(SRC_ROOT)
    if len(rel.parts) == 1:
        return "root"
    return rel.parts[0]


def collect_images():
    images = []
    images.extend(p for p in SRC_ROOT.iterdir() if is_image(p))
    for dirname in sorted(PERSON_DIRS):
        d = SRC_ROOT / dirname
        if d.exists():
            images.extend(p for p in d.rglob("*") if is_image(p))
    return sorted(images, key=lambda p: (source_scope(p), str(p).lower()))


def make_dirs():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    SHEETS_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)


def load_font(size: int):
    candidates = [
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ]
    for item in candidates:
        try:
            return ImageFont.truetype(item, size)
        except Exception:
            pass
    return ImageFont.load_default()


def make_thumb(path: Path, size=(180, 180)):
    img = Image.open(path)
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail(size, Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", size, "white")
    x = (size[0] - img.width) // 2
    y = (size[1] - img.height) // 2
    canvas.paste(img, (x, y))
    return canvas


def draw_sheet(rows, out_path: Path, title: str, cols=5):
    thumb_w, thumb_h = 180, 180
    label_h = 58
    pad = 16
    header_h = 44
    font_title = load_font(22)
    font = load_font(13)
    cell_w = thumb_w + pad
    cell_h = thumb_h + label_h + pad
    count = len(rows)
    sheet_rows = max(1, (count + cols - 1) // cols)
    img = Image.new("RGB", (cols * cell_w + pad, header_h + sheet_rows * cell_h + pad), "white")
    draw = ImageDraw.Draw(img)
    draw.text((pad, 10), title, fill="black", font=font_title)
    for idx, row in enumerate(rows):
        c = idx % cols
        r = idx // cols
        x = pad + c * cell_w
        y = header_h + r * cell_h
        try:
            thumb = make_thumb(Path(row["copy_path"]), (thumb_w, thumb_h))
            img.paste(thumb, (x, y))
        except Exception:
            draw.rectangle((x, y, x + thumb_w, y + thumb_h), outline="red", width=3)
            draw.text((x + 8, y + 70), "LOAD ERR", fill="red", font=font)
        label = f'{row["image_id"]} | {row["source_scope"]}\n{row["original_name"][:28]}'
        draw.multiline_text((x, y + thumb_h + 4), label, fill="black", font=font, spacing=2)
    img.save(out_path, quality=92)


def main():
    make_dirs()
    images = collect_images()
    records = []
    for i, src in enumerate(images, start=1):
        image_id = f"IMG{i:04d}"
        copy_name = f"{image_id}{safe_ext(src)}"
        dst = RAW_DIR / copy_name
        shutil.copy2(src, dst)
        rel = src.relative_to(SRC_ROOT)
        scope = source_scope(src)
        name_stem = src.stem
        has_chinese_name = bool(re.search(r"[\u4e00-\u9fff]", name_stem)) and not re.search(
            r"微信|美图|截图|图片|未命名|设计室|变清晰|ScreenShot|wechat", name_stem, re.I
        )
        records.append(
            {
                "image_id": image_id,
                "source_scope": scope,
                "source_relative_path": str(rel),
                "original_name": src.name,
                "copy_path": str(dst),
                "sha1": sha1_file(src),
                "size_bytes": src.stat().st_size,
                "filename_name_hint": name_stem if has_chinese_name else "",
                "person_id": "",
                "person_name_confirmed": "",
                "variant": "",
                "notes": "",
            }
        )

    manifest = TABLE_DIR / "图片清单.csv"
    with manifest.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    draw_sheet(records, SHEETS_DIR / "全部目标图片_总览.jpg", "全部目标图片总览")
    root_rows = [r for r in records if r["source_scope"] == "root"]
    for page_start in range(0, len(root_rows), 40):
        page = page_start // 40 + 1
        draw_sheet(
            root_rows[page_start : page_start + 40],
            SHEETS_DIR / f"根目录图片_第{page:02d}页.jpg",
            f"根目录图片 第{page:02d}页",
        )
    for scope in sorted(PERSON_DIRS):
        scoped = [r for r in records if r["source_scope"] == scope]
        if scoped:
            draw_sheet(scoped, SHEETS_DIR / f"英文文件夹_{scope}.jpg", f"英文文件夹 {scope}")

    print(f"records={len(records)}")
    print(f"manifest={manifest}")
    print(f"sheets={SHEETS_DIR}")


if __name__ == "__main__":
    main()
