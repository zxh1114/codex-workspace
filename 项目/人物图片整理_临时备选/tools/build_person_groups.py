from pathlib import Path
import csv
import shutil


OUT_ROOT = Path(r"D:\codex工作区\项目\人物图片整理_临时备选")
TABLE_DIR = OUT_ROOT / "02_tables"
PERSON_DIR = OUT_ROOT / "03_by_person"

MANIFEST = TABLE_DIR / "图片清单.csv"
DETAIL_CSV = TABLE_DIR / "人物分组明细.csv"
SUMMARY_CSV = TABLE_DIR / "人物ID汇总.csv"


MERGE_GROUPS = [
    ("bb", ["IMG0001", "IMG0002", "IMG0003", "IMG0004", "IMG0005"], "英文文件夹bb，同一人"),
    ("mc", ["IMG0006", "IMG0007", "IMG0008", "IMG0009", "IMG0010"], "英文文件夹mc，同一人"),
    ("tn_A", ["IMG0165", "IMG0166", "IMG0167", "IMG0168", "IMG0169"], "英文文件夹tn前5张，同一人"),
    ("tn_B", ["IMG0170", "IMG0171"], "英文文件夹tn后2张，与tn_A不同，单独成组"),
    ("txy", ["IMG0172", "IMG0173", "IMG0174", "IMG0175", "IMG0176"], "英文文件夹txy，同一人"),
    ("ybr", ["IMG0177", "IMG0178", "IMG0179"], "英文文件夹ybr，同一人"),
    ("zq", ["IMG0180", "IMG0181", "IMG0182", "IMG0183", "IMG0184", "IMG0185", "IMG0186"], "英文文件夹zq，IMG0184待确认"),
    ("张甜_hint", ["IMG0036", "IMG0040", "IMG0066", "IMG0096"], "文件名含张甜或视觉一致"),
    ("演讲女性_A", ["IMG0039", "IMG0041"], "同一场景同一人，待确认"),
    ("儿童合影_A", ["IMG0042", "IMG0043"], "同一儿童人物，待确认"),
    ("旧照女性_A", ["IMG0047", "IMG0048", "IMG0049", "IMG0050"], "旧照同一人，待确认"),
    ("坐姿女性_A", ["IMG0058", "IMG0059"], "同一女性坐姿，待确认"),
    ("蓝裙女性_A", ["IMG0067", "IMG0068", "IMG0080"], "同一短发女性，待确认"),
    ("吴老师_hint", ["IMG0069", "IMG0070", "IMG0071", "IMG0092"], "文件名含吴老师或视觉一致"),
    ("彭老师_hint", ["IMG0033", "IMG0072", "IMG0089", "IMG0098"], "文件名含彭老师或视觉一致"),
    ("瑜伽女性_A", ["IMG0064", "IMG0101", "IMG0139"], "运动服女性，待确认"),
    ("中年女性_A", ["IMG0079", "IMG0119", "IMG0127"], "视觉相近，待确认"),
    ("绿色背心女性_A", ["IMG0082", "IMG0151"], "服装和面部相近，待确认"),
    ("小玲_hint", ["IMG0094", "IMG0095"], "文件名含小玲"),
    ("慧敏_hint", ["IMG0124", "IMG0125"], "文件名含慧敏"),
    ("白思琪_hint", ["IMG0131", "IMG0132"], "文件名含白思琪"),
    ("盼盼_hint", ["IMG0133", "IMG0134"], "文件名含盼盼"),
    ("舞台白衣女性_A", ["IMG0016", "IMG0159"], "视觉一致，待确认"),
    ("眼镜笑脸女性_A", ["IMG0027", "IMG0163"], "视觉一致，待确认"),
    ("白衣女性_B", ["IMG0121", "IMG0122"], "同一人近景，待确认"),
    ("红衣女性_A", ["IMG0037", "IMG0038"], "同一自拍，待确认"),
    ("短发群照_A", ["IMG0111", "IMG0112", "IMG0113", "IMG0114"], "同一批旧照，含多人，待确认"),
    ("多人合照_A", ["IMG0115", "IMG0116", "IMG0117", "IMG0118"], "同一批多人合照，待确认"),
    ("白衣舞台女性_B", ["IMG0108", "IMG0109"], "同一生成人物，待确认"),
]


def read_manifest():
    with MANIFEST.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def build_assignments(rows):
    by_id = {row["image_id"]: row for row in rows}
    used = set()
    groups = []

    for label, image_ids, note in MERGE_GROUPS:
        valid = [image_id for image_id in image_ids if image_id in by_id]
        if not valid:
            continue
        groups.append({"label": label, "image_ids": valid, "note": note})
        used.update(valid)

    for row in rows:
        image_id = row["image_id"]
        if image_id in used:
            continue
        hint = row.get("filename_name_hint") or row["source_scope"]
        note = "单图独立ID，待人工确认"
        if row.get("filename_name_hint"):
            note = f"文件名含人物名：{row['filename_name_hint']}"
        groups.append({"label": hint, "image_ids": [image_id], "note": note})

    assignments = {}
    for idx, group in enumerate(groups, start=1):
        person_id = f"P{idx:03d}"
        for variant_idx, image_id in enumerate(group["image_ids"], start=1):
            assignments[image_id] = {
                "person_id": person_id,
                "variant": f"S{variant_idx}",
                "group_label": group["label"],
                "group_note": group["note"],
                "confidence": "高" if "同一人" in group["note"] or "文件名含" in group["note"] else "待确认",
            }
    return groups, assignments


def copy_grouped(rows, assignments):
    if PERSON_DIR.exists():
        shutil.rmtree(PERSON_DIR)
    PERSON_DIR.mkdir(parents=True, exist_ok=True)

    for row in rows:
        a = assignments[row["image_id"]]
        group_dir = PERSON_DIR / a["person_id"]
        group_dir.mkdir(parents=True, exist_ok=True)
        src = Path(row["copy_path"])
        dst_name = f'{a["person_id"]}_{a["variant"]}_{row["image_id"]}{src.suffix.lower()}'
        shutil.copy2(src, group_dir / dst_name)


def write_tables(rows, groups, assignments):
    by_id = {row["image_id"]: row for row in rows}
    detail_fields = [
        "person_id",
        "variant",
        "image_id",
        "group_label",
        "confidence",
        "original_name",
        "source_scope",
        "source_relative_path",
        "copy_path",
        "group_note",
        "person_name_confirmed",
    ]
    with DETAIL_CSV.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=detail_fields)
        writer.writeheader()
        for row in rows:
            a = assignments[row["image_id"]]
            writer.writerow(
                {
                    "person_id": a["person_id"],
                    "variant": a["variant"],
                    "image_id": row["image_id"],
                    "group_label": a["group_label"],
                    "confidence": a["confidence"],
                    "original_name": row["original_name"],
                    "source_scope": row["source_scope"],
                    "source_relative_path": row["source_relative_path"],
                    "copy_path": row["copy_path"],
                    "group_note": a["group_note"],
                    "person_name_confirmed": "",
                }
            )

    summary_fields = [
        "person_id",
        "image_count",
        "variants",
        "image_ids",
        "group_label",
        "confidence",
        "source_scopes",
        "group_note",
        "person_name_confirmed",
    ]
    with SUMMARY_CSV.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=summary_fields)
        writer.writeheader()
        for idx, group in enumerate(groups, start=1):
            person_id = f"P{idx:03d}"
            image_ids = group["image_ids"]
            scopes = sorted({by_id[i]["source_scope"] for i in image_ids})
            confidence = "高" if "同一人" in group["note"] or "文件名含" in group["note"] else "待确认"
            writer.writerow(
                {
                    "person_id": person_id,
                    "image_count": len(image_ids),
                    "variants": ",".join(f"S{i}" for i in range(1, len(image_ids) + 1)),
                    "image_ids": ",".join(image_ids),
                    "group_label": group["label"],
                    "confidence": confidence,
                    "source_scopes": ",".join(scopes),
                    "group_note": group["note"],
                    "person_name_confirmed": "",
                }
            )


def main():
    rows = read_manifest()
    groups, assignments = build_assignments(rows)
    copy_grouped(rows, assignments)
    write_tables(rows, groups, assignments)
    print(f"images={len(rows)}")
    print(f"persons={len(groups)}")
    print(f"detail={DETAIL_CSV}")
    print(f"summary={SUMMARY_CSV}")
    print(f"grouped={PERSON_DIR}")


if __name__ == "__main__":
    main()
