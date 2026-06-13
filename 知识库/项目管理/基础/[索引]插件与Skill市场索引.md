# Codex 插件与 Skill 市场索引

> 最后更新：2026-06-10
> 用途：快速查找可用的 Codex 插件和 Skill 资源

---

## 一、官方渠道（已验证）

### 1. Codex 应用内插件目录
- **入口**：Codex 桌面端 → 插件标签页
- **分类**：
  - **OpenAI 精选**：面向所有用户推荐的插件（如 Browser、Chrome、Computer Use、LaTeX、HyperFrames）
  - **分享给您**：由 ChatGPT 工作区其他成员共享的插件
  - **由您创建**：您自己创建或添加到个人工作区的插件
- **特点**：安全可靠，自动更新，一键安装

### 2. Codex CLI 插件目录
- **入口**：运行 `codex` → 输入 `/plugins`
- **说明**：按市场分组浏览，支持安装/卸载/启用/禁用

### 3. MCP 官方注册表（MCP Registry）
- **地址**：https://registry.modelcontextprotocol.io/
- **说明**：MCP 官方服务器注册表，可搜索和浏览已发布的 MCP 服务器
- **API 文档**：https://registry.modelcontextprotocol.io/docs

### 4. 开放智能体技能标准
- **地址**：https://agentskills.ac.cn
- **说明**：中文网站，Codex Skill 基于此标准构建，包含技能规范和文档

---

## 二、社区精选列表（已验证）

### MCP 服务器合集
| 名称 | 地址 | 说明 |
|------|------|------|
| MCP 官方参考服务器 | https://github.com/modelcontextprotocol/servers | 官方维护的参考实现 |
| Awesome MCP Servers (appcypher) | https://github.com/appcypher/awesome-mcp-servers | 社区精选 MCP 服务器列表 |
| Awesome MCP Servers (punkpeye) | https://github.com/punkpeye/awesome-mcp-servers | 社区精选，配套网站 https://glama.ai/mcp/servers |
| Awesome MCP Servers (wong2) | https://github.com/wong2/awesome-mcp-servers | 社区精选，配套网站 https://mcpservers.org |
| Awesome Remote MCP Servers | https://github.com/jaw9c/awesome-remote-mcp-servers | 远程 MCP 服务器列表 |
| AiMCP | https://www.aimcp.info | MCP 客户端和服务器集合 |

### MCP 官方参考服务器（可直接使用）
| 服务器 | 命令 | 用途 |
|--------|------|------|
| Fetch | `npx -y @modelcontextprotocol/server-fetch` | 网页内容抓取 |
| Filesystem | `npx -y @modelcontextprotocol/server-filesystem` | 文件操作 |
| Git | `uvx mcp-server-git` | Git 仓库操作 |
| Memory | `npx -y @modelcontextprotocol/server-memory` | 知识图谱记忆 |
| Sequential Thinking | `npx -y @modelcontextprotocol/server-sequential-thinking` | 逐步推理 |
| Time | `npx -y @modelcontextprotocol/server-time` | 时间和时区转换 |

### MCP 开发框架
| 框架 | 语言 | 说明 |
|------|------|------|
| FastMCP | TypeScript | 快速构建 MCP 服务器 |
| MCP-Framework | TypeScript | 优雅构建 MCP 服务器，带 CLI |
| FastAPI to MCP | Python | 自动将 FastAPI 端点暴露为 MCP 工具 |
| Higress MCP Server | Go/WASM | 阿里巴巴出品，通过 API 网关托管 MCP 服务器 |
| Spring AI MCP Server | Java | Spring Boot 自动配置 MCP 服务器 |
| PHP MCP Server | PHP | PHP 实现 MCP 服务器 |

---

## 三、国内可用资源

### 1. 国内镜像与加速
- **GitHub 镜像**：ghproxy.com、mirror.ghproxy.com
- **npm 镜像**：registry.npmmirror.com
- **PyPI 镜像**：pypi.tuna.tsinghua.edu.cn

### 2. 国内 MCP 服务器/集成
| 服务 | 接入方式 | 说明 |
|------|---------|------|
| 钉钉 | DWS Skill（已安装） | 支持表格、日历、群聊、审批等 |
| 飞书 | 自定义 MCP | 需自建 MCP 服务器 |
| 企业微信 | 自定义 MCP | 需自建 MCP 服务器 |
| 阿里云 Higress | MCP Server Hosting | 阿里巴巴开源，通过网关托管 MCP 服务器 |
| 阿里云 API | 自定义 MCP | 通过阿里云 SDK 接入 |

### 3. 国内开发者工具
| 工具 | 地址 | 说明 |
|------|------|------|
| OpenMCP Client | https://github.com/LSTM-Kirigaya/openmcp-client | VSCode/Trae/Cursor 插件，调试 MCP 服务器 |
| llm-analysis-assistant | https://github.com/xuzexin-hz/llm-analysis-assistant | MCP 客户端，支持调用和监控 |

---

## 四、如何发现和安装插件/Skill

### 方法 1：Codex 应用内
1. 打开 Codex → 插件标签页
2. 浏览或搜索插件
3. 点击安装，按提示完成认证

### 方法 2：Codex CLI
```bash
# 打开插件浏览器
codex
/plugins

# 管理市场
codex plugin marketplace add owner/repo
codex plugin marketplace list
codex plugin marketplace upgrade
codex plugin marketplace remove marketplace-name
```

### 方法 3：安装 Skill
```bash
# 使用 skill-installer
$skill-installer <skill-name>

# 或从 GitHub 仓库安装
$skill-installer <github-repo-path>
```

### 方法 4：创建自定义插件
```bash
# 使用 plugin-creator
$plugin-creator
```

### 方法 5：手动添加市场
在 `~/.agents/plugins/marketplace.json` 或项目根目录 `.agents/plugins/marketplace.json` 中添加：
```json
{
  "plugins": [
    {
      "source": { "path": "./my-plugin" },
      "interface": { "displayName": "我的插件" }
    }
  ]
}
```

---

## 五、本工作区已安装资源

### 插件（5个）
| 插件名 | 来源 | 用途 |
|--------|------|------|
| Browser | OpenAI 官方 (openai-bundled) | 内置浏览器，操作本地网页 |
| Chrome | OpenAI 官方 (openai-bundled) | 控制外部 Chrome 浏览器 |
| Computer Use | OpenAI 官方 (openai-bundled) | 控制 Windows 桌面应用 |
| LaTeX | OpenAI 官方 (openai-bundled) | 编译 LaTeX 文档 |
| HyperFrames | HeyGen (openai-curated) | HTML 转视频，动画制作；方法见 `[方法]HyperFrames视频生成.md` |

### Skill（系统级 5个 + 用户级 6个）
| Skill 名 | 位置 | 用途 |
|---------|------|------|
| imagegen | ~/.codex/skills/.system | 生成/编辑图片 |
| openai-docs | ~/.codex/skills/.system | OpenAI 文档查询 |
| plugin-creator | ~/.codex/skills/.system | 创建 Codex 插件 |
| skill-creator | ~/.codex/skills/.system | 创建 Codex Skill |
| skill-installer | ~/.codex/skills/.system | 安装 Skill |
| agent-memory-mcp | ~/.agents/skills | 记忆管理 |
| dws | ~/.agents/skills + ~/.codex/skills | 钉钉产品能力 |
| 人才库 | ~/.agents/skills | 人才库管理 |
| 子代理调度 | ~/.agents/skills | 子代理调度 |
| 知识库优化 | ~/.agents/skills | 知识库优化 |
| 视频中心知识库 | ~/.agents/skills | 视频中心知识库 |

---

## 六、推荐安装

### 高价值 MCP 服务器
1. **@modelcontextprotocol/server-fetch** → 网页抓取
2. **@modelcontextprotocol/server-memory** → 持久化记忆
3. **@modelcontextprotocol/server-git** → Git 操作增强
4. **mcp-server-github** → GitHub 集成（需 Token）

### 高价值插件类型
1. **代码执行**：Python、Node.js 运行时
2. **版本控制**：GitHub、GitLab 集成
3. **数据库**：PostgreSQL、MySQL、SQLite
4. **云服务**：AWS、Azure、阿里云
5. **通讯**：Slack、Discord、钉钉、飞书
6. **设计**：Figma
7. **数据科学**：Jupyter、Pandas

---

## 七、注意事项

- **安全性**：安装第三方插件前，请审查代码来源
- **网络限制**：国内访问 GitHub 可能受限，建议使用镜像
- **兼容性**：插件版本需与 Codex CLI 版本匹配
- **更新**：定期运行 `codex plugin marketplace upgrade` 保持最新
- **Windows 注意**：npx 命令在 Codex MCP 配置中需用 `cmd /c npx` 包装

---

## 八、更新记录

| 日期 | 更新内容 |
|------|---------|
| 2026-06-10 | 初始版本，基于网上验证整理官方渠道、社区列表、国内资源 |

---

> **提示**：本索引已通过网络验证。如需最新信息，请访问 MCP Registry 或各 Awesome 列表。
