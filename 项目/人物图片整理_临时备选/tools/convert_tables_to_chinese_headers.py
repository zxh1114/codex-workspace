from pathlib import Path
import csv

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment


OUT_ROOT = Path(r"D:\codex工作区\项目\人物图片整理_临时备选")
TABLE_DIR = OUT_ROOT / "02_tables"
DETAIL_CSV = TABLE_DIR / "人物分组明细.csv"
SUMMARY_CSV = TABLE_DIR / "人物ID汇总.csv"
MANIFEST_CSV = TABLE_DIR / "图片清单.csv"
XLSX = TABLE_DIR / "人物ID整理表.xlsx"


DETAIL_HEADER_CN = {
    "person_id": "人物ID",
    "variant": "版本号",
    "image_id": "图片编号",
    "group_label": "分组标签",
    "confidence": "置信度",
    "original_name": "原始文件名",
    "source_scope": "来源目录",
    "source_relative_path": "源路径",
    "copy_path": "副本路径",
    "group_note": "备注",
    "person_name_confirmed": "确认姓名",
}

SUMMARY_HEADER_CN = {
    "person_id": "人物ID",
    "image_count": "图片数量",
    "variants": "版本列表",
    "image_ids": "图片编号列表",
    "group_label": "分组标签",
    "confidence": "置信度",
    "source_scopes": "来源目录",
    "group_note": "备注",
    "person_name_confirmed": "确认姓名",
}

MANIFEST_HEADER_CN = {
    "image_id": "图片编号",
    "source_scope": "来源目录",
    "source_relative_path": "源路径",
    "original_name": "原始文件名",
    "copy_path": "副本路径",
    "sha1": "sha1",
    "size_bytes": "文件大小",
    "filename_name_hint": "文件名含人物名",
    "person_id": "人物ID",
    "person_name_confirmed": "确认姓名",
    "variant": "版本号",
    "notes": "备注",
}


def read_rows(path):
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_rows(path, rows, headers):
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        chinese_headers = list(headers.values())
        writer = csv.DictWriter(f, fieldnames=chinese_headers)
        writer.writeheader()
        for row in rows:
            writer.writerow({cn: row.get(en, "") for en, cn in headers.items()})


def update_csv(path, headers_cn):
    rows = read_rows(path)
    return rows, headers_cn


def write_xlsx_with_cn_headers():
    wb = load_workbook(XLSX)

    detail = read_rows(DETAIL_CSV)
    summary = read_rows(SUMMARY_CSV)
    manifest = read_rows(MANIFEST_CSV)

    if "人物ID汇总" in wb.sheetnames:
        ws = wb["人物ID汇总"]
    else:
        ws = wb[wb.sheetnames[0]]
    ws.title = "人物ID汇总"
    _write_sheet_with_cn(ws, summary, SUMMARY_HEADER_CN)

    if "每张图片明细" in wb.sheetnames:
        ws2 = wb["每张图片明细"]
    else:
        ws2 = wb[wb.sheetnames[1]]
    ws2.title = "每张图片明细"
    _write_sheet_with_cn(ws2, detail, DETAIL_HEADER_CN)

    if "原始图片清单" in wb.sheetnames:
        ws3 = wb["原始图片清单"]
    else:
        ws3 = wb[wb.sheetnames[2]]
    ws3.title = "原始图片清单"
    _write_sheet_with_cn(ws3, manifest, MANIFEST_HEADER_CN)

    wb.save(XLSX)


def _write_sheet_with_cn(ws, rows, header_map):
    ws.delete_rows(1, ws.max_row)
    cn_headers = list(header_map.values())
    en_headers = list(header_map.keys())
    ws.append(cn_headers)
    for row in rows:
        ws.append([row.get(en, "") for en in en_headers])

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
    detail_rows = read_rows(DETAIL_CSV)
    summary_rows = read_rows(SUMMARY_CSV)
    manifest_rows = read_rows(MANIFEST_CSV)

    write_rows(DETAIL_CSV, detail_rows, DETAIL_HEADER_CN)
    write_rows(SUMMARY_CSV, summary_rows, SUMMARY_HEADER_CN)
    write_rows(MANIFEST_CSV, manifest_rows, MANIFEST_HEADER_CN)

    # 用当前中文表头重新生成 xlsx 里的显示标题
    write_xlsx_with_cn_headers()
    print("done")


if __name__ == "__main__":
    main()
