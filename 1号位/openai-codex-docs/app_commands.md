复制页面
使用这些命令和键盘快捷键来操作 Codex 应用程序。
## 键盘快捷键
|  | 操作 | macOS 快捷键 |
| --- | --- | --- |
| **常规** |  |  |
|  | 命令菜单 | `Cmd` + `Shift` + `P` 或 `Cmd` + `K` |
|  | 设置 | `Cmd` + `,` |
|  | 打开文件夹 | `Cmd` + `O` |
|  | 向后导航 | `Cmd` + `[` |
|  | 向前导航 | `Cmd` + `]` |
|  | 增大字体大小 | `Cmd` + `+` 或 `Cmd` + `=` |
|  | 减小字体大小 | `Cmd` + `-` 或 `Cmd` + `_` |
|  | 切换侧边栏 | `Cmd` + `B` |
|  | 切换差异面板 | `Cmd` + `Option` + `B` |
|  | 切换终端 | `Cmd` + `J` |
|  | 清空终端 | `Ctrl` + `L` |
| **会话 (Thread)** |  |  |
|  | 新会话 | `Cmd` + `N` 或 `Cmd` + `Shift` + `O` |
|  | 在会话中查找 | `Cmd` + `F` |
|  | 上一个会话 | `Cmd` + `Shift` + `[` |
|  | 下一个会话 | `Cmd` + `Shift` + `]` |
|  | 听写 | `Ctrl` + `M` |
## 斜杠命令
斜杠命令允许您在不离开会话编辑器的情况下控制 Codex。可用命令因您的环境和访问权限而异。
### 使用斜杠命令
1. 在会话编辑器中，输入 `/`。
2. 从列表中选择一个命令，或继续输入以筛选（例如 `/status`）。
您也可以通过在会话编辑器中输入 `$` 来明确调用技能。请参阅 [技能](/codex/skills)。
已启用的技能也会显示在斜杠命令列表中。
### 可用斜杠命令
| 斜杠命令 | 描述 |
| --- | --- |
| `/feedback` | 打开反馈对话框以提交反馈，并可选择包含日志。 |
| `/goal` | 为 Codex 设置一个持久目标；首先使用 `/plan` 来规划目标。 |
| `/mcp` | 打开 MCP 状态以查看已连接的服务器。 |
| `/plan` | 切换计划模式以进行多步规划。 |
| `/review` | 启动代码审查模式，以审查未提交的更改或与基础分支进行比较。 |
| `/status` | 显示会话 ID、上下文使用情况和速率限制。 |
### 使用 `/goal` 设置或管理目标
在应用编辑器中使用 `/goal` 来启动目标模式。目标是一个持久的指标，Codex 将朝着该目标努力，直到任务完成、暂停或需要更多输入。要先与 Codex 定义目标，请先从 `/plan` 开始，然后使用 `/goal` 设置细化后的目标。
如果斜杠命令列表中未出现 `/goal`，请在 `config.toml` 中启用 `features.goals`
```
[features]
goals = true
```
您也可以通过 CLI 运行 `codex features enable goals`，或要求 Codex 运行该命令。
当目标处于激活状态时，应用程序会在编辑器上方显示进度。使用该进度栏中的按钮可以暂停或恢复目标、编辑目标文本，或清除目标，而无需输入其他斜杠命令。目标运行时，您可以继续发送跟进消息来引导 Codex。
有关编写有效目标的指南，请参阅 [目标模式](/codex/prompting#goal-mode)。
## 深度链接
Codex 应用程序注册了 `codex://` URL 协议，因此链接可以直接打开应用程序的特定部分。
### 常见链接
当您只需要打开常用应用目的地时，请使用这些链接。以下部分列出了按链接类型分类的完整参考。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://threads/new` | 一个新的本地会话。 |
| `codex://threads/<thread-id>` | 一个本地会话。`<thread-id>` 必须是该会话的 UUID。 |
| `codex://settings` | 设置页面。 |
| `codex://skills` | 技能页面。 |
| `codex://automations` | 打开自动化创建流程。 |
### 线程
当您需要打开现有的本地会话或开始一个新会话时，请使用这些链接。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://threads/<thread-id>` | 一个本地会话。`<thread-id>` 必须是该会话的 UUID。 |
| `codex://threads/new` | 一个新的本地会话。 |
对于 `codex://threads/new`，可根据需要添加以下任何查询参数；您可以在同一 URL 中组合使用它们。
| 查询参数 | 必需 | 它做什么 |
| --- | --- | --- |
| `prompt=<text>` | 否 | 设置初始编辑器文本。 |
| `path=<absolute-path>` | 否 | 在本地工作区中打开新会话。`path` 必须是本地目录的绝对路径。如果路径有效，Codex 将使用该目录作为活动工作区。 |
| `originUrl=<git-remote-url>` | 否 | 通过 Git 远程 URL 匹配您当前的工作区根目录之一。如果同时指定了 `path`，Codex 将优先解析 `path`。 |
示例：[向我展示我使用 Codex 的一些有趣统计数据](codex://threads/new?prompt=Show%20me%20some%20fun%20stats%20about%20how%20I%27ve%20been%20using%20Codex)
### 设置
当您需要打开“设置”或特定的设置页面时，请使用这些链接。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://settings` | 设置页面。 |
| `codex://settings/browser-use` | 浏览器使用设置。 |
| `codex://settings/computer-use/google-chrome` | 计算机使用的 Google Chrome 设置。 |
| `codex://settings/connections` | 远程连接设置。 |
### 技能
当您需要打开“技能”时，请使用这些链接。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://skills` | 技能页面。 |
### 自动化
当您需要打开“自动化”时，请使用这些链接。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://automations` | 打开自动化创建流程。 |
### 插件
插件链接根据您是打开插件、从市场安装还是使用本地 `marketplace.json` 文件，有不同的形式。有关插件基础知识，请参阅 [插件](/codex/plugins)。有关本地或仓库市场设置，请参阅 [构建插件](/codex/plugins/build#build-your-own-curated-plugin-list)。
#### 插件详情
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://plugins/<plugin-id>` | 插件详情页面。 |
`<plugin-id>` 必须标识该插件。对于 OpenAI 策划的插件，请使用 `<plugin-name>@openai-curated` 格式。
Codex 生成的插件链接还可以包含以下查询参数。手动编写链接时请忽略这两个参数。
| 查询参数 | 必需 | 它做什么 |
| --- | --- | --- |
| `hostId=<host-id>` | 否 | 标识拥有插件上下文的 Codex 主机，例如 `local` 或您的一个已配置的远程连接。这些 ID 由 Codex 提供。 |
| `source=manage` | 否 | 保留应用程序的插件管理入口点。它不仅限于管理员使用。 |
示例：[打开 OpenAI Developers 插件](codex://plugins/openai-developers@openai-curated)
#### 本地插件
有关本地或仓库市场设置，请参阅 [构建插件](/codex/plugins/build#build-your-own-curated-plugin-list)。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://plugins/<plugin-name>?marketplacePath=<absolute-marketplace-path>` | 来自本地市场的本地插件详情页面。 |
| 查询参数 | 必需 | 它做什么 |
| --- | --- | --- |
| `marketplacePath=<absolute-marketplace-path>` | 是 | 本地 `marketplace.json` 的绝对路径，例如 `/Users/alex/.agents/plugins/marketplace.json`。 |
| `mode=share` | 否 | 打开该本地插件的共享流程。 |
### 宠物 (Pets)
当该功能启用时，请使用这些链接打开宠物安装流程。
| 深度链接 | 打开内容 |
| --- | --- |
| `codex://pets/install?name=<pet-name>&imageUrl=<https-image-url>` | 宠物安装流程。 |
| 查询参数 | 必需 | 它做什么 |
| --- | --- | --- |
| `name=<pet-name>` | 是 | 设置宠物名称。 |
| `imageUrl=<https-image-url>` | 是 | 设置宠物图片 URL。`imageUrl` 必须是 HTTPS。 |
| `description=<text>` | 否 | 设置可选的宠物描述。 |
## 另请参阅
* [功能](/codex/app/features)
* [设置](/codex/app/settings)