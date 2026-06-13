复制页面
## 推荐模型
对于 Codex 中的大多数任务，请从 `gpt-5.5` 开始使用。它在复杂编码、计算机使用、知识工作和研究工作流方面最为强大。当您使用 ChatGPT 或 API 密钥认证登录时，GPT-5.5 当前可在 Codex 中使用。使用
`gpt-5.4-mini`
当您需要为较轻的编码任务或子智能体提供更快、更低成本的选择时。`gpt-5.3-codex-spark` 模型目前作为研究预览版提供给 ChatGPT Pro 订阅者，并针对近乎即时的实时编码迭代进行了优化。
## 替代模型
## 其他模型
当您登录 ChatGPT 时，Codex 与上述模型配合使用效果最佳。
您还可以将 Codex 指向任何支持 [聊天补全 (Chat Completions)](https://platform.openai.com/docs/api-reference/chat) 或 [响应 (Responses) API](https://platform.openai.com/docs/api-reference/responses) 的模型和提供商，以满足您的特定用例。
对聊天补全 API 的支持已被弃用，并将在 Codex 的未来版本中移除。
## 配置模型
### 配置您的默认本地模型
Codex CLI 和 IDE 扩展使用相同的 `config.toml` [配置文件](/codex/config-basic)。要指定模型，请在配置文件中添加一个 `model` 条目。如果您不指定模型，Codex 应用、CLI 或 IDE 扩展将默认使用推荐模型。
### 临时选择其他本地模型
在 Codex CLI 中，您可以在活动线程中使用 `/model` 命令更改模型。在 IDE 扩展中，您可以使用输入框下方的模型选择器来选择您的模型。
要使用特定模型启动新的 Codex CLI 线程，或为 `codex exec` 指定模型，可以使用 `--model`/`-m` 标志
### 为云端任务选择模型
目前，您无法更改 Codex 云端任务的默认模型。