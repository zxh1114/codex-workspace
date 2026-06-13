复制页面
Beta 版本。权限配置文件目前正处于积极开发阶段，可能会发生变化。
权限配置文件不兼容较旧的沙盒设置。请配置 `default_permissions` 和 `[permissions]`，或者 `sandbox_mode` / `sandbox_workspace_write`，但不要同时配置。如果 `sandbox_mode` 出现在任何活跃的配置层中、您传递了 `--sandbox` 参数，或者某个配置项设置了 `sandbox_mode`，Codex 将使用这些旧的沙盒设置，而不是 `default_permissions`。
权限配置文件允许您对 Codex 代表您运行的本地命令应用最小权限边界。配置文件是一种命名策略，它结合了文件系统规则（定义命令可以读取或写入的内容）和网络规则（定义命令可以访问的目的地）。
使用配置文件可以让 Codex 获得当前任务所需的足够访问权限，而无需授予对您的机器或网络的广泛访问权限。例如，只读配置文件可以允许 Codex 在不编辑的情况下检查项目，而具备写入能力的配置文件可以将编辑权限限制在选定的工作区根目录下。
本地权限配置文件在 macOS、Linux、WSL 和原生 Windows 上受支持。特定平台的执行细节和注意事项见[安全限制](#security-limitations)。
有关 Codex 云网络设置，请参阅[互联网访问](/codex/cloud/internet-access)。
## 定义并选择配置文件
Codex 包含三个内置权限配置文件
* `:read-only`：使本地命令执行保持只读状态。
* `:workspace`：允许在活跃的工作区根目录下进行写入。
* `:danger-full-access`：移除本地沙盒限制，仅在明确需要此类广泛访问权限时使用。
在 `[permissions.<name>]` 下创建一个命名配置文件，然后将顶层的 `default_permissions` 键设置为该配置文件名称或上述内置配置之一。在此示例中，`project-edit` 是用户定义的配置文件名称，而非内置值。
自定义配置文件使用两个相关概念
* `[permissions.<name>.workspace_roots]`：添加具体的目录，这些目录应计为该配置文件的有效工作区根目录。
* `[permissions.<name>.filesystem.":workspace_roots"]`：定义 Codex 在每个有效工作区根目录下应用的文件系统规则：即当前会话的运行时工作区根目录加上上述配置文件定义的根目录。
配置文件同样遵循常规的配置层模型。高优先级的层可以在同一配置文件名称下添加或替换条目，而无需重写整个配置文件。
例如，组织级配置和用户级配置可以独立地扩展同一个配置文件
```
# /etc/codex/config.toml
[permissions.server.workspace_roots]
"~/code/server" = true
```
```
# ~/.codex/config.toml
[permissions.server.workspace_roots]
"~/code/mobile-app" = true
```
当 `server` 处于活跃状态时，两个工作区根目录都将参与到有效的配置文件中。
```
default_permissions = "project-edit"
[permissions.project-edit.workspace_roots]
"~/code/app" = true
"~/code/shared-lib" = true
[permissions.project-edit.filesystem]
":minimal" = "read"
[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"
".devcontainer" = "read"
"**/*.env" = "deny"
[permissions.project-edit.network]
enabled = true
[permissions.project-edit.network.domains]
"api.openai.com" = "allow"
"objects.githubusercontent.com" = "allow"
"*.github.com" = "allow"
"tracking.example.com" = "deny"
```
此配置文件
* 读取常用开发工具所需的最少运行时路径。
* 对当前会话和配置文件定义的根目录应用相同的工作区根规则。
* 保持每个根目录下的 IDE 相关设置（如 `.devcontainer/`）为只读。
* 通过 glob 规则拒绝匹配的环境文件。
* 仅允许通过配置的域名策略进行网络访问。
在活跃的配置文件内，即使更广泛的路径是可读或可写的，更窄的拒绝规则依然生效。例如，配置文件可以将工作区根目录设置为可写，同时仍将匹配的 `.env` 路径设置为 `deny`（拒绝）。
## 配置规范
| 条目 | 类型 / 值 | 默认 | 详情 |
| --- | --- | --- | --- |
| `default_permissions` | 字符串（配置文件名称） | 无 | 命名 Codex 默认应用的权限配置文件。该值必须匹配 `[permissions]` 下的配置文件或内置配置文件（如 `:workspace`）。当权限配置文件处于活跃状态时，此项为必填。如果使用了旧的沙盒设置，Codex 将优先使用那些旧设置。 |
| `[permissions.<name>]` | 表 | 无 | 定义一个配置文件及其标识符。`default_permissions` 选择一个配置文件作为默认值；其他权限配置文件选择器也使用此名称。 |
| `[permissions.<name>.workspace_roots]` | 表 | 无 | 添加配置文件定义的工作区根目录，这些目录在当前会话的运行时工作区根目录之外，也会接收 `:workspace_roots` 文件系统规则。 |
| `permissions.<name>.workspace_roots."<path>"` | Boolean (布尔值) | `false` | 当设置为 `true` 时，将路径添加到该配置文件的工作区根目录集合中。设置为 `false` 的条目将保持非活跃状态。 |
| `[permissions.<name>.filesystem]` | 表 | 无 | 将文件系统路径映射到访问值或作用域子路径映射。缺失或空的文件系统表将保持文件系统访问权限受限，并发出启动警告。 |
| `permissions.<name>.filesystem.glob_scan_max_depth` | Number (数字) | 无 | 在 Linux、WSL 和原生 Windows 上，当 Codex 在沙盒启动前对匹配项进行快照时，限制拒绝读取的 glob 扩展深度。较大的值可能会增加启动扫描的工作量。当无界 `**` 模式需要有界预扩展时，请使用至少为 `1` 的值。 |
| `[permissions.<name>.filesystem]."<path>"` | `read`, `write`, 或 `deny` | 无 | 授予对支持路径的直接访问权限。`deny` 表示拒绝访问，并且优先级高于同等具体的 `write` 或 `read` 条目。Codex 会拒绝活跃运行时无法强制执行的直接写入规则。 |
| `[permissions.<name>.filesystem."<path>"]."<subpath>"` | `read`, `write`, 或 `deny` | 无 | 授予对 `<path>` 子孙路径的访问权限。对于基路径，请使用 `.`。其他子路径必须是相对的子孙路径，且不能包含 `.` 或 `..` 组件。 |
| `[permissions.<name>.network]` | 表 | 无 | 为该配置文件配置网络沙盒代理和沙盒网络策略。 |
| `permissions.<name>.network.enabled` | Boolean (布尔值) | `false` | 启用该配置文件下沙盒命令的网络访问权限。这会改变沙盒网络策略，但不会自行启动网络代理。 |
| `[permissions.<name>.network.domains]` | 表 | 无 | 将主机模式映射到 `allow` 或 `deny`。如果没有 `allow` 条目，域名请求将被阻止。拒绝条目会覆盖允许条目。 |
| `permissions.<name>.network.domains."<pattern>"` | `allow` 或 `deny` | 无 | 支持精确主机、`*.example.com`（子域名）、`**.example.com`（顶点加子域名），以及 `*`（仅允许的全局通配符）。主机模式通过修剪、转换为小写、去掉尾部点号以及去掉简单端口或括号进行标准化处理。 |
| `[permissions.<name>.network.unix_sockets]` | 表 | 无 | 映射 Unix 套接字允许列表的覆盖项。仅用于本地集成，例如 Docker。 |
| `permissions.<name>.network.unix_sockets."<path>"` | `allow` 或 `none` | 无 | 使用 `allow` 将绝对 Unix 套接字路径添加到有效允许列表，或使用 `none` 清除继承的允许条目。`none` 不是单独的拒绝列表决策。 |
| `permissions.<name>.network.proxy_url` | URL 字符串 | `http://127.0.0.1:3128` | 用于 `HTTP_PROXY`、`HTTPS_PROXY`、websocket 代理变量及相关工具代理环境变量的 HTTP 代理监听器。 |
| `permissions.<name>.network.enable_socks5` | Boolean (布尔值) | `true` | 启用用于 `ALL_PROXY` 和 FTP 代理变量的 SOCKS5 监听器。 |
| `permissions.<name>.network.socks_url` | URL 字符串 | `http://127.0.0.1:8081` | SOCKS5 监听器地址。 |
| `permissions.<name>.network.enable_socks5_udp` | Boolean (布尔值) | `true` | 在启用 SOCKS5 监听器时，启用 SOCKS5 UDP 支持。 |
| `permissions.<name>.network.allow_upstream_proxy` | Boolean (布尔值) | `true` | 允许网络沙盒代理在处理出站请求时遵循上游 `HTTP(S)_PROXY` 和 `ALL_PROXY` 设置。 |
| `permissions.<name>.network.allow_local_binding` | Boolean (布尔值) | `false` | 当设置为 `true` 时，禁用本地/私有网络防护。当为 `false` 时，必须显式允许 `localhost` 或 `127.0.0.1` 等精确的本地文字目标，而解析为本地或私有 IP 的主机名将保持被阻止状态。 |
| `permissions.<name>.network.dangerously_allow_non_loopback_proxy` | Boolean (布尔值) | `false` | 允许代理监听器绑定非回环地址。对于普通的本地开发，请保持此项不设置。 |
| `permissions.<name>.network.dangerously_allow_all_unix_sockets` | Boolean (布尔值) | `false` | 在支持 Unix 套接字代理的地方绕过 Unix 套接字允许列表。这是一个广泛的本地“逃生舱”。 |
## 文件系统权限
文件系统条目使用 `read`, `write`, 或 `deny`
| 访问权限 | 含义 |
| --- | --- |
| `read` | 允许命令读取文件并列出路径下的目录。命令不能在其中创建、修改、重命名或删除文件。 |
| `write` | 允许命令读取和修改路径下的文件，包括在操作系统允许的情况下创建、重命名和删除文件。 |
| `deny` | 拒绝路径下的读取和写入。使用它来从更广泛的 `read` 或 `write` 授权中剔除某个拒绝的子路径。 |
更具体的条目会覆盖更广泛的条目。当两个条目针对同一路径时，`deny` 优于 `write`，`write` 优于 `read`。
这种优先级顺序允许配置文件先描述一个宽泛的工作区域，然后剔除那些应保持不可读的文件或目录。
```
[permissions.project-edit.filesystem]
":minimal" = "read"
[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"
".devcontainer" = "read"
"**/*.env" = "deny"
```
在此示例中，工作区根目录保持可写，`.devcontainer/` 保持可读但不可写，且匹配的环境文件对沙盒命令保持不可用。
更具体的路径也可以在更广泛的拒绝路径内重新打开一个更小的子树。
```
[permissions.project-edit.filesystem]
"~/Documents" = "deny"
"~/Documents/codex" = "write"
```
支持的路径格式
| 路径 | 含义 | 作用域子路径 |
| --- | --- | --- |
| `:root` | 文件系统根目录 | 仅 `.` |
| `:minimal` | 常用工具所需的平台和运行时路径 | 仅 `.` |
| `:workspace_roots` | 当前会话的工作区根目录加上任何启用的配置文件定义的工作区根目录 | 是 |
| `:tmpdir` | 可用的 `$TMPDIR` 位置 | 仅 `.` |
| `/absolute/path` | 平台绝对路径，例如 macOS/Linux/WSL 上的 `/path` 或原生 Windows 上的 `C:\path` | 是 |
| `~/path` | 当前用户主目录下的路径 | 是 |
在原生 Windows 上，主目录相对路径也可以使用反斜杠，例如 `~\work`。
仅在配置文件确实需要广泛的读取覆盖时使用 `:root`
```
[permissions.audit.filesystem]
":root" = "read"
```
使用 `:workspace_roots` 下的嵌套条目将访问权限限制在工作区根目录相关的子路径中
```
[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"          # each workspace root
"docs" = "read"        # each workspace-root docs directory
"generated" = "deny"   # each workspace-root generated directory
```
嵌套子路径必须位于其工作区根目录内。拒绝使用父级遍历（如 `../other-repo`）。
### 使用精确路径或 glob 拒绝读取
对于 Codex 不应读取的文件或子树，即使更广泛的配置文件规则授予了附近访问权限，也请使用 `deny`。精确路径适用于 `~/.ssh` 等稳定位置。当配置文件需要覆盖一系列敏感文件（且其精确位置在不同仓库中各不相同）时，glob 模式效果更好。
当 glob 位于 `:workspace_roots` 下时，Codex 会将其解析为相对于每个有效的工作区根目录。例如：
```
[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"
```
此规则拒绝读取在每个运行时或配置文件定义的工作区根目录下找到的匹配 `.env` 文件。当您希望在保留正常工作区写入的同时，使环境文件、生成的密钥或类似的凭据文件保持不可读时，请使用此功能。
`deny` glob 模式支持作为拒绝读取规则。`read` 或 `write` 的 glob 在 Linux、WSL 和原生 Windows 沙盒上的可移植性较差，因此尽可能优先使用精确路径或子树规则（如 `"docs/**" = "read"`）。
在 Linux、WSL 和原生 Windows 上，无界的 `**` 拒绝读取模式在沙盒启动前可能需要进行有界预扩展。当使用 `"**/*.env" = "deny"` 这种无界模式时，请设置 `glob_scan_max_depth`。
```
[permissions.project-edit.filesystem]
glob_scan_max_depth = 3
[permissions.project-edit.filesystem.":workspace_roots"]
"**/*.env" = "deny"
```
`glob_scan_max_depth` 必须至少为 `1`。较大的值会在沙盒启动前扫描更深，这可能会增加启动工作量。如果您不想使用有界扩展，请枚举明确的深度，例如 `*.env`, `*/*.env`, 和 `*/*/*.env`。
当相同的规则不仅适用于当前会话根目录时，将可重用的工作区根目录添加到配置文件中
```
[permissions.project-edit.workspace_roots]
"~/code/app" = true
"~/code/shared-lib" = true
```
当此配置文件处于活跃状态时，Codex 会将 `:workspace_roots` 规则应用于当前会话的运行时工作区根目录以及每个启用的配置文件定义的工作区根目录。
在原生 Windows 上，支持驱动器号路径（如 `D:\work`）和 UNC 路径（如 `\\server\share`）作为绝对路径。
## 网络权限
设置 `enabled = true` 以允许所选配置文件的网络访问
```
[permissions.project-edit.network]
enabled = true
```
启用网络访问后，Codex 默认使用完整的网络行为。大多数配置文件还应定义域名规则。
```
[permissions.project-edit.network.domains]
"example.com" = "allow"      # exact host
"*.example.com" = "allow"    # subdomains only
"**.example.com" = "allow"   # apex and subdomains
"ads.example.com" = "deny"   # deny wins over allow
```
网络沙盒代理默认绑定到本地监听器
```
[permissions.project-edit.network]
enabled = true
proxy_url = "http://127.0.0.1:3128"
enable_socks5 = true
socks_url = "http://127.0.0.1:8081"
enable_socks5_udp = true
```
除非您正在与特定运行时集成，否则请保持这些监听器设置为默认值。`dangerously_*` 网络键是针对特殊环境的“逃生舱”，不应在普通本地开发中使用。
### 本地和私有网络
Codex 默认应用本地/私有网络防护，以防御 DNS 重绑定和对本地服务的意外访问。要有意允许文字上的本地目标，请将精确的主机或 IP 文字添加到允许列表。
```
[permissions.project-edit.network.domains]
"localhost" = "allow"
"127.0.0.1" = "allow"
```
仅当配置文件必须访问解析为本地或私有地址的允许列表主机名时，才设置 `allow_local_binding = true`。
```
[permissions.project-edit.network]
enabled = true
allow_local_binding = true
[permissions.project-edit.network.domains]
"localhost" = "allow"
```
### Unix 套接字
Unix 套接字代理是 Docker 等工具的本地“逃生舱”。请谨慎使用。
```
[permissions.project-edit.network.unix_sockets]
"/var/run/docker.sock" = "allow"
"/tmp/old.sock" = "none"
```
使用 `none` 清除从低优先级配置层继承的套接字允许条目。它不是域名风格的拒绝规则。
启用 Unix 套接字后，请保持代理监听器绑定到回环地址。
## 从较旧的沙盒设置迁移
当您希望用一个可重用的配置文件来描述文件系统和网络行为时，权限配置文件将取代旧的 `sandbox_mode` 和 `sandbox_workspace_write` 的组合。一个会话请仅使用其中一种系统，不要混用。
建议的起点
* 对于只读工作流，使用内置的 `:read-only` 配置文件，或在需要时定义仅具备读取权限的自定义配置文件。
* 对于工作区编辑，使用内置的 `:workspace` 配置文件，或定义一个通过 `:workspace_roots` 进行写入的自定义配置文件，并仅添加工作流所需的额外临时或缓存路径。
* 对于不受限制的本地执行，仅在确实需要最广泛的本地访问模型时才使用 `:danger-full-access`。
配置文件描述了会话的本地默认姿态。组织管理的需求仍可添加用户配置不应放宽的限制。请参阅[托管配置](/codex/enterprise/managed-configuration)以了解管理员强制执行的文件系统和网络约束。
## 作用域与执行
权限配置文件定义了本地沙盒命令执行的边界。请将其与审批策略以及其他 Codex 界面的独立控制措施结合使用。
### 配置文件的控制范围
* **本地命令执行：**权限配置文件管理在您的机器上运行的沙盒命令。应用连接器、MCP 服务器、浏览器或计算机使用界面、Codex 云环境设置以及批准的升级操作均使用其各自的控制措施。
* **文件系统写入：**具备写入能力的配置文件可以创建持久性更改。由于后续工具或用户可能会在沙盒环境之外执行这些文件，因此请将脚本、构建步骤、包管理器钩子、shell 启动文件和共享目录的写入操作视为敏感内容。
* **出站目的地：**网络域名规则限制沙盒命令流量通过网络代理的去向。它们不决定被允许的目的地是否可信，且通配符允许规则依然保持宽泛。
* **本地服务：**本地和私有网络目标默认被阻止。允许 `localhost`、私有 IP、Unix 套接字或设置 `allow_local_binding = true` 将显式开启对本地服务的访问。
### 执行机制
* 在 macOS 上，Codex 使用 Seatbelt 沙盒配置文件。如果平台沙盒无法强制执行所选策略，Codex 将拒绝运行该命令，而不是在非沙盒模式下静默运行。
* 在 Linux 和 WSL 上，Codex 使用 [bubblewrap](https://github.com/containers/bubblewrap) 和 [seccomp](https://linuxkernel.org.cn/doc/html/latest/userspace-api/seccomp_filter.html)，并提供 Landlock 作为兼容性回退路径。最强的执行路径取决于用户命名空间和内核支持；受限的容器主机可能会强制使用兼容路径，而不支持的分割策略会被拒绝。
* 在原生 Windows 上，[`elevated`（提权）沙盒](/codex/windows#windows-sandbox)是最强的，因为它可以使用专门的低权限沙盒用户、文件系统权限边界和防火墙规则。`unelevated`（未提权）沙盒是一种网络隔离较弱的回退方案，无法强制执行每个分割的读/写剔除，因此不支持的策略会被拒绝。如果您需要 Linux 沙盒模型，请使用 WSL。
### 操作指南
在能够完成任务的前提下，选择最窄的配置文件，特别是在授予写入或出站网络访问权限时。请确保审批策略、密钥处理和允许规则与该访问级别保持一致。
## 常用配置文件
### 只读（带网络允许列表）
```
default_permissions = "readonly-net"
[permissions.readonly-net.filesystem]
":minimal" = "read"
[permissions.readonly-net.filesystem.":workspace_roots"]
"." = "read"
[permissions.readonly-net.network]
enabled = true
[permissions.readonly-net.network.domains]
"api.openai.com" = "allow"
```
### 工作区写入（无网络）
```
default_permissions = "project-edit"
[permissions.project-edit.filesystem]
":minimal" = "read"
[permissions.project-edit.filesystem.":workspace_roots"]
"." = "write"
[permissions.project-edit.network]
enabled = false
```
### 工作区写入（带公网访问）
```
default_permissions = "workspace-net"
[permissions.workspace-net.filesystem]
":minimal" = "read"
[permissions.workspace-net.filesystem.":workspace_roots"]
"." = "write"
[permissions.workspace-net.network]
enabled = true
[permissions.workspace-net.network.domains]
"*" = "allow"
```
仅在确实打算允许公共网络访问时使用全局 `"*"` 允许规则。拒绝规则可以缩小宽泛的允许列表。