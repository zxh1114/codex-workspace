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
    "asset_id": "E1-S030-R05-V01",
    "base_filename": "E1_S030_R05_真实码头完整集装箱_即梦.png",
    "pack_filename": "E1_S030_R05_真实码头完整集装箱_画册成片参考.png",
    "prompt_positive": (
        "高端画册杂志风格的真实港口码头堆场影像，纪录片摄影质感。"
        "画面主体是一个完整的标准海运集装箱，三分之四侧视角，不要正面怼脸，集装箱外观完整、真实、可信，"
        "它位于真实码头堆场的车道或装卸区，背景有多排整齐堆放的集装箱、港口吊机、地面标线、远处牵引车或拖车，"
        "空间关系符合真实港口：集装箱成排堆放，有纵深，有秩序，不像孤零零一个箱子，也不要像仓库内部。"
        "通过一层克制的扫描光幕或局部X光透视窗口，在集装箱侧面隐约显示内部抽象待审查货物模块，"
        "但不要把箱体剖开成仓库，不要破坏完整集装箱外观。内部货物只表现为有序的托盘、密封箱、金属模块、半透明保护箱轮廓，"
        "摆放符合物流装载逻辑。整体色彩自然高级：天空灰蓝、集装箱中性灰/深蓝/少量红橙点缀、金属银、混凝土地面，"
        "少量暖色阳光或边缘光，冷色不过度，不要全蓝，不要廉价科技感。"
        "构图像杂志跨页主视觉，画面左下或右侧留出稳定干净的暗部/天空/地面负空间，方便后期字幕和信息标题。"
        "真实摄影，电影感，空间纵深，细节清晰，稳重、高级、可信，16:9横屏，4K。"
    ),
    "prompt_negative": (
        "不要仓库内部，不要打开成货架仓库，不要正面怼脸，不要孤零零一个集装箱，不要不真实堆放，"
        "不要杂乱货物，不要武器或敏感设备，不要可读文字，不要品牌logo，不要人物正脸，"
        "不要过度霓虹蓝，不要密集HUD，不要夸张科幻UI，不要低质感，不要卡通。"
    ),
}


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


def parse_json(stdout: str) -> dict:
    stdout = stdout.strip()
    try:
        return json.loads(stdout)
    except json.JSONDecodeError:
        start = stdout.find("{")
        end = stdout.rfind("}")
        return json.loads(stdout[start : end + 1])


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


def add_editorial_packaging(base_path: Path) -> Path:
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    out = PACK_DIR / TASK["pack_filename"]
    img = Image.open(base_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Editorial lower-third gradient. Keep image as protagonist.
    for y in range(680, 1080):
        alpha = int(195 * ((y - 680) / 400))
        d.line([(0, y), (1920, y)], fill=(10, 13, 14, alpha))

    # Magazine-style quiet information block.
    d.rounded_rectangle((92, 78, 410, 126), radius=10, fill=(18, 20, 20, 145), outline=(220, 176, 92, 95), width=1)
    d.rectangle((150, 786, 875, 790), fill=(221, 178, 96, 190))
    d.rounded_rectangle((1370, 740, 1810, 920), radius=16, fill=(12, 16, 17, 132), outline=(210, 220, 216, 55), width=1)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    f28 = ImageFont.truetype(str(FONT_REGULAR), 28)
    f32 = ImageFont.truetype(str(FONT_REGULAR), 32)
    f40 = ImageFont.truetype(str(FONT_BOLD), 40)
    f58 = ImageFont.truetype(str(FONT_BOLD), 58)

    draw.text((116, 90), "专题视觉 · 货物识别", font=f24, fill=(238, 232, 218, 238))
    draw.text((150, 706), "真实的集装箱堆场里，", font=f40, fill=(245, 244, 236, 250))
    draw.text((150, 802), "要识别的不只是货物本身。", font=f58, fill=(255, 252, 242, 255))
    draw.text((150, 882), "还要判断它可能流向哪里、被谁使用、最终用于什么。", font=f32, fill=(226, 233, 230, 245))
    draw.text((150, 966), "货物识别  /  用途判断  /  清单比对", font=f28, fill=(235, 190, 101, 245))

    draw.text((1406, 776), "画面逻辑", font=f24, fill=(180, 198, 198, 225))
    draw.text((1406, 812), "完整集装箱", font=f40, fill=(250, 246, 235, 250))
    draw.text((1406, 866), "真实堆场  ·  局部扫描", font=f28, fill=(224, 231, 226, 238))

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
        "scene_function": "真实码头堆场/完整集装箱/局部扫描透视",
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
        "visual_review": "按用户反馈重做：完整集装箱、真实码头堆场、多排堆放背景、局部扫描透视、画册/杂志式成片参考。",
        "user_feedback": "用户更喜欢完整集装箱；要求画面合理性和真实码头堆放逻辑，不要仓库穿帮；整体更像画册/杂志风格。",
        "next_action": "提交用户审查，确认是否作为S030镜头基准。",
        "created_at": now,
        "updated_at": now,
    }
    records = [r for r in records if r.get("asset_id") != TASK["asset_id"]]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    meta = run_dreamina()
    pack = add_editorial_packaging(meta["base_path"])
    update_tracking(meta, pack)
    print(json.dumps({"submit_id": meta["submit_id"], "base": str(meta["base_path"]), "packaging": str(pack)}, ensure_ascii=False))
