复制页面
## 提示词
您通过发送描述您希望其执行的操作的提示（用户消息）来与 Codex 交互。
提示示例
```
Explain how the transform module works and how other modules use it.
```
```
Add a new command-line option `--json` that outputs JSON.
```
当您提交提示时，Codex 会循环工作：它调用模型，然后执行模型输出指示的操作，如读取文件、编辑文件和调用工具。此过程在任务完成或您取消时结束。
与 ChatGPT 一样，Codex 的效力取决于您给出的指令。以下是我们在对 Codex 进行提示时发现的一些有用技巧
* 当 Codex 能够验证其工作时，它会产生更高质量的输出。请包含重现问题、验证功能以及运行 linting 和 pre-commit 检查的步骤。
* 当您将复杂的工作拆分为较小的、专注的步骤时，Codex 处理得更好。较小的任务对 Codex 来说更容易测试，对您来说也更容易审查。如果您不确定如何拆分任务，请让 Codex 提出一个计划。
欲了解更多关于对 Codex 进行提示的想法，请参考[工作流](/codex/workflows)。
## 线程
线程是一个单一的会话：包含您的提示以及随后的模型输出和工具调用。一个线程可以包含多个提示。例如，您的第一个提示可能要求 Codex 实现一个功能，而后续提示可能要求它添加测试。
当 Codex 正在积极处理某个线程时，该线程被称为“运行中”。您可以同时运行多个线程，但应避免两个线程修改相同的文件。您也可以稍后通过另一个提示继续该线程来恢复它。
线程既可以在本地运行，也可以在云端运行
* **本地线程**在您的机器上运行。Codex 可以读取和编辑您的文件并运行命令，因此您可以看到更改并使用现有的工具。为了降低工作区外发生意外更改的风险，本地线程在[沙箱](/codex/agent-approvals-security)中运行。
* **云端线程**在隔离的[环境](/codex/cloud/environments)中运行。Codex 会克隆您的仓库并切换到其正在处理的分支。当您想要并行运行工作或从另一台设备委派任务时，云端线程非常有用。要将云端线程用于您的仓库，请先将代码推送到 GitHub。您还可以[从本地机器委派任务](/codex/ide/cloud-tasks)，这包括您当前的工作状态。
在 Codex 应用中，您还可以在不选择项目的情况下开始聊天。聊天不绑定到保存的仓库或项目文件夹。将它们用于研究、规划、连接工具的工作流，或者 Codex 不应从代码库开始的其他工作。聊天使用 Codex 主目录下由 Codex 管理的 `threads` 目录作为其工作位置。默认情况下，该位置为 `~/.codex/threads`。要更改此状态的基础位置，请设置 `CODEX_HOME`；请参阅[配置和状态位置](/codex/config-advanced#config-and-state-locations)。
## 上下文
当您提交提示时，请包含 Codex 可以使用的上下文，例如对相关文件和图像的引用。Codex IDE 扩展程序会自动将打开的文件列表和选定的文本范围作为上下文。
随着代理的工作，它还会从文件内容、工具输出以及它已完成工作和仍需完成工作的持续记录中收集上下文。
线程中的所有信息必须符合模型的\*\*上下文窗口\*\*，该窗口因模型而异。Codex 会监控并报告剩余空间。对于较长的任务，Codex 可能会通过总结相关信息并舍弃不太相关的细节来自动\*\*压缩\*\*上下文。通过重复压缩，Codex 可以持续处理跨越多个步骤的复杂任务。
## 目标模式
目标模式为 Codex 提供了一个在较长任务中努力实现的持久目标。当工作可能需要许多步骤，或者当 Codex 需要一个它在工作时可以不断检查的明确完成定义时，请使用它。
当您设置目标时，目标文本既作为起始提示也作为完成标准。Codex 使用它来决定下一步做什么以及任务是否完成。在 [Codex 应用](/codex/app/commands#set-or-manage-a-goal-with-goal)、[IDE 扩展程序](/codex/ide/slash-commands)或 [CLI](/codex/cli/slash-commands#set-or-view-a-task-goal-with-goal) 中使用 `/goal` 启动目标模式。
如果斜杠命令列表中未出现 `/goal`，请在 `config.toml` 中启用 `features.goals`
```
[features]
goals = true
```
您还可以从 CLI 运行 `codex features enable goals`，或者让 Codex 运行它。在 Codex 应用中，进度会显示在编辑器上方，带有暂停、恢复、编辑或清除目标的控制按钮。
编写目标时应使 Codex 能够判断其是否成功。好的目标包括具体的结果、可衡量的目标或测试标准。例如
```
Migrate this codebase from JavaScript to TypeScript. The app should compile in
strict mode without explicit `any` type definitions.
```
```
Reduce the time to interactive of the home page to below 1 second.
```
如果目标很难预先定义，请从 `/plan` 开始，让 Codex 在实施前对其进行塑造。您还可以让 Codex 对您进行访谈，并起草一个具有明确成功标准的目标。
目标开始后，您可以继续引导 Codex。发送后续消息以调整约束，例如要求 Codex 使用特定的库或避免特定的方法。当您想要状态回顾或解释而不中断主任务时，请使用侧边聊天。对于长时间运行的工作，请在失去连接前暂停目标，然后在准备好继续时恢复或编辑它。