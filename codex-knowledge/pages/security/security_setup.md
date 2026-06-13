复制页面
本页将引导您完成在 Codex Security 中从初始访问到审核发现以及补救拉取请求的过程。
请先确认您已设置 Codex Cloud。如果没有，请参阅 [Codex Cloud](/codex/cloud) 开始使用。
## 1. 访问与环境
Codex Security 会扫描通过 [Codex Cloud](/codex/cloud) 连接的 GitHub 仓库。
* 确认您的工作区拥有 Codex Security 的访问权限。
* 确认您要扫描的仓库在 Codex Cloud 中可用。
前往 [Codex 环境](https://chatgpt.com/codex/settings/environments)，检查该仓库是否已经拥有一个环境。如果没有，请在继续之前先创建一个。
[打开环境](https://chatgpt.com/codex/settings/environments)
## 2. 新建安全扫描
环境创建完成后，前往[创建安全扫描](https://chatgpt.com/codex/security/scans/new)并选择您刚刚连接的仓库。
[创建安全扫描](https://chatgpt.com/codex/security/scans/new)
Codex Security 会首先从最新的提交开始向后扫描仓库。它利用这些信息来构建扫描上下文，并在有新提交进入时进行刷新。
配置仓库步骤
1. 选择 GitHub 组织。
2. 选择仓库。
3. 选择您想要扫描的分支。
4. 选择环境。
5. 选择一个**历史窗口 (history window)**。较长的窗口可提供更多上下文，但回填所需时间更长。
6. 点击**创建**。
## 3. 初始扫描可能需要一段时间
创建扫描时，Codex Security 会首先对所选历史窗口进行提交级的安全检查。初始回填可能需要几个小时，对于较大的仓库或较长的窗口尤其如此。如果发现结果没有立即显示，这是正常现象。请在开启工单或进行故障排除前等待初始扫描完成。
初始扫描设置是自动且彻底的。这可能需要几个小时。如果第一批发现结果有所延迟，请不要惊慌。
## 4. 审查扫描并优化威胁模型
[审查扫描](https://chatgpt.com/codex/security/scans)
初始扫描完成后，打开扫描结果并审查生成的威胁模型。在初始发现出现后，请更新威胁模型，使其与您的架构、信任边界和业务背景相匹配。这有助于 Codex Security 为您的团队进行问题排序。
如果您希望更改扫描结果，可以根据更新后的范围、优先级和假设来编辑威胁模型。
初始发现出现后，请重新审视该模型，以使扫描指南与当前的优先级保持一致。保持模型更新有助于 Codex Security 生成更好的建议。
有关威胁模型及其如何影响严重程度和鉴别分类的深入解释，请参阅[优化威胁模型](/codex/security/threat-model)。
## 5. 审查发现并修复
初始回填完成后，从 **发现 (Findings)** 视图中审查结果。
[打开发现](https://chatgpt.com/codex/security/findings)
您可以使用两种视图
* **推荐发现 (Recommended Findings)**：仓库中最关键问题的动态前 10 列表
* **所有发现 (All Findings)**：整个仓库中发现结果的可排序、可过滤表格
点击一个发现以打开其详情页面，其中包含：
* 问题的简要描述
* 关键元数据，例如提交详情和文件路径
* 关于影响的上下文推理
* 相关代码片段
* 调用路径或数据流上下文（如果可用）
* 验证步骤和验证输出
您可以审查每个发现，并直接从发现详情页面创建 PR。
[审查发现并创建 PR](https://chatgpt.com/codex/security/findings)
## 相关文档
* [Codex Security](/codex/security) 提供产品概览。
* [常见问题 (FAQ)](/codex/security/faq) 涵盖了常见问题。
* [优化威胁模型](/codex/security/threat-model) 解释了如何改善扫描上下文和发现优先级排序。