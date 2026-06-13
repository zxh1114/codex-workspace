import json
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"D:\codex工作区\项目\出口管制宣教视频")
STYLE_DIR = ROOT / "03_视觉设计" / "风格参考图"
PACK_DIR = ROOT / "03_视觉设计" / "包装效果图"
TRACK = STYLE_DIR / "即梦风格参考图_追踪台账_v3.json"
FONT_DIR = ROOT / "03_视觉设计" / "hyperframes包装样张" / "assets" / "fonts"
FONT_REGULAR = FONT_DIR / "NotoSansSC-Regular.otf"
FONT_BOLD = FONT_DIR / "NotoSansSC-Bold.otf"

BASE = STYLE_DIR / "E1_S030_R06_版式融合完整集装箱_即梦.png"
OUT = PACK_DIR / "E1_S030_R06_管制物项_真实字幕成片参考.png"


def main():
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.open(BASE).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Use only soft readability support; the base image already reserves text zones.
    for y in range(695, 1080):
        alpha = int(118 * ((y - 695) / 385))
        d.line([(0, y), (1920, y)], fill=(8, 11, 12, alpha))
    d.rounded_rectangle((92, 78, 438, 126), radius=10, fill=(22, 24, 24, 112), outline=(220, 176, 92, 78), width=1)
    d.rectangle((150, 792, 800, 796), fill=(219, 177, 96, 170))
    d.rounded_rectangle((1366, 724, 1810, 922), radius=16, fill=(12, 15, 16, 106), outline=(220, 226, 220, 45), width=1)

    composite = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(composite)

    f24 = ImageFont.truetype(str(FONT_REGULAR), 24)
    f28 = ImageFont.truetype(str(FONT_REGULAR), 28)
    f32 = ImageFont.truetype(str(FONT_REGULAR), 32)
    f40 = ImageFont.truetype(str(FONT_BOLD), 40)
    f64 = ImageFont.truetype(str(FONT_BOLD), 64)

    draw.text((116, 90), "第五部分 · 管什么", font=f24, fill=(238, 232, 218, 238))

    draw.text((150, 712), "出口管制的对象，", font=f40, fill=(245, 244, 236, 250))
    draw.text((150, 808), "统称为“管制物项”。", font=f64, fill=(255, 252, 242, 255))
    draw.text((150, 894), "包括货物、技术、服务，以及相关技术资料等数据。", font=f32, fill=(226, 233, 230, 245))
    draw.text((150, 974), "两用物项  /  军品  /  核  /  其他相关物项", font=f28, fill=(235, 190, 101, 245))

    draw.text((1400, 764), "本镜信息", font=f24, fill=(180, 198, 198, 220))
    draw.text((1400, 806), "管制物项", font=f40, fill=(250, 246, 235, 248))
    draw.text((1400, 860), "从集装箱透视切入", font=f28, fill=(224, 231, 226, 236))

    composite.convert("RGB").save(OUT, quality=96)
    update_tracking()
    print(OUT)


def update_tracking():
    now = datetime.now().isoformat(timespec="seconds")
    records = json.loads(TRACK.read_text(encoding="utf-8-sig"))
    base = next((r for r in records if r.get("asset_id") == "E1-S030-R06-V01"), {})
    record = dict(base)
    record.update(
        {
            "asset_id": "E1-S030-R06-V02",
            "version": "v2",
            "status": "downloaded",
            "decision": "待评审",
            "asset_type": "packaging_ref",
            "source_tool": "dreamina_cli+local_pil",
            "submit_id": base.get("submit_id", "56a8db85-9501-48ee-abc3-51a167e4521e"),
            "expected_filename": OUT.name,
            "packaging_output_path": str(OUT.relative_to(ROOT)).replace("\\", "/"),
            "packaging_absolute_path": str(OUT),
            "download_status": "downloaded",
            "download_verified": OUT.exists(),
            "file_size_bytes": OUT.stat().st_size if OUT.exists() else None,
            "visual_review": "将试样文案替换为镜头29-30真实内容：第五部分 管什么、管制物项、出口管制对象说明。",
            "user_feedback": "用户要求字幕使用片子真实段落内容，而不是试样说明。",
            "next_action": "提交用户审查，确认真实字幕内容和版式融合是否可用。",
            "updated_at": now,
            "created_at": now,
        }
    )
    records = [r for r in records if r.get("asset_id") != "E1-S030-R06-V02"]
    records.append(record)
    TRACK.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
