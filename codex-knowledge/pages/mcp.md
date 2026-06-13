复制页面
模型上下文协议 (MCP) 将模型连接到工具和上下文。使用它可让 Codex 访问第三方文档，或让其与您的浏览器或 Figma 等开发人员工具进行交互。
Codex 在 CLI 和 IDE 扩展中均支持 MCP 服务器。
## 支持的 MCP 功能
* **STDIO 服务器**：作为本地进程运行的服务器（通过命令启动）。
+ 环境变量
* **流式 HTTP 服务器**：通过特定地址访问的服务器。
+ Bearer 令牌身份验证
+ OAuth 身份验证（对于支持 OAuth 的服务器，请运行 `codex mcp login <server-name>`）
## 将 Codex 连接到 MCP 服务器
Codex 将 MCP 配置与其他 Codex 配置设置一起存储在 `config.toml` 中。默认情况下，这是 `~/.codex/config.toml`，但您也可以使用 `.codex/config.toml` 将 MCP 服务器限制在项目范围内（仅限受信任的项目）。
CLI 和 IDE 扩展共享此配置。配置好 MCP 服务器后，您可以在这两个 Codex 客户端之间切换，而无需重新进行设置。
要配置 MCP 服务器，请选择以下选项之一
1. **使用 CLI**：运行 `codex mcp` 来添加和管理服务器。
2. **编辑 `config.toml`**：直接更新 `~/.codex/config.toml`（或受信任项目中的项目级 `.codex/config.toml`）。
### 使用 CLI 进行配置
#### 添加 MCP 服务器
```
codex mcp add <server-name> --env VAR1=VALUE1 --env VAR2=VALUE2 -- <stdio server-command>
```
例如，要添加 Context7（一个用于开发者文档的免费 MCP 服务器），您可以运行以下命令
```
codex mcp add context7 -- npx -y @upstash/context7-mcp
```
#### 其他 CLI 命令
要查看所有可用的 MCP 命令，您可以运行 `codex mcp --help`。
#### 终端用户界面 (TUI)
在 `codex` TUI 中，使用 `/mcp` 查看活动中的 MCP 服务器。
### 使用 config.toml 进行配置
要对 MCP 服务器选项进行更精细的控制，请编辑 `~/.codex/config.toml`（或项目范围内的 `.codex/config.toml`）。在 IDE 扩展中，从齿轮菜单中选择 **MCP 设置 (MCP settings)** > **打开 config.toml (Open config.toml)**。
在配置文件中使用 `[mcp_servers.<server-name>]` 表配置每个 MCP 服务器。
#### STDIO 服务器
* `command`（必填）：启动服务器的命令。
* `args`（选填）：传递给服务器的参数。
* `env`（选填）：为服务器设置的环境变量。
* `env_vars`（选填）：允许并转发的环境变量。
* `cwd`（选填）：启动服务器的工作目录。
* `experimental_environment`（选填）：当远程执行器环境可用时，将其设置为 `remote` 以通过该环境启动 stdio 服务器。
`env_vars` 可以包含纯变量名或带有源（source）的对象
```
env_vars = ["LOCAL_TOKEN", { name = "REMOTE_TOKEN", source = "remote" }]
```
字符串条目和 `source = "local"` 会读取 Codex 的本地环境。`source = "remote"` 则读取远程执行器环境，并且需要远程 MCP stdio 支持。
#### 流式 HTTP 服务器
* `url`（必填）：服务器地址。
* `bearer_token_env_var`（选填）：在 `Authorization` 中发送的 Bearer 令牌的环境变量名称。
* `http_headers`（选填）：标头名称到静态值的映射。
* `env_http_headers`（选填）：标头名称到环境变量名称的映射（值将从环境中拉取）。
#### 其他配置选项
* `startup_timeout_sec`（选填）：服务器启动的超时时间（秒）。默认值：`10`。
* `tool_timeout_sec`（选填）：服务器运行工具的超时时间（秒）。默认值：`60`。
* `enabled`（选填）：设置为 `false` 可以在不删除服务器的情况下禁用它。
* `required`（选填）：设置为 `true` 可使该启用的服务器在无法初始化时导致启动失败。
* `enabled_tools`（选填）：工具白名单（允许列表）。
* `disabled_tools`（选填）：工具黑名单（拒绝列表，在 `enabled_tools` 之后应用）。
* `default_tools_approval_mode`（选填）：来自此服务器的工具的默认审批行为。支持的值包括 `auto`、`prompt` 和 `approve`。
* `tools.<tool>.approval_mode`（选填）：针对特定工具的审批行为覆盖设置。
如果您的 OAuth 提供商需要固定的回调端口，请在 `config.toml` 中设置顶级属性 `mcp_oauth_callback_port`。如果未设置，Codex 将绑定到一个临时端口。
如果您的 MCP OAuth 流程必须使用特定的回调 URL（例如，远程 Devbox 的入口 URL 或自定义回调路径），请设置 `mcp_oauth_callback_url`。Codex 将使用此值作为 OAuth 的 `redirect_uri`，同时仍将 `mcp_oauth_callback_port` 用作回调侦听端口。本地回调 URL（例如 `localhost`）会绑定在本地接口上；非本地回调 URL 会绑定在 `0.0.0.0` 上，以便回调能到达宿主机。
如果 MCP 服务器声明了 `scopes_supported`，Codex 会在 OAuth 登录期间优先使用这些服务器声明的范围。否则，Codex 会退而使用 `config.toml` 中配置的范围。
#### config.toml 示例
```
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
env_vars = ["LOCAL_TOKEN"]
[mcp_servers.context7.env]
MY_ENV_VAR = "MY_ENV_VALUE"
```
```
# Optional MCP OAuth callback overrides (used by `codex mcp login`)
mcp_oauth_callback_port = 5555
mcp_oauth_callback_url = "https://devbox.example.internal/callback"
```
```
[mcp_servers.figma]
url = "https://mcp.figma.com/mcp"
bearer_token_env_var = "FIGMA_OAUTH_TOKEN"
http_headers = { "X-Figma-Region" = "us-east-1" }
```
```
[mcp_servers.chrome_devtools]
url = "https://:3000/mcp"
enabled_tools = ["open", "screenshot"]
disabled_tools = ["screenshot"] # applied after enabled_tools
default_tools_approval_mode = "prompt"
startup_timeout_sec = 20
tool_timeout_sec = 45
enabled = true
[mcp_servers.chrome_devtools.tools.open]
approval_mode = "approve"
```
### 插件提供的 MCP 服务器
已安装的插件可以在其插件清单中捆绑 MCP 服务器。这些服务器从插件启动，因此用户配置不需要设置它们的传输命令。用户配置仍可在 `plugins.<plugin>.mcp_servers.<server>` 下控制其启用/禁用状态以及工具策略。
```
[plugins."sample@test".mcp_servers.sample]
enabled = true
default_tools_approval_mode = "prompt"
enabled_tools = ["read", "search"]
[plugins."sample@test".mcp_servers.sample.tools.search]
approval_mode = "approve"
```
## 实用的 MCP 服务器示例
MCP 服务器的列表正在不断增加。以下是一些常用的服务器
* [OpenAI Docs MCP](/learn/docs-mcp)：搜索并阅读 OpenAI 开发者文档。
* [Context7](https://github.com/upstash/context7)：连接到最新的开发者文档。
* Figma [本地](https://developers.figma.com/docs/figma-mcp-server/local-server-installation/) 和 [远程](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/)：访问您的 Figma 设计。
* [Playwright](https://npmjs.net.cn/package/@playwright/mcp)：使用 Playwright 控制和检查浏览器。
* [Chrome 开发者工具](https://github.com/ChromeDevTools/chrome-devtools-mcp/)：控制和检查 Chrome。
* [Sentry](https://docs.sentry.io/product/sentry-mcp/#codex)：访问 Sentry 日志。
* [GitHub](https://github.com/github/github-mcp-server)：管理 `git` 支持范围之外的 GitHub 操作（例如拉取请求和议题/issues）。