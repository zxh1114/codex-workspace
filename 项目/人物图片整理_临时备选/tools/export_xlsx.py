from pathlib import Path
import csv

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


OUT_ROOT = Path(r"D:\codex工作区\项目\人物图片整理_临时备选")
TABLE_DIR = OUT_ROOT / "02_tables"
XLSX = TABLE_DIR / "人物ID整理表.xlsx"


def read_csv(path: Path):
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def add_sheet(wb, title, rows):
    ws = wb.create_sheet(title)
    if not rows:
        return
    headers = list(rows[0].keys())
    ws.append(headers)
    for row in rows:
        ws.append([row.get(h, "") for h in headers])

    fill = PatternFill("solid", fgColor="D9EAF7")
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = fill
        cell.alignment = Alignment(horizontal="center")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for col in ws.columns:
        max_len = 8
        letter = col[0].column_letter
        for cell in col[:200]:
            value = "" if cell.value is None else str(cell.value)
            max_len = max(max_len, min(len(value), 60))
        ws.column_dimensions[letter].width = max_len + 2


def main():
    summary = read_csv(TABLE_DIR / "人物ID汇总.csv")
    detail = read_csv(TABLE_DIR / "人物分组明细.csv")
    manifest = read_csv(TABLE_DIR / "图片清单.csv")

    wb = Workbook()
    wb.remove(wb.active)
    add_sheet(wb, "人物ID汇总", summary)
    add_sheet(wb, "每张图片明细", detail)
    add_sheet(wb, "原始图片清单", manifest)
    wb.save(XLSX)
    print(XLSX)


if __name__ == "__main__":
    main()
