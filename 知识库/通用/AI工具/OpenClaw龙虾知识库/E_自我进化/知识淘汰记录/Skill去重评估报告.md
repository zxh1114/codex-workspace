# Skill去重评估报告

> 评估日期：2026-05-26
> 依据：[E_自我进化/知识质检与淘汰体系.md](E_自我进化/知识质检与淘汰体系.md) 五维度评估法

---

## 一、浏览器自动化（10个 → 保留2个）

### 保留 🟢

| Skill | 理由 | 独占价值 |
|-------|------|---------|
| **agent-browser** | Rust CLI最快，轻量可靠，日常浏览器操作首选 | 50ms延迟、snapshots+refs结构化输出 |
| **playwright** (Playwright Automation+MCP+Scraper) | Playwright全功能，含MCP+脚本+测试，重型任务首选 | JS渲染页、多步表单、PDF生成、MCP双模式 |

### 冗余 🔴（功能被保留项覆盖）

| Skill | 冗余原因 | 替代方 |
|-------|---------|--------|
| playwright-mcp | playwright已含MCP模式 | playwright |
| playwright-browser-automation | 直接Playwright API，playwright已覆盖 | playwright |
| agent-browser-core | agent-browser的精简版，功能子集 | agent-browser |
| browser-automation (Stagehand) | 与stagehand-browser-cli完全重复 | stagehand-browser-cli |
| 浏览器自动化 | browser-use的中文副本，完全重复 | browser-use |

### 备用 🟡（特殊场景可能用到）

| Skill | 备用理由 | 何时启用 |
|-------|---------|---------|
| browser-use | 独立CLI工具，持久守护进程 | 需要跨会话保持浏览器状态时 |
| stagehand-browser-cli | 自然语言驱动，支持Browserbase云端 | 需要云端浏览器或自然语言操控时 |
| openclaw-browser-auto | CDP远程连接Docker | 需要连接远程Chrome/Docker浏览器时 |

### 使用指南

```
日常浏览器操作（导航/点击/截图/提取）→ agent-browser
重型自动化（JS渲染/表单/PDF/测试/MCP）→ playwright
远程Chrome/Docker → openclaw-browser-auto
自然语言操控 → stagehand-browser-cli
```

---

## 二、自我进化（3个 → 保留1个主力+1个辅助）

### 保留 🟢

| Skill | 角色 | 理由 |
|-------|------|------|
| **self-improving-agent** | 主力 | 最完整：3层记忆(HOT/WARM/COLD)+WAL协议+PDCA循环+自省自评 |
| **proactive-agent** | 辅助 | 独占"主动预判"能力：WAL协议+Working Buffer+Autonomous Crons |

### 冗余 🔴

| Skill | 冗余原因 |
|-------|---------|
| self-improving | 功能被self-improving-agent完全覆盖，后者更完整（含proactive模式） |

### 分工

```
自我反思/错误纠正/知识积累 → self-improving-agent
主动预判需求/定时自省/持续性跟踪 → proactive-agent
```

> 注：proactive-agent的WAL协议与self-improving-agent有部分重叠，但proactive-agent独有"主动行动"能力（不等用户指令就提前做事），这是互补的。

---

## 三、抖音工具（7个 → 全部保留，明确分工）

这7个Skill各有明确独立功能，**不是冗余，是分工不同**：

| Skill | 核心功能 | 触发场景 | 状态 |
|-------|---------|---------|------|
| **douyin-transcribe-api** | API方式提取视频字幕 | 有抖音链接需要提取文字 | 🟢 核心 |
| **douyin-transcribe-skill** | 浏览器方式转录+智能处理 | 需要总结/归档/讨论视频内容 | 🟢 核心 |
| **douyin-auto-search-learn** | 搜索→采集→提取→生成学习报告 | 需要在抖音搜索学习某话题 | 🟢 核心 |
| **douyin-hot** | 获取抖音热榜/热搜数据 | 需要查看抖音热门内容 | 🟡 备用 |
| **douyin-report-search** | 深度搜索+CAPTCHA+数据分析+HTML报告 | 需要深度分析某话题的传播数据 | 🟡 备用 |
| **douyin-auto-reply** | 自动回复评论+私信引流 | 需要管理抖音评论区 | 🟡 备用 |
| **douyin-video-publish** | 浏览器自动化发布视频 | 需要发视频到抖音 | 🟡 备用 |

### 分工流程图

```
搜索学习 → douyin-auto-search-learn
提取字幕 → douyin-transcribe-api (API快) / douyin-transcribe-skill (功能多)
看热榜   → douyin-hot
深度分析 → douyin-report-search
发视频   → douyin-video-publish
管评论   → douyin-auto-reply
```

### 补充说明

- **douyin-transcribe-api vs douyin-transcribe-skill**：两者都是转录，但方式不同
  - `transcribe-api`：通过API调用coze-js-api，速度快，适合批量处理
  - `transcribe-skill`：通过浏览器自动化+本地处理，功能更全（总结/归档/讨论），适合单视频深度处理
  - **不算冗余**，是两种技术路径

---

## 四、其他Skill状态评估

| Skill | 状态 | 理由 |
|-------|------|------|
| find-skills | 🟢 核心 | 安装新Skill的前置工具 |
| skill-vetter | 🟢 核心 | 安全审计，防止恶意Skill |
| github | 🟢 核心 | Git操作必备 |
| ontology | 🟡 备用 | 知识图谱，暂无高频使用 |
| metaso-search | 🟡 备用 | 秘塔搜索，与WebSearch有重叠 |
| hopeids | 🟡 备用 | 用途待确认 |
| common-installation-troubleshooting | 🟡 备用 | 排障参考 |
| vscode | 🟡 备用 | VSCode排障参考 |
| feishu-enhanced | 🟡 备用 | 飞书集成，用户暂未高频使用 |
| 腾讯云COS | 🟡 备用 | COS存储管理 |
| 腾讯云COS向量 | 🟡 备用 | 向量搜索 |
| 腾讯文档 | 🟡 备用 | 腾讯文档操作 |
| 飞书套件 | 🔴 与feishu-enhanced重叠 | 功能被feishu-enhanced覆盖 |
| 钉钉套件 | 🟡 备用 | 钉钉集成 |
| MCP管理器 | 🟡 备用 | MCP管理 |
| 技能创建指南 | 🟡 备用 | Skill开发参考 |

---

## 五、建议删除的Skill

以下Skill建议卸载或重命名标记为废弃（需用户确认）：

1. 🔴 **浏览器自动化** — browser-use的中文副本，完全重复
2. 🔴 **playwright-mcp** — playwright已含MCP
3. 🔴 **playwright-browser-automation** — playwright已含直接API
4. 🔴 **agent-browser-core** — agent-browser已含核心功能
5. 🔴 **browser-automation** (Stagehand) — 与stagehand-browser-cli重复
6. 🔴 **self-improving** — self-improving-agent已完全覆盖
7. 🔴 **飞书套件** — feishu-enhanced更完整

**共7个冗余Skill待清理。**

---

## 六、执行记录

| 日期 | 操作 | 结果 |
|------|------|------|
| 2026-05-26 | 首次全量Skill评估 | 识别7个冗余、5个备用、2个需保留核心 |
