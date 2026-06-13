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
    "asset_id": "E1-S007-R03-V01",
    "base_filename": "E1_S007_R03_海面渐变法规资料空间_v2_即梦.png",
    "pack_filename": "E1_S007_R03_海面渐变法规资料空间_v2_成片参考.png",
    "prompt_positive": (
        "真实电影镜头，一艘货船在开阔海面航行，海面波光、细小涟漪、晨间空气透视清楚可见。"
        "画面正在发生相似物转场：海水表面的反光和纹理逐渐延展为纸张纤维、资料板表面、文件夹阵列、"
        "展示墙和研究空间地面的材质，海洋环境自然过渡为一个可进入的法规资料空间。"
        "这个空间不是普通办公桌近景，而是一个有纵深的法规研究环境：前景是海面与纸张材质的过渡，"
        "中景出现规整的文件夹阵列、资料板和展示墙，远景有书架边缘、档案架、研究空间的层次和通道。"
        "船的朝向、尺度和运动保持不变，继续向前航行，作为贯穿锚点存在于空间中，但不要贴在近景文件夹上。"
        "画面要像观众正在进入法规资料空间，而不是看桌面静物。"
        "整体色彩从自然海面蓝平滑过渡到暖中性纸张色、米白、浅灰、木质、金属资料框，电影质感，"
        "16:9，4K，真实、克制、高级，具有空间纵深和轻微沉浸式引导感。"
    ),
    "prompt_negative": (
        "不要普通办公桌静物，不要近景文件夹摆拍，不要书本法典，不要巨型封面，不要散页海洋，"
        "不要旧书页海浪，不要复古羊皮纸，不要图书馆插画，不要硬切，不要可读中文，不要英文，"
        "不要品牌，不要卡通，不要过度梦幻，不要人物正脸，不要让船贴在纸面或文件夹上。"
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
    prompt = f"{TASK['prompt_positive']} 负向要求：{TASK['prompt_negative']}"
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
    draw_overlay = ImageDraw.Draw(overlay)
    draw_overlay.rounded_rectangle(
        (92, 78, 650, 126),
        radius=10,
        fill=(22, 24, 24, 118),
        outline=(220, 176, 92, 82),
        width=1,
    )
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "镜头7 · 海面渐变法规资料空间 v2", font=f24, fill=(238, 232, 218, 238))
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
        "scene_function": "出台背景转场：海面渐变法规资料空间 v2",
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
        "reference_assets": [
            "03_视觉设计/首尾帧设计说明.md",
            "03_视觉设计/全片分镜头设计表_v2_导演修订.md",
            "03_视觉设计/提示词审查包/镜头07-08_海面到法规资料空间_提示词审查包_v1.md",
        ],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "v2 重生重点检查空间纵深、资料板/展示墙秩序、船的贯穿锚点，以及摆脱普通桌面静物感。",
        "user_feedback": "强化法规资料空间，不是桌面静物；加入资料板、文件夹阵列、展示墙、研究空间纵深；船不要贴在近景文件夹上。",
        "next_action": "人工检查是否达到成功标准；若通过，再推进镜头08。",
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
    print(
        json.dumps(
            {
                "asset_id": TASK["asset_id"],
                "submit_id": meta["submit_id"],
                "base": str(meta["base_path"]),
                "packaging": str(pack),
            },
            ensure_ascii=False,
        )
    )
