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
FONT_BOLD = FONT_DIR / "NotoSansSC-Bold.otf"


TASK = {
    "asset_id": "E1-S030-R06-V01",
    "base_filename": "E1_S030_R06_版式融合完整集装箱_即梦.png",
    "pack_filename": "E1_S030_R06_版式融合完整集装箱_成片参考.png",
    "prompt_positive": (
        "高端画册杂志式政务宣教片主视觉，真实港口码头堆场，完整标准海运集装箱为主体，"
        "三分之四侧视角，集装箱在画面左中部到中部，背景有多排真实堆放的集装箱、港口吊机、地面标线、拖车，"
        "空间关系真实可信，有码头堆场秩序。画面在构图阶段就预留平面设计功能区：右侧约32%为干净可阅读的暗部/天空/地面过渡区域，"
        "下方约22%为低纹理、低对比的字幕承载区，背景不能有复杂线条穿过文字区域。"
        "这些留白要自然融入摄影画面，不要像后期硬加黑块；通过阴影、景深、地面暗部、天空渐变和集装箱投影形成可读区域。"
        "主体集装箱保持完整外观，只在侧面有一层非常克制的局部扫描透视感，隐约看到内部抽象待审查货物模块，"
        "不要大面积开仓，不要仓库内部。色彩白平衡自然，冷暖阈值小，整体为中性灰、金属灰、混凝土地面、少量暖阳边缘光，"
        "冷蓝只作为极弱扫描提示，不要偏冷、不要全蓝、不要强烈青蓝。画面低饱和、高级、可信、干净，"
        "像一张已经为标题、字幕和信息图层预留版面的杂志跨页摄影，电影写实，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要正面怼脸，不要孤零零一个集装箱，不要仓库内部，不要大面积剖开，不要复杂背景穿过文字区，"
        "不要文字区杂乱，不要硬黑块，不要过冷白平衡，不要强烈蓝色，不要廉价科技感，不要可读文字，不要品牌logo，"
        "不要武器或敏感设备，不要人物正脸，不要卡通，不要低质感。"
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


def add_packaging(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Minimal editorial overlay: trust the image's reserved zones.
    for y in range(710, 1080):
        alpha = int(125 * ((y - 710) / 370))
        d.line([(0, y), (1920, y)], fill=(9, 12, 13, alpha))

    d.rounded_rectangle((92, 78, 438, 126), radius=10, fill=(22, 24, 24, 115), outline=(220, 176, 92, 82), width=1)
    d.rectangle((150, 792, 840, 796), fill=(219, 177, 96, 165))
    d.rounded_rectangle((1366, 730, 1810, 914), radius=16, fill=(12, 15, 16, 104), outline=(220, 226, 220, 44), width=1)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    f28 = ImageFont.truetype(str(FONT_REGULAR), 28)
    f32 = ImageFont.truetype(str(FONT_REGULAR), 32)
    f40 = ImageFont.truetype(str(FONT_BOLD), 40)
    f58 = ImageFont.truetype(str(FONT_BOLD), 58)

    draw.text((116, 90), "版式融合 · 货物识别", font=f24, fill=(238, 232, 218, 238))
    draw.text((150, 712), "真实场景里，信息层不是贴上去的。", font=f40, fill=(245, 244, 236, 250))
    draw.text((150, 808), "画面要先为判断留出位置。", font=f58, fill=(255, 252, 242, 255))
    draw.text((150, 888), "货物识别、用途判断、清单比对，才是这一镜的主角。", font=f32, fill=(226, 233, 230, 245))
    draw.text((150, 970), "完整集装箱  /  真实堆场  /  局部扫描", font=f28, fill=(235, 190, 101, 245))

    draw.text((1400, 768), "设计原则", font=f24, fill=(180, 198, 198, 220))
    draw.text((1400, 806), "先分区", font=f40, fill=(250, 246, 235, 248))
    draw.text((1400, 860), "再叠加信息", font=f28, fill=(224, 231, 226, 236))

    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S030",
        "scene_function": "真实码头堆场/完整集装箱/画面功能分区/版式融合",
        "asset_type": "packaging_ref",
        "version": "v1",
        "status": "downloaded",
        "decision": "待评审",
        "source_tool": "dreamina_cli+local_pil",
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
        "reference_assets": [],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "根据用户追加意见生成：画面本身预留文字功能区，背景低干扰，文字与画面版式融合；白平衡更自然，降低冷色阈值。",
        "user_feedback": "用户要求画面区块与文字相互配合，不要硬贴；背景不能干扰阅读；色彩白平衡阈值收窄，不要偏冷。",
        "next_action": "提交用户审查，若通过作为S030最终基准。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    meta = run_dreamina()
    pack = add_packaging(meta["base_path"])
    update_tracking(meta, pack)
    print(json.dumps({"submit_id": meta["submit_id"], "base": str(meta["base_path"]), "packaging": str(pack)}, ensure_ascii=False))
