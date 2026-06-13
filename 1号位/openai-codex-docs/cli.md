复制页面
Codex CLI 是 OpenAI 的编程代理，你可以直接从终端在本地运行它。它可以读取、更改并运行所选目录中的代码。它是[开源](https://github.com/openai/codex)的，并使用 Rust 构建，以实现高性能和高效率。
ChatGPT Plus、Pro、Business、Edu 和 Enterprise 方案均包含 Codex。详细了解[包含的内容](/codex/pricing)。
## CLI 设置
Codex CLI 支持 macOS、Windows 和 Linux。在 Windows 上，你可以在带有 Windows 沙盒的 PowerShell 中原生运行 Codex，或者在需要 Linux 原生环境时使用 WSL2。有关设置详情，请参阅 [Windows 设置指南](/codex/windows)。
如果你是 Codex 的新手，请阅读[最佳实践指南](/codex/learn/best-practices)。
---
## 使用 Codex CLI
[### 交互式运行 Codex
运行 `codex` 以启动交互式终端 UI (TUI) 会话。](/codex/cli/features#running-in-interactive-mode)[### 控制模型与推理
使用 `/model` 在 GPT-5.4、GPT-5.3-Codex 和其他可用模型之间切换，或调整推理级别。](/codex/cli/features#models-reasoning)[### 图像输入
附加屏幕截图或设计规范，以便 Codex 在处理你的提示词时参考它们。](/codex/cli/features#image-inputs)[### 图像生成
直接在 CLI 中生成或编辑图像，并在需要 Codex 对现有资产进行迭代时附加参考。](/codex/cli/features#image-generation)[### 运行本地代码评审
在提交或推送更改之前，让另一个 Codex 代理评审你的代码。](/codex/cli/features#running-local-code-review)[### 使用子代理
使用子代理来并行化复杂任务。](/codex/subagents)[### 网页搜索
使用 Codex 搜索网页并获取任务所需的最新信息。](/codex/cli/features#web-search)[### Codex Cloud 任务
启动 Codex Cloud 任务，选择环境，并在不离开终端的情况下应用生成的 diff。](/codex/cli/features#working-with-codex-cloud)[### 脚本化 Codex
使用 `exec` 命令编写 Codex 脚本，自动化可重复的工作流程。](/codex/noninteractive)[### 模型上下文协议 (MCP)
使用模型上下文协议 (MCP) 为 Codex 提供对额外第三方工具和上下文的访问权限。](/codex/mcp)[### 批准模式
在 Codex 编辑文件或运行命令之前，选择符合你舒适度的批准模式。](/codex/cli/features#approval-modes)