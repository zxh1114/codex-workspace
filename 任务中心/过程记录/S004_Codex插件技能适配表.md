---
name: S004_Codex插件技能适配表
type: process_record
status: 已完成初版
date: 2026-06-12
owner: 学习委员
validation_rule: 只把已完成小样验证的能力标注为可试用，其他保持待验证
---

# S004 Codex插件技能适配表

## 一、适配原则

1. 先看岗位问题，再选插件或 Skill。
2. 先选最小可用层，不要把所有问题都推到重型插件。
3. 当前会话“可见”不等于“已验证适合公司流程”。
4. 未做小样验证的能力，不进入正式流程。

## 二、优先适配表

| 能力 | 类型 | 当前状态 | 适用岗位 | 适用场景 | 本轮验证 | 建议 |
|---|---|---|---|---|---|---|
| Browser + `control-in-app-browser` | 插件 + Skill | 已验证 | 学习委员、项目经理、测试/验收岗位 | 网页资料核查、公开网页学习、网页端抖音萃取 | 已用抖音网页端完成小样 | 进入试用 |
| `openai-docs` | Skill | 部分验证 | 学习委员、计算机大神、知识库管理员 | 查 Codex/OpenAI 官方方法、术语边界、产品能力 | 已用官方文档网页回退确认 Codex 能力分层 | 进入试用，继续补本地 helper 验证 |
| `multi_tool_use.parallel` | 开发工具方法 | 已验证 | 学习委员、计算机大神 | 并行读文件、并行查上下文 | 本轮持续使用 | 进入试用 |
| `apply_patch` | 开发工具方法 | 已验证 | 学习委员、计算机大神 | 落中文文件、修知识库、写过程记录 | 本轮持续使用 | 进入试用 |
| `node_repl js` | MCP工具 | 已验证 | 学习委员、计算机大神 | 控制浏览器、做前端/网页验证 | 已驱动 Browser 插件完成网页验证 | 进入试用 |
| Chrome + `control-chrome` | 插件 + Skill | 待验证 | 学习委员、项目经理 | 需要登录态、Cookie、用户浏览器已有状态的网站 | 本轮未使用 | 下轮验证 |
| Computer Use | 插件 | 待验证 | 学习委员、计算机大神 | 桌面软件、跨窗口操作、非浏览器 UI | 本轮未使用 | 下轮验证 |
| HyperFrames by HeyGen | 插件 | 待验证 | 后期剪辑师、视觉设计师、计算机大神 | HTML 视频样片、字幕、转场、配音、TTS | 本轮未使用 | 适合视频产品化验证 |
| Remotion | 插件 | 待验证 | 后期剪辑师、计算机大神 | React 程序化视频、复杂模板化包装 | 本轮未使用 | 适合技术型视频产线验证 |
| `dws` | Skill | 待验证 | 中台、任务中心、项目经理、知识库管理员 | 钉钉文档、表格、审批、知识库、待办 | 本轮未使用 | 适合中台协同验证 |
| `agent-memory-mcp` | Skill | 待验证 | 知识库管理员、学习委员 | 持久记忆、架构决策、模式沉淀 | 本轮未使用 | 适合知识治理验证 |
| `plugin-creator` | Skill | 待验证 | 计算机大神、知识库管理员 | 把成熟 workflow 打包成插件 | 本轮未使用 | 等能力成熟后再用 |
| `skill-creator` | Skill | 待验证 | 学习委员、知识库管理员、计算机大神 | 把岗位流程固化为 Skill | 本轮未使用 | 等方法稳定后再用 |
| `skill-installer` | Skill | 待验证 | 计算机大神 | 安装已有 Skill | 本轮未使用 | 只在确认价值后使用 |

## 三、岗位推荐

| 岗位 | P0 推荐 | P1 推荐 | 暂不推荐 |
|---|---|---|---|
| 学习委员 | Browser、openai-docs、node_repl、parallel | Chrome、dws | Computer Use、creator类 Skill |
| 项目经理 | Browser、dws | Chrome、openai-docs | HyperFrames、Remotion |
| 知识库管理员 | openai-docs、parallel、apply_patch | agent-memory-mcp、skill-creator | Computer Use |
| 计算机大神 | node_repl、Browser、apply_patch | HyperFrames、Remotion、plugin-creator、skill-installer | 无 |
| 视觉设计师 | Browser | HyperFrames、Remotion | Chrome、Computer Use |
| 后期剪辑师 | Browser | HyperFrames、Remotion | Chrome、Computer Use |
| 中台 / 任务中心 | dws、Browser | openai-docs | HyperFrames、Remotion |

## 四、当前可直接试用的方法

| 方法 | 适用岗位 | 为什么能先试用 |
|---|---|---|
| 用 Browser 插件做公开网页学习验证 | 学习委员、项目经理 | 已完成抖音网页端真实小样 |
| 用 `openai-docs` 思路查 Codex 官方边界 | 学习委员、知识库管理员 | 已确认官方文档层次：AGENTS/Skills/MCP/Plugin/Subagent |
| 用 `multi_tool_use.parallel` 并行读上下文 | 学习委员、计算机大神 | 已在多轮任务中稳定使用 |
| 用 `apply_patch` 写中文知识文件 | 学习委员、知识库管理员 | 已在当前工作区稳定使用 |

## 五、当前不能直接进流程的能力

| 能力 | 原因 |
|---|---|
| Chrome 登录态网页学习 | 本轮未验证 |
| Computer Use 桌面学习流程 | 本轮未验证 |
| HyperFrames 视频产线 | 本轮未验证 |
| Remotion 视频产线 | 本轮未验证 |
| plugin-creator / skill-creator 正式能力产品化 | 需要先有成熟方法，再打包 |

## 六、验证优先级建议

1. `Chrome`：验证登录态网页学习，补抖音搜索结果主体与评论区限制。
2. `dws`：验证中台把学习成果同步到钉钉文档/表格/待办。
3. `HyperFrames`：验证能否把学习卡转成视频样片或字幕包装样张。
4. `Remotion`：验证能否做高重复度的视频模板产线。
5. `skill-creator`：把已稳定的学习委员流程固化成 Skill。

## 七、来源

| 来源 | 用途 |
|---|---|
| 当前会话已启用插件清单 | 确认哪些插件实际可用 |
| 当前会话已启用 Skill 清单 | 确认哪些 Skill 实际可见 |
| `https://developers.openai.com/codex/concepts/customization` | 确认 Skill、MCP、Subagent 定位 |
| `https://developers.openai.com/codex/plugins/build` | 确认 Plugin 打包定位 |
| 本轮抖音网页端实操 | 验证 Browser / node_repl 的实际可用性 |

