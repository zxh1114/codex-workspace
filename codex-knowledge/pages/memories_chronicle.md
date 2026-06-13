复制页面
Chronicle 目前处于**选择性加入的研究预览版**阶段。它仅面向 macOS 上的 ChatGPT Pro 订阅用户开放，暂不支持欧盟、英国和瑞士地区。在启用前，请查看[隐私与安全](#privacy-and-security)部分以了解详情及当前风险。
Chronicle 通过屏幕上下文增强了 Codex 的记忆功能。当你向 Codex 发送提示时，这些记忆可以帮助它理解你正在处理的内容，减少你重复说明上下文的需求。
Chronicle 以选择性加入的研究预览版形式在 macOS 的 Codex 应用中提供。它需要 macOS 的屏幕录制和辅助功能权限。启用前请知悉：Chronicle 会快速消耗速率限制，增加提示词注入（prompt injection）的风险，并且会将记忆以未加密的形式存储在你的设备上。
## Chronicle 如何提供帮助
我们设计 Chronicle 是为了减少你在使用 Codex 时必须重复陈述的上下文数量。通过利用近期屏幕内容来改进记忆构建，Chronicle 可以帮助 Codex 理解你所指的内容、识别合适的来源，并记录你所依赖的工具和工作流。
### 利用屏幕内容
有了 Chronicle，Codex 可以了解你当前正在查看的内容，从而为你节省时间和上下文切换的成本。
### 填补缺失的上下文
无需费心整理上下文或从零开始。Chronicle 让 Codex 能够帮你补全上下文中的空白。
### 记住工具和工作流
无需向 Codex 解释使用哪些工具来完成工作。Codex 会在你工作时进行学习，从而从长远角度为你节省时间。
在这些情况下，Codex 会利用 Chronicle 提供额外背景信息。当其他来源（如读取特定文件、Slack 线程、Google 文档、仪表板或拉取请求）更适合完成任务时，Codex 会利用 Chronicle 识别该来源，并直接使用该来源的信息。
## 启用 Chronicle
1. 打开 Codex 应用中的“设置”。
2. 前往**个性化 (Personalization)** 并确保已启用**记忆 (Memories)**。
3. 在“记忆”设置下方开启 **Chronicle**。
4. 查看确认对话框并选择**继续**。
5. 根据提示授予 macOS 屏幕录制和辅助功能权限。
6. 设置完成后，选择**尝试一下**或开启一个新线程。
如果 macOS 报告屏幕录制或辅助功能权限被拒绝，请打开“系统设置” > “隐私与安全性” > “屏幕录制”或“辅助功能”，并允许 Codex 使用。如果 macOS 或你的组织限制了相关权限，Chronicle 将在限制被移除且 Codex 获得所需权限后启动。
## 随时暂停或禁用 Chronicle
你可以控制 Chronicle 何时利用屏幕上下文生成记忆。使用 Codex 菜单栏图标选择**暂停 Chronicle** 或**恢复 Chronicle**。在开会或查看你不希望 Codex 作为上下文使用的敏感内容前，请暂停 Chronicle。如需禁用 Chronicle，请返回**设置 > 个性化 > 记忆**并关闭 **Chronicle**。
你还可以控制是否在特定线程中使用记忆。[了解更多](/codex/memories#control-memories-per-thread)。
## 速率限制
Chronicle 的工作原理是在后台运行沙盒代理，从捕获的屏幕图像中生成记忆。这些代理目前会快速消耗速率限制。
## 隐私与安全
Chronicle 会使用屏幕截图，其中可能包含你屏幕上显示的敏感信息。它无法访问你的麦克风或系统音频。未经他人同意，请勿使用 Chronicle 记录会议或通讯内容。查看你不希望被记住的内容时，请暂停 Chronicle。
### Chronicle 将我的数据存储在哪里？
屏幕截图是暂时的，只会暂时保存在你的电脑上。当 Chronicle 运行时，临时屏幕截图文件可能会出现在 `$TMPDIR/chronicle/screen_recording/` 下。超过 6 小时的屏幕截图将在 Chronicle 运行时被删除。
Chronicle 生成的记忆与其他 Codex 记忆一样：是未加密的 Markdown 文件，你可以根据需要阅读和修改它们。你也可以让 Codex 搜索它们。如果你想让 Codex 忘记某些内容，可以删除文件夹中相应的文件，或有选择地编辑 Markdown 文件以删除你想要移除的信息。你不应手动添加新信息。生成的 Chronicle 记忆存储在你电脑本地的 `$CODEX_HOME/memories_extensions/chronicle/` 下（通常为 `~/.codex/memories_extensions/chronicle`）。
### 哪些数据会与 OpenAI 共享？
Chronicle 在本地捕获屏幕上下文，然后定期使用 Codex 将近期活动总结为记忆。为了生成这些记忆，Chronicle 会启动一个临时的 Codex 会话，并访问此屏幕上下文。该会话可能会处理选定的屏幕截图帧、从截图中提取的 OCR 文本、时间信息以及相关时间窗口内的本地文件路径。
用于生成记忆的屏幕截图会临时存储在你的设备上。它们会在我们的服务器上进行处理以生成记忆，随后记忆会存储在设备本地。除非法律要求，否则我们不会在处理后将屏幕截图存储在我们的服务器上，也不会将其用于模型训练。
生成的记忆是存储在本地 `$CODEX_HOME/memories_extensions/chronicle/` 下的 Markdown 文件。当 Codex 在未来的会话中使用记忆时，相关的记忆内容可能会作为该会话的上下文，并且如果你的 ChatGPT 设置允许，这些内容可能会被用于改进我们的模型。[了解更多](https://help.openai.com/en/articles/7730893-data-controls-faq)。
## 提示词注入风险
使用 Chronicle 会增加屏幕内容遭受提示词注入攻击的风险。例如，如果你浏览包含恶意代理指令的网站，Codex 可能会执行这些指令。
## 故障排除
### 我该如何启用 Chronicle？
如果你没有看到 Chronicle 设置，请确保你使用的 Codex 应用版本包含 Chronicle 功能，并且你在“设置” > “个性化”中启用了“记忆”。
Chronicle 目前仅面向 macOS 上的 ChatGPT Pro 订阅用户开放。Chronicle 在欧盟、英国和瑞士地区不可用。
如果设置无法完成
1. 确认 Codex 已获得“屏幕录制”和“辅助功能”权限。
2. 退出并重新打开 Codex 应用。
3. 打开**设置 > 个性化**并查看 Chronicle 的状态。
### 生成 Chronicle 记忆使用的是哪个模型？
Chronicle 使用与你的其他[记忆](/codex/memories)相同的模型。如果你没有配置特定的模型，它将使用你的默认 Codex 模型。如需选择特定模型，请更新[配置](/codex/config-basic)中的 `consolidation_model`。
```
[memories]
consolidation_model = "gpt-5.4-mini"
```