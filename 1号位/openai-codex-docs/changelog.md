[全部更新](/codex/changelog)  [常规](/codex/changelog?type=general)  [Codex 应用](/codex/changelog?type=codex-app)  [Codex CLI](/codex/changelog?type=codex-cli)
[2026 年 5 月](#month-2026-05)  [2026 年 4 月](#month-2026-04)  [2026 年 3 月](#month-2026-03)  [2026 年 2 月](#month-2026-02)  [2026 年 1 月](#month-2026-01)  [2025 年 12 月](#month-2025-12)  [2025 年 11 月](#month-2025-11)  [2025 年 10 月](#month-2025-10)  [2025 年 9 月](#month-2025-09)  [2025 年 8 月](#month-2025-08)  [2025 年 6 月](#month-2025-06)  [2025 年 5 月](#month-2025-05)
## 2026 年 5 月
* 2026-05-21
### Appshots（应用快照）、目标模式等 26.519
[Appshots](/codex/appshots) 现已在 macOS 的 Codex 应用中推出。只需按下两个 Command 键，即可将最前端的应用窗口发送给 Codex，并附带截图和可用文本，这样 Codex 就能直接利用其他应用的上下文进行工作，无需手动复制、粘贴或描述。
此次发布还包括
+ [目标模式 (Goal mode)](/codex/prompting#goal-mode) 不再是实验性功能，现已在 Codex 应用、IDE 插件和 CLI 中可用。通过目标模式，您可以让 Codex 为实现特定目标进行数小时甚至数天的驱动工作。
+ [远程计算机使用](/codex/app/computer-use#locked-use)，即使在 Mac 锁定后，Codex 也能使用桌面应用，包括通过 Codex Mobile 进行远程操作。Codex 将锁定后的使用限制在主动、受信任的计算机使用回合中，并包含诸如短期授权、覆盖显示、本地输入时重新锁定以及手动解锁回退等安全措施。
+ [插件共享](/codex/plugins/build#share-a-local-plugin-with-your-workspace)现已面向 ChatGPT Business 开放，通过市场源进行共享。企业版支持即将推出。团队可以分发包含技能、应用集成、MCP 服务器和生命周期钩子的可复用插件包。
+ [应用内浏览器的高级标注](/codex/app/browser#styling-feedback)允许您通过标注直接微调字体大小、颜色和间距等样式。这为 Codex 提供了更清晰的变更信号。
+ 应用内浏览器和 Chrome 的浏览器使用体验改进
- Codex 现在可以更快地从页面下载并提取所有图像资源。
- Codex 现在可以通过只读 JS 沙箱更有效地从页面提取结构化数据并更快速地查找信息。
+ Chrome 扩展程序在使用时将减少干扰。当接管现有标签页时，Codex 不再创建标签页组，在任务交接结束时也不再如此。相反，它使用标签页图标来指示状态。
+ 显著提高了浏览器使用的可靠性。我们修复了 Windows 上的错误，解决了插件在非地理屏蔽区域可用性不稳定的问题，以及许多其他影响性能的问题。
* 2026-05-14
### 随时随地与 Codex 协作
您现在可以通过连接到运行 Codex 应用的 Mac，在 ChatGPT 移动应用中使用 Codex。Codex 从连接的主机运行，因此相同的项目、文件、凭据、插件、技能和配置都可以在手机上使用。
请参阅[远程连接](/codex/remote-connections)，了解移动端设置、主机选择、来自连接机器的内容以及 SSH 主机。此次发布还包括[钩子 (Hooks)](/codex/hooks) 的正式发布、用于受信任自动化的 [Codex 访问令牌](/codex/enterprise/access-tokens)以及 [企业管理员设置](/codex/enterprise/admin-setup)指南。
* 2026-05-11
### 扩展的自动审查文档
添加了一个专门的[自动审查 (Auto-review)](/codex/concepts/sandboxing/auto-review) 页面，涵盖审查者生命周期、触发条件、故障行为以及本地或托管配置。
同时更新了[代理审批与安全](/codex/agent-approvals-security)及[沙箱](/codex/concepts/sandboxing)文档，以便更清晰地解释自动审查与沙箱边界之间的关系。
* 2026-05-08
### Codex 应用 26.506
### 新功能
+ 为钩子添加了应用内信任审查流程，并保持钩子设置在完全配置前仍可访问。
### 性能改进与错误修复
+ 恢复了在工具提示重写后可能无法打开的带工具提示的下拉菜单。
+ 在对话线程切换时保留正在进行的消息编辑。
+ 修复了若干桌面工作流回归问题，包括 Windows 终端中的 `Ctrl+V` 粘贴、在应用内浏览器外打开修改后的外部链接，以及将反馈斜杠命令保持在正确的线程中。
+ 改进了加载和面板显示，例如在线程恢复时显示模型加载状态、在加载期间隐藏不可用的模型控件，以及整合了摘要面板布局和悬停修复。
+ 即使在卸载时也保持计算机使用设置控件可见，并禁用了有问题的扩展程序悬停面板。
+ 其他的性能改进和错误修复。
* 2026-05-07
### Codex for Chrome
借助全新的 Chrome 扩展程序，Codex 在处理浏览器中的应用程序和网站时表现更佳。它可以在后台跨标签页并行工作，而无需接管您的浏览器，且您可以随时控制 Codex 可以使用的网站。
在 [Codex Chrome 扩展程序文档](/codex/app/chrome-extension)中了解更多信息。
* 2026-05-06
### Codex 分析治理文档更新
更新了 Codex 企业治理指南，更详细地涵盖了分析仪表板图表、数据导出选项和企业分析 API 端点。
* 2026-05-05
### 创建 Codex 访问令牌
ChatGPT 企业工作区所有者和管理员可以允许经许可的成员创建用于受信任的非交互式 Codex 本地工作流的 Codex 访问令牌。成员可以使用访问令牌通过其 ChatGPT 工作区身份从脚本、调度程序和私有 CI 运行器运行 Codex。
在[访问令牌](/codex/enterprise/access-tokens)中了解更多信息。
* 2026-05-05
### Codex 应用 26.429
### 新功能
+ 增加了听写清理功能以及用于姓名、文件路径和代码符号的可配置听写词典。
+ 在图像灯箱中增加了缩放和下载控件。
### 性能改进与错误修复
+ 改进了针对麦克风、连接和配额故障的语音和听写错误消息。
+ 修复了应用内浏览器注释标记，使其在滚动、缩放和响应式布局更改时保持对齐。
+ 通过保留新创建的拉取请求状态、将更多应用服务器故障归类为需要重启，以及停止耗尽的远程重连循环，使拉取请求的创建和恢复流程更加可靠。
+ 其他的性能改进和错误修复。
## 2026 年 4 月
* 2026-04-24
### Codex 应用 26.423
### 新功能
+ 在实时委派消息上添加了工具提示，以澄清 Codex 使用周围的语音对话作为上下文。
### 性能改进与错误修复
+ 修复了长审查文件中的搜索功能，使下一条和上一条结果能可靠地跳转到屏幕外匹配项。
+ 保持嵌入式 MCP 应用面板在全屏切换和线程重新加载期间不会重启或丢失状态。
+ 修复了若干桌面回归问题，包括本地连接丢失时的托盘崩溃、macOS 全屏菜单条目重复，以及旧版 macOS 上全局听写热键失效的问题。
+ 其他的性能改进和错误修复。
* 2026-04-23
### GPT-5.5 和 Codex 应用更新
[GPT-5.5 现已在 Codex 中可用](https://openai.com/index/introducing-gpt-5-5/)，这是 OpenAI 用于复杂编码、计算机使用、知识工作和研究工作流的最新前沿模型。
#### Codex 中的 GPT-5.5
当 GPT-5.5 出现在您的模型选择器中时，它是大多数 Codex 任务的推荐选择。它对于实现、重构、调试、测试、验证和知识工作工件特别有用。
切换到 GPT-5.5 的方法
+ 在 CLI 中，使用以下命令开启新线程
```
codex --model gpt-5.5
```
或在会话期间使用 `/model`。
+ 在 IDE 插件中，从编写器的模型选择器中选择 GPT-5.5。
+ 在 Codex 应用中，从编写器的模型选择器中选择 GPT-5.5。
如果您尚未看到 GPT-5.5，请将 CLI、IDE 插件或 Codex 应用更新到最新版本。在推广期间，如果 GPT-5.5 尚未提供，请继续使用 GPT-5.4。
#### Codex 应用中的浏览器使用
Codex 应用现在可以让 Codex 操作应用内浏览器来处理本地开发服务器和文件支撑页面。当 Codex 需要点击渲染的 UI、重现视觉错误或验证应用内的本地修复时，请要求其使用浏览器。
浏览器使用通过捆绑的 Browser 插件运行。在设置中，您可以管理该插件并审查允许或阻止的网站。
#### 自动审批审查
Codex 可以在请求运行之前将符合条件的审批提示通过自动审查代理进行路由。配置后，Codex 应用会显示带有审查状态和风险级别的自动审查项目，以便您在决策前查看审查者是批准、拒绝、停止还是超时。
* 2026-04-20
### Codex 应用 26.417
### 新功能
+ 在编写器中增加了本地分支搜索和非图像文件粘贴功能。
+ 增加了可折叠侧边栏部分、托盘使用限制显示以及命令面板主题切换器。
### 性能改进与错误修复
+ 通过更好的差异批处理和保留差异及搜索状态，使审查更快且更稳定。
+ 修复了无项目 cwd 和权限处理、默认文件打开、电子表格建议以及远程控制重连问题。
+ 其他的性能改进和错误修复。
* 2026-04-16
### Codex 现在可以帮助您完成更多工作 26.415
Codex 正成为一个利用 AI 完成工作的更广阔的工作区。此更新让启动工作所需的设置更少，验证 Codex 的构建成果更简单，创建更丰富的输出，并在长时间运行的任务中保持动力。
#### 验证您的更多工作
Codex 应用现包含一个早期的[**应用内浏览器**](/codex/app/browser)。您可以打开无需登录的本地或公共页面，直接对渲染页面进行评论，并要求 Codex 解决页面级反馈。
[**计算机使用**](/codex/app/computer-use)功能允许 Codex 通过查看、点击和输入来操作 macOS 应用，这有助于原生应用测试、模拟器流程、低风险应用设置和 GUI 专用错误。
该功能在发布时不支持欧洲经济区、英国或瑞士。
#### 启动、跟踪和指导工作
[**聊天 (Chats)**](/codex/app/features#projectless-threads) 是无需先选择项目文件夹即可启动的线程。它们对于研究、写作、规划、分析、源收集以及不以代码库为起点的工具驱动工作非常有用。
对于需要稍后检查的工作，[**线程自动化 (Thread automations)**](/codex/app/automations#thread-automations) 可以在预定时间唤醒同一个线程，同时保留对话上下文。使用它们来检查长时间运行的过程、监视更新或继续跟进循环，而无需从头开始。
[**任务侧边栏**](/codex/app/features#task-sidebar)使计划、来源、生成的工件和摘要在 Codex 工作时更易于跟踪。[**上下文感知建议**](/codex/app/settings#context-aware-suggestions)也可以在您启动或返回 Codex 时帮助您拾取相关的后续行动。
#### 在软件开发方面更强大
Codex 现在将更多的**拉取请求工作流**引入了应用中。您可以在侧边栏中检查 [**GitHub 拉取请求**](/codex/app/review#pull-request-reviews)，查看差异中的评论，审查更改的文件，然后要求 Codex 解释反馈、进行更改、检查更改，并推动审查继续进行。
#### 审查更丰富的输出
[**工件查看器**](/codex/app/features#artifact-viewer)可以在您提交或共享之前在侧边栏预览生成的工件，如 PDF 文件、电子表格、文档和演示文稿。[**记忆 (Memories)**](/codex/memories)（在可用时）也可以将过去任务中的有用上下文带入未来的线程，包括稳定的偏好、项目约定和重复的工作模式。
#### 其他功能
+ [远程连接](/codex/remote-connections) - 我们正在 alpha 版本中逐步推出 SSH 远程连接
+ 支持[多个终端](/codex/app/features#integrated-terminal)
+ macOS 菜单栏和 [Windows 系统托盘](/codex/app/windows)支持
+ [多窗口支持](/codex/app/features#floating-pop-out-window)
+ [Intel Mac 支持](/codex/app)
+ [新插件](/codex/plugins)
+ 改进了线程和工具的渲染
* 2026-04-12
### Codex 应用 26.410
### 新功能
+ 增加了命令菜单文件搜索，包括 `Cmd+P` 路由到工作区文件搜索。
+ 在侧边栏文件查看器中增加了对图像、PDF 和 Markdown 的丰富预览。
+ 增加了每个线程的终端标签页、所选文本 Ask Codex 叠加层以及“帮助”菜单反馈条目。
### 性能改进与错误修复
+ 改进了审查差异的空白处理和搜索高亮显示。
+ 修复了应用内浏览器地址栏和外部打开问题，以及若干文件查看器和侧面板错误。
+ 其他的性能改进和错误修复。
* 2026-04-10
### Codex 应用 26.409
### 新功能
+ 增加了 Windows 应用商店更新程序支持。
+ 扩展了拉取请求工作流，包括活动时间线、PR 页面评论以及推送模态框中的推送选择。
+ 在线程侧面板中增加了工作区文件标签页、拖放标签页排序、运行操作编辑以及注销确认对话框。
### 性能改进与错误修复
+ 改进了拉取请求面板性能和评论弹出窗口。
+ 改进了更新和导航的弹性，并修复了无项目可见性、未读状态和置顶行边缘情况。
+ 其他的性能改进和错误修复。
* 2026-04-09
### Codex 应用 26.406
### 新功能
+ 增加了可折叠的内联审查评论以及内联或分离的审查模式。
+ 在线程侧面板中增加了 Git 摘要和来源部分。
+ 增加了新建快速聊天命令和应用中的本地视频嵌入。
### 性能改进与错误修复
+ 在窗口间保留每个对话的线程滚动位置和未读状态。
+ 改进了审查刷新可靠性，并修复了听写丢失、右面板重置以及 GitHub 重连消息传递。
+ 其他的性能改进和错误修复。
* 2026-04-07
### Codex 模型可用性更新
我们正在更新使用 ChatGPT 登录的用户的模型可用性。自 4 月 7 日起，模型选择器不再显示 `gpt-5.2-codex`、`gpt-5.1-codex-mini`、`gpt-5.1-codex-max`、`gpt-5.1-codex`、`gpt-5.1` 或 `gpt-5`。4 月 14 日，我们将从 ChatGPT 登录的 Codex 中移除这些模型。
用户仍然可以选择 `gpt-5.4`、`gpt-5.4-mini`、`gpt-5.3-codex` 和 `gpt-5.2`。ChatGPT Pro 用户还可以选择 `gpt-5.3-codex-spark`。
要在 Codex 中使用其他 API 支持的模型，请使用 API 密钥登录或配置模型提供商。
* 2026-04-01
### Codex 应用 26.325, 26.331, 26.401
### 新功能
+ 在应用中增加了工作区设置。
+ 增加了对自定义 MCP 审批面板的“不再询问”处理和润色。
+ 增加了原生 Windows 更新程序支持，包括 MSIX 支持，以及 Windows 系统托盘菜单，以便 Codex 在最后一个窗口关闭后仍能驻留。
+ 在自动化编写器中增加了应用和文件 `@` 提及，在编写器中显示子代理差异统计信息，并为生成的引用文件增加了工件卡片。
+ 增加了快速聊天应用菜单快捷方式、审查文件树打开菜单、线程中早期的心跳自动化引导以及远程连接的图像支持。
### 性能改进与错误修复
+ 修复了对话仍在运行时审查面板滚动跳转和 PR 状态操作的问题。
+ 修复了若干多窗口问题，以及 `@` 提及结果、重复项目标签、Windows `runGit` 行为以及还原、取消暂存和全部暂存操作。
+ 改进了远程线程和侧边栏润色、Windows 更新恢复、不受支持版本的指导以及整体线程搜索速度。
+ 修复了粘性审查问题，如差异块展开、标题重叠、存档线程崩溃和窗口缩放 shell 大小调整。
+ 其他的性能改进和错误修复。
## 2026 年 3 月
* 2026-03-25
### 在 Codex 中构建和安装插件
Codex 现在支持**插件**：这是可安装的包，将技能、应用集成和 MCP 服务器配置打包在一起，以用于可复用的工作流。
插件在 Codex 应用、CLI 和 IDE 插件中可用。
您可以从插件目录安装精选插件，或者使用 `@plugin-creator` 构建本地插件，并使用工作区范围或主目录范围的市场进行测试。
在[插件文档](/codex/plugins)中了解更多信息。
#### 插件结构
每个插件都是一个文件夹，包含一个必需的 `.codex-plugin/plugin.json` 清单和可选的支持文件
```
my-plugin/
.codex-plugin/
plugin.json   # Required: plugin manifest
skills/         # Optional: packaged skills
.app.json       # Optional: app or connector mappings
.mcp.json       # Optional: MCP server configuration
assets/         # Optional: icons, logos, screenshots
```
#### 按用户或按仓库安装插件
您可以仅为自己安装插件（使用 `~/.agents/plugins/marketplace.json` 和 `~/.codex/plugins/`），或者为项目中的每个人安装插件（使用 `.agents/plugins/marketplace.json` 和仓库本地的插件目录，例如 `./plugins/`）。
#### 精选插件与本地开发
Codex 在插件目录中显示精选的公共插件。Codex 还附带了内置的 `@plugin-creator` 技能，可帮助您构建插件、添加本地市场条目并在与队友共享之前进行测试。
* 2026-03-25
### Codex 应用 26.324
### 新功能
+ 重新设计了技能和插件浏览及管理页面。
+ 增加了单窗口缩放和审查中更清晰的已编辑文件状态。
+ 在侧边栏中增加了自动化标题和图标，以及捆绑的 Raycast 主题。
### 性能改进与错误修复
+ 在重连期间保持已加载的线程和项目可见，并使导航感觉更快。
+ 修复了存档冻结、Markdown 换行、热键窗口回归以及若干权限、终端和工作树问题。
+ 其他的性能改进和错误修复。
* 2026-03-24
### Codex 应用 26.323
### 新功能
+ 增加了对过去 Codex 应用线程的搜索功能，包括侧边栏快捷方式和跳转到最近线程的键盘快捷键。
+ 增加了一键存档项目中所有本地线程的选项。
+ 同步了 Codex 应用和 VS Code 插件之间的关键设置，并在插件中增加了设置入口。
### 性能改进与错误修复
+ 其他的性能改进和错误修复。
* 2026-03-20
### Codex 应用 26.320
### 新功能
+ 增加了浮动编写器 (Floating Composer) v2。
+ 增加了按单词和行跳转的终端快捷键。
+ 改进了插件发现界面和保存图像的文件路径渲染。
### 性能改进与错误修复
+ 修复了子代理转次项目缺失时的侧边栏崩溃问题。
+ 修复了弹出线程路由并为编写器图像附件保留了本地路径。
+ 其他的性能改进和错误修复。
* 2026-03-19
### Codex 应用 26.318, 26.319
### 新功能
+ 将技能添加到 `@` 菜单，以便您可以从编写器中将其与其他提及内容一起插入。
+ `Cmd/Ctrl+F` 现在以您当前选定的文本开始，这使得搜索审查和差异更快，同时改进了更广泛的审查导航功能，例如刷新的文件树和基于百分比的文件树调整大小。
+ 在应用启动时增加了品牌加载闪烁效果。
### 性能改进与错误修复
+ 改进了审查中折叠的差异摘要。
+ 修复了斜杠命令焦点和编写器对齐问题，并润色了插件卡片和步骤详情。
+ 其他的性能改进和错误修复。
* 2026-03-18
### Codex 应用 26.317
### 新功能
+ 您现在可以从较早的消息分叉对话，而不仅仅是从最新的转次。
+ 增加了切换模型和推理级别的斜杠命令，并使斜杠命令在草稿提示符中间生效。
+ 为计划模式问题增加了通知，以便在 Codex 需要输入时更容易注意到。
### 性能改进与错误修复
+ 修复了跨工作树和 VS Code 插件的线程交接和子代理导航问题。
+ 其他的性能改进和错误修复。
* 2026-03-17
### Codex 引入 GPT-5.4 mini
GPT-5.4 mini 现已在 Codex 中可用，这是一个快速、高效的模型，适用于轻量级编码任务和子代理。
它在编码、推理、图像理解和工具使用方面比 GPT-5 mini 有所改进，同时运行速度快 2 倍以上。在 Codex 中，GPT-5.4 mini 使用的额度仅为 GPT-5.4 的 30%，因此在达到限制之前，类似任务可以运行的时间延长约 3.3 倍。
GPT-5.4 mini 在 Codex 应用、CLI、IDE 插件和 Web 版 Codex 中可用。GPT-5.4 mini 也已在 API 中提供。
使用 GPT-5.4 mini 进行代码库探索、大文件审查、处理支持文档以及其他对推理要求不高的子代理工作。对于更复杂的规划、协调和最终判断，请从 GPT-5.4 开始。
切换到 GPT-5.4 mini 的方法
+ 在 CLI 中，使用以下命令开启新线程
```
codex --model gpt-5.4-mini
```
或在会话期间使用 `/model`。
+ 在 IDE 插件中，从编写器的模型选择器中选择 GPT-5.4 mini。
+ 在 Codex 应用中，从编写器的模型选择器中选择 GPT-5.4 mini。
如果您尚未看到 GPT-5.4 mini，请将 CLI、IDE 插件或 Codex 应用更新到最新版本。
* 2026-03-16
### Codex 应用 26.313
### 新功能
+ 在标题栏中增加了后退和前进按钮，以便您可以在最近的屏幕之间更快移动。
+ 从线程菜单中增加了“在 Finder 中打开”、“在资源管理器中打开”或“在文件管理器中打开”操作，以直接跳转到线程的项目文件夹。
### 性能改进与错误修复
+ 改进了恢复和线程错误提示，并在出错时提供更清晰的详情。
+ 其他的性能改进和错误修复。
* 2026-03-12
### Codex 应用 26.312
### 主题
通过在**设置**中选择基础主题、调整强调色、背景色和前景色以及更改 UI 和代码字体，来更改 Codex 应用的外观。您还可以与朋友共享您的自定义主题。
### 焕新自动化
您现在可以选择自动化是在本地运行还是在工作树上运行，定义自定义推理级别和模型，并使用模板寻找新自动化的灵感。
### 性能改进与错误修复
各种错误修复和性能改进。
* 2026-03-11
### Codex 应用 26.311
### 新功能
+ Codex 现在可以读取当前线程的集成终端，因此它可以检查正在运行的开发服务器的状态，或在与您一起工作时回顾失败的构建输出。
### 性能改进与错误修复
+ 其他的性能改进和错误修复。
* 2026-03-05
### Codex 引入 GPT-5.4
GPT-5.4 现已在 Codex 中可用，作为 OpenAI 用于专业工作最强大且高效的前沿模型。
它将推理、编码和代理工作流的最新进展结合在一个模型中，是大多数 Codex 任务的推荐选择。
在 Codex 中，GPT-5.4 是第一个具有原生计算机使用能力的通用模型。Codex 中的 GPT-5.4 包括对 1M 上下文窗口的实验性支持。它支持跨应用程序的复杂工作流和长周期任务，具有更强的工具使用和工具搜索能力，帮助代理更高效地查找和使用正确的工具。
GPT-5.4 在您可以使用的所有地方均可用：Codex 应用、CLI、IDE 插件和 Web 版 Codex 云端。GPT-5.4 也已在 API 中提供。
切换到 GPT-5.4 的方法
+ 在 CLI 中，使用以下命令开启新线程
```
codex --model gpt-5.4
```
或在会话期间使用 `/model`。
+ 在 IDE 插件中，从编写器的模型选择器中选择 GPT-5.4。
+ 在 Codex 应用中，从编写器的模型选择器中选择 GPT-5.4。
如果您尚未看到 GPT-5.4，请将 CLI、IDE 插件或 Codex 应用更新到最新版本。
* 2026-03-05
### Codex 应用 26.305
### 性能改进与错误修复
+ 改进了远程连接，包括更清晰的连接错误、更好的状态更新以及线程和设置视图中更清晰的主机标签。
+ 修复了 Windows 集成终端上的复制和粘贴快捷键。
+ 修复了已存档的置顶线程可能重新出现在侧边栏中的问题。
+ 修复了当应用已打开时，重复的 `codex://new` 链接可能停止预填充新对话的问题。
+ 其他的性能改进和错误修复。
* 2026-03-04
### Codex 应用 26.304
#### Windows 版 Codex 应用
Codex 应用现已在 Windows 上可用。该应用为您提供了一个统一的界面，用于跨项目工作、运行并行代理线程以及在一个地方审查结果。
Codex 应用在 Windows 上使用 PowerShell 和原生 Windows 沙箱进行边界权限限制原生运行，因此您可以在 Windows 上使用 Codex，而无需将工作流迁移到 WSL、虚拟机或停用沙箱。
Windows 应用包含 Codex 应用的其他核心功能
+ [技能](/codex/app/features#skills-support)以发现和扩展 Codex 能力。
+ [自动化](/codex/app/automations)以在后台运行工作。
+ [工作树](/codex/app/worktrees)以处理同一项目中的独立任务。
如果您更喜欢在 WSL 中进行开发，也可以切换 Codex 代理和集成终端在那里运行。
从 [Microsoft Store](https://get.microsoft.com/installer/download/9PLM9XGG6VKS?cid=website_cta_psi) 下载并使用您的 ChatGPT 帐户或 API 密钥登录。有关设置和配置详情，请参阅[设置](/codex/app/windows#setup)、[在 Codex 应用中使用 WSL](/codex/app/windows#use-wsl-with-the-codex-app) 以及[为您的开发设置自定义应用](/codex/app/windows#customize-the-app-for-your-development-setup)。
* 2026-03-03
### Codex 应用 26.303
### 新功能
+ 增加了一个工作树设置，用于开启或关闭 Codex 管理的工作树的自动清理。
+ 增加了在本地和[工作树](/codex/app/worktrees)之间移动线程的交接支持。
+ 在语言菜单中增加了明确的英语选项。
### 性能改进与错误修复
+ 改进了 GitHub 和拉取请求工作流。
+ 改进了审批提示和应用连接登录流程。
+ 其他的性能改进和错误修复。
## 2026 年 2 月
* 2026-02-28
### Codex 应用 26.228
### 性能改进与错误修复
+ 修复了 Codex 在流式传输响应时对话和任务视图可能停止更新的回归问题。
+ 其他的性能改进和错误修复。
* 2026-02-27
### Codex 应用 26.227
### 新功能
+ 在任务行和 PR 按钮中增加了拉取请求状态徽章，包括草稿、打开、合并和关闭状态。
+ 增加了工作树设置，用于选择在清理旧工作树之前保留多少个 Codex 管理的工作树。
### 性能改进与错误修复
+ 改进了长对话和代码审查中的滚动和导航，包括修复线程跳转、侧边栏抖动和差异滚动问题。
+ 改进了应用启动可靠性和键盘缩放行为。
+ 其他的性能改进和错误修复。
* 2026-02-26
### Codex 应用 26.226
### 新功能
+ 在编写器中增加了新的 MCP 快捷方式，包括安装关键字建议以及“添加上下文”中的 MCP 服务器子菜单。
+ 增加了对内联审查评论中 `@mentions` 和技能提及的支持。
### 性能改进与错误修复
+ 改进了 MCP 工具调用的渲染和 Mermaid 图表错误处理。
+ 修复了已停止的终端命令可能继续显示为正在运行的问题。
+ 其他的性能改进和错误修复。
* 2026-02-17
### Codex 应用 26.217
### 新功能
+ 增加了对重排排队消息的拖放支持。
+ 在所选模型降级时增加了警告。
### 改进和错误修复
+ 通过模糊文件搜索改进了文件工作流，并在重启后提供更好的附件恢复。
+ 其他的性能改进和错误修复。
* 2026-02-12
### 引入 GPT-5.3-Codex-Spark
[今天，我们发布了 GPT-5.3-Codex-Spark 的研究预览版](https://openai.com/index/introducing-gpt-5-3-codex-spark/)，它是 GPT-5.3-Codex 的一个较小版本，也是我们首个专为实时编码设计的模型。Codex-Spark 经过优化，感觉近乎瞬时，每秒可提供超过 1000 个 token，同时在现实世界的编码任务中保持高度能力。
Codex-Spark 以研究预览版形式面向 ChatGPT Pro 用户在最新的 Codex 应用、CLI 和 IDE 插件中提供。此发布也标志着我们与 Cerebras 合作的第一个里程碑。
发布时，Codex-Spark 仅支持文本，并具有 128k 上下文窗口。在研究预览期间，使用量有单独的模型特定限制，且不计入标准 Codex 限制。在高需求期间，在我们平衡各用户的可靠性时，访问速度可能会变慢或排队。
切换到 GPT-5.3-Codex-Spark 的方法
+ 在 CLI 中，使用以下命令开启新线程
```
codex --model gpt-5.3-codex-spark
```
或在会话期间使用 `/model`。
+ 在 IDE 插件中，从编写器的模型选择器中选择 GPT-5.3-Codex-Spark。
+ 在 Codex 应用中，从编写器的模型选择器中选择 GPT-5.3-Codex-Spark。
如果您尚未看到 GPT-5.3-Codex-Spark，请将 CLI、IDE 插件或 Codex 应用更新到最新版本。
GPT-5.3-Codex-Spark 在发布时不在 API 中提供。对于 API 密钥工作流，请继续使用 `gpt-5.2-codex`。
* 2026-02-12
### Codex 应用 26.212
### 新功能
+ 对 GPT-5.3-Codex-Spark 的支持
+ 增加了对话分叉
+ 增加了[浮动弹出窗口](/codex/app/features#floating-pop-out-window)以随身携带对话
### 错误修复
+ 改进了性能并修复了错误
Windows 版 Codex 应用的 alpha 测试也已开始。[点击此处注册](https://openai.com/form/codex-app/)以成为潜在的 alpha 测试人员。
* 2026-02-10
### Codex 应用 26.210
### 新功能
+ 在分支选择器中增加了分支搜索。
+ 在编写器中输入 `plan` 时，增加了进入计划模式的更清晰指导。
+ 增加了对并行审批的支持。
### 改进和错误修复
+ 其他的性能改进和错误修复。
* 2026-02-09
### Cursor 和 VS Code 中的 GPT-5.3-Codex
从今天开始，GPT-5.3-Codex 在 Cursor 和 VS Code 中原生可用。
API 访问作为分阶段发布的一部分，正开始向一小部分客户开放。
这是第一个根据准备框架 (Preparedness Framework) 被视为高安全能力的模型。
安全控制将继续扩展，API 访问将在未来几周内扩大。
* 2026-02-08
### Codex 应用 26.208
### 新功能
+ 在命令面板中增加了 MCP 和个性化操作。
+ 将后续行为更新为默认排队。
### 改进和错误修复
+ 其他的性能改进和错误修复。
* 2026-02-06
### Codex 应用 26.206
### 新功能
+ 增加了一个文件引用操作，可在您的 OS 文件管理器中直接显示文件。
### 改进和错误修复
+ 改进了对大型审查的处理，取消了审查窗格中的整体差异大小上限。
+ 其他的性能改进和错误修复。
* 2026-02-05
### 引入 GPT-5.3-Codex
[今天我们发布了 GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/)，这是迄今为止最强大的代理编码模型，适用于复杂的现实世界软件工程。
GPT-5.3-Codex 结合了 GPT-5.2-Codex 的前沿编码性能与更强的推理和专业知识能力，并为 Codex 用户提升了 25% 的运行速度。它在代理工作时也更善于协作——提供更频繁的进度更新并实时响应指导。
GPT-5.3-Codex 可通过付费 ChatGPT 计划在您可以使用 Codex 的任何地方获得：Codex 应用、CLI、IDE 插件和 Web 版 Codex 云端。该模型的 API 访问权限即将推出。
切换到 GPT-5.3-Codex 的方法
+ 在 CLI 中，使用以下命令开启新线程
```
codex --model gpt-5.3-codex
```
或在会话期间使用 `/model`。
+ 在 IDE 插件中，确保您已使用 ChatGPT 登录，然后从编写器的模型选择器中选择 GPT-5.3-Codex。
+ 在 Codex 应用中，确保您已使用 ChatGPT 登录，然后从编写器的模型选择器中选择 GPT-5.3-Codex。
+ 如果您没有看到 GPT-5.3-Codex，请将 CLI、IDE 插件或 Codex 应用更新到最新版本。
对于 API 密钥工作流，请在 API 支持推出时继续使用 `gpt-5.2-codex`。
* 2026-02-05
### Codex 应用 26.205
### 新功能
+ 对 **[GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/)** 的支持。
+ 增加了中途指导。在 Codex 工作时提交消息以引导其行为。
+ 附加或拖放任何文件类型。
### 错误修复
+ 修复应用的闪烁问题。
* 2026-02-04
### Codex 应用 26.204
### 新功能
+ 增加了 **Zed** 和 **Textmate** 作为打开文件和文件夹的选项。
+ 在审查面板中增加了 PDF 预览。
### 错误修复
+ 性能改进。
* 2026-02-03
### Codex 应用 26.203
### 新功能
+ 增加了双击线程列表重命名线程的功能。
### 改进和错误修复
+ 将 **Sync** 重命名为 **Handoff**，并在交接 UI 中增加了更清晰的源/目标统计信息。
+ 其他的性能改进和错误修复。
* 2026-02-02
### 引入 Codex 应用
#### Codex 应用
macOS 版 Codex 应用是一个桌面界面，用于并行运行代理线程并就长时间运行的任务与代理协作。它包括一个项目侧边栏、线程列表和用于跟踪跨项目工作的审查窗格。
关键功能
+ [跨项目多任务处理](/codex/app/features#multitask-across-projects)
+ [内置工作树支持](/codex/app/worktrees)
+ [语音听写](/codex/app/features#voice-dictation)
+ [内置 Git 工具](/codex/app/features#built-in-git-tools)
+ [技能](/codex/app/features#skills-support)
+ [自动化](/codex/app/automations)
在限时内，**ChatGPT Free 和 Go 包含 Codex**，并且 **Plus、Pro、Business、Enterprise 和 Edu** 计划可获得 **双倍速率限制**。这些更高的限制适用于应用、CLI、您的 IDE 和云端。
在[介绍 Codex 应用](https://openai.com/index/introducing-the-codex-app/)的博文中了解更多信息。
查看 [Codex 应用文档](/codex/app)了解更多。
[开始使用 Codex 应用](https://persistent.oaistatic.com/codex-app-prod/Codex.dmg)
## 2026 年 1 月
* 2026-01-28
### Web 搜索现已默认启用
Codex 现在在 Codex CLI 和 IDE 插件中为本地任务启用了 Web 搜索。默认情况下，Codex 使用 Web 搜索缓存，这是 OpenAI 维护的 Web 结果索引。缓存模式返回预索引结果而不是获取实时页面，而实时模式则从 Web 获取最新数据。如果您正在使用 `--yolo` 或其他[完全访问沙箱设置](/codex/agent-approvals-security)，Web 搜索默认返回实时结果。要禁用此行为或切换模式，请使用 `web\_search` 配置选项
+ `web\_search = "cached"`（默认；从 Web 搜索缓存提供结果）
+ `web\_search = "live"`（获取 Web 上的最新数据；与 `--search` 相同）
+ `web\_search = "disabled"` 以移除该工具
要了解更多信息，请查看[配置文档](/codex/config-basic)。
* 2026-01-23
### 团队配置 (Team Config) 实现共享配置
团队配置将团队用于在不同仓库和机器上标准化 Codex 的文件分组。使用它来共享
+ `config.toml` 默认值
+ `rules/` 用于沙箱外的命令控制
+ `skills/` 用于可复用的工作流
Codex 从当前工作目录、父文件夹和仓库根目录中的 `.codex/` 文件夹以及用户 (`~/.codex/`) 和系统 (`/etc/codex/`) 位置加载这些层。优先级较高的位置覆盖优先级较低的位置。
管理员仍然可以使用 `requirements.toml` 强制执行约束，它会覆盖默认值，无论位置如何。
在[团队配置](/codex/enterprise/admin-setup#team-config)中了解更多信息。
* 2026-01-22
### 自定义提示词弃用
自定义提示词现已弃用。请使用[技能](/codex/skills)来实现可复用的指令和工作流。
* 2026-01-14
### GPT-5.2-Codex API 可用性
GPT-5.2-Codex 现已在 API 中提供，也适用于使用 API 登录 Codex 的用户。
要了解更多关于使用 GPT-5.2-Codex 的信息，请查看我们的 [API 文档](https://platform.openai.com/docs/models/gpt-5.2-codex)。
## 2025 年 12 月
* 2025-12-19
### Codex 中的代理技能
Codex 现在支持 **代理技能 (Agent skills)**：可复用的指令包（加上可选的脚本和资源），帮助 Codex 可靠地完成特定任务。
技能在 Codex CLI 和 IDE 插件中均可用。
您可以通过输入 `$skill-name`（例如 `$skill-installer` 或安装后的实验性 `$create-plan` 技能）显式调用技能，或让 Codex 根据您的提示词自动选择技能。
在[技能文档](/codex/skills)中了解更多信息。
#### 基于文件夹的标准 (agentskills.io)
遵循公开的 [代理技能规范](https://agentskills.ac.cn/specification)，技能是一个文件夹，包含一个必需的 `SKILL.md` 和可选的支持文件
```
my-skill/
SKILL.md       # Required: instructions + metadata
scripts/       # Optional: executable code
references/    # Optional: documentation
assets/        # Optional: templates, resources
```
#### 按用户或按仓库安装技能
您可以仅为自己安装技能（在 `~/.codex/skills` 中），或通过将技能签入到仓库中的 `.codex/skills` 中为项目中的每个人安装技能。
Codex 还附带了一些内置的系统技能以便入门，包括 `$skill-creator` 和 `$skill-installer`。`$create-plan` 技能是实验性的，需要安装（例如：`$skill-installer install the create-plan skill from the .experimental folder`）。
#### 精选技能目录
Codex 附带了一套受 OpenAI 流行工作流启发的[精选技能](https://github.com/openai/skills)。使用 `$skill-installer` 安装它们，随着时间的推移，我们将提供更多技能。
* 2025-12-18
### 引入 GPT-5.2-Codex
[今天我们发布了 GPT-5.2-Codex](https://openai.com/index/gpt-5-2-codex)，这是迄今为止最先进的代理编码模型，适用于复杂的现实世界软件工程。
GPT-5.2-Codex 是 [GPT-5.2](https://openai.com/index/introducing-gpt-5-2/) 的一个版本，针对 Codex 中的代理编码进行了进一步优化，包括通过上下文压缩改善长周期工作、对重构和迁移等大型代码更改的表现更强、在 Windows 环境中性能提高以及网络安全能力显著增强。
从今天开始，对于使用 ChatGPT 登录的用户，CLI 和 IDE 插件将默认使用 `gpt-5.2-codex`。该模型的 API 访问权限即将推出。
如果您的 [`config.toml` 配置文件](/codex/local-config)中指定了模型，您可以尝试为新的 Codex CLI 会话使用 `gpt-5.2-codex`
```
codex --model gpt-5.2-codex
```
您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 插件中，您可以从下拉菜单中选择 GPT-5.2-Codex。
如果您想切换所有会话，可以通过更新 `config.toml` [配置文件](/codex/local-config)将默认模型更改为 `gpt-5.2-codex`
```
model = "gpt-5.2-codex”
```
* 2025-12-04
### 引入 Codex for Linear
在问题中分配或提及 @Codex 以启动 Codex 云任务。当 Codex 工作时，它会向 Linear 发布更新，提供指向已完成任务的链接，以便您审查、打开 PR 或继续工作。
要了解更多关于如何通过 MCP 和新集成将 Codex 连接到 Linear 的信息，请查看 [Codex for Linear 文档](/codex/integrations/linear)。
## 2025 年 11 月
* 2025-11-24
### 使用量和额度修复
针对 Codex 使用量和额度的几个问题进行的少量更新
+ 调整所有使用量仪表板以显示“剩余限制”以保持一致性。CLI 之前显示的是“已用限制”。
+ 修复了防止用户购买额度的问题，如果他们的 ChatGPT 订阅是通过 iOS 或 Google Play 购买的。
+ 修复了 CLI 可能显示过时使用信息的问题；现在无需先发送消息即可刷新。
+ 优化了后端以帮助全天平滑使用量，无论总体 Codex 负载或流量路由如何。之前，用户可能会运气不好，连续遇到几次缓存未命中，导致使用量大大减少。
* 2025-11-18
### 引入 GPT-5.1-Codex-Max
[今天我们发布了 GPT-5.1-Codex-Max](https://openai.com/index/gpt-5-1-codex-max)，这是我们新的前沿代理编码模型。
GPT-5.1-Codex-Max 基于我们基础推理模型的更新构建，该模型在软件工程、数学、研究等代理任务中进行了训练。GPT-5.1-Codex-Max 在开发周期的每个阶段都更快、更智能、且 token 效率更高——这是迈向成为可靠编程合作伙伴的又一步。
从今天开始，对于使用 ChatGPT 登录的用户，CLI 和 IDE 插件将默认使用 `gpt-5.1-codex-max`。该模型的 API 访问权限即将推出。
对于非延迟敏感的任务，我们还增加了一种新的超高 (xhigh) 推理力度，让模型可以思考更长的时间以获得更好的答案。我们仍然建议将中等力度作为大多数任务的日常选择。
如果您的 [`config.toml` 配置文件](/codex/local-config)中指定了模型，您可以尝试为新的 Codex CLI 会话使用 `gpt-5.1-codex-max`
```
codex --model gpt-5.1-codex-max
```
您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 插件中，您可以从下拉菜单中选择 GPT-5.1-Codex。
如果您想切换所有会话，可以通过更新 `config.toml` [配置文件](/codex/local-config)将默认模型更改为 `gpt-5.1-codex-max`
```
model = "gpt-5.1-codex-max”
```
* 2025-11-13
### 引入 GPT-5.1-Codex 和 GPT-5.1-Codex-Mini
随着 [API 中 GPT-5.1 的发布](https://openai.com/index/gpt-5-1-for-developers/)，我们正在 Codex 中引入新的 `gpt-5.1-codex-mini` 和 `gpt-5.1-codex` 模型选项，这是 GPT-5.1 的一个版本，针对长时间运行的代理编码任务以及在 Codex 或类似 Codex 的工具中使用进行了优化。
从今天开始，macOS 和 Linux 上的 CLI 和 IDE 插件将默认使用 `gpt-5.1-codex`，而 Windows 上将默认使用 `gpt-5.1`。
如果您的 [`config.toml` 配置文件](/codex/local-config)中指定了模型，您可以尝试为新的 Codex CLI 会话使用 `gpt-5.1-codex`
```
codex --model gpt-5.1-codex
```
您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 插件中，您可以从下拉菜单中选择 GPT-5.1-Codex。
如果您想切换所有会话，可以通过更新 `config.toml` [配置文件](/codex/local-config)将默认模型更改为 `gpt-5.1-codex`
```
model = "gpt-5.1-codex”
```
* 2025-11-07
### 引入 GPT-5-Codex-Mini
今天我们向 Codex CLI 和 IDE 插件引入了新的 `gpt-5-codex-mini` 模型选项。该模型是 `gpt-5-codex` 的一个更小、更具成本效益但能力稍逊的版本，它作为 ChatGPT 订阅的一部分为您提供了约 4 倍的使用量。
从今天开始，当您达到 5 小时使用限制的 90% 时，CLI 和 IDE 插件将自动建议切换到 `gpt-5-codex-mini`，以帮助您更长时间工作而不会中断。
您可以尝试为新的 Codex CLI 会话使用该模型
```
codex --model gpt-5-codex-mini
```
您也可以在 CLI 中使用 `/model` 斜杠命令。在 Codex IDE 插件中，您可以从下拉菜单中选择 GPT-5-Codex-Mini。
或者，可以通过更新 `config.toml` [配置文件](/codex/local-config)将默认模型更改为 `gpt-5-codex-mini`
```
model = "gpt-5-codex-mini”
```
* 2025-11-06
### GPT-5-Codex 模型更新
我们发布了 GPT-5-Codex 的一个小更新
+ 使用 `apply\_patch` 进行更可靠的文件编辑。
+ 更少的破坏性操作，如 `git reset`。
+ 在文件中遇到用户编辑时更具协作性的行为。
+ 在时间和使用量上效率提高 3%。
## 2025 年 10 月
* 2025-10-30
### ChatGPT Pro 和 Plus 上的额度
ChatGPT Plus 和 Pro 上的 Codex 用户现在可以使用按需额度，以获取超出计划包含范围的更多 Codex 使用量。[了解更多。](/codex/pricing)
* 2025-10-22
### 在 GitHub 问题和 PR 上标记 @Codex
您现在可以在队友的拉取请求上标记 `@codex` 以提出澄清问题、请求跟进或要求 Codex 进行更改。GitHub 问题现在也支持 `@codex` 提及，因此您可以从任何问题启动任务，而无需离开您的工作流。
* 2025-10-06
### Codex 现已全面发布 (GA)
Codex 现已全面发布，具有 3 项新功能 — Slack 中的 @Codex、Codex SDK 和新的管理工具。
#### Slack 中的 @Codex
您现在可以直接从 Slack 向 Codex 提问和分配任务。请参阅 [Slack 指南](/codex/integrations/slack)以开始。
#### Codex SDK
使用 Typescript Codex SDK 将支持 Codex CLI 的同一个代理集成到您自己的工具和工作流中。借助新的 Codex GitHub Action，您可以轻松地将 Codex 添加到 CI/CD 工作流中。请参阅 [Codex SDK 指南](/codex/sdk)以开始。
```
import { Codex } from "@openai/codex-sdk";
const agent = new Codex();
const thread = await agent.startThread();
const result = await thread.run("Explore this repo");
console.log(result);
const result2 = await thread.run("Propose changes");
console.log(result2);
```
#### 新的管理控制和分析
ChatGPT 工作区管理员现在可以编辑或删除 Codex 云环境。通过托管配置文件，他们可以为 CLI 和 IDE 使用设置安全默认值，并监控 Codex 如何在本地使用命令。新的分析仪表板可帮助您跟踪 Codex 使用情况和代码审查反馈。在[企业管理员指南](/codex/enterprise/admin-setup)中了解更多。
#### 可用性和定价更新
Slack 集成和 Codex SDK 从今天开始面向 ChatGPT Plus、Pro、Business、Edu 和 Enterprise 计划的开发者提供，而新的管理功能将提供给 Business、Edu 和 Enterprise 计划。从 10 月 20 日开始，Codex 云任务将计入您的 Codex 使用量。查看 [Codex 定价指南](/codex/pricing)了解计划特定的详情。
## 2025 年 9 月
* 2025-09-23
### API 中的 GPT-5-Codex
GPT-5-Codex 现已在 Responses API 中提供，您也可以在 Codex CLI 中通过您的 API 密钥使用它。我们计划定期更新此模型快照。它的定价与 GPT-5 相同。您可以在我们的 [模型页面](https://platform.openai.com/docs/models/gpt-5-codex)上了解有关此模型的定价和速率限制的更多信息。
* 2025-09-15
### 引入 GPT-5-Codex
#### 新模型：GPT-5-Codex
GPT-5-Codex 是 GPT-5 的一个版本，针对 Codex 中的代理编码进行了进一步优化。当您使用 ChatGPT 帐户登录时，它在 IDE 插件和 CLI 中可用。它还为云代理和 GitHub 中的代码审查提供支持。
要了解关于 GPT-5-Codex 的更多信息及其在软件工程任务中与 GPT-5 的性能对比，请参阅我们的[公告博文](https://openai.com/index/introducing-upgrades-to-codex/)。
#### 图像输出
在云端处理前端工程任务时，GPT-5-Codex 现在可以在 Codex Web 中显示 UI 截图供您审查。通过图像输出，您可以迭代设计而无需在本地检出分支。
#### Codex CLI 新功能
+ 您现在可以使用 `codex resume` 从上次中断的地方恢复会话。
+ 上下文压缩在会话接近上下文窗口限制时会自动对其进行总结。
在[最新发行说明](https://github.com/openai/codex/releases/tag/rust-v0.36.0)中了解更多信息
## 2025 年 8 月
* 2025-08-27
### 8 月下旬更新
#### IDE 插件（兼容 VS Code、Cursor、Windsurf）
Codex 现在在您的 IDE 中运行，并带有用于快速本地迭代的交互式 UI。轻松在模式和推理力度之间切换。
#### 使用 ChatGPT 登录 (IDE & CLI)
一键认证，无需 API 密钥，并使用 ChatGPT Enterprise 额度。
#### 本地与云端之间移动工作
从 IDE 向 Codex Web 交接任务，并能够将更改应用到本地，这样您无需离开编辑器即可委派工作。
#### 代码审查
Codex 超越了静态分析。它根据意图检查 PR，跨代码库和依赖项进行推理，并且可以运行代码来验证更改的行为。
* 2025-08-21
### 8 月中旬更新
#### 图像输入
您现在可以在 Codex Web 的提示词中附加图像。这对于要求 Codex 实现前端更改或跟进白板会议非常有用。
#### 容器缓存
Codex 现在缓存容器以更快地启动新任务和跟进任务（提速 90%），将中位数启动时间从 48 秒降至 5 秒。您可以选择配置维护脚本来更新缓存状态下的环境，为新任务做准备。请参阅文档了解更多。
#### 自动环境设置
现在，没有手动设置脚本的环境会自动运行常见包管理器的标准安装命令，如 yarn、pnpm、npm、go mod、gradle、pip、poetry、uv 和 cargo。这减少了新环境 40% 的测试失败率。
## 2025 年 6 月
* 2025-06-13
### N 个中的最佳 (Best of N)
Codex 现在可以同时为单个任务生成多个响应，帮助您快速探索可能的解决方案以选择最佳方法。
#### 修复与改进
+ 添加了一些键盘快捷键和一个浏览它们的页面。按下 macOS 上的 ⌘-/ 和其他平台上的 Ctrl+/ 即可打开。
+ 除了现有的“environment”、“prompt”和“tab=archived”参数外，还添加了“branch”查询参数。
+ 在容器设置期间下载仓库时添加了加载指示器。
+ 增加了对取消任务的支持。
+ 修复了导致任务在设置过程中失败的问题。
+ 修复了在设置脚本更改了被 gitignore 的文件的环境中运行跟进任务的问题。
+ 改进了代理理解和应对网络访问限制的方式。
+ 提高了描述 Codex 正在做什么的文本更新率。
+ 将 Pro 和 Business 用户的设置脚本持续时间限制提高到 20 分钟。
+ 润色代码差异：您现在可以 option-click 代码差异标题来全部展开/折叠它们。
* 2025-06-03
### 6 月更新
#### 代理互联网访问
现在您可以在任务执行期间给 Codex 访问互联网的权限，以安装依赖项、升级包、运行需要外部资源的测试等。
互联网访问默认关闭。Plus、Pro 和 Business 用户可以为特定环境启用它，并对 Codex 可以访问的域和 HTTP 方法进行精细控制。企业版用户的互联网访问权限即将推出。
在[文档](/codex/cloud/agent-internet)中了解有关使用和风险的更多信息。
#### 更新现有 PR
现在您可以在跟进任务时更新现有的拉取请求。
#### 语音听写
现在您可以向 Codex 听写任务。
#### 修复与改进
+ 在个人资料菜单中添加了此更新日志的链接。
+ 增加了对二进制文件的支持：应用补丁时，支持所有文件操作。使用 PR 时，目前仅支持删除或重命名二进制文件。
+ 修复了 iOS 上跟进任务在任务列表中显示重复的问题。
+ 修复了 iOS 上拉取请求状态过期的问题。
+ 修复了跟进任务中环境错误地以第一次转次的状态启动，而不是最近状态的问题。
+ 修复了任务事件和日志的国际化问题。
+ 改进了设置脚本的错误消息。
+ 将任务差异的限制从 1 MB 提高到 5 MB。
+ 将设置脚本的持续时间限制从 5 分钟提高到 10 分钟。
+ 润色了 GitHub 连接流程。
+ 在解决错过通知的问题后，重新启用了 iOS 上的实时活动 (Live Activities)。
+ 为使用 SSO 或社交登录的用户删除了强制性双重身份验证要求。
## 2025 年 5 月
* 2025-05-22
### 重构环境页面
现在设置代码执行变得更轻松、更快捷。
#### 修复与改进
+ 添加了一个按钮以重试失败的任务
+ 添加了指标以显示代理在设置后在没有网络访问的情况下运行
+ 添加了在推送 PR 后复制 git 补丁的选项
+ 增加了对 Unicode 分支名称的支持
+ 修复了秘钥未传递给设置脚本的错误
+ 修复了存在分支名称冲突时创建分支的问题。
+ 修复了渲染包含多字符表情符号的差异的问题。
+ 改进了启动任务、运行设置脚本、推送 PR 或与 GitHub 断开连接时的错误消息，使其更具体并指明如何解决错误。
+ 改进了团队入职流程。
+ 润色了新任务加载时的外观。
+ 润色了跟进编写器。
+ 将 GitHub 断开连接减少了 90%。
+ 将 PR 创建延迟降低了 35%。
+ 将工具调用延迟降低了 50%。
+ 将任务完成延迟降低了 20%。
+ 开始将页面标题设置为任务名称，以便更易于区分 Codex 标签页。
+ 调整了系统提示词，以便代理知道它在没有网络的情况下工作，并可以建议用户设置依赖项。
+ 更新了文档。
* 2025-05-19
### ChatGPT iOS 应用中的 Codex
当您不在办公桌前时，启动任务、查看差异并推送 PR。