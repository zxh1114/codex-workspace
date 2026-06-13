---
name: LibTV_CLI文档地图
type: skill
description: LibTV CLI文档地图——文档结构索引
when_to_use: 需要了解LibTV CLI文档整体结构时
prerequisites: []
---

# LibTV CLI 文档地图

## 工具信息

| 项目 | 值 |
|------|-----|
| 来源 | skills/libtv-cli/SKILL.md |
| 核心原则 | 凡是和LibTV画布/项目/节点/模型/素材相关的操作，一律通过libtv CLI完成，不要自己捏造HTTP请求或绕到网页端步骤 |

### 项目/分组范围机制

在画布所在工作目录执行 `libtv project use <项目UUID>`，写入 `.libtv/project.json` 的 `projectUuid`；之后大多数子命令在省略 `-p`/`--project` 时即使用该项目。需要限定到某个普通分组时，再执行 `libtv group use <分组>` 写入 `groupNodeKey`。

## 什么时候用

| 场景 | 用这个工具 |
|------|-----------|
| 了解文档整体结构 | ✅ |
| 快速定位某类文档 | ✅ |
| 具体命令用法 | ❌ 用LibTV_CLI命令参考索引 |
| 遇到问题 | ❌ 用LibTV问题索引 |
| 画布操作方法 | ❌ 用LibTV画布工具调用方法 |

## 怎么调用

### 文档索引

| 分类 | 主题 |
|------|------|
| **安装** | scripts/install.md — 一键安装/指定版本安装 |
| **认证** | libtv login web, libtv login phone, libtv logout, libtv account |
| **项目管理** | libtv project create/list/use/unuse |
| **分组管理** | libtv group list/create/use/unuse |
| **节点管理** | libtv node create/list/delete |
| **素材上传** | libtv upload |
| **生图命令** | libtv image shortcut list, libtv image shortcut [scene] -n [node] |
| **分镜命令** | libtv script storyboard |
| **模型管理** | libtv model search, libtv model |
| **节点类型** | text, image, video, video-clip, audio, script, storyboard |
| **管道** | examples/pipes/README.md（NDJSON、stdout/stderr、嵌套case）, error-handling.md, group-and-node.md, nested-dag.md |
| **工作流案例** | all-in-one.md, common-errors.md, connect-only.md, create-and-run.md, group-batch-run.md, update-params.md |

## 注意事项

- 🔴🔴🔴 **凡是和LibTV画布/项目/节点/模型/素材相关的操作，一律通过libtv CLI完成**，不要自己捏造HTTP请求或绕到网页端步骤
- 项目/分组范围机制：先`libtv project use`绑定项目，后续命令省略`-p`即使用该项目
