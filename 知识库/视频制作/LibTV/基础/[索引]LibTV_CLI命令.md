---
name: LibTV_CLI命令参考索引
type: skill
description: LibTV CLI命令参考索引——按功能分类的命令速查
when_to_use: 需要查找LibTV CLI具体命令用法时
prerequisites: [LibTV CLI已安装]
---

# LibTV CLI 命令参考索引

## 工具信息

| 项目 | 值 |
|------|-----|
| 来源 | skills/libtv-cli/ 目录 |
| 详见 | 各命令的参考文件路径见下表 |

## 什么时候用

| 场景 | 用这个工具 |
|------|-----------|
| 查找某个命令的用法 | ✅ |
| 查找节点类型枚举 | ✅ |
| 查找工作流案例 | ✅ |
| 画布全流程操作 | ❌ 用LibTV画布工具调用方法 |

## 怎么调用

### 账号管理

| 命令 | 说明 | 参考文件 |
|------|------|---------|
| `libtv login web` | 网页登录 | commands/login.md |
| `libtv login phone` | 手机号登录 | commands/login.md |
| `libtv logout` | 退出登录 | commands/logout.md |
| `libtv account info` | 查看账户信息 | commands/account.md |
| `libtv account list` | 列出账户 | commands/account.md |
| `libtv account use` | 切换账户 | commands/account.md |

### 项目管理

| 命令 | 说明 | 参考文件 |
|------|------|---------|
| `libtv project create` | 创建项目 | commands/project.md |
| `libtv project list` | 列出项目 | commands/project.md |
| `libtv project use` | 绑定项目 | commands/project.md |
| `libtv project unuse` | 解绑项目 | commands/project.md |

### 分组管理

| 命令 | 说明 | 参考文件 |
|------|------|---------|
| `libtv group list` | 列出分组 | commands/group.md |
| `libtv group create` | 创建分组 | commands/group.md |
| `libtv group use` | 使用分组 | commands/group.md |
| `libtv group unuse` | 解绑分组 | commands/group.md |

### 节点管理

| 命令 | 说明 | 参考文件 |
|------|------|---------|
| `libtv node create` | 创建节点 | commands/node.md |
| `libtv node list` | 列出节点 | commands/node.md |
| `libtv node delete` | 删除节点 | commands/node.md |

### 素材/生图/分镜/模型

| 命令 | 说明 | 参考文件 |
|------|------|---------|
| `libtv upload` | 上传素材到画布 | commands/upload.md |
| `libtv image shortcut list` | 列出快捷生图场景 | commands/image.md |
| `libtv image shortcut [scene] -n [node]` | 快捷生图 | commands/image.md |
| `libtv script storyboard` | 从脚本节点生成分镜图组 | commands/script.md |
| `libtv model search` | 搜索模型 | commands/model.md |
| `libtv model` | 查看完整模型schema | commands/model.md |

### 节点类型（`-t` 枚举）

| 节点类型 | 说明 | 参考文件 |
|---------|------|---------|
| `text` | 文本节点 | node-types/text.md |
| `image` | 图片节点 | node-types/image.md |
| `video` | 视频节点 | node-types/video.md |
| `video-clip` | 视频片段节点 | node-types/video-clip.md |
| `audio` | 音频节点 | node-types/audio.md |
| `script` | 脚本节点 | node-types/script.md |
| `storyboard` | 故事板节点 | node-types/storyboard.md |

### 常见场景（examples）

| 分类 | 文件 |
|------|------|
| 认证 | login-web.md, login-phone.md, logout.md, config-dir.md |
| 节点类型 | text.md, image.md, video.md, video-clip.md, audio.md, script.md, storyboard.md |
| 管道 | README.md(NDJSON), error-handling.md, group-and-node.md, nested-dag.md |
| 工作流 | all-in-one.md, common-errors.md, connect-only.md, create-and-run.md, group-batch-run.md, update-params.md |

## 注意事项

- 所有命令参考文件位于 skills/libtv-cli/ 目录下
- 安装详见 scripts/install.md
