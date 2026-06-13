复制页面
记忆功能默认处于关闭状态，且在发布初期不适用于欧洲经济区、英国或瑞士。您可以在 Codex 设置中启用该功能，或在 `~/.codex/config.toml` 文件的 `[features]` 表中设置 `memories = true`。
记忆功能允许 Codex 将早期对话线程中的有用上下文传递到后续工作中。启用记忆功能后，Codex 能够记住稳定的偏好设置、重复的工作流程、技术栈、项目规范以及已知的陷阱，因此您无需在每个线程中重复提供相同的上下文。
请将必需的团队指南保留在 `AGENTS.md` 或已提交的文档中。应将记忆功能视为一种有用的本地回溯层，而非作为必须始终适用的规则的唯一来源。
[编年史 (Chronicle)](/codex/memories/chronicle) 能够帮助 Codex 从您的屏幕中恢复近期工作上下文，从而构建记忆。
## 启用记忆功能
在 Codex 应用程序中，于设置内启用“记忆”。
若需通过配置文件进行设置，请将功能标志添加到 `config.toml` 中
```
[features]
memories = true
```
请参阅[配置基础](/codex/config-basic)，了解 Codex 在何处存储用户级配置以及如何加载 `~/.codex/config.toml`。
## 记忆功能的工作原理
启用记忆功能后，Codex 可以将符合条件的先前对话中的有用上下文转化为本地记忆文件。Codex 会跳过处于活跃状态或短期运行的会话，对生成的记忆字段中的敏感信息进行脱敏，并在后台更新记忆，而非在每个线程结束时立即更新。
记忆内容在线程结束后可能不会立即更新。Codex 会等待线程进入足够长时间的空闲状态，以避免总结正在进行中的工作。
当您的 Codex 剩余速率限制百分比低于配置阈值时，记忆生成可能会跳过后台处理过程，确保 Codex 不会在您接近额度上限时消耗过多配额。
## 记忆存储
Codex 将记忆存储在您的 Codex 主目录下。默认路径为 `~/.codex`。有关 Codex 如何使用 `CODEX_HOME` 的详细信息，请参阅[配置和状态位置](/codex/config-advanced#config-and-state-locations)。
主要的记忆文件位于 `~/.codex/memories/` 下，其中包括摘要、持久性条目、近期输入以及来自先前线程的支持证据。
请将这些文件视为生成的系统状态。您可以在排查问题或共享 Codex 主目录之前查看它们，但不建议手动编辑它们作为主要控制手段。
## 按线程控制记忆
在 Codex 应用和 Codex TUI 中，使用 `/memories` 命令来控制当前线程的记忆行为。线程级选项允许您决定当前线程是否可以使用现有记忆，以及 Codex 是否可以将该线程用于生成未来的记忆。
线程级选项不会更改您的全局记忆设置。
## 配置
在 Codex 应用设置中启用记忆，或在 `config.toml` 的 `[features]` 部分设置 `memories = true`。
有关配置文件位置及记忆相关设置的完整列表，请参阅[配置参考](/codex/config-reference)。
常见的记忆专用设置包括
* `memories.generate_memories`：控制新创建的线程是否可以被存储为记忆生成的输入。
* `memories.use_memories`：控制 Codex 是否将现有记忆注入到未来的会话中。
* `memories.disable_on_external_context`：设置为 `true` 时，会将使用外部上下文（如 MCP 工具调用、网络搜索或工具搜索）的线程排除在记忆生成之外。旧的键名 `memories.no_memories_if_mcp_or_web_search` 仍然作为别名被接受。
* `memories.min_rate_limit_remaining_percent`：控制开始生成记忆前所需的最低 Codex 剩余速率限制百分比。* `memories.extract_model`：覆盖用于逐线程记忆提取的模型。
* `memories.consolidation_model`：覆盖用于全局记忆整合的模型。
## 查看记忆
请勿在记忆中存储敏感信息。Codex 会从生成的记忆字段中删除敏感数据，但在共享 Codex 主目录或生成的记忆工件之前，您仍应检查这些记忆文件。