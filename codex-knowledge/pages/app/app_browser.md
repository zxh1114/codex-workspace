复制页面
内置浏览器为您和 Codex 在对话线程中提供渲染网页的共享视图。当您正在构建或调试 Web 应用，并希望预览页面及添加视觉评论时，请使用此功能。
它适用于本地开发服务器、基于文件的预览以及无需登录的公开页面。对于任何依赖登录状态或浏览器扩展的内容，请使用常规浏览器或 [Codex Chrome 扩展](/codex/app/chrome-extension)。
您可以通过工具栏、点击 URL、在浏览器中手动导航，或按下 `Cmd`+`Shift`+`B`（Windows 为 `Ctrl`+`Shift`+`B`）来打开内置浏览器。
内置浏览器不支持身份验证流、已登录页面、常规浏览器配置文件、Cookie、扩展程序或现有标签页。请仅将其用于 Codex 无需登录即可打开的页面。
请将页面内容视为不可信上下文。请勿在浏览器流程中粘贴密钥或敏感信息。
## 浏览器使用
“浏览器使用”功能允许 Codex 直接操作内置浏览器。当 Codex 需要执行点击、键入、检查渲染状态、截图、下载页面资源、运行只读页面检查 JavaScript 或验证页面修复时，请针对本地开发服务器和基于文件的预览使用此功能。
要使用此功能，请安装并启用浏览器插件。然后，在任务中要求 Codex 使用浏览器，或使用 `@Browser` 直接引用它。该应用会将浏览器活动限制在内置浏览器内，并允许您在设置中管理允许和屏蔽的网站。
示例
```
Use the browser to open https://:3000/settings, reproduce the layout
bug, and fix only the overflowing controls.
```
除非您已允许该网站，否则 Codex 在使用前会进行确认。从允许列表中移除站点后，Codex 将再次进行确认；从屏蔽列表中移除站点后，Codex 将再次询问而不再将其视为屏蔽状态。
对于 Chrome 中已登录的网站，请参阅 [Codex Chrome 扩展](/codex/app/chrome-extension)。
## 预览页面
1. 在 [集成终端](/codex/app/features#integrated-terminal) 中或通过 [本地环境操作](/codex/app/local-environments#actions) 启动应用开发服务器。
2. 通过点击 URL 或在浏览器中手动导航，打开无需身份验证的本地路由、基于文件的页面或公开页面。
3. 结合代码差异对比查看渲染状态。
4. 在需要修改的元素或区域留下浏览器评论。
5. 要求 Codex 处理这些评论，并尽量缩小修改范围。
反馈示例
```
I left comments on the pricing page in the in-app browser. Address the mobile
layout issues and keep the card structure unchanged.
```
## 在页面上添加评论
当错误仅在渲染页面中可见时，请使用浏览器评论为 Codex 提供精确的页面反馈。
* 开启标注模式（Annotation mode），选择元素或区域，然后提交评论。
* 在标注模式下，按住 `Shift` 并点击可选择一个区域。
* 点击时按住 `Cmd` 可立即发送评论。
留下评论后，在对话线程中发送消息要求 Codex 处理。当 Codex 需要进行精确的视觉更改时，评论最为有效。
有效的反馈应当具体
```
This button overflows on mobile. Keep the label on one line if it fits,
otherwise wrap it without changing the card height.
```
```
This tooltip covers the data point under the cursor. Reposition the tooltip so
it stays inside the chart bounds.
```
### 样式反馈
在页面某一部分添加标注时，点击文本输入框旁的配置图标，可为 Codex 提供更细致的样式反馈。您可以修改字体、文本、间距和颜色等数值，直接在页面上预览效果，然后发送标注，使 Codex 有更明确的修改目标。
## 保持浏览器任务范围明确
内置浏览器主要用于审查和迭代。请保持每个浏览器任务足够精简，以便一次性审查完毕。
* 指明页面、路由或本地 URL 的名称。
* 说明您关注的视觉状态，例如加载中、空白、错误或成功。
* 在具体需要更改的元素或区域留下评论。
* 在 Codex 更改代码后审查更新后的路由。
* 在 Codex 使用浏览器之前，要求其启动或检查开发服务器。
对于代码库的更改，请使用 [审查面板](/codex/app/review) 检查更改并留下评论。