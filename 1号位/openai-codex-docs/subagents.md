复制页面
Codex 可以通过并行生成专门的代理来运行子代理工作流，然后将它们的结果收集到一个响应中。这对于高度并行的复杂任务（例如代码库探索或实现多步骤功能计划）特别有帮助。
通过子代理工作流，您还可以根据任务定义自己的自定义代理，并设置不同的模型配置和指令。
有关子代理工作流背后的概念和权衡（包括上下文污染、上下文陈旧以及模型选择指导），请参阅 [子代理概念](/codex/concepts/subagents)。
## 可用性
当前的 Codex 版本默认启用子代理工作流。
子代理活动目前在 Codex 应用和 CLI 中呈现。IDE 扩展中的可见性即将推出。
仅当您明确要求时，Codex 才会生成子代理。由于每个子代理都执行自己的模型和工具工作，子代理工作流消耗的 Token 比相当的单代理运行更多。
## 典型工作流
Codex 负责跨代理的编排，包括生成新的子代理、路由后续指令、等待结果以及关闭代理线程。
当运行多个代理时，Codex 会等到所有请求的结果都可用，然后返回合并后的响应。
仅当您明确要求时，Codex 才会生成新代理。
要查看实际效果，请在您的项目上尝试以下提示词
```
I would like to review the following points on the current PR (this branch vs main). Spawn one agent per point, wait for all of them, and summarize the result for each point.
1. Security issue
2. Code quality
3. Bugs
4. Race
5. Test flakiness
6. Maintainability of the code
```
## 管理子代理
* 在 CLI 中使用 `/agent` 在活跃的代理线程之间切换并检查当前线程。
* 直接要求 Codex 指导运行中的子代理、停止它或关闭已完成的代理线程。
## 审批与沙盒控制
子代理继承您当前的沙盒策略。
在交互式 CLI 会话中，即便您正在查看主线程，来自非活跃代理线程的审批请求也可能会出现。审批叠加层会显示源线程标签，您可以按 `o` 打开该线程，然后再审批、拒绝或回答请求。
在非交互式流程中，或者当运行无法弹出新的审批时，需要新审批的操作会失败，Codex 会将错误返回给父工作流。
Codex 在生成子代时也会重新应用父轮次的实时运行时覆盖。这包括您在会话期间以交互方式设置的沙盒和审批选择，例如 `/permissions` 更改或 `--yolo`，即使选定的自定义代理文件设置了不同的默认值。
您还可以为单个 [自定义代理](#custom-agents) 覆盖沙盒配置，例如明确将其标记为在只读模式下工作。
## 自定义代理
Codex 附带内置代理
* `default`：通用后备代理。
* `worker`：侧重于实现和修复的执行型代理。
* `explorer`：以读取为主的代码库探索代理。
要定义您自己的自定义代理，请在 `~/.codex/agents/`（个人代理）或 `.codex/agents/`（项目级代理）下添加独立的 TOML 文件。
每个文件定义一个自定义代理。Codex 将这些文件作为生成会话的配置层加载，因此自定义代理可以覆盖与普通 Codex 会话配置相同的设置。这可能感觉比专门的代理清单更重，格式可能会随着创作和共享功能的成熟而演变。
每个独立的自定义代理文件必须定义
* `name`
* `description`
* `developer_instructions（开发者指令）`
如果省略，可选字段（例如 `nickname_candidates`、`model`、`model_reasoning_effort`、`sandbox_mode`、`mcp_servers` 和 `skills.config`）将从父会话继承。
### 全局设置
全局子代理设置仍位于您的 [配置](/codex/config-basic#configuration-precedence) 中的 `[agents]` 下。
| 字段 | 类型 | 必需 | 目的 |
| --- | --- | --- | --- |
| `agents.max_threads` | number | 否 | 并发开启代理线程的上限。 |
| `agents.max_depth` | number | 否 | 已生成代理的嵌套深度（根会话从 0 开始）。 |
| `agents.job_max_runtime_seconds` | number | 否 | `spawn_agents_on_csv` 作业中每个 worker 的默认超时时间。 |
**备注**
* 如果未设置，`agents.max_threads` 默认为 `6`。
* `agents.max_depth` 默认值为 `1`，这允许生成直接子代理，但防止更深层的嵌套。除非您特别需要递归委派，否则请保留默认值。调高此值可能会将广泛的委派指令变成重复的扇出，从而增加 Token 使用量、延迟和本地资源消耗。`agents.max_threads` 仍然限制并发开启的线程，但它无法消除更深层递归带来的成本和可预测性风险。
* `agents.job_max_runtime_seconds` 是可选的。如果未设置，`spawn_agents_on_csv` 将回退到其每个调用 1800 秒的默认超时时间。
* 如果自定义代理名称与内置代理（如 `explorer`）匹配，则您的自定义代理优先。
### 自定义代理文件架构
| 字段 | 类型 | 必需 | 目的 |
| --- | --- | --- | --- |
| `name` | string | 是 | name：Codex 在生成或引用此代理时使用的名称。 |
| `description` | string | 是 | description：面向人类的指导，说明 Codex 应在何时使用此代理。 |
| `developer_instructions（开发者指令）` | string | 是 | developer\_instructions：定义代理行为的核心指令。 |
| `nickname_candidates` | 字符串数组 | 否 | 为生成的代理提供可选的显示昵称池。 |
您还可以在自定义代理文件中包含其他受支持的 `config.toml` 键，例如 `model`、`model_reasoning_effort`、`sandbox_mode`、`mcp_servers` 和 `skills.config`。
Codex 通过其 `name` 字段识别自定义代理。使文件名与代理名称匹配是最简单的约定，但 `name` 字段是事实来源。
### 显示昵称
当您希望 Codex 为生成的代理分配更具可读性的显示名称时，请使用 `nickname_candidates`。当您运行同一自定义代理的多个实例并希望 UI 显示不同的标签而不是重复相同的代理名称时，这特别有用。
昵称仅用于呈现。Codex 仍然通过其 `name` 识别和生成代理。
昵称候选者必须是唯一名称的非空列表。每个昵称可以使用 ASCII 字母、数字、空格、连字符和下划线。
示例
```
name = "reviewer"
description = "PR reviewer focused on correctness, security, and missing tests."
developer_instructions = """
Review code like an owner.
Prioritize correctness, security, behavior regressions, and missing test coverage.
"""
nickname_candidates = ["Atlas", "Delta", "Echo"]
```
实际上，Codex 应用和 CLI 可以在出现代理活动的地方显示昵称，而底层代理类型保持为 `reviewer`。
### 自定义代理示例
最好的自定义代理是狭窄且专一的。为每个代理赋予清晰的工作职责、匹配该工作的工具面，以及防止其偏离到相邻工作的指令。
#### 示例 1：PR 审查
此模式将审查拆分为三个专注的自定义代理：
* `pr_explorer`：映射代码库并收集证据。
* `reviewer`：寻找正确性、安全性和测试风险。
* `docs_researcher`：通过专用 MCP 服务器检查框架或 API 文档。
项目配置 (`.codex/config.toml`)
```
[agents]
max_threads = 6
max_depth = 1
```
`.codex/agents/pr-explorer.toml`:
```
name = "pr_explorer"
description = "Read-only codebase explorer for gathering evidence before changes are proposed."
model = "gpt-5.3-codex-spark"
model_reasoning_effort = "medium"
sandbox_mode = "read-only"
developer_instructions = """
Stay in exploration mode.
Trace the real execution path, cite files and symbols, and avoid proposing fixes unless the parent agent asks for them.
Prefer fast search and targeted file reads over broad scans.
"""
```
`.codex/agents/reviewer.toml`:
```
name = "reviewer"
description = "PR reviewer focused on correctness, security, and missing tests."
model = "gpt-5.4"
model_reasoning_effort = "high"
sandbox_mode = "read-only"
developer_instructions = """
Review code like an owner.
Prioritize correctness, security, behavior regressions, and missing test coverage.
Lead with concrete findings, include reproduction steps when possible, and avoid style-only comments unless they hide a real bug.
"""
```
`.codex/agents/docs-researcher.toml`:
```
name = "docs_researcher"
description = "Documentation specialist that uses the docs MCP server to verify APIs and framework behavior."
model = "gpt-5.4-mini"
model_reasoning_effort = "medium"
sandbox_mode = "read-only"
developer_instructions = """
Use the docs MCP server to confirm APIs, options, and version-specific behavior.
Return concise answers with links or exact references when available.
Do not make code changes.
"""
[mcp_servers.openaiDeveloperDocs]
url = "https://developers.openai.ac.cn/mcp"
```
此设置非常适用于以下类型的提示：
```
Review this branch against main. Have pr_explorer map the affected code paths, reviewer find real risks, and docs_researcher verify the framework APIs that the patch relies on.
```
## 使用子代理处理 CSV 批次（实验性）
此工作流是实验性的，可能会随着子代理支持的演变而更改。当您有许多类似的、可映射为每行一个工作项的任务时，请使用 `spawn_agents_on_csv`。Codex 读取 CSV，为每一行生成一个 worker 子代理，等待整个批次完成，并将合并的结果导出到 CSV。
这适用于重复审计，例如：
* 每行审查一个文件、包或服务
* 检查事件、PR 或迁移目标的列表
* 为许多类似的输入生成结构化摘要
该工具接受：
* `csv_path`：源 CSV 路径
* `instruction`：使用 `{column_name}` 占位符的 worker 提示模板
* `id_column`：当您需要来自特定列的稳定项目 ID 时
* `output_schema`：当每个 worker 应该返回具有固定形状的 JSON 对象时
* `output_csv_path`, `max_concurrency`, `max_runtime_seconds`：用于作业控制
每个 worker 必须准确调用 `report_agent_job_result` 一次。如果 worker 在未报告结果的情况下退出，Codex 会在导出的 CSV 中将该行标记为错误。
示例提示
```
Create /tmp/components.csv with columns path,owner and one row per frontend component.
Then call spawn_agents_on_csv with:
- csv_path: /tmp/components.csv
- id_column: path
- instruction: "Review {path} owned by {owner}. Return JSON with keys path, risk, summary, and follow_up via report_agent_job_result."
- output_csv_path: /tmp/components-review.csv
- output_schema: an object with required string fields path, risk, summary, and follow_up
```
当您通过 `codex exec` 运行此操作时，Codex 会在批次运行时在 `stderr` 上显示单行进度更新。导出的 CSV 包含原始行数据以及元数据，例如 `job_id`、`item_id`、`status`、`last_error` 和 `result_json`。
相关的运行时设置
* `agents.max_threads`：限制可以同时保持开启的代理线程数量。
* `agents.job_max_runtime_seconds`：设置 CSV 扇出作业中每个 worker 的默认超时时间。每个调用的 `max_runtime_seconds` 覆盖具有更高优先级。
* `sqlite_home`：控制 Codex 存储用于代理作业及其导出结果的 SQLite 支持状态的位置。
#### 示例 2：前端集成调试
此模式适用于 UI 回归、不稳定的浏览器流程或跨越应用程序代码与运行产品的集成错误。
项目配置 (`.codex/config.toml`)
```
[agents]
max_threads = 6
max_depth = 1
```
`.codex/agents/code-mapper.toml`:
```
name = "code_mapper"
description = "Read-only codebase explorer for locating the relevant frontend and backend code paths."
model = "gpt-5.4-mini"
model_reasoning_effort = "medium"
sandbox_mode = "read-only"
developer_instructions = """
Map the code that owns the failing UI flow.
Identify entry points, state transitions, and likely files before the worker starts editing.
"""
```
`.codex/agents/browser-debugger.toml`:
```
name = "browser_debugger"
description = "UI debugger that uses browser tooling to reproduce issues and capture evidence."
model = "gpt-5.4"
model_reasoning_effort = "high"
sandbox_mode = "workspace-write"
developer_instructions = """
Reproduce the issue in the browser, capture exact steps, and report what the UI actually does.
Use browser tooling for screenshots, console output, and network evidence.
Do not edit application code.
"""
[mcp_servers.chrome_devtools]
url = "https://:3000/mcp"
startup_timeout_sec = 20
```
`.codex/agents/ui-fixer.toml`:
```
name = "ui_fixer"
description = "Implementation-focused agent for small, targeted fixes after the issue is understood."
model = "gpt-5.3-codex-spark"
model_reasoning_effort = "medium"
developer_instructions = """
Own the fix once the issue is reproduced.
Make the smallest defensible change, keep unrelated files untouched, and validate only the behavior you changed.
"""
[[skills.config]]
path = "/Users/me/.agents/skills/docs-editor/SKILL.md"
enabled = false
```
此设置非常适用于以下类型的提示：
```
Investigate why the settings modal fails to save. Have browser_debugger reproduce it, code_mapper trace the responsible code path, and ui_fixer implement the smallest fix once the failure mode is clear.
```