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
    "asset_id": "E1-S007-R01-V01",
    "base_filename": "E1_S007_R01_海面到法规纸面_即梦.png",
    "pack_filename": "E1_S007_R01_海面到法规纸面_成片参考.png",
    "prompt_positive": (
        "A cargo ship sailing on a vast ocean that gradually transforms into a warm cream parchment paper surface, "
        "the wave ripples smoothly morph into paper fibers, the deep blue sea color fades into parchment beige in a seamless transition, "
        "the ship remains exactly the same and keeps moving forward, cinematic low-angle tracking shot, golden sunrise light, "
        "expansive horizon, elegant legal atmosphere, the scene should feel like a believable morph between two related surfaces, "
        "not a sudden cut, not a book page, not an old manuscript close-up, no readable legal text, no brand marks, "
        "keep a large clean area for later subtitles and information packaging, 16:9, 4K, film-grade realism, subtle mist, calm yet authoritative"
    ),
    "prompt_negative": (
        "no readable text, no book cover, no thick paper stacks, no old library interior, no messy typography, "
        "no brand logos, no fantasy ocean, no exaggerated neon blue, no cartoon style, no surreal deformation, "
        "no ship changing shape, no hard cut, no cluttered composition, no people faces"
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
    draw.text((116, 90), "步骤7 · 海面到法规纸面转场测试", font=f24, fill=(238, 232, 218, 238))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S007",
        "scene_function": "出台背景转场：海面渐变为法规纸面",
        "asset_type": "transitional_ref",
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
        "visual_review": "转场桥梁镜头，重点检查海面到纸面的连续性、船是否保持不变、纸面是否高级且不旧书页化。",
        "user_feedback": "这一步应服务后续法规纸面和法典，不要把转场做得太突兀。",
        "next_action": "检查相似物延续是否成立，再决定是否进入步骤8和9。",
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
