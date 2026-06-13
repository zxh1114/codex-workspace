# Skill 安装管理

> 来源：小龙虾实战站 + 鱼皮教程

## 常用命令

```bash
# 安装 Skill
openclaw skills install <名称>

# 查看可用 Skills（符合当前环境条件的）
openclaw skills list --eligible

# 查看 Skill 详细信息
openclaw skills info <名称>

# 更新 Skill 到最新版本
openclaw skills update <名称>

# 从 ClawHub 搜索技能
openclaw skills search <关键词>
```

## 推荐安装的 Skill 清单

### 必备基础
| Skill | 用途 |
|-------|------|
| `clawhub` | ClawHub 技能市场，搜索安装更多技能 |
| `skill-creator` | AI 自动创建新技能 |
| `web-search` | 网页搜索 |

### 效率提升
| Skill | 用途 |
|-------|------|
| `agent-browser` | 浏览器自动化 |
| `shell` | Shell 命令执行 |
| `cron` | 定时任务 |
| `pdf` | PDF 处理 |

### 开发相关
| Skill | 用途 |
|-------|------|
| `github` | GitHub 操作 |
| `git` | Git 版本控制 |
| `coding-agent` | 代码开发助手 |

## 要点

- 使用 `--eligible` 参数只显示当前环境可用的 Skill
- 初学者先装 `clawhub`、`skill-creator`、`web-search` 三个
- 安装前先用 `openclaw skills info` 了解详情