复制页面
斜杠命令让您能以键盘优先的方式快速控制 Codex。在编辑器中输入 `/` 即可打开斜杠弹出菜单，选择一个命令，Codex 就会执行诸如切换模型、调整权限或总结长对话等操作，而无需离开终端。
本指南将向您展示如何：
* 为任务找到合适的内置斜杠命令
* 使用 `/model`、`/fast`、`/personality`、`/permissions`、`/approve`、`/raw`、`/agent` 和 `/status` 等命令来引导活跃会话
## 内置斜杠命令
Codex 附带以下命令。打开斜杠弹出菜单并开始输入命令名称即可筛选列表。
当任务正在运行时，您可以输入斜杠命令并按下 `Tab` 键将其排入队列，以在下一轮运行。Codex 会在运行排队的斜杠命令时进行解析，因此命令菜单和错误信息会在当前轮次结束后显示。在排队命令之前，斜杠补全功能依然有效。
| 命令 | 目的 | 使用时机 |
| --- | --- | --- |
| [`/permissions`](#update-permissions-with-permissions) | 设置 Codex 在无需提前询问的情况下可以执行的操作。 | 在会话中途放宽或收紧审批要求，例如在“自动”和“只读”模式间切换。 |
| [`/ide`](#include-ide-context-with-ide) | 包含已打开的文件、当前选定内容以及其他 IDE 上下文。 | 将编辑器上下文引入下一次提示中，无需重复解释 IDE 中打开了什么。 |
| [`/keymap`](#remap-tui-shortcuts-with-keymap) | 重映射 TUI 键盘快捷键。 | 在 `config.toml` 中检查并持久化自定义快捷键绑定。 |
| [`/vim`](#toggle-vim-mode-with-vim) | 切换编辑器的 Vim 模式。 | 在 Vim 普通/插入模式行为与默认编辑器编辑模式之间切换。 |
| [`/sandbox-add-read-dir`](#grant-sandbox-read-access-with-sandbox-add-read-dir) | 授予沙箱对额外目录的读取权限（仅限 Windows）。 | 解锁需要读取当前可读根目录之外的绝对目录路径的命令。 |
| [`/agent`](#switch-agent-threads-with-agent) | 切换活跃的代理线程。 | 检查或继续在已生成的子代理线程中工作。 |
| [`/apps`](#browse-apps-with-apps) | 浏览应用（连接器）并将其插入提示词中。 | 在要求 Codex 使用应用之前，将其作为 `$app-slug` 附加。 |
| [`/plugins`](#browse-plugins-with-plugins) | 浏览已安装和可发现的插件。 | 检查插件工具、安装建议的插件或管理插件可用性。 |
| [`/hooks`](#review-hooks-with-hooks) | 查看生命周期钩子。 | 检查已配置的钩子，信任新钩子或已更改的钩子，或在未托管的钩子运行前将其禁用。 |
| [`/clear`](#clear-the-terminal-and-start-a-new-chat-with-clear) | 清空终端并开始新的聊天。 | 当您想重新开始时，同时重置可视界面和对话。 |
| [`/compact`](#keep-transcripts-lean-with-compact) | 总结可视对话以释放 Token。 | 在长任务运行后使用，以便 Codex 保留关键点而不超出上下文窗口。 |
| [`/copy`](#copy-the-latest-response-with-copy) | 复制最新完成的 Codex 输出。 | 无需手动选择即可获取最近完成的响应或计划文本。您也可以按下 `Ctrl+O`。 |
| [`/diff`](#review-changes-with-diff) | 显示 Git 差异，包括 Git 尚未跟踪的文件。 | 在提交或运行测试之前审查 Codex 的编辑内容。 |
| [`/exit`](#exit-the-cli-with-quit-or-exit) | 退出 CLI（与 `/quit` 相同）。 | 拼写替代项；两个命令都会退出会话。 |
| [`/experimental`](#toggle-experimental-features-with-experimental) | 切换实验性功能。 | 从 CLI 启用可选功能，如子代理。 |
| [`/approve`](#approve-an-auto-review-denial-with-approve) | 批准一次最近被自动审查拒绝的重试。 | 重试被自动审查员拒绝的命令或操作。 |
| [`/memories`](#configure-memories-with-memories) | 配置内存使用和生成。 | 在不离开 TUI 的情况下开启或关闭内存注入或内存生成。 |
| [`/skills`](#use-skills-with-skills) | 浏览并使用技能。 | 通过选择相关的本地技能来改善特定任务的行为。 |
| [`/hooks`](#view-lifecycle-hooks-with-hooks) | 查看和管理生命周期钩子。 | 检查加载到当前会话中的钩子配置。 |
| [`/feedback`](#send-feedback-with-feedback) | 将日志发送给 Codex 维护人员。 | 报告问题或与支持团队分享诊断信息。 |
| [`/init`](#generate-agentsmd-with-init) | 在当前目录中生成 `AGENTS.md` 脚手架。 | 为正在工作的存储库或子目录捕获持久化指令。 |
| [`/logout`](#sign-out-with-logout) | 退出 Codex 登录。 | 在共享机器上使用时清除本地凭据。 |
| [`/mcp`](#list-mcp-tools-with-mcp) | 列出已配置的模型上下文协议 (MCP) 工具。 | 检查 Codex 在会话期间可以调用哪些外部工具；添加 `verbose` 以获取服务器详情。 |
| [`/mention`](#highlight-files-with-mention) | 将文件附加到对话中。 | 指示 Codex 下一步检查特定的文件或文件夹。 |
| [`/model`](#set-the-active-model-with-model) | 选择活跃模型（以及推理能力，如果可用）。 | 在运行任务前，在通用模型 (`gpt-4.1-mini`) 和深度推理模型间切换。 |
| [`/fast`](#toggle-fast-mode-with-fast) | 当模型目录提供快速服务层级时，切换该层级。 | 开启或关闭当前模型的快速层级，或检查线程是否正在使用它。 |
| [`/plan`](#switch-to-plan-mode-with-plan) | 切换到计划模式，并可选择发送提示词。 | 在开始实施工作前，要求 Codex 提出执行计划。 |
| [`/goal`](#set-or-view-a-task-goal-with-goal) | 设置、暂停、恢复、查看或清除任务目标。 | 给 Codex 一个持久化目标，以便在运行更大任务时进行跟踪。 |
| [`/personality`](#set-a-communication-style-with-personality) | 选择响应的交流风格。 | 在不更改说明的情况下，使 Codex 更简洁、更具解释性或更具协作性。 |
| [`/ps`](#check-background-terminals-with-ps) | 显示实验性后台终端及其近期输出。 | 无需离开主对话记录即可检查长时间运行的命令。 |
| [`/stop`](#stop-background-terminals-with-stop) | 停止所有后台终端。 | 取消由当前会话启动的后台终端工作。 |
| [`/fork`](#fork-the-current-conversation-with-fork) | 将当前对话分支到一个新线程中。 | 分支活跃会话以探索新方案，而不丢失当前对话记录。 |
| [`/side`](#start-a-side-conversation-with-side) | 开启临时的侧边对话。 | 在不打断主线程记录的情况下进行针对性的后续提问。 |
| [`/raw`](#toggle-raw-scrollback-with-raw) | 切换原始回滚模式。 | 在审查长输出时，使终端的选择和复制格式更简单。 |
| [`/resume`](#resume-a-saved-conversation-with-resume) | 从您的会话列表中恢复已保存的对话。 | 无需从头开始，从之前的 CLI 会话继续工作。 |
| [`/new`](#start-a-new-conversation-with-new) | 在同一个 CLI 会话内开启新对话。 | 当您想在同一个代码库中获得新提示词时，在不离开 CLI 的情况下重置聊天上下文。 |
| [`/quit`](#exit-the-cli-with-quit-or-exit) | 退出 CLI。 | 立即离开会话。 |
| [`/review`](#ask-for-a-working-tree-review-with-review) | 要求 Codex 审查您的工作树。 | 在 Codex 完成工作后或当您想对本地更改进行二次确认时运行。 |
| [`/status`](#inspect-the-session-with-status) | 显示会话配置和 Token 使用情况。 | 确认活跃模型、审批策略、可写根目录和剩余上下文容量。 |
| [`/debug-config`](#inspect-config-layers-with-debug-config) | 打印配置层和需求诊断信息。 | 调试优先级和策略需求，包括实验性的网络约束。 |
| [`/statusline`](#configure-footer-items-with-statusline) | 交互式配置 TUI 状态栏字段。 | 选择并重新排序底部项（模型/上下文/限制/git/token/会话）并持久化到 config.toml。 |
| [`/title`](#configure-terminal-title-items-with-title) | 交互式配置终端窗口或标签页标题字段。 | 选择并重新排序标题项，如项目、状态、线程、分支、模型和任务进度。 |
| [`/theme`](#choose-a-syntax-theme-with-theme) | 选择语法高亮主题。 | 预览并持久化终端语法高亮主题。 |
`/quit` 和 `/exit` 均会退出 CLI。请仅在保存或提交重要工作后使用它们。
使用 `/permissions` 调整 Codex 在无需询问时可执行的操作。仅在需要重试近期被自动审查拒绝的操作时才使用 `/approve`。
## 使用斜杠命令控制您的会话
以下工作流可在不重启 Codex 的情况下保持会话正常进行。
### 使用 `/model` 设置活跃模型
1. 启动 Codex 并打开编辑器。
2. 输入 `/model` 并按回车键。
3. 从弹出菜单中选择模型，如 `gpt-4.1-mini` 或 `gpt-4.1`。
预期结果：Codex 在对话记录中确认新模型。运行 `/status` 以验证更改。
### 使用 `/fast` 切换快速模式
1. 输入 `/fast on`、`/fast off` 或 `/fast status`。
2. 如果您希望设置持久化，在 Codex 询问保存时确认更新。
预期结果：Codex 会报告当前模型在该线程中的快速服务层级是开启还是关闭。在 TUI 底部栏中，您也可以通过 `/statusline` 显示快速模式状态项。
快速层级命令由目录驱动。如果当前模型未声明快速层级，Codex 将不会显示 `/fast`。
### 使用 `/personality` 设置交流风格
使用 `/personality` 在不重写提示词的情况下更改 Codex 的交流方式。
1. 在活跃对话中，输入 `/personality` 并按回车键。
2. 从弹出菜单中选择一种风格。
预期结果：Codex 在对话记录中确认新风格，并将其用于该线程后续的响应中。
Codex 支持 `friendly`（友好）、`pragmatic`（务实）和 `none`（无）个性。使用 `none` 禁用个性化指令。
如果活跃模型不支持个性化指令，Codex 会隐藏此命令。
### 使用 `/plan` 切换到计划模式
1. 输入 `/plan` 并按回车键，将活跃对话切换至计划模式。
2. 可选：提供内联提示文本（例如：`/plan Propose a migration plan for this service`）。
3. 在使用内联 `/plan` 参数时，您可以粘贴内容或附加图像。
预期结果：Codex 进入计划模式，并将您的可选内联提示作为第一个规划请求。
当任务已在运行时，`/plan` 暂时不可用。
### 使用 `/goal` 设置或查看任务目标
1. 输入 `/goal <objective>` 设置目标，例如 `/goal Finish the migration and keep tests green`。
2. 输入 `/goal` 查看当前目标。
3. 使用 `/goal pause`、`/goal resume` 或 `/goal clear` 来暂停、恢复或移除它。
预期结果：Codex 将目标附加到活跃线程，并保持跟踪直至工作完成。
目标描述必须非空且不超过 4,000 个字符。如需更长的指令，请将详细信息放入文件中并让目标指向该文件。
### 使用 `/experimental` 切换实验性功能
1. 输入 `/experimental` 并按回车键。
2. 切换您想要的功能（例如：应用或智能审批），然后根据提示重启 Codex。
预期结果：Codex 将您的功能选择保存到配置中，并在重启时应用。
### 使用 `/approve` 批准被拒绝的自动审查
当自动审查拒绝了近期操作，且您希望 Codex 重试一次时，使用 `/approve`。
1. 输入 `/approve`。
2. 当 Codex 显示相关的被拒绝操作时确认重试。
预期结果：Codex 在当前会话策略下重试该被拒绝操作一次。
### 使用 `/memories` 配置记忆功能
1. 输入 `/memories`。
2. 选择 Codex 是否应该使用现有记忆、生成新记忆或禁用记忆行为。
预期结果：Codex 更新未来会话的相关记忆设置。
### 使用 `/skills` 使用技能
1. 输入 `/skills`。
2. 选择您希望 Codex 应用的技能。
预期结果：Codex 插入选定的技能上下文，以便下一次请求遵循该技能的说明。
### 使用 `/hooks` 查看生命周期钩子
1. 输入 `/hooks`。
2. 审查已加载的生命周期钩子配置。
预期结果：Codex 显示当前会话中可以运行的钩子。
### 使用 `/clear` 清空终端并开始新聊天
1. 输入 `/clear` 并按回车键。
预期结果：Codex 清空终端、重置可视对话记录，并在同一个 CLI 会话中开始新的聊天。
与 `Ctrl`+`L` 不同，`/clear` 会开启新的对话。
`Ctrl`+`L` 仅清空终端视图并保留当前聊天。任务进行中时，Codex 会禁用这两个操作。
### 使用 `/permissions` 更新权限
1. 输入 `/permissions` 并按回车键。
2. 选择符合您舒适度的审批预设，例如用于自主运行的 `Auto` 或用于审查编辑的 `Read Only`。
预期结果：Codex 宣布更新后的策略。未来的操作将遵守该审批模式，直至您再次更改。
### 使用 `/ide` 包含 IDE 上下文
1. 输入 `/ide`。
2. 如果您希望解释 Codex 如何处理当前 IDE 选择或打开的文件，可以添加可选的内联文本。
预期结果：Codex 在下一个提示词中包含可用的 IDE 上下文。
### 使用 `/vim` 切换 Vim 模式
1. 输入 `/vim`。
2. 在编辑器中继续编辑。
预期结果：Codex 切换当前会话的编辑器 Vim 模式。要将 Vim 模式设为新会话的默认模式，请在 `config.toml` 中设置 `tui.vim_mode_default = true`。
### 使用 `/copy` 复制最新响应
1. 输入 `/copy` 并按回车键。
预期结果：Codex 将最近完成的 Codex 输出复制到您的剪贴板。
如果某轮任务仍在运行，`/copy` 会使用最近完成的输出而不是正在进行的响应。该命令在首次完成输出之前以及回滚后立即不可用。
您也可以在主 TUI 界面按下 `Ctrl`+`O` 来复制最近完成的响应，而无需打开斜杠命令菜单。
### 使用 `/raw` 切换原始回滚
1. 输入 `/raw`、`/raw on` 或 `/raw off`。
预期结果：Codex 切换原始回滚模式，使终端的选择和复制更直接。您也可以使用默认的 `Alt`+`R` 绑定，或在 `config.toml` 中将 `tui.raw_output_mode = true` 设置为默认值。
### 使用 `/sandbox-add-read-dir` 授予沙箱读取权限
此命令仅在 Windows 上原生运行 CLI 时可用。
1. 输入 `/sandbox-add-read-dir C:\absolute\directory\path` 并按回车键。
2. 确认路径是现有的绝对目录。
预期结果：Codex 刷新 Windows 沙箱策略，并为后续在沙箱中运行的命令授予对该目录的读取权限。
### 使用 `/status` 检查会话
1. 在任何对话中，输入 `/status`。
2. 查看活跃模型、审批策略、可写根目录和当前 Token 使用情况的输出。
预期结果：您会看到类似 `codex status` 在 shell 中打印的总结，确认 Codex 运行在预期的位置。
### 使用 `/debug-config` 检查配置层
1. 输入 `/debug-config`。
2. 查看配置层顺序（优先级最低在前）、开启/关闭状态和策略来源的输出。
预期结果：Codex 打印层诊断信息以及策略详情，例如配置后的 `allowed_approval_policies`、`allowed_sandbox_modes`、`mcp_servers`、`rules`、`enforce_residency` 和 `experimental_network`。
使用此输出调试为什么实际生效的设置与 `config.toml` 不同。
### 使用 `/statusline` 配置底部栏项
1. 输入 `/statusline`。
2. 使用选择器切换并重新排序条目，然后确认。
预期结果：底部状态栏立即更新并持久化到 `config.toml` 中的 `tui.status_line`。
可用的状态栏条目包括模型、模型+推理、上下文统计、速率限制、git 分支、Token 计数器、会话 ID、当前目录/项目根目录和 Codex 版本。
### 使用 `/title` 配置终端标题条目
1. 输入 `/title`。
2. 使用选择器切换并重新排序条目，然后确认。
预期结果：终端窗口或标签页标题立即更新并持久化到 `config.toml` 中的 `tui.terminal_title`。
可用的标题条目包括应用名称、项目、旋转器、状态、线程、git 分支、模型和任务进度。
### 使用 `/theme` 选择语法主题
1. 输入 `/theme`。
2. 从选择器中预览主题，然后确认。
预期结果：Codex 更新语法高亮并将选择持久化到 `config.toml` 中的 `tui.theme`。
### 使用 `/keymap` 重映射 TUI 快捷键
使用 `/keymap` 检查、更新并持久化 TUI 的键盘快捷键绑定。
1. 输入 `/keymap`。
2. 选择您想要更改的快捷键上下文和操作。
3. 输入新绑定或删除现有绑定。
预期结果：Codex 更新活跃快捷键映射并将自定义绑定写入 `config.toml` 中的 `tui.keymap`。
键绑定使用诸如 `ctrl-a`、`shift-enter` 和 `page-down` 的名称。上下文特定的绑定会覆盖 `tui.keymap.global`；空的绑定列表会取消该操作的绑定。
### 使用 `/ps` 检查后台终端
1. 输入 `/ps`。
2. 审查后台终端列表及其状态。
预期结果：Codex 显示每个后台终端的命令以及最多三行最近的非空输出，以便您一目了然地评估进度。
当 `unified_exec` 被使用时，后台终端会出现；否则列表可能为空。
### 使用 `/stop` 停止后台终端
1. 输入 `/stop`。
2. 如果 Codex 在停止列出的终端前询问，请确认。
预期结果：Codex 停止当前会话的所有后台终端。`/clean` 依然可用作 `/stop` 的别名。
### 使用 `/compact` 保持简洁的对话记录
1. 在漫长的交流后，输入 `/compact`。
2. 当 Codex 提议总结迄今为止的对话时进行确认。
预期结果：Codex 用简明扼要的总结替换早期的对话轮次，释放上下文空间并保留关键细节。
### 使用 `/diff` 审查更改
1. 输入 `/diff` 以检查 Git 差异。
2. 在 CLI 内滚动输出以审查编辑和新增的文件。
预期结果：Codex 显示您已暂存的更改、尚未暂存的更改以及 Git 尚未开始跟踪的文件，以便您决定保留哪些内容。
### 使用 `/mention` 突出显示文件
1. 输入 `/mention` 后跟路径，例如 `/mention src/lib/api.ts`。
2. 从弹出菜单中选择匹配结果。
预期结果：Codex 将文件添加到对话中，确保后续轮次能直接引用它。
### 使用 `/new` 开启新对话
1. 输入 `/new` 并按回车键。
预期结果：Codex 在同一个 CLI 会话中开启新对话，以便您在不离开终端的情况下切换任务。
与 `/clear` 不同，`/new` 不会先清空当前终端视图。
### 使用 `/resume` 恢复已保存的对话
1. 输入 `/resume` 并按回车键。
2. 从已保存会话的选择器中选择您想要的会话。
预期结果：Codex 重新加载所选对话的记录，以便您接着之前的进度继续工作，同时保持原始历史完整。
### 使用 `/fork` 分支当前对话
1. 输入 `/fork` 并按回车键。
预期结果：Codex 将当前对话克隆为一个具有新 ID 的新线程，保持原始记录不被修改，以便您并行探索替代方案。
如果您需要分支一个已保存的会话而非当前会话，请在终端运行 `codex fork` 打开会话选择器。
### 使用 `/side` 开启侧边对话
使用 `/side` 从当前对话开启临时分支，而无需离开主要任务。
1. 输入 `/side` 打开侧边对话。
2. 可选：添加内联文本，例如 `/side Check whether this plan has an obvious risk`。
3. 在专注的侧线工作完成后返回父线程。
预期结果：Codex 打开一个对话记录独立于父线程的侧边对话。当您处于侧边模式时，TUI 继续显示父线程状态，以便您观察主任务是否仍在运行。
`/side` 在另一个侧边对话内部以及审查模式期间不可用。
### 使用 `/init` 生成 `AGENTS.md`
1. 在您希望 Codex 查找持久化指令的目录中运行 `/init`。
2. 审查生成的 `AGENTS.md`，并对其进行编辑以符合您的存储库规范。
预期结果：Codex 创建一个 `AGENTS.md` 脚手架，您可以对其进行完善并提交，供未来会话使用。
### 使用 `/review` 请求审查工作树
1. 输入 `/review`。
2. 如果您想检查确切的文件更改，请在后面跟上 `/diff`。
预期结果：Codex 总结在您的工作树中发现的问题，重点关注行为变化和缺失的测试。它使用当前会话的模型，除非您在 `config.toml` 中设置了 `review_model`。
### 使用 `/mcp` 列出 MCP 工具
1. 输入 `/mcp`。
2. 审查列表以确认哪些 MCP 服务器和工具可用。
预期结果：您会看到 Codex 在此会话中可以调用的已配置模型上下文协议 (MCP) 工具。
使用 `/mcp verbose` 以包含详细的服务器诊断信息。如果您传入除 `verbose` 以外的任何内容，Codex 会显示命令用法。
### 使用 `/apps` 浏览应用
1. 输入 `/apps`。
2. 从列表中选择一个应用。
预期结果：Codex 将应用提及项作为 `$app-slug` 插入编辑器中，以便您可以立即要求 Codex 使用它。
### 使用 `/plugins` 浏览插件
1. 输入 `/plugins`。
2. 选择一个市场标签页，然后挑选一个插件以检查其功能或可用操作。
预期结果：Codex 打开插件浏览器，以便您可以查看已安装的插件、配置允许的发现插件以及已安装插件的状态。在已安装的插件上按 `Space` 键切换其启用状态。
### 使用 `/hooks` 审查钩子
1. 输入 `/hooks`。
2. 选择一个钩子事件以检查匹配的处理程序。
3. 根据需要信任、禁用或重新启用非托管钩子。
预期结果：Codex 打开钩子浏览器，以便您可以审查已配置的生命周期钩子。托管钩子显示为“已托管”，无法从用户钩子浏览器中禁用。
### 使用 `/agent` 切换代理线程
1. 输入 `/agent` 并按回车键。
2. 从选择器中选择您想要的线程。
预期结果：Codex 切换活跃线程，以便您可以检查或继续该代理的工作。
### 使用 `/feedback` 发送反馈
1. 输入 `/feedback` 并按回车键。
2. 按照提示包含日志或诊断信息。
预期结果：Codex 收集所请求的诊断信息并将其提交给维护人员。
### 使用 `/logout` 退出登录
1. 输入 `/logout` 并按回车键。
预期结果：Codex 清除当前用户会话的本地凭据。
### 使用 `/quit` 或 `/exit` 退出 CLI
1. 输入 `/quit` (或 `/exit`) 并按回车键。
预期结果：Codex 立即退出。请先保存或提交任何重要的工作。