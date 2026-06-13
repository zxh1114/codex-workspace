复制页面
使用这些设置来自定义 Codex IDE 扩展。
## 更改设置
要更改设置，请遵循以下步骤：
1. 打开编辑器设置。
2. 搜索 `Codex` 或具体设置名称。
3. 更新数值。
Codex IDE 扩展使用 Codex CLI。请在共享的 `~/.codex/config.toml` 文件中而非编辑器设置中配置某些行为，例如默认模型、批准和沙盒设置。请参阅[配置基础](/codex/config-basic)。
该扩展还支持 VS Code 内置的聊天字体设置，用于 Codex 对话界面。
## 设置参考
| 设置 | 描述 |
| --- | --- |
| `chat.fontSize` | 控制 Codex 侧边栏中的聊天文字大小，包括对话内容和作曲器 (composer)。 |
| `chat.editor.fontSize` | 控制 Codex 对话中代码呈现的内容，包括代码片段和差异对比 (diffs)。 |
| `chatgpt.cliExecutable` | 仅限开发：Codex CLI 可执行文件的路径。除非您正在积极开发 Codex CLI，否则无需设置此项。如果您手动设置此项，扩展的某些部分可能无法按预期工作。 |
| `chatgpt.commentCodeLensEnabled` | 在待办事项 (to-do) 注释上方显示 CodeLens，以便您可以使用 Codex 完成它们。 |
| `chatgpt.localeOverride` | Codex UI 的首选语言。留空以自动检测。 |
| `chatgpt.openOnStartup` | 当扩展完成启动时聚焦 Codex 侧边栏。 |
| `chatgpt.runCodexInWindowsSubsystemForLinux` | 仅限 Windows：在 Windows Subsystem for Linux (WSL) 可用时，在 WSL 中运行 Codex。当您的代码仓库和工具链位于 WSL2 中，或需要 Linux 原生工具时，请使用此项。否则，Codex 可以通过 Windows 沙盒在 Windows 上原生运行。更改此设置将重载 VS Code 以应用更改。 |