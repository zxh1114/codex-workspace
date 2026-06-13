## 快速模式 (Fast mode)
Codex 能够以消耗更多积分（credits）为代价，提高模型的处理速度。
快速模式可将所支持模型的速度提升至 1.5 倍，但积分消耗率高于标准模式。目前该模式支持 GPT-5.5 和 GPT-5.4，其中 GPT-5.5 的积分消耗率为标准模式的 2.5 倍，GPT-5.4 的积分消耗率为标准模式的 2 倍。
在 CLI 中使用 `/fast on`、`/fast off` 或 `/fast status` 命令来更改或检查当前设置。您也可以在 `config.toml` 中配置 `service_tier = "fast"` 并在 `[features]` 下添加 `fast_mode = true`，从而实现持久化默认设置。当您使用 ChatGPT 账号登录时，Codex IDE 扩展、Codex CLI 和 Codex 应用均提供快速模式。若使用 API Key，Codex 将采用标准 API 定价，且无法使用快速模式积分。
[ 
Your browser does not support the video tag.
](/videos/codex/fast-mode-demo.mp4)
## Codex-Spark
GPT-5.3-Codex-Spark 是一款独立的、轻量级且功能稍弱的 Codex 模型，专为近乎即时的实时编码迭代而优化。与通过提高积分消耗率来加速支持模型的“快速模式”不同，Codex-Spark 是一个单独的模型选项，并拥有其自身的使用限制。
在研究预览阶段，Codex-Spark 仅面向 ChatGPT Pro 订阅用户开放。