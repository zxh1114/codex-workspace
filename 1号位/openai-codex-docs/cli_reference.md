复制页面
## 如何阅读本参考手册
本页面收录了所有已记录的 Codex CLI 命令和标志。使用交互式表格按键名或描述进行搜索。每个部分都指出了该选项是稳定版还是实验版，并指出了存在风险的组合。
CLI 大部分默认设置继承自 `~/.codex/config.toml`。你在命令行传递的任何 `-c key=value` 重写设置在本次调用中具有优先权。更多信息请参阅[配置基础](/codex/config-basic#configuration-precedence)。
## 全局标志
这些选项适用于基础的 `codex` 命令，并会传播到每个子命令，除非下方另有说明。运行子命令时，请将全局标志放在其后（例如 `codex exec --oss ...`），以便 Codex 按预期应用它们。
## 命令概览
“成熟度”列使用了如 Experimental（实验版）、Beta（测试版）和 Stable（稳定版）等标签。关于如何解读这些标签，请参阅[功能成熟度](/codex/feature-maturity)。
## 命令详情
### `codex` (交互模式)
在不带子命令的情况下运行 `codex` 将启动交互式终端 UI (TUI)。代理接受上述全局标志以及图像附件。Web 搜索默认为缓存模式；使用 `--search` 可切换到实时浏览。对于低摩擦的本地工作，请使用 `--sandbox workspace-write --ask-for-approval on-request`。
使用 `--remote ws://主机:端口` 或 `--remote wss://主机:端口` 将 TUI 连接到已通过 `codex app-server --listen ws://IP:端口` 启动的应用服务器。如果服务器需要 bearer 令牌进行 WebSocket 身份验证，请添加 `--remote-auth-token-env <环境变量>`。
### `codex app-server`
在本地启动 Codex 应用服务器。这主要用于开发和调试，可能会在不另行通知的情况下更改。
`codex app-server --listen stdio://` 保持默认的 JSONL-over-stdio 行为。`--listen ws://IP:端口` 启用应用服务器客户端的 WebSocket 传输。服务器接受 `ws://` 监听 URL；当客户端使用 `wss://` 连接时，请使用 TLS 终止或安全代理。使用 `--listen unix://` 在 Codex 的默认 Unix 套接字上接受 WebSocket 握手，或使用 `--listen unix:///absolute/path.sock` 指定套接字路径。如果为客户端绑定生成架构，请添加 `--experimental` 以包含受限字段和方法。
### `codex remote-control`
确保应用服务器守护进程在启用远程控制支持的情况下运行。托管远程控制客户端和 SSH 远程工作流使用此命令；当你构建本地协议客户端时，它不能替代 `codex app-server --listen`。
### `codex app`
在 macOS 或 Windows 上从终端启动 Codex Desktop。在 macOS 上，Codex 可以打开特定的工作区路径；在 Windows 上，Codex 会打印出待打开的路径。
`codex app` 会打开已安装的 Codex Desktop 应用，如果找不到则启动安装程序。在 macOS 上，Codex 会打开提供的工作区路径；在 Windows 上，它会在安装完成后打印出待打开的路径。
### `codex debug app-server send-message-v2`
使用内置的应用服务器测试客户端通过 app-server 的 V2 线程/轮次流程发送一条消息。
此调试流程以 `experimentalApi: true` 初始化，启动一个线程，发送一轮消息，并流式传输服务器通知。可用于在本地重现和检查应用服务器协议行为。
### `codex debug models`
将 Codex 所见到的原始模型目录作为 JSON 打印出来。
当你只想检查当前二进制文件内置的目录，而不从远程模型端点刷新时，请使用 `--bundled`。
### `codex apply`
将 Codex 云任务的最新差异应用到本地仓库。你必须完成身份验证并拥有该任务的访问权限。
Codex 会打印已修补的文件，如果 `git apply` 失败（例如因冲突），则会以非零状态码退出。
### `codex cloud`
在终端与 Codex 云任务交互。默认命令会打开一个交互式选择器；`codex cloud exec` 直接提交任务，`codex cloud list` 返回最近的任务以供脚本编写或快速查看。
身份验证遵循主 CLI 的凭据。如果任务提交失败，Codex 将以非零状态码退出。
#### `codex cloud list`
列出最近的云任务，支持可选的过滤和分页。
纯文本输出会打印任务 URL 以及状态详细信息。自动化请使用 `--json`。JSON 有效载荷包含一个 `tasks` 数组以及一个可选的 `cursor` 值。每个任务包含 `id`、`url`、`title`、`status`、`updated_at`、`environment_id`、`environment_label`、`summary`、`is_review` 和 `attempt_total`。
### `codex completion`
生成 shell 补全脚本并将输出重定向到适当位置，例如 `codex completion zsh > "${fpath[1]}/_codex"`。
### `codex features`
管理存储在 `~/.codex/config.toml` 中的功能标志。`enable` 和 `disable` 命令会持久化更改，使其应用于未来的会话。使用 `--profile` 启动时，Codex 会写入该配置文件而非根配置。
### `codex exec`
对于脚本或 CI 式运行，请使用 `codex exec`（或缩写 `codex e`），这些运行应在无需人工干预的情况下完成。
Codex 默认写入格式化输出。添加 `--json` 可接收换行分隔的 JSON 事件（每个状态更改一个）。可选的 `resume` 子命令允许你继续非交互式任务。使用 `--last` 可从当前工作目录选取最近的会话，或者添加 `--all` 可跨所有会话进行搜索。
### `codex execpolicy`
在保存 `execpolicy` 规则文件前进行检查。`codex execpolicy check` 接受一个或多个 `--rules` 标志（例如 `~/.codex/rules` 下的文件），并输出显示最严格决策和任何匹配规则的 JSON。添加 `--pretty` 可格式化输出。`execpolicy` 命令目前处于预览阶段。
### `codex login`
使用 ChatGPT 账户、API 密钥或访问令牌对 CLI 进行身份验证。不带标志时，Codex 会打开浏览器进行 ChatGPT OAuth 流程。
`codex login status` 在存在凭据时返回 `0`，这在自动化脚本中非常有用。
### `codex logout`
删除保存的 API 密钥和 ChatGPT 身份验证凭据。此命令不带任何标志。
### `codex mcp`
管理存储在 `~/.codex/config.toml` 中的模型上下文协议（MCP）服务器条目。
`add` 子命令支持 stdio 和可流式传输的 HTTP 传输
OAuth 操作（`login`, `logout`）仅适用于可流式传输的 HTTP 服务器（且仅在该服务器支持 OAuth 时）。
### `codex plugin marketplace`
管理插件市场源，Codex 可从中浏览和安装插件。
`codex plugin marketplace add` 接受诸如 `owner/repo` 或 `owner/repo@ref` 之类的 GitHub 简写、HTTP/HTTPS Git URL、SSH Git URL 以及本地市场根目录。使用 `--ref` 锁定 Git 引用，重复 `--sparse 路径` 可对 Git 支持的市场仓库使用稀疏检出。
`codex plugin marketplace list` 打印作用域内的市场名称和根路径，包括隐式发现的默认市场和已配置的市场快照。
### `codex mcp-server`
将 Codex 作为 MCP 服务器通过 stdio 运行，以便其他工具可以连接。此命令继承全局配置覆盖，并在下游客户端关闭连接时退出。
### `codex resume`
按 ID 继续交互式会话或恢复最近一次对话。`codex resume` 将 `--last` 限定在当前工作目录，除非你传递 `--all`。它接受与 `codex` 相同的全局标志，包括模型和沙盒覆盖。
### `codex fork`
将之前的交互式会话分叉到新线程。默认情况下，`codex fork` 打开会话选择器；添加 `--last` 可自动分叉最近的会话。
### `codex sandbox`
使用沙盒助手在 Codex 内部使用的相同策略下运行命令。
#### macOS seatbelt
#### Linux Landlock
#### 窗口
### `codex update`
当安装的发行版支持自动更新时，检查并应用 Codex CLI 更新。调试构建版本会打印消息提示你安装发行版构建。
## 标志组合与安全提示
* 对于可以留在工作区内的无人值守本地工作，请使用 `--sandbox workspace-write`；除非处于专用的沙盒虚拟机中，否则请避免使用 `--dangerously-bypass-approvals-and-sandbox`。
* 当需要授予 Codex 对更多目录的写入权限时，请优先使用 `--add-dir` 而非强制使用 `--sandbox danger-full-access`。
* 在 CI 中将 `--json` 与 `--output-last-message` 配对，以捕获机器可读的进度和最终的自然语言总结。
## 相关资源
* [Codex CLI 概览](/codex/cli)：安装、升级和快速提示。
* [配置基础](/codex/config-basic)：持久化模型和提供程序等默认设置。
* [高级配置](/codex/config-advanced)：配置文件、提供程序、沙盒调优和集成。
* [AGENTS.md](/codex/guides/agents-md)：Codex 代理能力和最佳实践的概念概览。