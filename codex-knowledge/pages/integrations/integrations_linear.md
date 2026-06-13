复制页面
使用 Linear 中的 Codex 来委派来自问题的任务。将问题分配给 Codex 或在评论中提及 `@Codex`，Codex 将创建一个云任务，并回复进度和结果。
Codex in Linear 适用于付费计划（请参阅 [定价](/codex/pricing)）。
如果您使用的是企业计划，请让您的 ChatGPT 工作区管理员在[工作区设置](https://chatgpt.com/admin/settings)中开启 Codex 云任务，并在[连接器设置](https://chatgpt.com/admin/ca)中启用 **Codex for Linear**。
## 设置 Linear 集成
1. 通过在 [Codex](https://chatgpt.com/codex) 中连接 GitHub 并为您希望 Codex 工作的代码库创建 [环境](/codex/cloud/environments)，来设置 [Codex 云任务](/codex/cloud)。
2. 转到 [Codex 设置](https://chatgpt.com/codex/settings/connectors) 并为您的工作区安装 **Codex for Linear**。
3. 通过在 Linear 问题的评论串中提及 `@Codex` 来链接您的 Linear 帐户。
## 委派任务给 Codex
您可以通过两种方式进行委派
### 将问题分配给 Codex
安装集成后，您可以像分配给队友一样将问题分配给 Codex。Codex 将开始工作并将更新发布回问题中。
### 在评论中提及 `@Codex`
您还可以在评论串中提及 `@Codex` 来委派工作或提出问题。Codex 回复后，在评论串中进行后续跟进以继续同一会话。
在 Codex 开始处理某个问题后，它会[选择一个环境和代码库](#how-codex-chooses-an-environment-and-repo)进行工作。如需固定特定的代码库，请将其包含在您的评论中，例如：`@Codex fix this in openai/codex`。
追踪进度
* 打开问题的 **Activity（活动）** 以查看进度更新。
* 打开任务链接以获取更详细的跟进。
任务完成后，Codex 会发布摘要和完成的任务链接，以便您创建拉取请求 (Pull Request)。
### Codex 如何选择环境和代码库
* Linear 会根据问题上下文建议一个代码库。Codex 会选择与该建议最匹配的环境。如果请求不明确，它将回退到您最近使用的环境。
* 该任务会在该环境代码库映射中列出的第一个代码库的默认分支上运行。如果您需要不同的默认设置或更多代码库，请在 Codex 中更新代码库映射。
* 如果没有合适的环境或代码库，Codex 将在 Linear 中回复说明，指导您在重试前修复该问题。
## 自动将问题分配给 Codex
您可以使用分类规则（triage rules）自动将问题分配给 Codex
1. 在 Linear 中，转到 **Settings（设置）**。
2. 在 **Your teams（您的团队）** 下，选择您的团队。
3. 在工作流设置中，打开 **Triage（分类）** 并开启它。
4. 在 **Triage rules（分类规则）** 中，创建一个规则并选择 **Delegate（委派）** > **Codex**（以及您想要设置的任何其他属性）。
Linear 会自动将进入分类的新问题分配给 Codex。当您使用分类规则时，Codex 使用问题创建者的帐户运行任务。
## 数据使用、隐私与安全
当您提及 `@Codex` 或将问题分配给它时，Codex 会接收您的问题内容以理解您的请求并创建任务。数据处理遵循 OpenAI 的 [隐私政策](https://openai.com/privacy)、[使用条款](https://openai.com/terms/) 以及其他适用的 [政策](https://openai.com/policies)。有关安全性的更多信息，请参阅 [Codex 安全文档](/codex/agent-approvals-security)。
Codex 使用大型语言模型，可能会出现错误。请务必审阅答案和差异 (diffs)。
## 提示与故障排除
* **连接缺失**：如果 Codex 无法确认您的 Linear 连接，它会在问题中回复一个链接以供您连接帐户。
* **环境选择异常**：在评论串中回复您想要使用的环境（例如，`@Codex please run this in openai/codex`）。
* **代码位置错误**：在问题中添加更多上下文，或在您的 `@Codex` 评论中给出明确的说明。
* **更多帮助**：请参阅 [OpenAI 帮助中心](https://help.openai.com/)。
## 连接 Linear 以进行本地任务 (MCP)
如果您正在使用 Codex 应用、CLI 或 IDE 扩展，并希望 Codex 在本地访问 Linear 问题，请配置 Codex 以使用 Linear 模型上下文协议 (MCP) 服务器。
要了解更多信息，请[查看 Linear MCP 文档](https://linear.app/integrations/codex-mcp)。
无论您使用 IDE 扩展还是 CLI，MCP 服务器的设置步骤都是相同的，因为它们共享相同的配置。
### 使用 CLI（推荐）
如果您安装了 CLI，请运行
```
codex mcp add linear --url https://mcp.linear.app/mcp
```
这将提示您使用您的 Linear 帐户登录并将其连接到 Codex。
### 手动配置
1. 在编辑器中打开 `~/.codex/config.toml`。
2. 添加以下内容
```
[mcp_servers.linear]
url = "https://mcp.linear.app/mcp"
```
3. 运行 `codex mcp login linear` 进行登录。