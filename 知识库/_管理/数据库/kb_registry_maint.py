#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知识库文件注册表维护工具。

职责：
- audit：只读巡检数据库和磁盘文件状态。
- sync --dry-run：预览需要同步的文件、标签、岗位、引用。
- sync --apply：备份后执行同步、迁移约束、导出 CSV。
- export-csv：导出当前数据库快照。
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import sqlite3
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable


SCRIPT_PATH = Path(__file__).resolve()
DB_DIR = SCRIPT_PATH.parent
DB_PATH = DB_DIR / "kb_registry.db"
KB_ROOT = DB_DIR.parents[1]
WORKSPACE_ROOT = DB_DIR.parents[2]
BACKUP_DIR = DB_DIR / "backups"

FILE_TYPES = ("proc", "method", "rule", "ref", "index", "plan", "record")
FILE_STATUSES = ("active", "archived", "deleted")
TAG_TYPES = ("project", "step", "domain", "tool", "level")
HISTORY_ACTIONS = ("create", "move", "rename", "archive", "delete", "sync", "update")
ROLE_PRIORITIES = ("main", "support")

CSV_EXPORTS = {
    "files": "kb_files_backup.csv",
    "refs": "kb_refs_backup.csv",
    "file_tags": "kb_tags_backup.csv",
    "tags": "kb_tags_list.csv",
    "roles": "kb_roles_backup.csv",
    "file_roles": "kb_file_roles_backup.csv",
    "history": "kb_history_backup.csv",
}

TAG_LABELS = {
    "proj-ai-drama": ("AI短剧", "project", "AI短剧项目"),
    "proj-export-control": ("出口管制宣教视频", "project", "出口管制宣教视频项目"),
    "proj-moments": ("朋友圈素材库", "project", "朋友圈素材库"),
    "proj-huangjin": ("黄晶心理咨询", "project", "黄晶心理咨询"),
    "proj-common": ("通用", "project", "通用知识"),
    "step-0": ("步骤0_制片定班底", "step", "AI短剧步骤0"),
    "step-1": ("步骤1_剧本", "step", "AI短剧步骤1"),
    "step-1a": ("步骤1a_剧本诊断", "step", "AI短剧步骤1a"),
    "step-1b": ("步骤1b_剧本改写", "step", "AI短剧步骤1b"),
    "step-1c": ("步骤1c_三视角检查", "step", "AI短剧步骤1c"),
    "step-2": ("步骤2_视觉设计", "step", "AI短剧步骤2"),
    "step-3": ("步骤3_分镜设计", "step", "AI短剧步骤3"),
    "step-4": ("步骤4_故事板生成", "step", "AI短剧步骤4"),
    "step-5": ("步骤5_视频生成", "step", "AI短剧步骤5"),
    "step-6": ("步骤6_视频合成", "step", "AI短剧步骤6"),
    "step-7": ("步骤7_视频发布", "step", "AI短剧步骤7"),
    "step-mgmt": ("管理", "step", "知识库管理"),
    "domain-video": ("视频制作", "domain", "视频制作领域"),
    "domain-visual": ("视觉设计", "domain", "视觉设计领域"),
    "domain-script": ("剧本写作", "domain", "剧本写作领域"),
    "domain-storyboard": ("分镜故事板", "domain", "分镜故事板领域"),
    "domain-publish": ("运营发布", "domain", "运营发布领域"),
    "domain-pm": ("项目管理", "domain", "项目管理领域"),
    "domain-dingtalk": ("钉钉", "domain", "钉钉工具使用"),
    "tool-jimeng": ("即梦", "tool", "即梦工具"),
    "tool-libtv": ("LibTV", "tool", "LibTV工具"),
    "tool-jianying": ("剪映", "tool", "剪映工具"),
    "tool-dingtalk": ("钉钉", "tool", "钉钉协作平台"),
    "level-basic": ("基础", "level", "基础知识"),
    "level-advanced": ("进阶", "level", "进阶知识"),
}

ROLE_LABELS = {
    "role-producer": ("制片人", "项目总负责人，组建班底、把控全局"),
    "role-scriptwriter": ("编剧", "剧本诊断、改写、广播剧文本"),
    "role-visual-designer": ("视觉设计师", "角色/场景/道具设定、生图提示词"),
    "role-storyboard-director": ("分镜导演", "分镜设计、运镜、声音设计"),
    "role-storyboard-artist": ("故事板画师", "故事板生成和排版"),
    "role-jimeng-operator": ("即梦操作员", "AI视频生成执行者"),
    "role-editor": ("后期剪辑师", "视频合成、配音、字幕"),
    "role-media-operator": ("新媒体运营", "发布到各平台、数据分析"),
    "role-kb-admin": ("知识库管理员", "知识库维护和优化"),
    "role-tech-expert": ("计算机大神", "技术实现和工具维护"),
}


@dataclass(frozen=True)
class FileInfo:
    path: str
    name: str
    type: str
    status: str
    tags: tuple[str, ...]
    roles: tuple[str, ...]


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def rel_path(path: Path) -> str:
    return path.relative_to(WORKSPACE_ROOT).as_posix()


def disk_path(db_path: str) -> Path:
    return WORKSPACE_ROOT / Path(db_path.replace("/", "\\"))


def now_text() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def today_text() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def fetch_table_counts(conn: sqlite3.Connection) -> dict[str, int]:
    names = [
        row["name"]
        for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
    ]
    return {name: conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0] for name in names}


def all_markdown_paths() -> list[str]:
    return sorted(rel_path(path) for path in KB_ROOT.rglob("*.md"))


def normalize_title(stem: str) -> str:
    title = re.sub(r"^\[[^\]]+\]", "", stem).strip()
    return title or stem


def infer_type(path: str) -> str:
    name = Path(path).name
    if name.startswith("[流程]"):
        return "proc"
    if name.startswith("[方法]"):
        return "method"
    if name.startswith("[规则]") or name.startswith("[标准]"):
        return "rule"
    if name.startswith("[参考]"):
        return "ref"
    if name.startswith("[索引]") or name == "索引.md":
        return "index"
    if name.startswith("[方案]"):
        return "plan"
    return "record"


def infer_status(path: str) -> str:
    return "archived" if "/_归档/" in path else "active"


def infer_project_tag(path: str) -> str:
    if "知识库/AI短剧/" in path:
        return "proj-ai-drama"
    if "知识库/出口管制宣教视频/" in path:
        return "proj-export-control"
    if "知识库/朋友圈素材库/" in path:
        return "proj-moments"
    if "知识库/黄晶心理咨询/" in path:
        return "proj-huangjin"
    return "proj-common"


def infer_step_tag(path: str) -> str | None:
    if "/_管理/" in path or path.startswith("知识库/_管理/"):
        return "step-mgmt"
    match = re.search(r"步骤([0-7])_", path)
    if match:
        return f"step-{match.group(1)}"
    return None


def infer_domain_tags(path: str) -> set[str]:
    tags: set[str] = set()
    if "剧本" in path:
        tags.add("domain-script")
    if "视觉设计" in path:
        tags.add("domain-visual")
    if "分镜" in path or "故事板" in path:
        tags.add("domain-storyboard")
    if "视频制作" in path or "视频生成" in path or "视频合成" in path:
        tags.add("domain-video")
    if "运营发布" in path or "视频发布" in path or "抖音" in path:
        tags.add("domain-publish")
    if "项目管理" in path or "AI工具" in path or "OpenClaw" in path or "知识管理" in path:
        tags.add("domain-pm")
    if "钉钉" in path:
        tags.add("domain-dingtalk")
    return tags


def infer_tool_tags(path: str) -> set[str]:
    tags: set[str] = set()
    if "即梦" in path or "Seedream" in path or "Seedance" in path:
        tags.add("tool-jimeng")
    if "LibTV" in path:
        tags.add("tool-libtv")
    if "剪映" in path:
        tags.add("tool-jianying")
    if "钉钉" in path:
        tags.add("tool-dingtalk")
    return tags


def infer_tags(path: str) -> tuple[str, ...]:
    tags = {infer_project_tag(path)}
    step = infer_step_tag(path)
    if step:
        tags.add(step)
    tags |= infer_domain_tags(path)
    tags |= infer_tool_tags(path)
    tags.add("level-advanced" if "/进阶/" in path else "level-basic")
    return tuple(sorted(tags))


def infer_roles(path: str) -> tuple[str, ...]:
    roles: set[str] = set()
    step_roles = {
        "步骤0_": "role-producer",
        "步骤1_": "role-scriptwriter",
        "步骤2_": "role-visual-designer",
        "步骤3_": "role-storyboard-director",
        "步骤4_": "role-storyboard-artist",
        "步骤5_": "role-jimeng-operator",
        "步骤6_": "role-editor",
        "步骤7_": "role-media-operator",
    }
    for marker, role_id in step_roles.items():
        if marker in path:
            roles.add(role_id)
    if "/_管理/" in path or path.startswith("知识库/_管理/") or "知识管理" in path:
        roles.add("role-kb-admin")
    if any(token in path for token in ("AI工具", "OpenClaw", "LibTV", "MCP", "CLI", "插件", "Codex", "上网方法")):
        roles.add("role-tech-expert")
    if "即梦" in path:
        roles.add("role-jimeng-operator")
    if "视觉设计" in path:
        roles.add("role-visual-designer")
    if "剧本写作" in path:
        roles.add("role-scriptwriter")
    if "分镜故事板" in path:
        roles.add("role-storyboard-director")
    if "视频制作" in path and "即梦" not in path and "LibTV" not in path:
        roles.add("role-editor")
    if "运营发布" in path or "抖音" in path:
        roles.add("role-media-operator")
    if not roles:
        roles.add("role-kb-admin")
    return tuple(sorted(roles))


def infer_file_info(path: str) -> FileInfo:
    stem = Path(path).stem
    return FileInfo(
        path=path,
        name=normalize_title(stem),
        type=infer_type(path),
        status=infer_status(path),
        tags=infer_tags(path),
        roles=infer_roles(path),
    )


def next_id(existing_ids: set[str], file_type: str, path: str) -> str:
    if "知识库/AI短剧/" in path and "/_管理/" not in path:
        step = re.search(r"步骤([0-7])_", path)
        if step and file_type in {"proc", "method", "rule", "ref", "index", "plan"}:
            base = f"{file_type}-{step.group(1)}"
        else:
            base = f"{file_type}-mgmt"
    else:
        base = f"{file_type}-mgmt"
    if base not in existing_ids:
        return base
    index = 1
    while f"{base}-{index}" in existing_ids:
        index += 1
    return f"{base}-{index}"


def ensure_vocab(conn: sqlite3.Connection) -> None:
    for tag_id, (name, tag_type, desc) in TAG_LABELS.items():
        conn.execute(
            """
            INSERT INTO tags(tag_id, tag_name, tag_type, description)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(tag_id) DO UPDATE SET
                tag_name = excluded.tag_name,
                tag_type = excluded.tag_type,
                description = COALESCE(tags.description, excluded.description)
            """,
            (tag_id, name, tag_type, desc),
        )
    for role_id, (name, desc) in ROLE_LABELS.items():
        conn.execute(
            """
            INSERT INTO roles(role_id, role_name, description)
            VALUES (?, ?, ?)
            ON CONFLICT(role_id) DO UPDATE SET
                role_name = excluded.role_name,
                description = COALESCE(roles.description, excluded.description)
            """,
            (role_id, name, desc),
        )


def find_archive_moves(actual_paths: set[str], registered_rows: Iterable[sqlite3.Row]) -> dict[str, str]:
    archived_by_name: dict[str, list[str]] = defaultdict(list)
    for path in actual_paths:
        if "/_归档/" in path:
            archived_by_name[Path(path).name].append(path)

    moves: dict[str, str] = {}
    for row in registered_rows:
        if row["status"] != "archived":
            continue
        old_path = row["path"].replace("\\", "/")
        if old_path in actual_paths:
            continue
        candidates = archived_by_name.get(Path(old_path).name, [])
        if len(candidates) == 1:
            moves[row["id"]] = candidates[0]
    return moves


def plan_sync(conn: sqlite3.Connection) -> dict[str, object]:
    actual_paths = set(all_markdown_paths())
    rows = conn.execute("SELECT * FROM files ORDER BY id").fetchall()
    registered_paths = {row["path"].replace("\\", "/") for row in rows}
    archive_moves = find_archive_moves(actual_paths, rows)
    move_targets = set(archive_moves.values())
    missing_paths = sorted(actual_paths - registered_paths - move_targets)

    active_rows = conn.execute("SELECT id, path, status FROM files WHERE status='active'").fetchall()
    missing_role_files = [
        row["id"]
        for row in active_rows
        if conn.execute("SELECT COUNT(*) FROM file_roles WHERE file_id=?", (row["id"],)).fetchone()[0] == 0
    ]

    missing_tag_files = [
        row["id"]
        for row in conn.execute("SELECT id FROM files WHERE status<>'deleted'").fetchall()
        if conn.execute("SELECT COUNT(*) FROM file_tags WHERE file_id=?", (row["id"],)).fetchone()[0] == 0
    ]

    return {
        "archive_moves": archive_moves,
        "missing_paths": missing_paths,
        "missing_role_files": missing_role_files,
        "missing_tag_files": missing_tag_files,
    }


def insert_history(
    conn: sqlite3.Connection,
    file_id: str,
    action: str,
    reason: str,
    old_path: str | None = None,
    new_path: str | None = None,
    old_name: str | None = None,
    new_name: str | None = None,
) -> None:
    conn.execute(
        """
        INSERT INTO history(file_id, old_path, new_path, old_name, new_name, action, reason, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (file_id, old_path, new_path, old_name, new_name, action, reason, now_text()),
    )


def apply_sync(conn: sqlite3.Connection) -> dict[str, int]:
    ensure_vocab(conn)
    plan = plan_sync(conn)
    stats = Counter()

    for file_id, new_path in plan["archive_moves"].items():
        row = conn.execute("SELECT path, name FROM files WHERE id=?", (file_id,)).fetchone()
        conn.execute(
            "UPDATE files SET path=?, updated=? WHERE id=?",
            (new_path, today_text(), file_id),
        )
        insert_history(
            conn,
            file_id,
            "move",
            "同步归档实际路径",
            old_path=row["path"],
            new_path=new_path,
            old_name=row["name"],
            new_name=row["name"],
        )
        stats["archive_moves"] += 1

    existing_ids = {row["id"] for row in conn.execute("SELECT id FROM files")}
    existing_paths = {row["path"].replace("\\", "/") for row in conn.execute("SELECT path FROM files")}
    archive_targets = set(plan["archive_moves"].values())
    for path in sorted(set(all_markdown_paths()) - existing_paths - archive_targets):
        info = infer_file_info(path)
        file_id = next_id(existing_ids, info.type, path)
        existing_ids.add(file_id)
        conn.execute(
            """
            INSERT INTO files(id, name, path, type, status, description, updated, created)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (file_id, info.name, info.path, info.type, info.status, None, today_text(), today_text()),
        )
        insert_history(conn, file_id, "create", "同步新增文件注册", new_path=info.path, new_name=info.name)
        for tag_id in info.tags:
            conn.execute("INSERT OR IGNORE INTO file_tags(file_id, tag_id) VALUES (?, ?)", (file_id, tag_id))
            stats["file_tags"] += 1
        for role_id in info.roles:
            conn.execute(
                "INSERT OR IGNORE INTO file_roles(file_id, role_id, priority) VALUES (?, ?, 'main')",
                (file_id, role_id),
            )
            stats["file_roles"] += 1
        stats["new_files"] += 1

    for row in conn.execute("SELECT id, path, status FROM files WHERE status<>'deleted'").fetchall():
        info = infer_file_info(row["path"].replace("\\", "/"))
        for tag_id in info.tags:
            before = conn.total_changes
            conn.execute("INSERT OR IGNORE INTO file_tags(file_id, tag_id) VALUES (?, ?)", (row["id"], tag_id))
            stats["file_tags"] += conn.total_changes - before
        if row["status"] == "active":
            roles = infer_roles(row["path"].replace("\\", "/"))
            for idx, role_id in enumerate(roles):
                priority = "main" if idx == 0 else "support"
                before = conn.total_changes
                conn.execute(
                    "INSERT OR IGNORE INTO file_roles(file_id, role_id, priority) VALUES (?, ?, ?)",
                    (row["id"], role_id, priority),
                )
                stats["file_roles"] += conn.total_changes - before

    refs_added = sync_explicit_refs(conn)
    stats["refs"] += refs_added
    return dict(stats)


def strip_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return "", text
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, flags=re.S)
    if not match:
        return "", text
    return match.group(1), text[match.end() :]


def parse_listish(value: str) -> list[str]:
    value = value.strip()
    if not value or value == "[]":
        return []
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [item.strip().strip("'\"") for item in inner.split(",") if item.strip()]
    return [value.strip().strip("'\"")]


def frontmatter_refs(frontmatter: str) -> list[tuple[str, str]]:
    refs: list[tuple[str, str]] = []
    current_key: str | None = None
    for raw in frontmatter.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        key_match = re.match(r"^(prerequisites|downstream):\s*(.*)$", line)
        if key_match:
            current_key = key_match.group(1)
            for item in parse_listish(key_match.group(2)):
                refs.append((current_key, item))
            continue
        item_match = re.match(r"^\s*-\s+(.+)$", line)
        if current_key and item_match:
            refs.append((current_key, item_match.group(1).strip().strip("'\"")))
        elif not line.startswith(" "):
            current_key = None
    return refs


def resolve_markdown_target(source_path: str, target: str, path_to_id: dict[str, str]) -> str | None:
    target = target.split("#", 1)[0].strip()
    if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
        return None
    target = target.replace("\\", "/")
    candidates: list[str] = []
    if target.startswith("知识库/"):
        candidates.append(target)
    else:
        base = Path(source_path).parent
        normalized = (base / Path(target)).as_posix()
        parts: list[str] = []
        for part in normalized.split("/"):
            if part == "..":
                if parts:
                    parts.pop()
            elif part != ".":
                parts.append(part)
        candidates.append("/".join(parts))
    if target and not target.endswith(".md"):
        candidates += [candidate + ".md" for candidate in list(candidates)]
    for candidate in candidates:
        if candidate in path_to_id:
            return path_to_id[candidate]
    return None


def sync_explicit_refs(conn: sqlite3.Connection) -> int:
    rows = conn.execute("SELECT id, name, path, status FROM files WHERE status<>'deleted'").fetchall()
    path_to_id = {row["path"].replace("\\", "/"): row["id"] for row in rows}
    name_to_ids: dict[str, list[str]] = defaultdict(list)
    stem_to_ids: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        name_to_ids[row["name"]].append(row["id"])
        stem_to_ids[Path(row["path"]).stem].append(row["id"])

    added = 0
    md_link = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    plain_path = re.compile(r"(知识库/[^\s\]\)）>，。；;：:\"'`]+?\.md)")
    for row in rows:
        source_id = row["id"]
        source_path = row["path"].replace("\\", "/")
        path_obj = disk_path(source_path)
        if not path_obj.exists():
            continue
        text = path_obj.read_text(encoding="utf-8-sig", errors="replace")
        frontmatter, body = strip_frontmatter(text)
        candidates: list[tuple[str, str]] = []

        for target in md_link.findall(body):
            candidates.append(("markdown_link", target))
        for target in plain_path.findall(body):
            candidates.append(("explicit_path", target))
        for key, value in frontmatter_refs(frontmatter):
            target_id = None
            if value in name_to_ids and len(name_to_ids[value]) == 1:
                target_id = name_to_ids[value][0]
            elif value in stem_to_ids and len(stem_to_ids[value]) == 1:
                target_id = stem_to_ids[value][0]
            if target_id and target_id != source_id:
                before = conn.total_changes
                conn.execute(
                    "INSERT OR IGNORE INTO refs(from_id, to_id, context) VALUES (?, ?, ?)",
                    (source_id, target_id, f"frontmatter:{key}"),
                )
                added += conn.total_changes - before

        for context, target in candidates:
            target_id = resolve_markdown_target(source_path, target, path_to_id)
            if not target_id or target_id == source_id:
                continue
            before = conn.total_changes
            conn.execute(
                "INSERT OR IGNORE INTO refs(from_id, to_id, context) VALUES (?, ?, ?)",
                (source_id, target_id, context),
            )
            added += conn.total_changes - before
    return added


def backup_database() -> Path:
    BACKUP_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    target = BACKUP_DIR / f"kb_registry_{stamp}.db"
    shutil.copy2(DB_PATH, target)
    return target


def export_csv(conn: sqlite3.Connection, output_dir: Path | None = None) -> Path:
    target_dir = output_dir or DB_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    for table, filename in CSV_EXPORTS.items():
        rows = conn.execute(f'SELECT * FROM "{table}"').fetchall()
        path = target_dir / filename
        with path.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.writer(handle)
            if rows:
                writer.writerow(rows[0].keys())
                writer.writerows([tuple(row) for row in rows])
            else:
                columns = [row["name"] for row in conn.execute(f'PRAGMA table_info("{table}")')]
                writer.writerow(columns)
    return target_dir


def export_prechange_csv(conn: sqlite3.Connection) -> Path:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    target = BACKUP_DIR / f"csv_before_{stamp}"
    return export_csv(conn, target)


def migrate_schema(conn: sqlite3.Connection) -> None:
    conn.commit()
    conn.execute("PRAGMA foreign_keys = OFF")
    schema_sql = [
        """
        CREATE TABLE files_new (
            id TEXT PRIMARY KEY NOT NULL,
            name TEXT NOT NULL,
            path TEXT NOT NULL,
            type TEXT NOT NULL CHECK (type IN ('proc','method','rule','ref','index','plan','record')),
            status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','archived','deleted')),
            description TEXT,
            updated TEXT NOT NULL,
            created TEXT NOT NULL
        )
        """,
        """
        CREATE TABLE tags_new (
            tag_id TEXT PRIMARY KEY NOT NULL,
            tag_name TEXT NOT NULL,
            tag_type TEXT NOT NULL CHECK (tag_type IN ('project','step','domain','tool','level')),
            description TEXT
        )
        """,
        """
        CREATE TABLE roles_new (
            role_id TEXT PRIMARY KEY NOT NULL,
            role_name TEXT NOT NULL,
            description TEXT
        )
        """,
        """
        CREATE TABLE file_tags_new (
            file_id TEXT NOT NULL,
            tag_id TEXT NOT NULL,
            PRIMARY KEY (file_id, tag_id),
            FOREIGN KEY (file_id) REFERENCES files(id) ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY (tag_id) REFERENCES tags(tag_id) ON UPDATE CASCADE ON DELETE RESTRICT
        )
        """,
        """
        CREATE TABLE file_roles_new (
            file_id TEXT NOT NULL,
            role_id TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'main' CHECK (priority IN ('main','support')),
            PRIMARY KEY (file_id, role_id),
            FOREIGN KEY (file_id) REFERENCES files(id) ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY (role_id) REFERENCES roles(role_id) ON UPDATE CASCADE ON DELETE RESTRICT
        )
        """,
        """
        CREATE TABLE refs_new (
            from_id TEXT NOT NULL,
            to_id TEXT NOT NULL,
            context TEXT,
            PRIMARY KEY (from_id, to_id),
            FOREIGN KEY (from_id) REFERENCES files(id) ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY (to_id) REFERENCES files(id) ON UPDATE CASCADE ON DELETE RESTRICT
        )
        """,
        """
        CREATE TABLE history_new (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_id TEXT NOT NULL,
            old_path TEXT,
            new_path TEXT,
            old_name TEXT,
            new_name TEXT,
            action TEXT NOT NULL CHECK (action IN ('create','move','rename','archive','delete','sync','update')),
            reason TEXT,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (file_id) REFERENCES files(id) ON UPDATE CASCADE ON DELETE RESTRICT
        )
        """,
    ]
    for sql in schema_sql:
        conn.execute(sql)

    copy_sql = [
        "INSERT INTO files_new SELECT id, name, path, type, COALESCE(status, 'active'), description, updated, created FROM files",
        "INSERT INTO tags_new SELECT tag_id, tag_name, tag_type, description FROM tags",
        "INSERT INTO roles_new SELECT role_id, role_name, description FROM roles",
        "INSERT INTO file_tags_new SELECT file_id, tag_id FROM file_tags",
        "INSERT INTO file_roles_new SELECT file_id, role_id, COALESCE(priority, 'main') FROM file_roles",
        "INSERT INTO refs_new SELECT from_id, to_id, context FROM refs",
        "INSERT INTO history_new SELECT id, file_id, old_path, new_path, old_name, new_name, action, reason, timestamp FROM history",
    ]
    for sql in copy_sql:
        conn.execute(sql)

    for table in ("file_tags", "file_roles", "refs", "history", "tags", "roles", "files"):
        conn.execute(f'DROP TABLE "{table}"')
    for table in ("files", "tags", "roles", "file_tags", "file_roles", "refs", "history"):
        conn.execute(f'ALTER TABLE "{table}_new" RENAME TO "{table}"')

    index_sql = [
        "CREATE INDEX IF NOT EXISTS idx_files_path ON files(path)",
        "CREATE INDEX IF NOT EXISTS idx_files_status_type ON files(status, type)",
        "CREATE INDEX IF NOT EXISTS idx_file_tags_tag_id ON file_tags(tag_id)",
        "CREATE INDEX IF NOT EXISTS idx_refs_to_id ON refs(to_id)",
        "CREATE INDEX IF NOT EXISTS idx_history_file_timestamp ON history(file_id, timestamp)",
        "CREATE INDEX IF NOT EXISTS idx_file_roles_role_id ON file_roles(role_id)",
    ]
    for sql in index_sql:
        conn.execute(sql)
    conn.commit()
    conn.execute("PRAGMA foreign_keys = ON")


def audit(conn: sqlite3.Connection) -> dict[str, object]:
    actual = set(all_markdown_paths())
    rows = conn.execute("SELECT id, name, path, status FROM files").fetchall()
    registered = {row["path"].replace("\\", "/") for row in rows}
    missing_registered = [
        dict(row)
        for row in rows
        if row["status"] != "deleted" and not disk_path(row["path"].replace("\\", "/")).exists()
    ]
    active_no_tags = [
        row["id"]
        for row in conn.execute("SELECT id FROM files WHERE status='active'").fetchall()
        if conn.execute("SELECT COUNT(*) FROM file_tags WHERE file_id=?", (row["id"],)).fetchone()[0] == 0
    ]
    active_no_roles = [
        row["id"]
        for row in conn.execute("SELECT id FROM files WHERE status='active'").fetchall()
        if conn.execute("SELECT COUNT(*) FROM file_roles WHERE file_id=?", (row["id"],)).fetchone()[0] == 0
    ]
    duplicate_active_paths = [
        dict(row)
        for row in conn.execute(
            """
            SELECT path, COUNT(*) AS c, group_concat(id) AS ids
            FROM files
            WHERE status='active'
            GROUP BY path
            HAVING COUNT(*) > 1
            """
        ).fetchall()
    ]
    orphan_sql = {
        "file_tags_file": "SELECT COUNT(*) FROM file_tags ft LEFT JOIN files f ON f.id=ft.file_id WHERE f.id IS NULL",
        "file_tags_tag": "SELECT COUNT(*) FROM file_tags ft LEFT JOIN tags t ON t.tag_id=ft.tag_id WHERE t.tag_id IS NULL",
        "file_roles_file": "SELECT COUNT(*) FROM file_roles fr LEFT JOIN files f ON f.id=fr.file_id WHERE f.id IS NULL",
        "file_roles_role": "SELECT COUNT(*) FROM file_roles fr LEFT JOIN roles r ON r.role_id=fr.role_id WHERE r.role_id IS NULL",
        "refs_from": "SELECT COUNT(*) FROM refs rf LEFT JOIN files f ON f.id=rf.from_id WHERE f.id IS NULL",
        "refs_to": "SELECT COUNT(*) FROM refs rf LEFT JOIN files f ON f.id=rf.to_id WHERE f.id IS NULL",
        "history_file": "SELECT COUNT(*) FROM history h LEFT JOIN files f ON f.id=h.file_id WHERE f.id IS NULL",
    }
    return {
        "db": str(DB_PATH),
        "counts": fetch_table_counts(conn),
        "integrity_check": conn.execute("PRAGMA integrity_check").fetchone()[0],
        "foreign_key_check": [tuple(row) for row in conn.execute("PRAGMA foreign_key_check").fetchall()],
        "actual_md": len(actual),
        "registered_paths": len(registered),
        "not_registered": sorted(actual - registered),
        "registered_missing": missing_registered,
        "active_no_tags": active_no_tags,
        "active_no_roles": active_no_roles,
        "duplicate_active_paths": duplicate_active_paths,
        "orphans": {name: conn.execute(sql).fetchone()[0] for name, sql in orphan_sql.items()},
    }


def print_audit(result: dict[str, object], verbose: bool = False) -> None:
    print(f"数据库: {result['db']}")
    print(f"完整性: {result['integrity_check']}")
    print(f"外键检查: {len(result['foreign_key_check'])} 项")
    print("表计数:")
    for table, count in result["counts"].items():
        print(f"  {table}: {count}")
    print(f"Markdown 实际数量: {result['actual_md']}")
    print(f"数据库登记路径: {result['registered_paths']}")
    print(f"未登记 Markdown: {len(result['not_registered'])}")
    print(f"登记但路径缺失(active/archived): {len(result['registered_missing'])}")
    print(f"活跃文件缺标签: {len(result['active_no_tags'])}")
    print(f"活跃文件缺岗位: {len(result['active_no_roles'])}")
    print(f"重复活跃路径: {len(result['duplicate_active_paths'])}")
    print("孤儿引用:")
    for key, count in result["orphans"].items():
        print(f"  {key}: {count}")
    if verbose:
        for key in ("not_registered", "registered_missing", "active_no_tags", "active_no_roles", "duplicate_active_paths"):
            values = result[key]
            if values:
                print(f"\n{key}:")
                for item in values:
                    print(f"  {item}")


def command_audit(args: argparse.Namespace) -> int:
    with connect() as conn:
        print_audit(audit(conn), verbose=args.verbose)
    return 0


def command_sync(args: argparse.Namespace) -> int:
    with connect() as conn:
        plan = plan_sync(conn)
        print(f"待修正归档路径: {len(plan['archive_moves'])}")
        print(f"待新增登记文件: {len(plan['missing_paths'])}")
        print(f"当前缺岗位活跃文件: {len(plan['missing_role_files'])}")
        print(f"当前缺标签文件: {len(plan['missing_tag_files'])}")
        if args.dry_run:
            for old_id, new_path in plan["archive_moves"].items():
                print(f"  MOVE {old_id} -> {new_path}")
            for path in plan["missing_paths"][:200]:
                print(f"  ADD {path}")
            return 0
        if not args.apply:
            print("请使用 --dry-run 或 --apply")
            return 2

        backup_path = backup_database()
        csv_backup = export_prechange_csv(conn)
        print(f"已备份数据库: {backup_path}")
        print(f"已导出变更前 CSV: {csv_backup}")
        stats = apply_sync(conn)
        conn.commit()
        migrate_schema(conn)
        conn.commit()
        export_csv(conn)
        print("同步结果:")
        for key in sorted(stats):
            print(f"  {key}: {stats[key]}")
        print("已导出最新 CSV")
        print_audit(audit(conn), verbose=False)
    return 0


def command_export_csv(args: argparse.Namespace) -> int:
    with connect() as conn:
        target = Path(args.output).resolve() if args.output else DB_DIR
        export_csv(conn, target)
        print(f"已导出 CSV: {target}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="知识库文件注册表维护工具")
    sub = parser.add_subparsers(dest="command", required=True)

    audit_parser = sub.add_parser("audit", help="巡检数据库和磁盘文件")
    audit_parser.add_argument("-v", "--verbose", action="store_true", help="输出详细异常列表")
    audit_parser.set_defaults(func=command_audit)

    sync_parser = sub.add_parser("sync", help="同步文件、标签、岗位和引用")
    group = sync_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--dry-run", action="store_true", help="只预览，不修改")
    group.add_argument("--apply", action="store_true", help="执行同步")
    sync_parser.set_defaults(func=command_sync)

    export_parser = sub.add_parser("export-csv", help="导出 CSV 备份")
    export_parser.add_argument("-o", "--output", help="输出目录，默认数据库目录")
    export_parser.set_defaults(func=command_export_csv)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
