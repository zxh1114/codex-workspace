复制页面
沙盒是 Codex 的边界，它允许 Codex 在不获取对您的机器完全访问权限的情况下自主行动。当 Codex 在 **Codex 应用**、**IDE 插件**或 **CLI** 中运行本地命令时，这些命令会在一个受限环境中运行，而不是默认以完全访问权限运行。
该环境定义了 Codex 可以独立执行的操作，例如它可以修改哪些文件，以及命令是否可以使用网络。当任务保持在这些界限内时，Codex 可以继续运行而无需暂停等待确认。当它需要超出这些界限时，Codex 会退回到审批流程。
沙箱和审批是两种相互配合的不同控制机制。沙盒定义了技术边界。审批策略则决定了 Codex 在越界前何时必须停止并询问用户。
## 沙盒的作用
沙盒不仅适用于 Codex 的内置文件操作，还适用于其生成的命令。如果 Codex 运行诸如 `git`、包管理器或测试运行器等工具，这些命令将继承相同的沙盒边界。
Codex 在每个操作系统上使用原生平台强制执行。实现方式在 macOS、Linux、WSL2 和原生 Windows 之间有所不同，但核心理念在所有平台上都是一致的：为智能体提供一个有限的工作空间，以便常规任务可以在明确的限制内自主运行。
## 重要性
沙盒可以减少审批疲劳。Codex 无需让您确认每一项低风险命令，而是可以在您已经批准的边界内读取文件、进行编辑并运行常规项目命令。
它还为您提供了一个更清晰的智能体工作信任模型。您不仅仅是信任智能体的意图；您还可以确信智能体是在强制执行的限制内运行。这使得在让 Codex 独立工作时，更容易掌握它何时会停止并寻求帮助。
## 开始使用
当您使用默认权限模式时，Codex 会自动应用沙盒机制。
### 先决条件
在 **macOS** 上，沙盒通过内置的 Seatbelt 框架开箱即用。
在 **Windows** 上，当您在 PowerShell 中运行时，Codex 使用原生的 [Windows 沙盒](/codex/windows#windows-sandbox)，当您在 WSL2 中运行时，使用 Linux 沙盒实现。
在 **Linux 和 WSL2** 上，请先使用您的包管理器安装 `bubblewrap`：
选择一个选项
```
sudo apt install bubblewrap
```
```
sudo dnf install bubblewrap
```
Codex 使用它在 `PATH` 中找到的第一个 `bwrap` 可执行文件。如果没有可用的 `bwrap` 可执行文件，Codex 会回退到一个捆绑的辅助程序，但该辅助程序需要支持无特权用户命名空间的创建。安装提供 `bwrap` 的发行版包可以确保此设置的可靠性。
当缺少 `bwrap` 或辅助程序无法创建所需的用户命名空间时，Codex 会在启动时显示警告。在限制此 AppArmor 设置的发行版上，建议加载 `bwrap` AppArmor 配置文件，这样 `bwrap` 就可以在不全局禁用该限制的情况下继续工作。
**Ubuntu AppArmor 注意事项：**在 Ubuntu 25.04 上，从 Ubuntu 软件包仓库安装 `bubblewrap` 应该无需额外配置 AppArmor 即可工作。`bwrap-userns-restrict` 配置文件包含在 `apparmor` 包中，位于 `/etc/apparmor.d/bwrap-userns-restrict`。
在 Ubuntu 24.04 上，安装 `bubblewrap` 后，Codex 可能仍会警告无法创建所需的用户命名空间。请复制并加载额外的配置文件：
```
sudo apt update
sudo apt install apparmor-profiles apparmor-utils
sudo install -m 0644 \
/usr/share/apparmor/extra-profiles/bwrap-userns-restrict \
/etc/apparmor.d/bwrap-userns-restrict
sudo apparmor_parser -r /etc/apparmor.d/bwrap-userns-restrict
```
`apparmor_parser -r` 会将配置文件加载到内核中，无需重启。您也可以重新加载所有 AppArmor 配置文件：
```
sudo systemctl reload apparmor.service
```
如果该配置文件不可用或无法解决问题，您可以使用以下命令禁用 AppArmor 无特权用户命名空间限制：
```
sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0
```
## 如何进行控制
大多数用户从产品中的权限控制开始。
在 Codex 应用和 IDE 中，您可以从 Composer 或聊天输入框下方的权限选择器中选择模式。该选择器允许您依赖 Codex 的默认权限、切换到完全访问权限或使用您的自定义配置。
在 CLI 中，使用 [`/permissions`](/codex/cli/slash-commands#update-permissions-with-permissions) 在会话期间切换模式。
## 配置默认值
如果您希望 Codex 每次启动时都保持相同的行为，请使用自定义配置。Codex 将这些默认值存储在其本地设置文件 `config.toml` 中。[配置基础](/codex/config-basic)解释了其工作原理，[配置参考](/codex/config-reference)文档详细列出了 `sandbox_mode`、`approval_policy`、`approvals_reviewer` 和 `sandbox_workspace_write.writable_roots` 的精确键值。使用这些设置来确定 Codex 默认获得多少自主权、可以写入哪些目录、何时应暂停以获取审批，以及谁来评审符合条件的审批请求。
总体而言，常见的沙盒模式包括：
* `read-only`（只读）：Codex 可以检查文件，但在未经审批的情况下无法编辑文件或运行命令。
* `workspace-write`（工作区写入）：Codex 可以读取文件，在工作区内进行编辑，并在此边界内运行常规的本地命令。这是本地工作的默认低摩擦模式。
* `danger-full-access`（危险-完全访问）：Codex 在没有沙盒限制的情况下运行。这取消了文件系统和网络边界，仅当您希望 Codex 以完全访问权限运行时才应使用。
常见的审批策略包括：
* `untrusted`（不受信任）：Codex 在运行不在其受信任集合中的命令之前会进行询问。
* `on-request`（按需请求）：Codex 默认在沙盒内工作，并在需要超出该边界时进行询问。
* `never`（从不）：Codex 不会因审批提示而停止。
当审批是交互式时，您还可以使用 `approvals_reviewer` 选择评审员：
* `user`（用户）：审批提示会显示给用户。这是默认设置。
* `auto_review`（自动评审）：符合条件的审批请求会发送给评审智能体（请参阅 [自动评审](/codex/concepts/sandboxing/auto-review)）。
完全访问权限意味着同时使用 `sandbox_mode = "danger-full-access"` 和 `approval_policy = "never"`。相比之下，低风险本地自动化预设是 `sandbox_mode = "workspace-write"` 和 `approval_policy = "on-request"`，或对应的 CLI 标志 `--sandbox workspace-write --ask-for-approval on-request`。您可以将 `approvals_reviewer` 保留为 `"user"` 进行手动审批，或设置为 `"auto_review"` 进行自动审批评审。
如果您需要 Codex 在多个目录中工作，可写根目录 (writable roots) 让您可以扩展它可以修改的位置，而不必完全移除沙盒。如果您需要更宽或更窄的信任边界，请调整默认沙盒模式和审批策略，而不是依赖一次性的异常处理。
当工作流需要特定异常时，请使用[规则](/codex/rules)。规则允许您在沙盒外允许、提示或禁止命令前缀，这通常比广泛扩大访问权限更合适。有关应用中审批和沙盒行为的高级概述，请参阅 [Codex 应用功能](/codex/app/features#approvals-and-sandboxing)；有关 IDE 特定的设置入口点，请参阅 [Codex IDE 插件设置](/codex/ide/settings)。
自动评审（如果可用）不会改变沙盒边界。它是该边界处审批请求（例如沙盒升级、受阻的网络访问或仍需审批的具有副作用的工具调用）的一种可选 `approvals_reviewer`。在沙盒内已被允许的操作无需额外评审。有关评审员生命周期、触发类型、拒绝语义和配置详细信息，请参阅 [自动评审](/codex/concepts/sandboxing/auto-review)。
平台详细信息位于特定平台的文档中。有关原生 Windows 设置、行为和故障排除，请参阅 [Windows](/codex/windows)。有关沙盒和审批的管理员要求及组织级限制，请参阅 [智能体审批与安全](/codex/agent-approvals-security)。