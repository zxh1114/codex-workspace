# 轻语IP自动化操作方法

> 通过截图OCR定位 + pyautogui模拟操作，实现轻语IP桌面应用的全流程自动化。
> 核心原理：Electron应用无法用pywinauto访问DOM，只能用截图+OCR+坐标点击。

---

## 一、工具链

| 工具 | 用途 | 安装 |
|------|------|------|
| `pyautogui` | 前台鼠标键盘模拟 | `pip install pyautogui` |
| `pywinauto` | 窗口连接、标准化 | `pip install pywinauto` |
| `RapidOCR` | 截图文字识别 | `pip install rapidocr-onnxruntime` |
| `PIL/Pillow` | 截图裁剪 | `pip install Pillow` |
| `pyperclip` | 剪贴板粘贴 | `pip install pyperclip` |

---

## 二、核心流程

```
连接窗口 → 标准化窗口 → 切换旧工作流 → 输入文案 → 改写文案
→ 克隆声音 → 生成视频 → 字幕设置 → 背景音乐 → 封面设计
→ 一键生成标题/描述 → 剪辑视频 → 导出视频 → 发布
```

---

## 三、窗口标准化（关键！）

**为什么必须标准化？**
- OCR坐标是相对于窗口左上角的固定坐标
- 窗口大小改变 → 所有坐标失效
- 必须在每次操作前确保窗口大小一致

**标准化参数：**
```python
# 黄晶IP专用窗口参数
WIDTH = 1441
HEIGHT = 2306
X = 0
Y = 37  # 避开顶部任务栏
```

**标准化代码：**
```python
import ctypes
hwnd = window.handle
# SW_RESTORE = 9
ctypes.windll.user32.ShowWindow(hwnd, 9)  # 恢复窗口
ctypes.windll.user32.MoveWindow(hwnd, X, Y, WIDTH, HEIGHT, True)
```

---

## 四、旧工作流界面元素坐标

> 坐标基于1441×2306窗口，相对于窗口左上角。

### 步骤1：学习对标
| 元素 | 坐标 | 说明 |
|------|------|------|
| `original_text_area` | (200, 600) | 原文案输入区域 |
| `video_link_input` | (200, 490) | 视频链接输入框 |
| `paste_btn` | (324, 428) | 粘贴按钮 |
| `extract_btn` | (280, 483) | 提取文案按钮 |

### 步骤2：改写文案
| 元素 | 坐标 | 说明 |
|------|------|------|
| `rewrite_btn` | (200, 1362) | 改写文案按钮 |
| `rewritten_area` | (200, 1552) | 改写内容区域 |

### 步骤3：声音生成
| 元素 | 坐标 | 说明 |
|------|------|------|
| `voice_select` | (458, 385) | 声音选择下拉框 |
| `clone_voice_btn` | (546, 492) | 克隆声音按钮 |

### 步骤4：视频生成
| 元素 | 坐标 | 说明 |
|------|------|------|
| `avatar_select` | (466, 1070) | 形象选择下拉框 |
| `generate_video_btn` | (548, 1329) | 生成视频按钮 |

### 步骤5：一键成片
| 元素 | 坐标 | 说明 |
|------|------|------|
| `subtitle_setting` | (966, 566) | A字幕设置按钮 |
| `bgm` | (786, 830) | 背景音乐区域 |
| `clip_video` | (930, 1343) | 剪辑视频按钮 |

### 步骤6：标题封面
| 元素 | 坐标 | 说明 |
|------|------|------|
| `title_input` | (814, 1610) | 标题输入框 |
| `desc_input` | (817, 1723) | 描述输入框 |
| `tag_input` | (906, 1894) | 话题标签输入 |
| `open_cover` | (979, 2066) | 打开封面按钮 |
| `export_cover` | (999, 2114) | 导出封面按钮 |

### 步骤7：视频发布
| 元素 | 坐标 | 说明 |
|------|------|------|
| `account_select` | (1147, 1706) | 选择账号 |
| `publish_btn` | (1244, 1868) | 立即发布按钮 |

---

## 五、OCR定位方法

**截图方式：**
```python
from PIL import ImageGrab
img = ImageGrab.grab(bbox=(rect.left, rect.top, rect.right, rect.bottom))
```

**OCR识别：**
```python
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR()
result, elapse = ocr(image_path)
# result格式: [ [box, text, score], ... ]
# box: 四个角坐标 [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
```

**查找文字位置：**
```python
def find_text(target_text):
    ocr_result = ocr_screen()
    for item in ocr_result:
        text = item[1]
        score = float(item[2])
        if score > 0.5 and target_text in text:
            box = item[0]
            cx = sum(p[0] for p in box) / 4  # 中心X
            cy = sum(p[1] for p in box) / 4  # 中心Y
            return (cx - window_offset[0], cy - window_offset[1])
    return None
```

---

## 六、点击操作

**前台模式（推荐）：**
```python
import pyautogui
screen_x = window_offset[0] + rel_x
screen_y = window_offset[1] + rel_y
pyautogui.click(screen_x, screen_y, duration=0)  # 瞬间移动
```

**后台模式（不推荐，Electron不响应）：**
```python
# PostMessage对Electron应用基本无效
# Chromium有自己的事件循环，不处理Windows消息
lparam = (y << 16) | (x & 0xFFFF)
user32.PostMessageW(hwnd, 0x0201, 0, lparam)  # WM_LBUTTONDOWN
user32.PostMessageW(hwnd, 0x0202, 0, lparam)  # WM_LBUTTONUP
```

---

## 七、完整流水线代码示例

```python
from qingyu_ui import QingyuUIController

ui = QingyuUIController(bg_mode=False)  # 前台模式
ui.connect()
ui.normalize_window()  # 标准化窗口

# 切换旧工作流
ui.ensure_old_workflow()

# 输入文案
ui.input_text_content("口播文案内容...")

# 改写文案（可选）
ui.rewrite_content()

# 选择声音 + 克隆
ui.select_voice("黄晶声音1")
ui.clone_voice()

# 选择形象 + 生成视频
ui.select_avatar("图书馆2")
ui.generate_video()

# 字幕设置（点击后ESC关闭弹窗）
ui._click('subtitle_setting')
time.sleep(0.5)
pyautogui.press('esc')

# 输入标题描述
ui.input_title_and_desc("标题", "描述", ["#标签"])

# 剪辑视频
ui._click('clip_video')

# 导出视频（需要找到导出按钮位置）
# ...

# 发布（不推荐用软件内部发布，改为导出后手动上传）
```

---

## 八、关键注意事项

### 1. 必须用前台模式
- Electron应用不响应PostMessage后台点击
- pyautogui会移动物理鼠标，操作期间不要使用电脑
- 如果需要后台运行，考虑用虚拟桌面或远程桌面

### 2. 窗口标准化是前提
- 每次操作前检查窗口大小
- 坐标基于1441×2306，改变后全部失效

### 3. ESC键关闭弹窗
- 字幕设置弹窗：点击按钮 → 等待 → 按ESC
- 其他弹窗同理，优先尝试ESC

### 4. 等待时间要足够
- 克隆声音：等待5-180秒
- 生成视频：等待5-300秒
- 用OCR检测"完成"文字，不要硬等固定时间

### 5. 发布不用软件内部功能
- 导出视频和封面后，模拟人工到抖音/小红书后台上传
- 避免平台识别风控

---

## 九、工具文件位置

```
E:\workbuddy工作文件\黄晶心理咨询\tools\
├── qingyu_ui.py              ← ★ 核心控制器类
├── qingyu_ip_db.py           ← 数据库操作方案
├── qingyu_ip_control.py      ← 早期测试脚本
├── step1_input_text.py       ← 步骤1：输入文案
├── step2_rewrite.py          ← 步骤2：改写文案
└── full_pipeline_continue.py ← 完整流水线示例
```

---

## 十、与蝉镜方案的对比

| 维度 | 蝉镜API | 轻语IP桌面 |
|------|---------|-----------|
| 接入方式 | HTTP API调用 | UI自动化 |
| 稳定性 | 高（API稳定） | 中（UI可能变） |
| 功能完整度 | 只有TTS+口播 | 全流程（字幕+BGM+封面） |
| 后台运行 | 支持 | 不支持（需前台） |
| 维护成本 | 低 | 高（UI变化需更新坐标） |
| 当前状态 | 保留备用 | **主力使用** |

---

*最后更新：2026-06-07*
