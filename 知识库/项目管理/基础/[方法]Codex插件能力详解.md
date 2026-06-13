---
name: Codex插件能力详解
type: skill
description: Codex桌面应用四个插件的初始化、API、可用状态、使用场景
when_to_use: 需要使用浏览器/Chrome/桌面控制/LaTeX时
prerequisites: [Codex桌面应用已安装]
---

# Codex 插件能力详解

> 更新时间：2026-06-10
> 测试环境：Windows 11, Codex 26.602

---

## 一、插件总览

| 插件 | 状态 | 初始化方式 | 核心能力 |
|------|------|-----------|---------|
| Browser | ✅ 可用 | node_repl + browser-client.mjs | 控制内置浏览器 |
| Chrome | ⚠️ 需配置 | node_repl + browser-client.mjs | 控制用户Chrome浏览器 |
| Computer Use | ✅ 可用 | node_repl + computer-use-client.mjs | 控制Windows桌面应用 |
| LaTeX | ✅ 部分可用 | python脚本 | 编译LaTeX文档 |

---

## 二、Browser 插件

### 初始化
```js
const { setupBrowserRuntime } = await import("C:/Users/Administrator/.codex/plugins/cache/openai-bundled/browser/26.602.71036/scripts/browser-client.mjs");
await setupBrowserRuntime({ globals: globalThis });
const browser = await agent.browsers.get("iab");
```

### 可用 API（tab.playwright）

| 方法 | 说明 |
|------|------|
| goBack / goForward | 前进后退 |
| evaluate | 在页面执行JS |
| locator / getByRole / getByText / getByLabel | 元素定位 |
| waitForURL / waitForLoadState / waitForTimeout | 等待 |
| domSnapshot | 获取DOM快照 |
| elementInfo / elementScreenshot | 元素信息和截图 |

### ⚠️ 限制
- **Browser Use URL Policy** 阻止访问外部网站（如 bing.com, google.com）
- **只能访问**：localhost, 127.0.0.1, ::1, file://
- 访问被阻止的URL会报错："Browser Use cannot visit the requested page because its URL is blocked"
- **不能用于上网搜索**

### 适用场景
- 测试本地开发的网页
- 读取本地HTML文件
- 查看localhost上的应用

---

## 三、Chrome 插件

### 初始化
```js
const { setupBrowserRuntime } = await import("C:/Users/Administrator/.codex/plugins/cache/openai-bundled/chrome/26.602.40724/scripts/browser-client.mjs");
await setupBrowserRuntime({ globals: globalThis });
const browser = await agent.browsers.get("extension");
```

### ⚠️ 当前状态：不可用
- 需要安装 **Codex Chrome Extension**
- 当前可用浏览器列表中只有 `iab`（内置浏览器），没有 `extension`
- 安装Chrome扩展后，可以通过用户Chrome的登录状态、Cookie等访问需要认证的网站

### 适用场景
- 需要用户Chrome登录状态的操作
- 访问需要认证的网站
- 操作用户Chrome标签页

---

## 四、Computer Use 插件

### 初始化
```js
const { setupComputerUseRuntime } = await import("C:/Users/Administrator/.codex/plugins/cache/openai-bundled/computer-use/26.602.71036/scripts/computer-use-client.mjs");
await setupComputerUseRuntime({ globals: globalThis });
```

### 可用 API（sky 对象）

| 方法 | 说明 | 参数格式 |
|------|------|---------|
| list_apps | 列出所有应用 | 无参数 |
| list_windows | 列出所有窗口 | 无参数 |
| activate_window | 激活窗口 | `{window: {app, id}}` |
| get_window_state | 获取窗口状态 | `{window: {app, id}}` |
| click | 点击 | `{window: {app, id}, x, y, button?}` |
| scroll | 滚动 | `{window: {app, id}, x, y, scrollX, scrollY}` |
| drag | 拖拽 | `{window: {app, id}, path: [{x,y}]}` |
| press_key | 按键 | `{window: {app, id}, keys: ["Ctrl","C"]}` |
| type_text | 输入文字 | `{window: {app, id}, text}` |
| launch_app | 启动应用 | `{app}` |
| set_value | 设置值 | `{window: {app, id}, ...}` |
| perform_secondary_action | 右键等 | `{window: {app, id}, ...}` |

### ⚠️ 关键注意事项
- **参数格式**：所有需要窗口参数的方法，必须用 `{window: {app, id}}` 格式
- **不要用** `{app, id}` 直接传，会报错 "window.app must be a non-empty string"
- **用户可按 Escape 中断** Computer Use 操作
- list_apps / list_windows 返回的对象可以直接用作 window 参数

### 适用场景
- 控制Windows桌面应用（微信、VS Code、浏览器等）
- 自动化桌面操作
- 截图、点击、输入

---

## 五、LaTeX 插件

### 当前状态
- ✅ Tectonic 0.16.9 已安装（简单项目可用）
- ❌ TeX Live 未安装（复杂项目需要）
- 编译命令：`python scripts/compile_latex.py /path/to/main.tex`
- 检测命令：`python scripts/detect_tectonic.py`

### 适用场景
- 编译简单LaTeX文档
- 需要完整TeX Live时需先安装

---

## 六、上网能力现状

| 方式 | 状态 | 说明 |
|------|------|------|
| web_search | ❌ 不可用 | 工具调用失败 |
| Browser插件访问外部 | ❌ 被阻止 | URL Policy限制 |
| Chrome插件 | ⚠️ 需配置 | 需安装Chrome扩展 |
| PowerShell curl | ❌ 网络受限 | sandbox限制 |
| Computer Use控制Edge | ✅ 可行 | 通过sky操控Edge浏览器 |

### 最佳上网方案：Computer Use + Edge
1. 用 `sky.activate_window({window: edge窗口})` 激活Edge
2. 用 `sky.click` / `sky.type_text` 在Edge中输入搜索
3. 用 `sky.get_window_state` 读取页面内容

这是目前唯一可行的上网搜索方案！

---

## 七、子代理能力（multi_agent_v1）

| 方法 | 状态 | 说明 |
|------|------|------|
| spawn_agent | ✅ 可用 | 创建子代理 |
| send_input | ✅ 可用 | 发送消息给子代理 |
| wait_agent | ✅ 可用 | 等待子代理完成 |
| close_agent | ✅ 可用 | 关闭子代理 |
| resume_agent | ✅ 可用 | 恢复已关闭的子代理 |

### 对话间通讯方案
- **方案A**：子代理（spawn_agent + send_input）— 适合任务分发
- **方案B**：Computer Use 控制 Codex 窗口 — 适合操控其他对话
- **方案C**：文件系统中转 — 适合异步通讯
