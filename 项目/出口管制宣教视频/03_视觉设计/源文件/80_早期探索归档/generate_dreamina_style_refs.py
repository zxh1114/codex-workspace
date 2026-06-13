import json
import subprocess
import urllib.request
from pathlib import Path
from datetime import datetime
import time


ROOT = Path(__file__).resolve().parents[2]
DREAMINA = Path.home() / ".dreamina_cli" / "dreamina" / "dreamina.exe"
OUT_DIR = ROOT / "03_视觉设计" / "风格参考图"
OUT_DIR.mkdir(parents=True, exist_ok=True)
TRACK_FILE = OUT_DIR / "即梦风格参考图_追踪台账.json"


TASKS = [
    {
        "name": "E1_S1_01_港口电影写实_即梦.png",
        "prompt": "现代集装箱港口航拍，大型货轮停靠码头，吊机和集装箱排列有序，远处海面开阔，晨光金色洒在金属和海面上，空气透视明显，真实摄影质感，电影级光影，宽阔构图，画面下方和右侧留出干净空间用于后期标题包装，不出现真实品牌，不出现可读文字，不露正脸，16:9横屏，电影级画质，超高清，政府宣教片视觉风格",
    },
    {
        "name": "E1_S5_01_纸面法典_即梦.png",
        "prompt": "纸面法典风格，广阔的法律文书纸面像海洋一样铺展开，纸张纹理细腻，一艘抽象小货船行驶在纸面上，远处两本厚重庄严的法典立起，金色装饰，米白纸张，深棕阴影，庄重电影光影，画面有层次和纵深，预留后期文字区域，不生成可读中文书名，不生成具体法律条文，不出现真实品牌，16:9横屏，电影级画质，超高清，政府宣教片视觉风格",
    },
    {
        "name": "E1_S4_01_数据全息地球_即梦.png",
        "prompt": "数据全息风格，深蓝色数字地球悬浮在画面中央，蓝光贸易航线连接多个国际节点，粒子数据流环绕，半透明全息界面背景，科技感但克制，不要过度复杂，画面中央主体清晰，周围留出干净区域用于后期文字和图标，不生成可读中文文字，不出现真实地图标注，不出现品牌水印，16:9横屏，电影级画质，超高清，政府宣教片视觉风格",
    },
    {
        "name": "E1_S6_01_货物检测HUD_即梦.png",
        "prompt": "写实货物检测场景叠加HUD风格，集装箱扫描通道，半透明蓝光信息面板，扫描线、数据框、雷达元素和安全盾牌图形，背景略微虚化，专业监管科技感，整体克制干净，画面不拥挤，预留后期文字区域，不生成可读中文文字，不出现真实品牌，不露正脸，16:9横屏，电影级画质，超高清，政府宣教片视觉风格",
    },
    {
        "name": "E1_S2_01_工厂写实油画_即梦.png",
        "prompt": "写实油画风格，现代工业车间，金属设备和生产线整齐排列，窗外光线斜射进入，空间真实，有轻微油画笔触，厚重而典雅的暖色调，工业秩序感，画面右侧留出信息面板空间，适合叠加图标和分类文字，不出现真实品牌，不出现可读文字，不露正脸，16:9横屏，电影级画质，超高清，政府宣教片视觉风格",
    },
]


def run_task(task):
    out = OUT_DIR / task["name"]
    if out.exists() and out.stat().st_size > 0:
        return {
            "name": task["name"],
            "submit_id": "",
            "status": "exists_skipped",
            "path": str(out),
            "model_version": "5.0",
            "resolution_type": "4k",
            "updated_at": datetime.now().isoformat(timespec="seconds"),
        }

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
    image_url = data["result_json"]["images"][0]["image_url"]
    last_error = None
    for _ in range(3):
        try:
            urllib.request.urlretrieve(image_url, out)
            last_error = None
            break
        except Exception as exc:
            last_error = repr(exc)
            time.sleep(3)
    if last_error:
        raise RuntimeError(f"download failed after retries: {last_error}")
    return {
        "name": task["name"],
        "submit_id": data["submit_id"],
        "status": data["gen_status"],
        "path": str(out),
        "model_version": "5.0",
        "resolution_type": "4k",
        "width": data["result_json"]["images"][0].get("width"),
        "height": data["result_json"]["images"][0].get("height"),
        "credit_count": data.get("commerce_info", {}).get("credit_count"),
        "updated_at": datetime.now().isoformat(timespec="seconds"),
    }


if __name__ == "__main__":
    records = []
    for task in TASKS:
        try:
            record = run_task(task)
        except Exception as exc:
            record = {
                "name": task["name"],
                "status": "error",
                "error": repr(exc),
                "model_version": "5.0",
                "resolution_type": "4k",
                "updated_at": datetime.now().isoformat(timespec="seconds"),
            }
        records.append(record)
        TRACK_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(record, ensure_ascii=False))

    print(str(TRACK_FILE))
