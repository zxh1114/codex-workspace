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
    "asset_id": "E1-S002-R09-V01",
    "base_filename": "E1_S002_R09_片名落地局部特写_即梦.png",
    "pack_filename": "E1_S002_R09_片名落地局部特写_成片参考.png",
    "prompt_positive": (
        "真实电影海报级港口场景，现代化集装箱码头清晨金色光线，采用低机位仰拍和广角透视，"
        "主体不是整幅地标，而是一个局部特写可读的标题结构，标题必须真实落在集装箱堆场上，不可悬空。"
        "标题底座由几组集装箱平台、钢梁支架、货柜门框、脚手架和少量吊机结构支撑，明显有接地关系和阴影关系。"
        "从镜头里能看清楚这些构件属于现场真实港口设施，而不是随意堆叠的装饰件。"
        "标题不是密密麻麻堆满整幅画面，而是保持结构清晰、留白明确、局部可拆解；"
        "看得出每一笔由哪些物品构成，但每一笔只用少量元素完成，避免拥挤和失真。"
        "标题主要由集装箱、脚手架、吊机钢梁、货柜门框、港口桥架、车辆轨迹共同构成，"
        "但每个字内部不要堆太多物品，一个笔画可用一到两个集装箱或一个支架结构来完成，"
        "让构成逻辑一眼能看出来，局部特写时可以拆解出每个构件是什么。"
        "片名准确写成两行中文：第一行‘筑牢合规防线’，第二行‘护航安全出口’。"
        "文字长度要通过高大构图消化，允许分两行并显得更宏伟，但每个字都必须清晰可读，"
        "而且要像巨型地标建筑的结构部件，不是一般大小的排版文字。"
        "主标题要有地标感、纪实未来感和一点点科幻实体感，像真实港口上的大型纪念性建筑，"
        "但仍然扎根真实港口地面，带明显投影、钢结构、焊接支撑和层层框架。"
        "画面要体现大小物体结合：远处港口、货轮、吊机、车辆、工人都很小，强调标题是主角。"
        "标题区域要更像现场搭建的巨型结构，而不是海报排版，笔画要清晰可读，整体构图要像电影开场大片镜头。"
        "色彩自然高级，暖金晨光、中性灰、钢铁银、集装箱原色为主，少量蓝色数据流只作点缀。"
        "横屏16:9，4K，真实质感，沉浸感强，构图完整，留出适量安全边缘。"
    ),
    "prompt_negative": (
        "不要正面怼脸，不要普通大字排版，不要把标题做成平面字幕，不要错别字，不要多余英文，不要乱码，"
        "不要廉价科幻蓝，不要过度发光，不要卡通，不要抽象乱堆，不要背景穿帮，不要仓库内部视角，不要空旷大白底，"
        "不要把标题做得像普通横幅，不要让文字平铺铺满画面，不要让元素密密麻麻堆满笔画，不要把港口做得比标题大，不要让标题像小模型，"
        "不要悬空，不要没有落地点，不要让标题与集装箱堆场脱离，不要把底座省略掉，"
        "不要标题看起来像普通金属字牌，不要让文字模糊到看不出是集装箱或脚手架构成，不要人物正脸，不要品牌logo。"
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
    d = ImageDraw.Draw(overlay)
    d.rounded_rectangle((92, 78, 470, 126), radius=10, fill=(22, 24, 24, 118), outline=(220, 176, 92, 82), width=1)
    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)
    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    draw.text((116, 90), "镜头2 · 片名微缩实体建筑测试", font=f24, fill=(238, 232, 218, 238))
    composite.convert("RGB").save(out, quality=96)
    return out


def update_tracking(meta: dict, pack_path: Path) -> None:
    records = json.loads(TRACK.read_text(encoding="utf-8-sig")) if TRACK.exists() else []
    now = datetime.now().isoformat(timespec="seconds")
    base_path = meta["base_path"]
    record = {
        "asset_id": TASK["asset_id"],
        "episode": "E1",
        "shot_range": "S002",
        "scene_function": "片头主视觉：片名融入港口实景，微缩实体建筑感",
        "asset_type": "packaging_ref",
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
        "reference_assets": ["01_资料收集/参考提示词"],
        "expected_filename": TASK["base_filename"],
        "output_path": str(base_path.relative_to(ROOT)).replace("\\", "/"),
        "absolute_path": str(base_path),
        "packaging_output_path": str(pack_path.relative_to(ROOT)).replace("\\", "/"),
        "packaging_absolute_path": str(pack_path),
        "download_status": "downloaded",
        "download_verified": base_path.exists(),
        "file_size_bytes": base_path.stat().st_size if base_path.exists() else None,
        "visual_review": "用户要求加强微缩摄影感，强调大小物体结合，标题要像实体建筑而不是普通文字。",
        "user_feedback": "标题文字偏长时要通过构图和微缩场景消化，不要把字做成一般大小的段落。",
        "next_action": "检查标题可读性、实体建筑感和集装箱/脚手架/工人尺度关系。",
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
