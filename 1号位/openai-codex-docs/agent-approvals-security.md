复制页面
Codex 有助于保护您的代码与数据，并降低滥用风险。
本页面介绍了如何安全地运行 Codex，包括沙盒、审批和网络访问控制。如果您正在寻找用于扫描已连接 GitHub 仓库的 Codex Security 产品，请参阅 [Codex Security](/codex/security)。
默认情况下，代理运行在关闭网络访问的状态下。在本地，Codex 使用操作系统强制执行的沙盒，限制其访问范围（通常仅限于当前工作区），并配合审批策略，控制在执行任何操作前是否需要先停止并询问您。
有关 Codex 应用、IDE 扩展和 CLI 如何实现沙盒的高级说明，请参阅 [沙盒技术](/codex/concepts/sandboxing)。有关更广泛的企业安全概述，请参阅 [Codex 安全白皮书](https://trust.openai.com/?itemUid=382f924d-54f3-43a8-a9df-c39e6c959958&source=click)。
## 沙盒与审批
Codex 安全控制源自两个协同工作的层级：
* **沙盒模式 (Sandbox mode)**：当 Codex 执行模型生成的命令时，从技术上限定其操作范围（例如，它可以写入的位置，以及是否能够访问网络）。
* **审批策略 (Approval policy)**：规定 Codex 在执行操作前必须征求您意见的情况（例如，离开沙盒、使用网络或执行非受信任集合之外的命令）。
根据运行环境的不同，Codex 使用不同的沙盒模式：
* **Codex 云端 (Codex cloud)**：在隔离的 OpenAI 管理容器中运行，防止其访问您的宿主系统或无关数据。采用两阶段运行时模型：设置阶段在代理阶段之前运行，可以访问网络以安装指定的依赖项；随后代理阶段默认离线运行，除非您为该环境启用了互联网访问。为云环境配置的机密信息仅在设置期间可用，并在代理阶段开始前被移除。
* **Codex CLI / IDE 扩展**：通过操作系统级别的机制强制执行沙盒策略。默认设置包括禁用网络访问，并将写入权限限制在活动工作区内。您可以根据自己的风险承受能力配置沙盒、审批策略和网络设置。
在 `Auto`（自动）预设中（例如 `--sandbox workspace-write --ask-for-approval on-request`），Codex 可以自动读取文件、进行编辑并在工作目录中运行命令。
若 Codex 需要编辑工作区外的文件或运行需要网络访问的命令，则会请求审批。如果您只想在不进行任何更改的情况下进行对话或规划，请使用 `/permissions` 命令切换到 `read-only`（只读）模式。
对于声明具有副作用的应用（连接器）工具调用，即使该操作不是 Shell 命令或文件更改，Codex 也可能征求审批。当工具声明了破坏性注解时，即使它同时声明了其他提示（如只读提示），破坏性应用/MCP 工具调用也始终需要审批。
## 网络访问 [高风险](https://help.openai.com/articles/20001061)
对于 Codex 云端，请参阅 [代理互联网访问](/codex/cloud/internet-access) 以启用完整的互联网访问或域名允许列表。
对于 Codex 应用、CLI 或 IDE 扩展，默认的 `workspace-write` 沙盒模式会保持网络访问关闭，除非您在配置中将其开启。
```
[sandbox_workspace_write]
network_access = true
```
### 网络隔离
网络访问通过适用于脚本、程序和命令生成的子进程的目的地规则进行控制。当命令网络访问已启用时，开启 `network_proxy` 功能可将流量限制为您配置的网络策略内。
```
[features.network_proxy]
enabled = true
domains = { "api.openai.com" = "allow", "example.com" = "deny" }
```
对于一次性的 CLI 会话，当您只需要切换开关时可使用布尔简写；而在设置策略选项时，请使用表格形式。
```
codex \
-c 'features.network_proxy=true' \
-c 'sandbox_workspace_write.network_access=true'
codex \
-c 'features.network_proxy.enabled=true' \
-c 'features.network_proxy.domains={ "api.openai.com" = "allow", "example.com" = "deny" }' \
-c 'sandbox_workspace_write.network_access=true'
```
该功能更改了启用网络访问的强制执行方式；它本身并不授予网络访问权限。请结合 `workspace-write` 配置使用 `sandbox_workspace_write.network_access` 来决定命令是否具备网络访问能力。
* 网络关闭 + `network_proxy` 开启：网络保持关闭，该功能不产生作用。
* 网络开启 + `network_proxy` 关闭：网络保持开启，具有不受限制的直接出站访问权限。
* 网络开启 + `network_proxy` 开启：网络保持开启，出站流量受到已配置网络策略的约束。
由管理员管理的 `experimental_network` 要求独立于用户的特性开关。它们可以在不依赖 `features.network_proxy` 的情况下配置和启动沙盒网络，但当活动沙盒处于禁用状态时，它们不会开启网络访问。有关管理员侧 `requirements.toml` 格式的信息，请参阅 [托管配置](/codex/enterprise/managed-configuration#configure-network-access-requirements)。
#### 网络策略
域名规则遵循允许列表优先原则。
* 精确主机仅匹配其自身。
* `*.example.com` 匹配子域名（如 `api.example.com`），但不匹配 `example.com`。
* `**.example.com` 同时匹配顶点域和子域名。
* 全局 `*` 允许规则匹配任何未被拒绝的公共主机。请将 `*` 视为宽泛的网络访问，尽可能优先使用范围限定的规则。
* `deny`（拒绝）始终优于 `allow`（允许），且全局 `*` 仅对允许规则有效。
#### 本地与私有目的地
默认情况下，`allow_local_binding = false` 会阻止回环 (loopback)、本地链路 (link-local) 和私有目的地。
* 特殊例外：当命令需要特定的本地目标时，可添加精确的本地 IP 字面量或 `localhost` 允许规则。
* 更广泛的访问：仅在明确需要更广泛的本地/私有范围时，才设置 `allow_local_binding = true`。
* 通配符：通配符规则不被视为明确的本地例外。
* 已解析地址：即使主机名匹配允许列表，若其解析为本地/私有 IP，仍会被阻止。
#### DNS 重绑定保护
在允许主机名之前，Codex 会执行尽力而为的 DNS 和 IP 分类检查。
* 失败或超时的查询将被阻止。
* 解析为非公共地址的主机名将被阻止。
* 该检查降低了 DNS 重绑定风险，但并未完全消除。完全防止重绑定需要通过传输层固定解析的 IP。
如果存在恶意 DNS 风险，也请在更底层强制实施出站控制。
#### 危险设置
有两个设置会刻意扩大信任边界：
* `dangerously_allow_non_loopback_proxy = true` 可能将代理监听器暴露在回环之外。
* `dangerously_allow_all_unix_sockets = true` 会绕过 Unix 套接字允许列表。
仅在严密控制的环境中使用。启用 Unix 套接字代理后，即使请求了非回环绑定，监听器仍保持仅回环访问，因此沙盒网络不会成为进入本地守护进程的远程桥梁。
`network_proxy` 默认关闭。当您启用它时：
| 设置 | 默认 | 行为 |
| --- | --- | --- |
| `enabled` | `false` | 仅在命令网络访问已开启时才启动沙盒网络。 |
| `domains` | unset | 使用允许列表行为，在添加 `allow` 规则前不允许外部目的地。支持精确主机、范围限定的通配符和全局 `*` 允许规则；`deny` 始终优先。 |
| `unix_sockets` | unset | 在添加明确的 `allow` 规则前，不允许任何 Unix 套接字目的地。 |
| `allow_local_binding` | `false` | 除非添加精确的本地 IP 字面量或 `localhost` 允许规则，或明确选择更广泛的本地/私有访问，否则阻止本地和私有网络目的地。 |
| `enable_socks5` | `true` | 在策略允许时启用 SOCKS5 支持。 |
| `enable_socks5_udp` | `true` | 在 SOCKS5 可用时允许通过 SOCKS5 使用 UDP。 |
| `allow_upstream_proxy` | `true` | 允许沙盒网络遵循来自环境的上游代理。 |
| `dangerously_allow_non_loopback_proxy` | `false` | 除非明确将其暴露在 localhost 之外，否则将监听器端点保持在回环地址。 |
| `dangerously_allow_all_unix_sockets` | `false` | 除非明确绕过该保护，否则保持 Unix 套接字访问基于允许列表。 |
您还可以控制 [网页搜索工具](https://platform.openai.com/docs/guides/tools-web-search)，而无需向生成的命令授予完全的网络访问权限。Codex 默认使用网页搜索缓存来获取结果。缓存是 OpenAI 维护的网页结果索引，因此缓存模式返回预索引结果而非实时获取页面。这减少了对任意实时内容进行提示词注入的风险，但您仍应将网页结果视为不可信。如果您正在使用 `--yolo` 或其他 [完全访问沙盒设置](#common-sandbox-and-approval-combinations)，网页搜索默认使用实时结果。使用 `--search` 或设置 `web_search = "live"` 可允许实时浏览，将其设置为 `"disabled"` 可关闭该工具。
```
web_search = "cached"  # default
# web_search = "disabled"
# web_search = "live"  # same as --search
```
在 Codex 中启用网络访问或网页搜索时请务必谨慎。提示词注入可能导致代理获取并执行不可信的指令。
## 默认设置与建议
* 启动时，Codex 会检测文件夹是否处于版本控制中，并推荐：
+ 已版本控制的文件夹：`Auto`（工作区写入 + 按需审批）
+ 未版本控制的文件夹：`read-only`（只读）
* 根据您的设置，Codex 也可能以 `read-only` 模式启动，直到您明确信任该工作目录（例如通过引导提示或 `/permissions`）。
* 工作区包括当前目录和临时目录（如 `/tmp`）。使用 `/status` 命令查看工作区包含哪些目录。
* 要接受默认设置，请运行 `codex`。
* 您可以明确设置这些参数：
+ `codex --sandbox workspace-write --ask-for-approval on-request`
+ `codex --sandbox read-only --ask-for-approval on-request`
### 可写根目录中的受保护路径
在默认的 `workspace-write` 沙盒策略中，可写根目录仍包含受保护路径：
* `<writable_root>/.git` 无论作为目录还是文件，都受到只读保护。
* 如果 `<writable_root>/.git` 是指针文件（`gitdir: ...`），解析出的 Git 目录路径也受到只读保护。
* `<writable_root>/.agents` 以目录形式存在时受到只读保护。
* `<writable_root>/.codex` 以目录形式存在时受到只读保护。
* 保护是递归的，因此这些路径下的所有内容均为只读。
### 不带审批提示运行
您可以使用 `--ask-for-approval never` 或 `-a never`（简写）禁用审批提示。
此选项适用于所有 `--sandbox` 模式，因此您仍可控制 Codex 的自治级别。Codex 会在您设置的限制内尽力而为。
如果需要 Codex 在无审批提示的情况下读取文件、进行编辑并运行具有网络访问权限的命令，请使用 `--sandbox danger-full-access`（或 `--dangerously-bypass-approvals-and-sandbox` 标志）。执行此操作前请务必谨慎。
作为折中方案，`approval_policy = { granular = { ... } }` 允许您保持特定审批提示类别的交互性，同时自动拒绝其他类别。细粒度策略涵盖沙盒审批、执行策略规则提示、MCP 提示、`request_permissions` 提示和技能脚本审批。
### 自动审批审查
默认情况下，审批请求会发送给您。
```
approvals_reviewer = "user"
```
当审批具有交互性（如 `approval_policy = "on-request"` 或细粒度审批策略）时，自动审批审查适用。设置 `approvals_reviewer = "auto_review"` 可使符合条件的审批请求在 Codex 执行前先通过审查代理。
```
approval_policy = "on-request"
approvals_reviewer = "auto_review"
```
有关完整的审查生命周期、触发条件、配置优先级和失败行为，请参阅 [自动审查 (Auto-review)](/codex/concepts/sandboxing/auto-review)。
审查员仅评估那些本就需要审批的操作，如沙盒升级、被阻止的网络请求、`request_permissions` 提示或具有副作用的应用及 MCP 工具调用。在沙盒内进行的操作将继续执行，无需额外的审查步骤。
审查员策略会检查数据外泄、凭据探测、持续削弱安全性以及破坏性操作。策略允许时，低风险和中风险操作可继续执行。策略会拒绝关键风险操作。高风险操作需要足够的用户授权且无匹配的拒绝规则。提示构建、审查会话和解析失败将被关闭。超时会单独显示，但操作仍不会运行。
[默认审查员策略](https://github.com/openai/codex/blob/main/codex-rs/core/src/guardian/policy.md)位于开源 Codex 仓库中。企业可以在托管要求中通过 `guardian_policy_config` 替换其租户特定部分。也支持本地 `[auto_review].policy` 文本，但托管要求优先。有关设置详细信息，请参阅 [托管配置](/codex/enterprise/managed-configuration#configure-automatic-review-policy)。
在 Codex 应用中，这些审查显示为带有状态（如 Reviewing、Approved、Denied、Aborted 或 Timed out）的自动审查项目。它们还可能包含针对所审查请求的风险级别和用户授权评估。
自动审查使用额外的模型调用，可能会增加 Codex 的使用量。管理员可以使用 `allowed_approvals_reviewers` 对其进行约束。
### 常见的沙盒与审批组合
| 意图 | 标志 / 配置 | 效果 |
| --- | --- | --- |
| 自动 (预设) | *无需标志* 或 `--sandbox workspace-write --ask-for-approval on-request` | Codex 可以读取文件、进行编辑并在工作区运行命令。Codex 编辑工作区外文件或访问网络需审批。 |
| 安全只读浏览 | `--sandbox read-only --ask-for-approval on-request` | Codex 可以读取文件并回答问题。Codex 进行编辑、运行命令或访问网络需审批。 |
| 只读非交互式 (CI) | `--sandbox read-only --ask-for-approval never` | Codex 只能读取文件；从不询问审批。 |
| 自动编辑但运行不可信命令需审批 | `--sandbox workspace-write --ask-for-approval untrusted` | Codex 可以读取和编辑文件，但在运行不可信命令前会请求审批。 |
| 自动审查模式 | `--sandbox workspace-write --ask-for-approval on-request -c approvals_reviewer=auto_review` 或 `approvals_reviewer = "auto_review"` | 与标准按需模式相同的沙盒边界，但符合条件的审批请求由自动审查处理，而非向用户展示。 |
| 危险的完全访问 | `--dangerously-bypass-approvals-and-sandbox` (别名: `--yolo`) | [高风险](https://help.openai.com/articles/20001061)  无沙盒；无审批 *(不建议使用)* |
对于非交互式运行，请使用 `codex exec --sandbox workspace-write`；Codex 保留了旧的 `codex exec --full-auto` 调用作为废弃的兼容路径，并会打印警告。
使用 `--ask-for-approval untrusted` 时，Codex 仅自动运行已知安全的读取操作。可能改变状态或触发外部执行路径的命令（如破坏性 Git 操作或 Git 输出/配置覆盖标志）需要审批。
#### `config.toml` 中的配置
有关更广泛的配置工作流，请参阅 [配置基础](/codex/config-basic)、[高级配置](/codex/config-advanced#approval-policies-and-sandbox-modes) 和 [配置参考](/codex/config-reference)。
```
# Always ask for approval mode
approval_policy = "untrusted"
sandbox_mode    = "read-only"
allow_login_shell = false # optional hardening: disallow login shells for shell-based tools
# Optional: Allow network in workspace-write mode
[sandbox_workspace_write]
network_access = true
# Optional: granular approval policy
# approval_policy = { granular = {
#   sandbox_approval = true,
#   rules = true,
#   mcp_elicitations = true,
#   request_permissions = false,
#   skill_approval = false
# } }
```
您还可以将预设保存为配置文件 (profiles)，然后使用 `codex --profile <name>` 选择它们。
```
[profiles.full_auto]
approval_policy = "on-request"
sandbox_mode    = "workspace-write"
[profiles.readonly_quiet]
approval_policy = "never"
sandbox_mode    = "read-only"
```
### 在本地测试沙盒
要查看命令在 Codex 沙盒下运行时的情况，请使用这些 Codex CLI 命令：
```
# macOS
codex sandbox macos [--permissions-profile <name>] [--log-denials] [COMMAND]...
# Linux
codex sandbox linux [--permissions-profile <name>] [COMMAND]...
# Windows
codex sandbox windows [--permissions-profile <name>] [COMMAND]...
```
`sandbox` 命令也可作为 `codex debug` 使用，平台辅助工具也有对应的别名（例如 `codex sandbox seatbelt` 和 `codex sandbox landlock`）。
## 操作系统级沙盒
Codex 根据您的操作系统以不同方式强制执行沙盒：
* **macOS** 使用 Seatbelt 策略，并使用与您选择的 `--sandbox` 模式对应的配置文件 (`-p`) 通过 `sandbox-exec` 运行命令。当受限读取访问启用平台默认设置时，Codex 会附加一个精选的 macOS 平台策略（而不是宽泛地允许 `/System`），以保持常用工具的兼容性。
* **Linux** 默认使用 `bwrap` 加 `seccomp`。
* **Windows** 在 [Windows Linux 子系统 2 (WSL2)](/codex/windows#windows-subsystem-for-linux) 中运行时使用 Linux 沙盒实现。WSL1 在 Codex `0.114` 版本前受支持；自 `0.115` 起，Linux 沙盒已迁移至 `bwrap`，因此不再支持 WSL1。在 Windows 上本地运行时，Codex 使用 [Windows 沙盒](/codex/windows#windows-sandbox) 实现。
如果您在 Windows 上使用 Codex IDE 扩展，它直接支持 WSL2。请在 VS Code 设置中进行以下设置，以确保代理在可用时始终在 WSL2 中运行：
```
{
"chatgpt.runCodexInWindowsSubsystemForLinux": true
}
```
这确保了即使宿主操作系统是 Windows，IDE 扩展也能继承 Linux 沙盒语义，用于命令、审批和文件系统访问。了解更多信息，请参阅 [Windows 设置指南](/codex/windows)。
在 Windows 上本地运行时，请在 `config.toml` 中配置本地沙盒模式。
```
[windows]
sandbox = "unelevated" # or "elevated"
# sandbox_private_desktop = true  # default; set false only for compatibility
```
详细信息请参阅 [Windows 设置指南](/codex/windows#windows-sandbox)。
在 Docker 等容器化环境中运行 Linux 时，如果宿主或容器配置阻止了 Codex 所需的命名空间、setuid `bwrap` 或 `seccomp` 操作，沙盒可能无法工作。
在这种情况下，请配置 Docker 容器以提供所需的隔离，然后在容器内运行带有 `--sandbox danger-full-access`（或 `--dangerously-bypass-approvals-and-sandbox` 标志）的 `codex`。
### 在开发容器 (Dev Containers) 中运行 Codex
如果您的主机无法直接运行 Linux 沙盒，或者您的组织已经标准化了容器化开发，请使用开发容器运行 Codex，并让 Docker 提供外部隔离边界。这适用于 Visual Studio Code 开发容器及兼容工具。
使用 [Codex 安全开发容器示例](https://github.com/openai/codex/tree/main/.devcontainer) 作为参考实现。该示例安装了 Codex、常用开发工具、`bubblewrap` 以及基于防火墙的出站控制。
开发容器提供了实质性的保护，但不能防止所有攻击。如果您在容器内以 `--sandbox danger-full-access` 或 `--dangerously-bypass-approvals-and-sandbox` 运行 Codex，恶意项目可以外泄开发容器内可用的任何内容，包括 Codex 凭据。仅在受信任的仓库中使用此模式，并像在任何其他高权限环境中一样监控 Codex 活动。
参考实现包括：
* 一个安装了 Codex 和常用开发工具的 Ubuntu 24.04 基础镜像；
* 一个基于允许列表的防火墙配置文件，用于控制出站访问；
* 用于在容器中重新打开工作区的 VS Code 设置和扩展推荐；
* 命令历史记录和 Codex 配置的持久化挂载；
* `bubblewrap`，以便在容器授予所需功能时，Codex 仍能使用其 Linux 沙盒。
尝试步骤：
1. 安装 Visual Studio Code 和 [Dev Containers 扩展](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)。
2. 将 Codex 示例 `.devcontainer` 设置复制到您的仓库中，或直接从 Codex 仓库启动。
3. 在 VS Code 中，运行 **Dev Containers: Open Folder in Container…** 并选择 `.devcontainer/devcontainer.secure.json`。
4. 容器启动后，打开终端并运行 `codex`。
您也可以通过 CLI 启动容器。
```
devcontainer up --workspace-folder . --config .devcontainer/devcontainer.secure.json
```
该示例包含三个主要部分：
* `.devcontainer/devcontainer.secure.json` 控制容器设置、功能、挂载、环境变量和 VS Code 扩展。
* `.devcontainer/Dockerfile.secure` 定义基于 Ubuntu 的镜像和已安装的工具。
* `.devcontainer/init-firewall.sh` 应用出站网络策略。
参考防火墙旨在作为一个起点。如果您依赖域名允许列表进行隔离，请实施适合您环境的 DNS 重绑定和 DNS 刷新保护，例如 TTL 感知刷新或 DNS 感知防火墙。
在容器内，选择以下模式之一：
* 如果开发容器配置文件授予了 `bwrap` 创建内部沙盒所需的功能，请保持 Codex 的 Linux 沙盒启用。
* 如果容器是您预期的安全边界，请在容器内以 `--sandbox danger-full-access` 运行 Codex，这样 Codex 就不会尝试创建第二层沙盒。
## 版本控制
Codex 在版本控制工作流中表现最佳：
* 在功能分支上工作，并在委派前保持 `git status` 清洁。这使得 Codex 的补丁更容易隔离和回滚。
* 优先使用基于补丁的工作流（例如 `git diff`/`git apply`）而非直接编辑受跟踪的文件。频繁提交，以便您可以小幅度回滚。
* 像处理任何其他 PR 一样对待 Codex 的建议：运行针对性验证，审查差异，并在提交消息中记录决策以供审计。
## 监控与遥测
Codex 支持通过 OpenTelemetry (OTel) 进行选择性监控，以帮助团队审计使用情况、调查问题并满足合规性要求，同时不削弱本地安全默认设置。遥测默认关闭；请在配置中明确启用。
### 概述
* Codex 默认关闭 OTel 导出，以保持本地运行的自包含性。
* 启用后，Codex 会发出结构化日志事件，涵盖对话、API 请求、SSE/WebSocket 流活动、用户提示（默认脱敏）、工具审批决策和工具结果。
* Codex 使用 `service.name`（发起者）、CLI 版本和环境标签标记导出事件，以区分开发/测试/生产流量。
### 启用 OTel (选择性加入)
在您的 Codex 配置中（通常为 `~/.codex/config.toml`）添加一个 `[otel]` 块，选择导出器以及是否记录提示词文本。
```
[otel]
environment = "staging"   # dev | staging | prod
exporter = "none"          # none | otlp-http | otlp-grpc
log_user_prompt = false     # redact prompt text unless policy allows
```
* `exporter = "none"` 保持仪器激活但不发送任何数据。
* 要将事件发送到您自己的收集器，请选择以下之一：
```
[otel]
exporter = { otlp-http = {
endpoint = "https://otel.example.com/v1/logs",
protocol = "binary",
headers = { "x-otlp-api-key" = "${OTLP_TOKEN}" }
}}
```
```
[otel]
exporter = { otlp-grpc = {
endpoint = "https://otel.example.com:4317",
headers = { "x-otlp-meta" = "abc123" }
}}
```
Codex 会批量处理事件并在关闭时将其刷出。Codex 仅导出由其 OTel 模块生成的遥测数据。
### 事件类别
代表性的事件类型包括：
* `codex.conversation_starts`（模型、推理设置、沙盒/审批策略）
* `codex.api_request`（尝试、状态/成功、持续时间及错误详情）
* `codex.sse_event`（流事件类型、成功/失败、持续时间，以及 `response.completed` 上的 token 计数）
* `codex.websocket_request` 和 `codex.websocket_event`（请求持续时间，加上每条消息的类型/成功/错误）
* `codex.user_prompt`（长度；内容除非明确启用，否则经过脱敏）
* `codex.tool_decision`（批准/拒绝，来源：配置 vs 用户）
* `codex.tool_result`（持续时间、成功、输出片段）
关联的 OTel 指标（计数器加上持续时间直方图对）包括 `codex.api_request`、`codex.sse_event`、`codex.websocket.request`、`codex.websocket.event` 和 `codex.tool.call`（具有对应的 `.duration_ms` 仪表）。
有关完整的事件目录和配置参考，请参阅 [GitHub 上的 Codex 配置文档](https://github.com/openai/codex/blob/main/docs/config.md#otel)。
### 安全与隐私指南
* 除非策略明确允许存储提示内容，否则请保持 `log_user_prompt = false`。提示词可能包含源代码和敏感数据。
* 仅将遥测数据路由到您控制的收集器；应用符合您合规性要求的保留限制和访问控制。
* 将工具参数和输出视为敏感信息。尽可能在收集器或 SIEM 端进行脱敏。
* 如果您不希望 Codex 在 `CODEX_HOME` 下保存会话脚本，请审查本地数据保留设置（例如 `history.persistence` / `history.max_bytes`）。请参阅 [高级配置](/codex/config-advanced#history-persistence) 和 [配置参考](/codex/config-reference)。
* 如果您在网络访问关闭的情况下运行 CLI，OTel 导出将无法到达您的收集器。如需导出，请在 `workspace-write` 模式下为 OTel 端点允许网络访问，或通过 Codex 云端并将收集器域名添加到您的批准列表中进行导出。
* 定期审查关于审批/沙盒更改和意外工具执行的事件。
OTel 是可选的，旨在补充（而非替代）上述沙盒和审批保护。
## 托管配置
企业管理员可以在 [托管配置](/codex/enterprise/managed-configuration) 中为其工作区配置 Codex 安全设置。请参阅该页面了解设置和策略详情。