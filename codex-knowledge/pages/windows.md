复制页面
使用原生 [Codex 应用](/codex/app/windows)、[CLI](/codex/cli) 或 [IDE 扩展](/codex/ide)在 Windows 上使用 Codex。
Windows 上的 Codex 应用支持核心工作流，例如并行智能体线程 (parallel agent threads)、工作树 (worktrees)、自动化、Git 功能、应用内浏览器、工件预览、插件和技能。
[使用 Windows 上的 Codex 应用
通过原生 Windows 应用，跨项目协作、运行并行智能体线程并在一个地方查看结果。](/codex/app/windows)
根据环境和配置，Codex 可通过以下三种实用方式在 Windows 上运行：
* 以原生方式在 Windows 上运行，并使用更强大的 `elevated`（提权）沙盒；
* 以原生方式在 Windows 上运行，并使用后备的 `unelevated`（未提权）沙盒；
* 或在 [Linux 版 Windows 子系统 2](https://learn.microsoft.com/en-us/windows/wsl/install) (WSL2) 内运行，该环境使用 Linux 沙盒实现。
## Windows 沙盒
当您在 Windows 上原生运行 Codex 时，智能体模式会使用 Windows 沙盒来阻止对工作文件夹之外的文件系统写入，并在未经您明确批准的情况下禁止网络访问。
原生 Windows 沙盒支持两种模式，您可以在 `config.toml` 中进行配置：
```
[windows]
sandbox = "elevated" # or "unelevated"
```
`elevated` 是首选的原生 Windows 沙盒。它使用专用的低权限沙盒用户、文件系统权限边界、防火墙规则以及沙盒内运行命令所需的本地策略更改。
`unelevated` 是后备的原生 Windows 沙盒。它使用源自当前用户的受限 Windows 令牌来运行命令，应用基于 ACL 的文件系统边界，并使用环境级的离线控制而非专用的离线用户防火墙规则。虽然它比 `elevated` 弱，但在本地或企业策略阻止管理员批准的设置时，它依然有用。
如果两种模式都可用，请使用 `elevated`。如果默认的原生沙盒在您的环境中无法工作，请使用 `unelevated` 作为故障排除时的后备方案。
默认情况下，两种沙盒模式都使用专用桌面以实现更强的 UI 隔离。只有在需要旧版 `Winsta0\Default` 行为以实现兼容性时，才设置 `windows.sandbox_private_desktop = false`。
### 沙盒权限
以完全访问模式运行 Codex 意味着 Codex 不仅限于您的项目目录，并且可能会执行意想不到的破坏性操作，从而导致数据丢失。为了更安全地实现自动化，请保持沙盒边界，并针对特定异常使用 [规则](/codex/rules)，或将您的 [批准策略设置为从不 (never)](/codex/agent-approvals-security#run-without-approval-prompts)，以便 Codex 在基于您的 [批准和安全设置](/codex/agent-approvals-security) 时尝试解决问题，而无需请求升级权限。
### Windows 版本矩阵
| Windows 版本 | 支持级别 | 备注 |
| --- | --- | --- |
| Windows 11 | 推荐 | Windows 上运行 Codex 的最佳基准。如果您正在标准化企业部署，请使用此版本。 |
| 较新的、已完全更新的 Windows 10 | 尽力支持 (Best effort) | 可以使用，但可靠性低于 Windows 11。对于 Windows 10，Codex 依赖于现代控制台支持（包括 ConPTY）。实际上，要求 Windows 10 1809 或更高版本。 |
| 旧版 Windows 10 构建 | 不推荐 | 更有可能缺少所需的控制台组件（如 ConPTY），且在企业配置中更容易失败。 |
其他环境假设
* 应安装 `winget`。如果缺失，请在设置 Codex 前更新 Windows 或安装 Windows 软件包管理器。
* 推荐的原生沙盒依赖于管理员批准的设置。
* 某些受企业管理设备即使在操作系统版本本身可用的情况下，也会阻止所需的设置步骤。
### 授予沙盒读取权限
当命令因 Windows 沙盒无法读取目录而失败时，请使用：
```
/sandbox-add-read-dir C:\absolute\directory\path
```
该路径必须是现有的绝对目录。在命令执行成功后，后续在沙盒中运行的命令可以在当前会话期间读取该目录。
默认使用原生 Windows 沙盒。原生 Windows 沙盒在保持相同安全性的同时，提供了最佳性能和最高速度。当您需要在 Windows 上使用原生 Linux 环境、您的工作流已在 WSL2 中，或原生 Windows 沙盒模式无法满足您的需求时，请选择 WSL2。
## Linux 版 Windows 子系统 (WSL)
如果您选择 WSL2，Codex 将在 Linux 环境内运行，而不是使用原生 Windows 沙盒。如果您需要在 Windows 上使用原生 Linux 工具、您的存储库和开发者工作流已在 WSL2 中，或者原生 Windows 沙盒模式均不适用于您的环境，这将非常有用。
WSL1 在 Codex `0.114` 及之前版本受支持。自 Codex `0.115` 起，Linux 沙盒迁移至 `bubblewrap`，因此不再支持 WSL1。
### 在 WSL 内启动 VS Code
有关分步说明，请参阅 [VS Code 官方 WSL 教程](https://vscode.js.cn/docs/remote/wsl-tutorial)。
#### 先决条件
* 已安装 WSL 的 Windows。要安装 WSL，请以管理员身份打开 PowerShell，然后运行 `wsl --install`（Ubuntu 是常用选择）。
* 已安装 [WSL 扩展](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) 的 VS Code。
#### 从 WSL 终端打开 VS Code
```
# From your WSL shell
cd ~/code/your-project
code .
```
这将打开一个 WSL 远程窗口，根据需要安装 VS Code Server，并确保集成终端在 Linux 中运行。
#### 确认已连接到 WSL
* 查看状态栏，若显示绿色 `WSL: <发行版名称>`，即表示已连接。
* 集成终端应显示 Linux 路径（例如 `/home/...`）而不是 `C:\`。
* 您可以通过以下方式验证：
```
echo $WSL_DISTRO_NAME
```
这将打印您的发行版名称。
如果您在状态栏中没有看到“WSL: …”，请按 `Ctrl+Shift+P`，选择 `WSL: Reopen Folder in WSL`，并将您的存储库保存在 `/home/...`（而非 `C:\`）下以获得最佳性能。
如果 Windows 应用或项目选择器未显示您的 WSL 存储库，请在文件选择器或资源管理器中键入 `\wsl$`，然后导航到您发行版的家目录。
### 在 WSL 中使用 Codex CLI
从提权的 PowerShell 或 Windows Terminal 运行这些命令：
```
# Install default Linux distribution (like Ubuntu)
wsl --install
# Start a shell inside Windows Subsystem for Linux
wsl
```
然后从您的 WSL shell 运行这些命令：
```
# https://learn.microsoft.com/en-us/windows/dev-environment/javascript/nodejs-on-wsl
# Install Node.js in WSL (via nvm)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/master/install.sh | bash
# In a new tab or after exiting and running `wsl` again to install Node.js
nvm install 22
# Install and run Codex in WSL
npm i -g @openai/codex
codex
```
### 在 WSL 内编写代码
* 在 Windows 挂载路径（如 `/mnt/c/…`）中工作可能比在 Windows 原生路径中慢。请将存储库保留在您的 Linux 家目录（例如 `~/code/my-app`）下，以获得更快的 I/O 并减少符号链接和权限问题。
```
mkdir -p ~/code && cd ~/code
git clone https://github.com/your/repo.git
cd repo
```
* 如果您需要从 Windows 访问文件，它们在资源管理器中位于 `\wsl$\Ubuntu\home\<用户>` 下。
## 故障排除与常见问题解答
如果您正在排查受管理的 Windows 机器，请从原生沙盒模式、Windows 版本以及 Codex 显示的任何策略错误入手。大多数原生 Windows 支持问题源于沙盒设置、登录权限或文件系统权限，而非编辑器本身。