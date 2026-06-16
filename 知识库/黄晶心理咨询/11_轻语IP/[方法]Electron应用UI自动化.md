# Electron应用UI自动化方法论

> 为什么Electron应用不能用传统的pywinauto DOM操作？如何用截图OCR+坐标点击实现自动化？

---

## 一、Electron应用的特殊性

### 什么是Electron应用？

Electron = Chromium浏览器内核 + Node.js + 本地API封装

典型应用：
- 轻语IP智能体
- VS Code
- Discord
- Slack
- Notion桌面版

### 为什么pywinauto无法操作？

```
传统桌面应用（Win32/WPF/WinForms）:
  pywinauto → Windows UI Automation API → DOM树 → 控件

Electron应用:
  pywinauto → Windows UI Automation API → ❌ 只能看到窗口外壳
                                        → 看不到内部DOM（Chromium自己渲染）
```

**结果：**
- `print_control_identifiers()` 只能看到窗口本身
- 找不到按钮、输入框等内部控件
- `child_window()` 查找失败

---

## 二、解决方案：截图OCR+坐标点击

### 核心思路

```
1. 截图 → 获取窗口画面
2. OCR → 识别文字位置
3. 坐标转换 → 相对窗口坐标
4. 点击 → pyautogui模拟鼠标
```

### 技术栈

| 组件 | 工具 | 说明 |
|------|------|------|
| 截图 | PIL.ImageGrab | 截取指定窗口区域 |
| OCR | RapidOCR | 轻量级ONNX OCR，速度快 |
| 点击 | pyautogui | 前台鼠标模拟 |
| 窗口管理 | pywinauto + ctypes | 连接窗口、标准化大小 |

---

## 三、窗口标准化（关键！）

### 为什么必须标准化？

OCR返回的是屏幕绝对坐标，我们需要的是相对窗口坐标。

```
屏幕坐标 = 窗口左上角 + 相对窗口坐标

如果窗口大小改变：
- 相对坐标对应的UI元素位置会变
- 所有预设坐标失效
```

### 标准化方法

```python
import ctypes

def normalize_window(window, width=1441, height=2306, x=0, y=37):
    hwnd = window.handle
    
    # 1. 恢复窗口（如果最小化）
    ctypes.windll.user32.ShowWindow(hwnd, 9)  # SW_RESTORE
    
    # 2. 移动并调整大小
    ctypes.windll.user32.MoveWindow(hwnd, x, y, width, height, True)
    
    # 3. 激活窗口
    window.set_focus()
```

### 标准化参数选择

- **宽度**：足够显示所有UI元素（轻语IP需要1441）
- **高度**：足够显示完整工作流（轻语IP需要2306）
- **X/Y**：固定位置，方便调试（建议X=0, Y=37避开任务栏）

---

## 四、OCR定位流程

### 1. 截图

```python
from PIL import ImageGrab

def screenshot(window):
    rect = window.rectangle()
    img = ImageGrab.grab(bbox=(rect.left, rect.top, rect.right, rect.bottom))
    return img
```

### 2. OCR识别

```python
from rapidocr_onnxruntime import RapidOCR

ocr = RapidOCR()
result, elapse = ocr(image_path)

# result格式解析
for item in result:
    box = item[0]      # 四角坐标 [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
    text = item[1]     # 识别文字
    score = float(item[2])  # 置信度
```

### 3. 计算中心点

```python
def get_center(box):
    cx = sum(p[0] for p in box) / 4
    cy = sum(p[1] for p in box) / 4
    return (cx, cy)
```

### 4. 转换为相对坐标

```python
def to_relative(screen_x, screen_y, window_offset):
    rel_x = screen_x - window_offset[0]
    rel_y = screen_y - window_offset[1]
    return (rel_x, rel_y)
```

---

## 五、点击操作

### 前台模式（推荐）

```python
import pyautogui

def click_foreground(rel_x, rel_y, window_offset):
    screen_x = window_offset[0] + rel_x
    screen_y = window_offset[1] + rel_y
    pyautogui.click(screen_x, screen_y, duration=0)
```

**特点：**
- ✅ 兼容性最好，所有应用都响应
- ❌ 会移动物理鼠标，操作期间不能使用电脑

### 后台模式（不推荐用于Electron）

```python
import ctypes

def click_background(hwnd, x, y):
    user32 = ctypes.windll.user32
    lparam = (y << 16) | (x & 0xFFFF)
    user32.PostMessageW(hwnd, 0x0201, 0, lparam)  # WM_LBUTTONDOWN
    user32.PostMessageW(hwnd, 0x0202, 0, lparam)  # WM_LBUTTONUP
```

**为什么Electron不响应？**
- Chromium有自己的事件循环
- 不处理Windows消息队列的鼠标事件
- 只响应真实的硬件输入（或模拟硬件输入的pyautogui）

---

## 六、文字输入

### 方法1：剪贴板粘贴（推荐）

```python
import pyperclip
import pyautogui

def paste_text(text):
    pyperclip.copy(text)
    time.sleep(0.2)
    pyautogui.hotkey('ctrl', 'v')
```

### 方法2：逐字符输入

```python
def type_text(text):
    pyautogui.typewrite(text, interval=0.02)
```

**注意：** 中文输入需要输入法支持，粘贴更可靠。

---

## 七、等待策略

### 固定等待（简单但不精确）

```python
time.sleep(5)  # 等待5秒
```

### OCR检测等待（推荐）

```python
def wait_for_text(target_text, timeout=120, interval=3):
    start = time.time()
    while time.time() - start < timeout:
        pos = find_text(target_text)
        if pos:
            return pos
        time.sleep(interval)
    return None
```

---

## 八、错误处理

### 常见错误

| 错误 | 原因 | 解决 |
|------|------|------|
| 找不到窗口 | 应用未启动 | 先启动应用 |
| OCR识别失败 | 截图模糊/文字被遮挡 | 调整窗口大小/等待加载 |
| 点击无反应 | 坐标错误/元素未加载 | 重新OCR定位/增加等待 |
| PostMessage无效 | Electron不响应 | 改用pyautogui前台点击 |

### 重试机制

```python
def click_with_retry(element_name, max_retries=3):
    for i in range(max_retries):
        try:
            ui._click(element_name)
            time.sleep(1)
            # 验证是否生效（通过OCR检测变化）
            if verify_click():
                return True
        except:
            continue
    return False
```

---

## 九、调试技巧

### 1. 保存截图

```python
img = screenshot(window)
img.save('debug_screenshot.png')
```

### 2. 打印OCR结果

```python
result = ocr_screen()
for item in result:
    print(f'[{item[1]}] at ({get_center(item[0])}) score={item[2]}')
```

### 3. 可视化点击位置

```python
from PIL import ImageDraw
img = screenshot(window)
draw = ImageDraw.Draw(img)
draw.ellipse([x-5, y-5, x+5, y+5], fill='red')
img.save('click_position.png')
```

---

## 十、与其他方案的对比

| 方案 | 适用场景 | 优点 | 缺点 |
|------|---------|------|------|
| pywinauto DOM | Win32/WPF应用 | 稳定、后台运行 | 不支持Electron |
| 截图OCR+坐标 | Electron/Web应用 | 通用性强 | 需前台、坐标依赖窗口大小 |
| Selenium/Playwright | Web应用 | 可访问DOM | 不支持桌面应用 |
| Accessibility API | 支持无障碍的应用 | 可获取控件树 | Electron支持有限 |

---

## 十一、最佳实践

1. **每次操作前标准化窗口**——确保坐标有效
2. **用OCR检测而非固定等待**——更精确、更快
3. **保存每次截图用于调试**——出问题可回溯
4. **前台模式优先**——兼容性最好
5. **关键操作后验证**——通过OCR确认状态变化
6. **记录所有坐标**——维护一个ELEMENTS字典
7. **异常时重新OCR定位**——不要硬编码坐标

---

*最后更新：2026-06-07*
