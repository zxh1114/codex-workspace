复制页面
使用 Codex GitHub Action (`openai/codex-action@v1`) 在 CI/CD 作业中运行 Codex、应用补丁或从 GitHub Actions 工作流中提交评审。该 Action 会安装 Codex CLI，并在您提供 API 密钥时启动 Responses API 代理，并在您指定的权限下运行 `codex exec`。
在以下场景中使用此 Action：
* 自动化 Codex 对拉取请求（PR）或发布的反馈，无需手动管理 CLI。
* 将 Codex 驱动的质量检查作为 CI 流水线的一部分，对变更进行把关。
* 通过工作流文件运行可重复的 Codex 任务（代码评审、发布准备、迁移）。
有关 CI 示例，请参阅[非交互模式](/codex/noninteractive)，并在 [openai/codex-action 仓库](https://github.com/openai/codex-action)中探索源代码。
## 先决条件
* 将您的 OpenAI 密钥存储为 GitHub Secret（例如 `OPENAI_API_KEY`）并在工作流中引用它。
* 在 Linux 或 macOS 运行器上执行作业。对于 Windows，请设置 `safety-strategy: unsafe`。
* 在调用该 Action 之前先检出代码，以便 Codex 可以读取仓库内容。
* 决定要运行的提示词。您可以通过 `prompt` 提供内联文本，或使用 `prompt-file` 指向仓库中已提交的文件。
## 工作流示例
以下示例工作流用于评审新的拉取请求，捕获 Codex 的响应，并将其发布回 PR 中。
```
name: Codex pull request review
on:
pull_request:
types: [opened, synchronize, reopened]
jobs:
codex:
runs-on: ubuntu-latest
permissions:
contents: read
pull-requests: write
outputs:
final_message: ${{ steps.run_codex.outputs.final-message }}
steps:
- uses: actions/checkout@v5
with:
ref: refs/pull/${{ github.event.pull_request.number }}/merge
- name: Pre-fetch base and head refs
run: |
git fetch --no-tags origin \
${{ github.event.pull_request.base.ref }} \
+refs/pull/${{ github.event.pull_request.number }}/head
- name: Run Codex
id: run_codex
uses: openai/codex-action@v1
with:
openai-api-key: ${{ secrets.OPENAI_API_KEY }}
prompt-file: .github/codex/prompts/review.md
output-file: codex-output.md
safety-strategy: drop-sudo
sandbox: workspace-write
post_feedback:
runs-on: ubuntu-latest
needs: codex
if: needs.codex.outputs.final_message != ''
steps:
- name: Post Codex feedback
uses: actions/github-script@v7
with:
github-token: ${{ github.token }}
script: |
await github.rest.issues.createComment({
owner: context.repo.owner,
repo: context.repo.repo,
issue_number: context.payload.pull_request.number,
body: process.env.CODEX_FINAL_MESSAGE,
});
env:
CODEX_FINAL_MESSAGE: ${{ needs.codex.outputs.final_message }}
```
将 `.github/codex/prompts/review.md` 替换为您自己的提示词文件，或使用 `prompt` 输入项进行内联输入。该示例还将最终的 Codex 消息写入 `codex-output.md`，以便后续检查或上传工件。
## 配置 `codex exec`
通过设置与 `codex exec` 选项映射的 Action 输入，来微调 Codex 的运行方式：
* `prompt` 或 `prompt-file`（二选一）：内联指令，或包含任务的 Markdown/文本文件的仓库路径。建议将提示词存储在 `.github/codex/prompts/` 中。
* `codex-args`：额外的 CLI 标志。提供 JSON 数组（例如 `["--json"]`）或 shell 字符串（`--sandbox workspace-write --json`）以允许编辑、流式传输或配置 MCP。
* `model` 和 `effort`：选择您需要的 Codex 代理配置；留空则使用默认值。
* `sandbox`：将沙盒模式（`workspace-write`, `read-only`, `danger-full-access`）与 Codex 运行期间所需的权限相匹配。
* `output-file`：将最终的 Codex 消息保存到磁盘，以便后续步骤上传或进行对比。
* `codex-version`：锁定特定的 CLI 版本。留空则使用最新发布的版本。
* `codex-home`：如果您希望在不同步骤间复用配置文件或 MCP 设置，请指向一个共享的 Codex 主目录。
## 管理特权
除非您进行限制，否则 Codex 在 GitHub 托管的运行器上拥有广泛的访问权限。请使用以下输入项来控制风险：
* `safety-strategy`（默认为 `drop-sudo`）：在运行 Codex 前移除 `sudo` 权限。此操作对作业而言是不可逆的，并且能保护内存中的密钥。在 Windows 上，您必须设置 `safety-strategy: unsafe`。
* `unprivileged-user`：将 `safety-strategy: unprivileged-user` 与 `codex-user` 配合使用，以特定账户运行 Codex。确保该用户可以读写检出的仓库（有关所有权修复，请参阅 `.cache/codex-action/examples/unprivileged-user.yml`）。
* `read-only`：防止 Codex 修改文件或使用网络，但它仍会在提升的权限下运行。不要仅仅依赖 `read-only` 来保护密钥。
* `sandbox`：限制 Codex 自身的文件系统和网络访问。选择能完成任务的最小范围选项。
* `allow-users` 和 `allow-bots`：限制哪些人可以触发工作流。默认情况下只有拥有写入权限的用户才能运行该 Action；请明确列出其他受信任的账户，或留空以使用默认行为。
## 捕获输出
该 Action 通过 `final-message` 输出返回最后一条 Codex 消息。您可以将其映射到作业输出（如上所示），或在后续步骤中直接处理。如果您希望收集运行器的完整记录，请将 `output-file` 与上传工件功能结合使用。当需要结构化数据时，请通过 `codex-args` 传递 `--output-schema` 以强制生成 JSON 格式。
## 安全检查清单
* 限制启动工作流的人员。优先使用受信任的事件或明确的审批，而不是允许所有人针对您的仓库运行 Codex。
* 对来自拉取请求、提交信息或 Issue 内容的提示词输入进行清理，以防止提示词注入。在将内容交给 Codex 前，检查 HTML 注释或隐藏文本。
* 通过将 `safety-strategy` 保持在 `drop-sudo`，或将 Codex 迁移到非特权用户来保护您的 `OPENAI_API_KEY`。切勿在多租户运行器上将 Action 设置为 `unsafe` 模式。
* 将 Codex 作为作业的最后一步运行，以确保后续步骤不会继承任何意外的状态变更。
* 如果您怀疑代理日志或 Action 输出泄露了密钥材料，请立即轮换密钥。
## 故障排除
* **您同时设置了 prompt 和 prompt-file**：移除重复的输入项，确保仅提供一个来源。
* **responses-api-proxy 未写入服务器信息**：确认 API 密钥存在且有效；代理仅在您提供 `openai-api-key` 时启动。
* **预期移除 `sudo`，但 `sudo` 仍然成功**：确保没有早期步骤恢复了 `sudo`，且运行器系统为 Linux 或 macOS。尝试使用全新的作业重新运行。
* **`drop-sudo` 后出现权限错误**：在 Action 运行前授予写入权限（例如使用 `chmod -R g+rwX "$GITHUB_WORKSPACE"`，或使用非特权用户模式）。
* **未经授权的触发被拦截**：如果您需要允许默认写入协作者之外的服务账户，请调整 `allow-users` 或 `allow-bots` 输入项。