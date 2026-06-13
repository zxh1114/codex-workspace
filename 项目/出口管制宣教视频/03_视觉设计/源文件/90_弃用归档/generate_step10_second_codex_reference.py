import hashlib
import json
import subprocess
import time
import urllib.request
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"D:\codex工作区\项目\出口管制宣教视频")
DREAMINA = Path.home() / ".dreamina_cli" / "dreamina" / "dreamina.exe"
STYLE_DIR = ROOT / "03_视觉设计" / "风格参考图"
PACK_DIR = ROOT / "03_视觉设计" / "包装效果图"
TRACK = STYLE_DIR / "即梦风格参考图_追踪台账_v3.json"
FONT_DIR = ROOT / "03_视觉设计" / "hyperframes包装样张" / "assets" / "fonts"
FONT_REGULAR = FONT_DIR / "NotoSansSC-Regular.otf"


TASK = {
    "asset_id": "E1-S010-R01-V01",
    "base_filename": "E1_S010_R01_第二本法典并列_即梦.png",
    "pack_filename": "E1_S010_R01_第二本法典并列_成片参考.png",
    "prompt_positive": (
        "A second monumental legal codex standing beside the first one on the parchment-paper sea, both books are huge and architectural, "
        "like twin landmark buildings, thick dark brown leather covers, gold embossed Chinese title area but no readable text, "
        "the cargo ship remains small and realistic below as a scale reference, the two codices tower over the ship like formal monuments, "
        "warm golden sunrise light, solemn authoritative atmosphere, low-angle cinematic shot, the books should feel like part of a larger legal system, "
        "not a library shelf, not an old manuscript, not a thin booklet, no readable legal text, no brand marks, "
        "reserve clean space for later subtitles and tier labels, 16:9, 4K, film-grade realism, elegant and monumental"
    ),
    "prompt_negative": (
        "no readable text, no library shelves, no interior room, no fantasy glow, no cartoon, no old paper clutter, "
        "no brand logos, no hard cut, no messy typography, no people faces, no ship deformation"
    ),
}


def parse_json(stdout: str) -> dict:
    stdout = stdout.strip()
    try:
        return json.loads(stdout)
    except json.JSONDecodeError:
        return json.loads(stdout[stdout.find("{") : stdout.rfind("}") + 1])


def download(url: str, out: Path) -> None:
    last_error = None
    for _ in range(4):
        try:
            urllib.request.urlretrieve(url, out)
            return
        except Exception as exc:
            last_error = exc
            time.sleep(3)
    raise RuntimeError(f"download failed: {last_error!r}")


def run_dreamina() -> dict:
    STYLE_DIR.mkdir(parents=True, exist_ok=True)
    out = STYLE_DIR / TASK["base_filename"]
    prompt = f"{TASK['prompt_positive']} Negative: {TASK['prompt_negative']}"
    cmd = [
        str(DREAMINA),
        "text2image",
        f"--prompt={prompt}",
        "--ratio=16:9",
        "--resolution_type=4k",
        "--model_version=5.0",
        "--poll",
        "180",
    ]
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=True)
    data = parse_json(result.stdout)
    image = data["result_json"]["images"][0]
    image_url = image.get("image_url", "")
    download(image_url, out)
    triplets = data.get("commerce_info", {}).get("triplets") or [{}]
    return {
        "submit_id": data["submit_id"],
        "platform_status": data.get("gen_status", ""),
        "remote_image_url": image_url,
        "remote_image_url_hash": hashlib.sha256(image_url.encode("utf-8")).hexdigest()[:16] if image_url else "",
        "image_width": image.get("width"),
        "image_height": image.get("height"),
        "base_path": out,
        "commerce_credit_count": data.get("commerce_info", {}).get("credit_count"),
        "commerce_benefit_type": triplets[0].get("benefit_type", ""),
    }


def add_review_label(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    d.rounded_rectangle((92, 78, 470, 126), radius=10, fill=(22, 24, 24, 118), outline=(220, 176, 92, 82), width=1)
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "步骤10 · 第二本法典并列测试", font=f24, fill=(238, 232, 218, 238))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S010",
        "scene_function": "出台背景：第二本法典出现，与第一本并列",
        "asset_type": "background_ref",
        "version": "v1",
        "status": "downloaded",
        "decision": "待评审",
        "source_tool": "dreamina_cli",
        "platform": "dreamina",
        "platform_session": "default",
        "platform_task_type": "text2image",
        "platform_status": meta["platform_status"],
        "model_version": "5.0",
        "ratio": "16:9",
        "resolution_type": "4k",
        "submit_id": meta["submit_id"],
        "result_index": 0,
        "remote_image_url": meta["remote_image_url"],
        "remote_image_url_hash": meta["remote_image_url_hash"],
        "image_width": meta["image_width"],
        "image_height": meta["image_height"],
        "commerce_credit_count": meta["commerce_credit_count"],
        "commerce_benefit_type": meta["commerce_benefit_type"],
        "prompt_positive": TASK["prompt_positive"],
        "prompt_negative": TASK["prompt_negative"],
        "reference_assets": ["03_视觉设计/首尾帧设计说明.md", "03_视觉设计/AI提示词清单.md"],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "第二本法典要与第一本同语法并列，保持庄严，不要抢走主法典的层级。",
        "user_feedback": "这是制度体系的承接镜头，要自然地进入双法典并列结构。",
        "next_action": "如果通过，再做步骤11的双法典正面展示。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    meta = run_dreamina()
    pack = add_review_label(meta["base_path"])
    update_tracking(meta, pack)
    print(json.dumps({"submit_id": meta["submit_id"], "base": str(meta["base_path"]), "packaging": str(pack)}, ensure_ascii=False))
