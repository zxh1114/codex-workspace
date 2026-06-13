复制页面
在执行任何工作之前，Codex 会读取 `AGENTS.md` 文件。通过将全局指导与特定于项目的覆盖配置（overrides）相结合，无论您打开哪个存储库，每次任务开始时都能保持一致的预期。
## Codex 如何发现指导信息
Codex 在启动时（每次运行一次；在 TUI 中通常意味着每次启动会话时）构建指令链。发现过程遵循以下优先级顺序：
1. **全局范围：**在您的 Codex 主目录中（默认为 `~/.codex`，除非您设置了 `CODEX_HOME`），如果存在 `AGENTS.override.md`，Codex 会读取它。否则，Codex 会读取 `AGENTS.md`。Codex 仅在此层级使用第一个非空文件。
2. **项目范围：**从项目根目录（通常是 Git 根目录）开始，Codex 会向下遍历到您当前的工作目录。如果 Codex 找不到项目根目录，它仅检查当前目录。在路径上的每个目录中，它会检查 `AGENTS.override.md`，然后是 `AGENTS.md`，以及 `project_doc_fallback_filenames` 中的任何备用名称。每个目录最多包含一个文件。
3. **合并顺序：**Codex 从根目录向下串联文件，并用空行连接它们。距离您当前目录越近的文件会覆盖之前的指导，因为它们出现在组合提示词的末尾。
Codex 会跳过空文件，并在组合大小达到 `project_doc_max_bytes`（默认 32 KiB）定义的限制后停止添加文件。有关这些参数的详细信息，请参阅 [项目指令发现](/codex/config-advanced#project-instructions-discovery)。当达到上限时，请调高限制或将指令拆分到嵌套目录中。
## 创建全局指导
在您的 Codex 主目录中创建持久的默认设置，以便每个存储库都能继承您的工作约定。
1. 确保目录存在
```
mkdir -p ~/.codex
```
2. 使用可重用的偏好设置创建 `~/.codex/AGENTS.md`
```
# ~/.codex/AGENTS.md
## Working agreements
- Always run `npm test` after modifying JavaScript files.
- Prefer `pnpm` when installing dependencies.
- Ask for confirmation before adding new production dependencies.
```
3. 在任意位置运行 Codex 以确认它加载了该文件
```
codex --ask-for-approval never "Summarize the current instructions."
```
预期：Codex 在提出工作建议之前会引用 `~/.codex/AGENTS.md` 中的项目。
当您需要临时全局覆盖而不删除基础文件时，请使用 `~/.codex/AGENTS.override.md`。移除覆盖即可恢复共享指导。
## 层叠项目指令
存储库级的文件使 Codex 了解项目规范，同时仍能继承您的全局默认设置。
1. 在您的存储库根目录中，添加一个涵盖基本设置的 `AGENTS.md`
```
# AGENTS.md
## Repository expectations
- Run `npm run lint` before opening a pull request.
- Document public utilities in `docs/` when you change behavior.
```
2. 当特定团队需要不同规则时，在嵌套目录中添加覆盖。例如，在 `services/payments/` 内部创建 `AGENTS.override.md`
```
# services/payments/AGENTS.override.md
## Payments service rules
- Use `make test-payments` instead of `npm test`.
- Never rotate API keys without notifying the security channel.
```
3. 从 payments 目录启动 Codex
```
codex --cd services/payments --ask-for-approval never "List the instruction sources you loaded."
```
预期：Codex 首先报告全局文件，其次是存储库根目录的 `AGENTS.md`，最后是 payments 的覆盖文件。
Codex 一旦到达您当前目录就会停止搜索，因此请将覆盖文件尽可能放置在靠近特定工作的地方。
以下是您添加全局文件和特定于 payments 的覆盖后的示例存储库
* AGENTS.md    存储库预期
* services/  
+ payments/  
- AGENTS.md    因存在覆盖文件而被忽略
- AGENTS.override.md    Payments 服务规则
- README.md
+ search/  
- AGENTS.md
- …
## 自定义备用文件名
如果您的存储库已经使用不同的文件名（例如 `TEAM_GUIDE.md`），请将其添加到备用列表中，以便 Codex 将其视为指令文件。
1. 编辑您的 Codex 配置
```
# ~/.codex/config.toml
project_doc_fallback_filenames = ["TEAM_GUIDE.md", ".agents.md"]
project_doc_max_bytes = 65536
```
2. 重启 Codex 或运行新命令，以便加载更新后的配置。
现在 Codex 会按此顺序检查每个目录：`AGENTS.override.md`、`AGENTS.md`、`TEAM_GUIDE.md`、`.agents.md`。不在列表中的文件名将被忽略。更大的字节限制允许在截断之前包含更多的组合指导。
设置备用列表后，Codex 会将备用文件视为指令
* TEAM\_GUIDE.md    通过备用列表检测到
* .agents.md    根目录中的备用文件
* support/  
+ AGENTS.override.md    覆盖备用指导
+ playbooks/  
- …
当您需要不同的配置文件（例如用于项目特定的自动化用户）时，请设置 `CODEX_HOME` 环境变量。
```
CODEX_HOME=$(pwd)/.codex codex exec "List active instruction sources"
```
预期：输出列出相对于自定义 `.codex` 目录的文件。
## 验证您的设置
* 在存储库根目录中运行 `codex --ask-for-approval never "Summarize the current instructions."`。Codex 应该按优先级顺序回显来自全局和项目文件的指导。
* 使用 `codex --cd subdir --ask-for-approval never "Show which instruction files are active."` 来确认嵌套覆盖是否替换了更广泛的规则。
* 如果您需要审计 Codex 加载了哪些指令文件，请在会话结束后检查 `~/.codex/log/codex-tui.log`（或已启用的 `session-*.jsonl` 文件）。
* 如果指令看起来已过时，请在目标目录中重启 Codex。Codex 在每次运行（以及每个 TUI 会话开始时）都会重新构建指令链，因此无需手动清除缓存。
## 排查发现问题
* **无法加载任何内容：**验证您是否在预期的存储库中，并且 `codex status` 是否报告了您预期的工作区根目录。确保指令文件包含内容；Codex 会忽略空文件。
* **出现错误的指导：**查找目录树中更高层级或 Codex 主目录下的 `AGENTS.override.md`。重命名或删除覆盖文件以回退到常规文件。
* **Codex 忽略备用名称：**确认您在 `project_doc_fallback_filenames` 中列出的名称没有拼写错误，然后重启 Codex 以使更新后的配置生效。
* **指令被截断：**调高 `project_doc_max_bytes` 或将大文件拆分到嵌套目录中，以保持关键指导完整。
* **配置文件混淆：**在启动 Codex 之前运行 `echo $CODEX_HOME`。非默认值会指向与您编辑的不同的主目录。
## 后续步骤
* 访问官方 [AGENTS.md](https://agents.md) 网站以获取更多信息。
* 查看 [Prompting Codex](/codex/prompting) 以获取与持久指导搭配良好的对话模式。