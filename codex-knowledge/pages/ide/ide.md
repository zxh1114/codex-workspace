复制页面
Codex 是 OpenAI 的编程智能体，可以读取、编辑和运行代码。它可以帮助您更快地构建项目、消除 Bug 并理解不熟悉的代码。借助 Codex VS Code 扩展，您可以在 IDE 中并排使用 Codex，或者将任务委托给 Codex Cloud。
ChatGPT Plus、Pro、Business、Edu 和 Enterprise 方案均包含 Codex。详细了解[包含的内容](/codex/pricing)。
## 扩展设置
Codex IDE 扩展适用于 Cursor 和 Windsurf 等 VS Code 分支版本。
您可以从 [Visual Studio Code 应用市场](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)获取 Codex 扩展，或者为您的 IDE 下载它
* [下载 Visual Studio Code 版](vscode:extension/openai.chatgpt)
* [下载 Cursor 版](cursor:extension/openai.chatgpt)
* [下载 Windsurf 版](windsurf:extension/openai.chatgpt)
* [下载 Visual Studio Code Insiders 版](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)
* [下载 JetBrains IDE 版](#jetbrains-ide-integration)
适用于兼容 VS Code 的编辑器和 JetBrains IDE 的 Codex IDE 集成可在 macOS、Windows 和 Linux 上使用。在 Windows 上，您可以通过 Windows 沙箱原生运行 Codex，或者在需要 Linux 原生环境时使用 WSL2。有关设置详情，请参阅 [Windows 设置指南](/codex/windows)。
安装后，您将在编辑器的侧边栏中找到 Codex。在 VS Code 中，Codex 默认在右侧边栏打开。如果您使用的是 VS Code 且没有立即看到 Codex，请重启编辑器。
如果您使用的是 Cursor，活动栏默认水平显示。折叠的项可能会隐藏 Codex，因此您可以将其固定并重新调整扩展的顺序。
## JetBrains IDE 集成
如果您想在 Rider、IntelliJ、PyCharm 或 WebStorm 等 JetBrains IDE 中使用 Codex，请安装 JetBrains IDE 集成。它支持通过 ChatGPT、API 密钥或 JetBrains AI 订阅进行登录。
[安装 JetBrains IDE 版 Codex](https://blog.jetbrains.com/ai/2026/01/codex-in-jetbrains-ides/)
### 将 Codex 移动到右侧边栏
在 VS Code 中，Codex 会自动显示在右侧边栏。如果您更喜欢它在主（左侧）边栏中，请将 Codex 图标拖回左侧活动栏。
在 Cursor 等 VS Code 分支版本中，您可能需要手动将 Codex 移动到右侧边栏。为此，您可能需要先临时更改活动栏的方向
1. 打开编辑器设置，然后搜索 `activity bar`（在工作区设置中）。
2. 将方向更改为 `vertical`。
3. 重启编辑器。
现在将 Codex 图标拖到右侧边栏（例如，放在 Cursor 聊天的旁边）。Codex 将作为侧边栏中的另一个标签页显示。
移动后，将活动栏方向重置为 `horizontal` 以恢复默认行为。如果您以后改变主意，可以随时将 Codex 拖回主（左侧）边栏。
### 登录
安装扩展后，它会提示您使用 ChatGPT 账号或 API 密钥登录。您的 ChatGPT 方案包含使用额度，因此您无需额外设置即可使用 Codex。请在[定价页面](/codex/pricing)了解更多信息。
### 更新扩展
该扩展会自动更新，但您也可以在 IDE 中打开扩展页面来手动检查更新。
### 设置快捷键
Codex 包含一些命令，您可以在 IDE 设置中将它们绑定为快捷键（例如，切换 Codex 聊天或向 Codex 上下文添加项）。
要查看所有可用命令并将其绑定为快捷键，请选择 Codex 聊天中的设置图标，然后选择 **键盘快捷键**。您也可以参考 [Codex IDE 扩展命令](/codex/ide/commands)页面。有关支持的斜杠命令列表，请参阅 [Codex IDE 扩展斜杠命令](/codex/ide/slash-commands)。如果您是 Codex 新手，请阅读[最佳实践指南](/codex/learn/best-practices)。
---
## 使用 Codex IDE 扩展
[### 使用编辑器上下文进行提示
使用打开的文件、选定内容以及 `@file` 引用，以更短的提示词获得更具相关性的结果。](/codex/ide/features#prompting-codex)[### 切换模型
使用默认模型或切换到其他模型，以发挥各自的优势。](/codex/ide/features#switch-between-models)[### 调整推理程度
选择 `low`、`medium` 或 `high`，根据任务在速度和深度之间进行权衡。](/codex/ide/features#adjust-reasoning-effort)[### 图像生成
无需离开编辑器即可生成或编辑图像，并在需要迭代时使用参考资源。](/codex/ide/features#image-generation)[### 选择审批模式
在 `Chat`、`Agent` 和 `Agent (Full Access)` 之间进行切换，具体取决于您希望 Codex 拥有多少自主权。](/codex/ide/features#choose-an-approval-mode)[### 委托给云端
将耗时较长的工作转移到云端环境，然后在不离开 IDE 的情况下监控进度并查看结果。](/codex/ide/features#cloud-delegation)[### 跟进云端工作
预览云端更改，要求进行后续处理，并在本地应用生成的差异以进行测试和完成。](/codex/ide/features#cloud-task-follow-up)[### IDE 扩展命令
浏览可从命令面板运行并绑定到快捷键的完整命令列表。](/codex/ide/commands)[### 斜杠命令
使用斜杠命令来控制 Codex 的行为，并从聊天中快速更改常用设置。](/codex/ide/slash-commands)[### 扩展设置
通过有关模型、审批和其他默认值的编辑器设置，使 Codex 适应您的工作流程。](/codex/ide/settings)