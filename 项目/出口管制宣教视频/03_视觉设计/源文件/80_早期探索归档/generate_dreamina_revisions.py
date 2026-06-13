import json
import subprocess
import time
import urllib.request
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DREAMINA = Path.home() / ".dreamina_cli" / "dreamina" / "dreamina.exe"
OUT_DIR = ROOT / "03_视觉设计" / "风格参考图"
TRACK = OUT_DIR / "即梦风格参考图_追踪台账_v2.json"
OUT_DIR.mkdir(parents=True, exist_ok=True)


TASKS = [
    {
        "name": "E1_S2_02_现代化工厂写实油画_即梦.png",
        "prompt": (
            "现代化高端智能制造工厂内部，明亮洁净，自动化生产线，机械臂，精密设备，"
            "玻璃隔断与金属结构，地面干净有反光，空间纵深强，构图像高品质游戏概念场景，"
            "轻微写实油画质感但不要老旧，不要脏乱，不要复古车间，不要烟尘，不出现真实品牌，"
            "不出现可读文字，不露正脸，右侧或上方保留后期信息面板空间，16:9横屏，4K，电影级光影，精致高级"
        ),
    },
    {
        "name": "E1_S1X_02_集装箱剖面抽象货物_即梦.png",
        "prompt": (
            "现代港口集装箱近景，集装箱一侧箱壁被隐藏或剖开，可以看到内部整齐摆放的抽象货物模块，"
            "货物不要具体成武器或敏感设备，只用简洁几何箱体、密封箱、金属模块、半透明保护箱表达“待审查货物”，"
            "整体是电影写实风格，带一点高级游戏场景构图感，蓝色冷光和少量金色边缘光，"
            "画面干净克制，内部货物有神秘感但不夸张，不要蓝图线稿，不要生成文字，不要品牌，不露人脸，"
            "预留右侧或上方后期文字区域，16:9横屏，4K，电影级画质"
        ),
    },
    {
        "name": "E1_S6_02_高级货物检测HUD_即梦.png",
        "prompt": (
            "高级货物检测场景，现代海关/港口检测通道，集装箱或货物模块经过扫描门，"
            "画面有精致的游戏概念艺术构图感，写实与轻微插画质感结合，冷蓝色主调，少量青色光线和金色反光，"
            "背景干净、有层次、空间纵深强，HUD信息层只表现为抽象半透明扫描光、细线框、光点和界面轮廓，"
            "不要廉价科技蓝，不要粗俗霓虹，不要密集乱码，不要生成可读文字，不要真实品牌，不露正脸，"
            "预留一侧用于后期中文信息包装，16:9横屏，4K，电影级精致光影"
        ),
    },
]


def download(url, out):
    last_error = None
    for _ in range(4):
        try:
            urllib.request.urlretrieve(url, out)
            return
        except Exception as exc:
            last_error = repr(exc)
            time.sleep(3)
    raise RuntimeError(last_error)


def run(task):
    out = OUT_DIR / task["name"]
    cmd = [
        str(DREAMINA),
        "text2image",
        f"--prompt={task['prompt']}",
        "--ratio=16:9",
        "--resolution_type=4k",
        "--model_version=5.0",
        "--poll",
        "120",
    ]
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=True)
    data = json.loads(result.stdout)
    image = data["result_json"]["images"][0]
    download(image["image_url"], out)
    return {
        "name": task["name"],
        "submit_id": data["submit_id"],
        "status": data["gen_status"],
        "path": str(out),
        "model_version": "5.0",
        "resolution_type": "4k",
        "width": image.get("width"),
        "height": image.get("height"),
        "prompt": task["prompt"],
        "updated_at": datetime.now().isoformat(timespec="seconds"),
    }


if __name__ == "__main__":
    records = []
    for task in TASKS:
        try:
            record = run(task)
        except Exception as exc:
            record = {
                "name": task["name"],
                "status": "error",
                "error": repr(exc),
                "prompt": task["prompt"],
                "updated_at": datetime.now().isoformat(timespec="seconds"),
            }
        records.append(record)
        TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(record, ensure_ascii=False))
    print(str(TRACK))
