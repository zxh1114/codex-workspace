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
    "asset_id": "E1-S007-R04-V01",
    "base_filename": "E1_S007_R04_海面渐变法规资料空间_v3_即梦.png",
    "pack_filename": "E1_S007_R04_海面渐变法规资料空间_v3_成片参考.png",
    "prompt_positive": (
        "真实电影镜头，一艘货船在开阔海面航行，海面波光、细小涟漪、晨间空气透视清晰可见。"
        "画面正在发生相似物转场：海水表面的反光和纹理逐渐延展为纸张纤维、法规资料面板、展示墙、"
        "研究空间地面和通道的材质，海洋环境自然过渡为一个可进入的法规资料空间。"
        "这个空间不是普通办公桌，不是文件库，不是桌面静物，而是一个高级、克制、具有纵深的法规研究展示环境。"
        "中景和远景可以看到大型资料板、文件夹阵列、展示墙、通道、研究台和空间层次，"
        "画面像观众正从海面进入一个法规信息环境。船的朝向、尺度和运动保持不变，继续向前航行，"
        "作为贯穿锚点存在于空间中，不贴近任何单个文件夹或货架。"
        "整体色彩从自然海面蓝平滑过渡到暖中性纸张色、米白、浅灰、木质、金属资料框，"
        "少量克制冷色反光点缀，电影质感，16:9，4K，真实、高级、具有空间纵深和沉浸式引导感。"
    ),
    "prompt_negative": (
        "不要普通办公桌静物，不要近景文件夹摆拍，不要档案库主视角，不要密集货架占满画面，"
        "不要书本法典，不要巨型封面，不要散页海洋，不要旧书页海浪，不要复古羊皮纸，"
        "不要图书馆插画，不要硬切，不要可读中文，不要英文，不要品牌，不要卡通，不要过度梦幻，"
        "不要人物正脸，不要让船贴在纸面或货架之上。"
    ),
}


def parse_json(stdout: str) -> dict:
    text = stdout.strip()
    if not text:
        raise RuntimeError("即梦未返回内容")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start == -1 or end == -1 or end <= start:
            raise
        return json.loads(text[start : end + 1])


def run_cmd(cmd: list[str]) -> dict:
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=True)
    return parse_json(result.stdout)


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


def wait_for_result(submit_id: str, timeout_sec: int = 240) -> dict:
    started = time.time()
    while time.time() - started < timeout_sec:
        data = run_cmd([str(DREAMINA), "query_result", f"--submit_id={submit_id}"])
        images = data.get("result_json", {}).get("images") or []
        if data.get("gen_status") == "success" and images:
            return data
        if data.get("gen_status") in {"failed", "error"}:
            raise RuntimeError(f"即梦生成失败: {json.dumps(data, ensure_ascii=False)}")
        time.sleep(3)
    raise TimeoutError(f"等待即梦结果超时: {submit_id}")


def run_dreamina() -> dict:
    STYLE_DIR.mkdir(parents=True, exist_ok=True)
    out = STYLE_DIR / TASK["base_filename"]
    prompt = f"{TASK['prompt_positive']} 负向要求：{TASK['prompt_negative']}"
    submit_data = run_cmd(
        [
            str(DREAMINA),
            "text2image",
            f"--prompt={prompt}",
            "--ratio=16:9",
            "--resolution_type=4k",
            "--model_version=5.0",
            "--poll",
            "10",
        ]
    )
    submit_id = submit_data.get("submit_id")
    if not submit_id:
        raise RuntimeError(f"未拿到 submit_id: {json.dumps(submit_data, ensure_ascii=False)}")

    data = submit_data
    images = data.get("result_json", {}).get("images") or []
    if not images:
        data = wait_for_result(submit_id)
        images = data.get("result_json", {}).get("images") or []

    image = images[0]
    image_url = image.get("image_url", "")
    if not image_url:
        raise RuntimeError(f"未拿到 image_url: {json.dumps(data, ensure_ascii=False)}")
    download(image_url, out)

    triplets = data.get("commerce_info", {}).get("triplets") or [{}]
    return {
        "submit_id": submit_id,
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
        (92, 78, 690, 126),
        radius=10,
        fill=(22, 24, 24, 118),
        outline=(220, 176, 92, 82),
        width=1,
    )
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "镜头07 · 海面渐变法规资料空间 v3", font=f24, fill=(238, 232, 218, 238))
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
        "scene_function": "镜头07：海面渐变法规资料空间 v3",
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
        "visual_review": "v3 重点检查是否建立法规资料空间而非档案库，是否保留海面到资料材质的平滑转场，是否具有电影纵深。",
        "user_feedback": "环境要像可进入的空间，而不是平铺桌面或档案库主视角；船继续作为锚点。",
        "next_action": "人工审图；通过后再推进镜头08。",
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
