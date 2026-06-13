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
    "asset_id": "E1-S010-R02-V01",
    "base_filename": "E1_S010_R02_两用物项出口管制条例出台_即梦.png",
    "pack_filename": "E1_S010_R02_两用物项出口管制条例出台_成片参考.png",
    "prompt_positive": (
        "真实电影主视觉，延续上一镜打开法规书页上的微缩航行风格，同一本打开的法规书籍或展开法规纸面"
        "平放在真实案头环境中，纸张纤维、页边和书脊清晰，背景文字纹理只作为模糊质感，不出现可读文字。"
        "微缩货船位于左侧或左下方，作为连续锚点但不抢画面。画面右页或中右区域出现第二个干净、"
        "稳定、受光的主信息区域，像新的法规层级被光线点亮；可有轻微翻页感、页角掀起、第二层纸面露出、"
        "金属书签或压条等细节，表达在原有法律基础上新的条例进一步出台。光线比上一镜略更集中、更明确，"
        "暖光照亮纸面和信息区，整体庄重、安静、权威，适合后期叠加正式条例信息。16:9，4K，真实、细腻、克制、高级。"
    ),
    "prompt_negative": (
        "不要生成可读中文，不要英文，不要错误文字，不要两本巨型法典并排，不要第二本法典地标，"
        "不要厚重封面特写，不要文件柜墙，不要档案室大全景，不要平铺书桌说明图，不要乱纸堆，不要散页海洋，"
        "不要品牌，不要卡通，不要廉价科技蓝，不要赛博朋克，不要人物正脸，不要让船消失，不要让船抢占字幕区。"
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
    d = ImageDraw.Draw(overlay)
    d.rounded_rectangle((92, 78, 760, 126), radius=10, fill=(22, 24, 24, 118), outline=(220, 176, 92, 82), width=1)
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "镜头10 · 两用物项出口管制条例出台 v1", font=f24, fill=(238, 232, 218, 238))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    try:
        records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    except Exception:
        records = []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S010",
        "scene_function": "镜头10：2024年两用物项出口管制条例出台",
        "asset_type": "keyframe_ref",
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
            "03_视觉设计/风格参考图/E1_S009_R02_出口管制法正式施行_即梦.png",
            "03_视觉设计/提示词审查包/镜头10_两用物项出口管制条例出台_提示词审查包_v1.md",
        ],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "重点检查是否延续镜头09，是否出现第二个受光主信息区，是否避免两本法典并列和AI文字。",
        "user_feedback": "真实条例名称和年份由后期包装叠加；底图只做受光信息区和法规氛围。",
        "next_action": "人工审图；通过后推进镜头11。",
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
