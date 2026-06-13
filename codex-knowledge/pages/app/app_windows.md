复制页面
[Windows 版 Codex 应用](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi)为您提供了一个统一的界面，用于处理项目、运行并行智能体线程及审查结果。Windows 应用支持核心工作流，如工作树 (worktrees)、自动化、Git 功能、应用内浏览器、工件预览、插件和技能。它通过 PowerShell 和 [Windows 沙箱](/codex/windows#windows-sandbox)在 Windows 上原生运行，您也可以将其配置为在 [Linux 子系统 2 (WSL2)](#windows-subsystem-for-linux-wsl) 中运行。
## 下载并更新 Codex 应用
从 [Microsoft Store](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi) 下载 Codex 应用。
然后按照 [快速入门](/codex/quickstart?setup=app)指南进行设置。
要更新应用，请打开 Microsoft Store，转到**“下载”**，然后点击**“获取更新”**。之后 Store 将安装最新版本。
对于企业用户，管理员可以通过企业管理工具使用 Microsoft Store 应用分发功能来部署该应用。
如果您倾向于使用命令行安装方式，或者需要替代 Microsoft Store UI 的方法，请运行：
```
winget install Codex -s msstore
```
## 原生沙箱
Codex Windows 应用在智能体于 PowerShell 中运行时支持原生 [Windows 沙箱](/codex/windows#windows-sandbox)，并在您于 [Windows Linux 子系统 2 (WSL2)](#windows-subsystem-for-linux-wsl) 中运行智能体时使用 Linux 沙箱。要在任一模式下应用沙箱保护，请在向 Codex 发送消息之前，在 Composer 中将沙箱权限设置为**“默认权限”**。
以完全访问模式运行 Codex 意味着 Codex 将不受限于您的项目目录，并可能执行意料之外的破坏性操作，从而导致数据丢失。请保持沙箱边界，并使用 [规则](/codex/rules)进行有针对性的例外处理，或者将您的 [审批策略设置为“从不”](/codex/agent-approvals-security#run-without-approval-prompts)，以便 Codex 在根据您的 [审批和安全设置](/codex/agent-approvals-security)进行判断时，无需请求提权即可尝试解决问题。
## 自定义您的开发设置
### 首选编辑器
为**“打开”**操作选择一个默认应用，例如 Visual Studio、VS Code 或其他编辑器。您可以按项目覆盖此选择。如果您已经为某个项目从**“打开”**菜单中选择了其他应用，则该项目特定的选择优先。
### 集成终端
您也可以选择默认的集成终端。根据您已安装的软件，选项包括：
* PowerShell
* 命令提示符 (Command Prompt)
* Git Bash
* WSL
此更改仅适用于新的终端会话。如果您已经打开了集成终端，请重启应用或启动一个新线程，更改才会生效。
## Windows Linux 子系统 (WSL)
默认情况下，Codex 应用使用 Windows 原生智能体。这意味着智能体在 PowerShell 中运行命令。该应用仍可通过在需要时使用 `wsl` CLI 来处理位于 Windows Linux 子系统 2 (WSL2) 中的项目。
如果您想从 WSL 文件系统添加项目，请点击**“添加新项目”**或按下 `Ctrl`+`O`，然后在文件资源管理器窗口中输入 `\\wsl$\`。从那里选择您的 Linux 发行版和想要打开的文件夹。
如果您计划继续使用 Windows 原生智能体，建议将项目存储在 Windows 文件系统上，并通过 `/mnt/<驱动器号>/...` 从 WSL 访问它们。这种设置比直接从 WSL 文件系统打开项目更可靠。
如果您希望智能体本身在 WSL2 中运行，请打开**[设置](codex://settings)**，将智能体从 Windows 原生切换为 WSL，并**重启应用**。更改在重启前不会生效。重启后您的项目应保持原位。
WSL1 在 Codex `0.114` 及之前版本中受支持。从 Codex `0.115` 开始，Linux 沙箱迁移至 `bubblewrap`，因此不再支持 WSL1。
您可以独立于智能体配置集成终端。请参阅 [自定义您的开发设置](#customize-for-your-dev-setup)以了解终端选项。您可以根据工作流需要，保持智能体在 WSL 中运行的同时在终端使用 PowerShell，或者两者都使用 WSL。
## 实用的开发工具
当预先安装了以下几种常见的开发工具时，Codex 的工作效果最佳：
* **Git**：驱动 Codex 应用中的审查面板，并允许您检查或还原更改。
* **Node.js**：智能体用于更高效执行任务的常用工具。
* **Python**：智能体用于更高效执行任务的常用工具。
* **.NET SDK**：在您想要构建原生 Windows 应用时非常有用。
* **GitHub CLI**：驱动 Codex 应用中与 GitHub 相关的功能。
通过在 [集成终端](/codex/app/features#integrated-terminal)中粘贴以下命令或要求 Codex 为您安装，使用 Windows 默认包管理器 `winget` 进行安装：
```
winget install --id Git.Git
winget install --id OpenJS.NodeJS.LTS
winget install --id Python.Python.3.14
winget install --id Microsoft.DotNet.SDK.10
winget install --id GitHub.cli
```
安装 GitHub CLI 后，请运行 `gh auth login` 以启用应用中的 GitHub 功能。
如果您需要不同的 Python 或 .NET 版本，请将包 ID 修改为您需要的版本。
## 故障排除与常见问题解答
### 以管理员权限运行命令
如果您需要 Codex 以管理员权限运行命令，请以管理员身份启动 Codex 应用本身。安装后，打开“开始”菜单，找到 Codex，右键选择“以管理员身份运行”。Codex 智能体将继承该权限级别。
### PowerShell 执行策略阻止命令
如果您以前从未在 PowerShell 中使用过 Node.js 或 `npm` 等工具，Codex 智能体或集成终端可能会遇到执行策略错误。
如果 Codex 为您创建了 PowerShell 脚本，也可能会发生这种情况。在这种情况下，在 PowerShell 能够运行这些脚本之前，您可能需要设置一个限制较少的执行策略。
错误提示可能如下所示：
```
npm.ps1 cannot be loaded because running scripts is disabled on this system.
```
常见的解决方法是将执行策略设置为 `RemoteSigned`：
```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned
```
有关详细信息和其他选项，请在更改策略之前查阅微软的 [执行策略指南](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)。
### Windows 上的本地环境脚本
如果您的 [本地环境](/codex/app/local-environments)使用了诸如 `npm` 脚本之类的跨平台命令，您可以为每个平台保留一个共享的设置脚本或操作集。
如果您需要特定于 Windows 的行为，请创建特定于 Windows 的设置脚本或操作。
操作在集成终端所使用的环境中运行。请参阅 [自定义您的开发设置](#customize-for-your-dev-setup)。
本地设置脚本在智能体环境中运行：如果智能体使用 WSL，则在 WSL 中运行；否则在 PowerShell 中运行。
### 与 WSL 共享配置、身份验证和会话
Windows 应用使用与 Windows 原生 Codex 相同的 Codex 主目录：`%USERPROFILE%\.codex`。
如果您同时在 WSL 内部运行 Codex CLI，CLI 默认使用 Linux 主目录，因此它不会自动与 Windows 应用共享配置、缓存的身份验证或会话历史记录。
要共享这些内容，请使用以下方法之一：
* 将 WSL 的 `~/.codex` 与文件系统上的 `%USERPROFILE%\.codex` 同步。
* 通过设置 `CODEX_HOME` 将 WSL 指向 Windows Codex 主目录。
```
export CODEX_HOME=/mnt/c/Users/<windows-user>/.codex
```
如果您希望在每个 shell 中都使用该设置，请将其添加到您的 WSL shell 配置文件中，例如 `~/.bashrc` 或 `~/.zshrc`。
### Git 功能不可用
如果您没有在 Windows 上原生安装 Git，应用将无法使用某些功能。请通过 PowerShell 或 `cmd.exe` 运行 `winget install Git.Git` 进行安装。
### 从 `\\wsl$` 打开的项目检测不到 Git
目前，如果您想将 Windows 原生智能体与也可从 WSL 访问的项目一起使用，最可靠的解决方法是将项目存储在原生 Windows 驱动器上，并通过 `/mnt/<驱动器号>/...` 在 WSL 中访问它。
### `Cmder` 未列在打开对话框中
如果已安装 `Cmder` 但未出现在 Codex 的打开对话框中，请将其添加到 Windows “开始”菜单：右键点击 `Cmder` 并选择**“固定到开始菜单”**，然后重启 Codex 或重启系统。