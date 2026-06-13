复制页面
非交互模式允许您从脚本（例如持续集成 (CI) 作业）中运行 Codex，而无需打开交互式 TUI。您可以使用 `codex exec` 来调用它。
有关标志的详细信息，请参阅 [`codex exec`](/codex/cli/reference#codex-exec)。
## 何时使用 `codex exec`
当您希望 Codex 执行以下操作时，请使用 `codex exec`：
* 作为流水线的一部分运行（CI、预合并检查、定时任务）。
* 生成可传输给其他工具的输出（例如，用于生成发布说明或摘要）。
* 自然地融入到将命令输出链接至 Codex 并将 Codex 输出传递给其他工具的 CLI 工作流中。
* 使用明确的、预设的沙盒和审批设置运行。
## 基本用法
将任务提示词作为单个参数传递
```
codex exec "summarize the repository structure and list the top 5 risky areas"
```
当 `codex exec` 运行时，Codex 会将进度流式传输到 `stderr`，并仅将最终的代理消息打印到 `stdout`。这使得重定向或通过管道处理最终结果变得简单直接。
```
codex exec "generate release notes for the last 10 commits" | tee release-notes.md
```
当您不想将会话发布文件持久化到磁盘时，请使用 `--ephemeral`。
```
codex exec --ephemeral "triage this repository and suggest next steps"
```
如果通过管道传输了标准输入 (stdin) 并且您还提供了提示词参数，Codex 会将提示词视为指令，并将管道内容视为附加上下文。
这使得通过一个命令生成输入并直接将其交给 Codex 变得很容易。
```
curl -s https://jsonplaceholder.typicode.com/comments \
| codex exec "format the top 20 items into a markdown table" \
> table.md
```
有关更高级的 stdin 管道传输模式，请参阅 [高级 stdin 管道传输](#advanced-stdin-piping)。
## 权限与安全性
默认情况下，`codex exec` 在只读沙盒中运行。在自动化中，请为工作流设置所需的最小权限。
* 允许编辑：`codex exec --sandbox workspace-write "<task>"`
* 允许更广泛的访问：`codex exec --sandbox danger-full-access "<task>"`
仅在受控环境（例如隔离的 CI 运行程序或容器）中使用 `danger-full-access`。
Codex 保留了 `codex exec --full-auto` 作为已弃用的兼容性标志，并会打印警告。在新的脚本中，请优先使用明确的 `--sandbox workspace-write` 标志。
当您需要不加载 `$CODEX_HOME/config.toml` 的运行环境时，请使用 `--ignore-user-config`；当您需要跳过用户和项目执行策略 `.rules` 文件以获得受控的自动化环境时，请使用 `--ignore-rules`。
如果您配置了 `required = true` 的已启用 MCP 服务器但其初始化失败，`codex exec` 将报错退出，而不是在没有该服务器的情况下继续运行。
## 使输出可被机器读取
要在脚本中使用 Codex 输出，请使用 JSON Lines 输出。
```
codex exec --json "summarize the repo structure" | jq
```
当您启用 `--json` 时，`stdout` 将变为 JSON Lines (JSONL) 流，以便您可以捕获 Codex 在运行时发出的每个事件。事件类型包括 `thread.started`、`turn.started`、`turn.completed`、`turn.failed`、`item.*` 和 `error`。
项目类型包括代理消息、推理、命令执行、文件更改、MCP 工具调用、网络搜索和计划更新。
JSON 流示例（每一行都是一个 JSON 对象）
```
{"type":"thread.started","thread_id":"0199a213-81c0-7800-8aa1-bbab2a035a53"}
{"type":"turn.started"}
{"type":"item.started","item":{"id":"item_1","type":"command_execution","command":"bash -lc ls","status":"in_progress"}}
{"type":"item.completed","item":{"id":"item_3","type":"agent_message","text":"Repo contains docs, sdk, and examples directories."}}
{"type":"turn.completed","usage":{"input_tokens":24763,"cached_input_tokens":24448,"output_tokens":122,"reasoning_output_tokens":0}}
```
如果您只需要最终消息，请使用 `-o <path>`/`--output-last-message <path>` 将其写入文件。这会将最终消息写入文件，并仍将其打印到 `stdout`（详情请参阅 [`codex exec`](/codex/cli/reference#codex-exec)）。
## 创建带有模式的结构化输出
如果您需要下游步骤的结构化数据，请使用 `--output-schema` 来请求符合 JSON Schema 的最终响应。这对需要稳定字段的自动化工作流很有用（例如作业摘要、风险报告或发布元数据）。
`schema.json`
```
{
"type": "object",
"properties": {
"project_name": { "type": "string" },
"programming_languages": {
"type": "array",
"items": { "type": "string" }
}
},
"required": ["project_name", "programming_languages"],
"additionalProperties": false
}
```
运行带有模式的 Codex，并将最终的 JSON 响应写入磁盘
```
codex exec "Extract project metadata" \
--output-schema ./schema.json \
-o ./project-metadata.json
```
最终输出示例 (stdout)
```
{
"project_name": "Codex CLI",
"programming_languages": ["Rust", "TypeScript", "Shell"]
}
```
## 在 CI 中进行身份验证
`codex exec` 默认重复使用已保存的 CLI 身份验证。在 CI 中，通常需要明确提供凭据。
### 使用 API 密钥身份验证（推荐）
* 将 `CODEX_API_KEY` 设置为作业的机密环境变量。
* 请注意提示词和工具输出：它们可能包含敏感代码或数据。
要为单次运行使用不同的 API 密钥，请内联设置 `CODEX_API_KEY`。
```
CODEX_API_KEY=<api-key> codex exec --json "triage open bug reports"
```
`CODEX_API_KEY` 仅在 `codex exec` 中受支持。
在 CI/CD 中使用 ChatGPT 管理的身份验证（高级）
如果您需要使用 Codex 用户帐户而非 API 密钥来运行 CI/CD 作业（例如使用 ChatGPT 管理的 Codex 访问权限的企业团队在受信任的运行程序上运行，或者用户需要 ChatGPT/Codex 速率限制而非 API 密钥使用限制），请阅读此部分。
API 密钥是自动化的正确默认选择，因为它们更容易配置和轮换。仅当您明确需要以您的 Codex 帐户身份运行时，才使用此路径。
像对待密码一样对待 `~/.codex/auth.json`：它包含访问令牌。请勿提交它、将其粘贴到工单中或在聊天中共享。
请勿在公共或开源仓库中使用此工作流。如果运行程序上无法使用 `codex login`，请通过安全存储提供 `auth.json`，在运行程序上运行 Codex 以便 Codex 就地刷新它，并在运行之间持久化更新后的文件。
请参阅 [在 CI/CD 中维护 Codex 帐户身份验证（高级）](/codex/auth/ci-cd-auth)。
## 恢复非交互式会话
如果您需要继续之前的运行（例如两阶段流水线），请使用 `resume` 子命令。
```
codex exec "review the change for race conditions"
codex exec resume --last "fix the race conditions you found"
```
您还可以使用 `codex exec resume <SESSION_ID>` 定位特定会话 ID。
## 需要 Git 仓库
Codex 要求命令在 Git 仓库内运行，以防止破坏性更改。如果您确信环境是安全的，请使用 `codex exec --skip-git-repo-check` 覆盖此检查。
## 常见自动化模式
### 示例：自动修复 GitHub Actions 中的 CI 失败
当 CI 工作流失败时，您可以使用 `codex exec` 自动提出修复方案。典型的模式是：
1. 在您的主 CI 工作流完成并报错时触发后续工作流。
2. 检出失败的提交 SHA。
3. 安装依赖项并使用简短的提示词和最小权限运行 Codex。
4. 重新运行测试命令。
5. 使用生成的补丁打开拉取请求 (Pull Request)。
#### 使用 Codex CLI 的最小工作流
下方的示例展示了核心步骤。请根据您的技术栈调整安装和测试命令。
```
name: Codex auto-fix on CI failure
on:
workflow_run:
workflows: ["CI"]
types: [completed]
permissions:
contents: write
pull-requests: write
jobs:
auto-fix:
if: ${{ github.event.workflow_run.conclusion == 'failure' }}
runs-on: ubuntu-latest
env:
OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
FAILED_HEAD_SHA: ${{ github.event.workflow_run.head_sha }}
FAILED_HEAD_BRANCH: ${{ github.event.workflow_run.head_branch }}
steps:
- uses: actions/checkout@v4
with:
ref: ${{ env.FAILED_HEAD_SHA }}
fetch-depth: 0
- uses: actions/setup-node@v4
with:
node-version: "20"
- name: Install dependencies
run: |
if [ -f package-lock.json ]; then npm ci; else npm i; fi
- name: Install Codex
run: npm i -g @openai/codex
- name: Authenticate Codex
run: codex login --api-key "$OPENAI_API_KEY"
- name: Run Codex
run: |
codex exec --sandbox workspace-write \
"Read the repository, run the test suite, identify the minimal change needed to make all tests pass, implement only that change, and stop. Do not refactor unrelated files."
- name: Verify tests
run: npm test --silent
- name: Create pull request
if: success()
uses: peter-evans/create-pull-request@v6
with:
branch: codex/auto-fix-${{ github.event.workflow_run.run_id }}
base: ${{ env.FAILED_HEAD_BRANCH }}
title: "Auto-fix failing CI via Codex"
```
#### 替代方案：使用 Codex GitHub Action
如果您想避免自行安装 CLI，可以通过 [Codex GitHub Action](/codex/github-action) 运行 `codex exec` 并将提示词作为输入传递。
## 高级 stdin 管道传输
当另一个命令为 Codex 产生输入时，根据指令的来源选择 stdin 模式。当您已经知道指令并希望将管道输出作为上下文传递时，请使用“提示词+stdin”。当 stdin 应该成为完整提示词时，请使用 `codex exec -`。
### 使用提示词+stdin
当另一个命令已经产生了您希望 Codex 检查的数据时，提示词+stdin 非常有用。在此模式下，您自行编写指令，并将输出作为上下文通过管道传入，这使其非常适合围绕命令输出、日志和生成数据构建的 CLI 工作流。
```
npm test 2>&1 \
| codex exec "summarize the failing tests and propose the smallest likely fix" \
| tee test-summary.md
```
更多提示词+stdin 示例
### 总结日志
```
tail -n 200 app.log \
| codex exec "identify the likely root cause, cite the most important errors, and suggest the next three debugging steps" \
> log-triage.md
```
### 检查 TLS 或 HTTP 问题
```
curl -vv https://api.example.com/health 2>&1 \
| codex exec "explain the TLS or HTTP failure and suggest the most likely fix" \
> tls-debug.md
```
### 准备 Slack 更新
```
gh run view 123456 --log \
| codex exec "write a concise Slack-ready update on the CI failure, including the likely cause and next step" \
| pbcopy
```
### 从 CI 日志起草拉取请求评论
```
gh run view 123456 --log \
| codex exec "summarize the failure in 5 bullets for the pull request thread" \
| gh pr comment 789 --body-file -
```
### 当 stdin 为提示词时使用 `codex exec -`
如果您省略提示词参数，Codex 会从 stdin 读取提示词。当您想明确强制执行该行为时，请使用 `codex exec -`。
当另一个命令或脚本动态生成整个提示词时，`-` 标记非常有用。当您将提示词存储在文件中、用 Shell 脚本组装提示词，或者在将整个提示词交给 Codex 之前将实时命令输出与指令结合时，这非常适用。
```
cat prompt.txt | codex exec -
```
```
printf "Summarize this error log in 3 bullets:\n\n%s\n" "$(tail -n 200 app.log)" \
| codex exec -
```
```
generate_prompt.sh | codex exec - --json > result.jsonl
```