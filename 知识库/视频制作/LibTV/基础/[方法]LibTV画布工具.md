---
name: LibTV画布工具
type: skill
description: LibTV CLI画布工具调用方法——Agent如何驾驭LibTV无限画布进行视频创作
when_to_use: 需要用LibTV画布编排时间线、创建节点、管理项目时
prerequisites: [LibTV CLI已安装, access_key已配置]
---

# LibTV画布工具调用方法

## 工具信息

| 项目 | 值 |
|------|-----|
| 来源 | 飞书文档 https://resonate.feishu.cn/wiki/RjelwT2UoidnTMka2nCc2chGnud |
| 核心价值 | 不只返回一个视频链接，而是返回一张可继续编辑、修改、复用的LibTV创作画布 |
| 默认视频模型 | seedance 2.0（也支持kling O3/3.0） |
| 推荐Agent模型 | GPT5.4、Claude 4.6、Gemini3.1、GLM5、Kimi2.5（不支持多模态理解的模型无法使用） |

### 画布结构

| 区域 | 内容 |
|------|------|
| 输入区 | 用户需求、参考素材、品牌/风格约束 |
| 规划区 | 故事大纲、脚本、分镜、角色与场景设定 |
| 生产区 | 图片参考节点、视频生成节点、失败重跑区、最终成片区 |

### 安装方式

1. **GitHub直达**：libtv-labs/libtv-skills仓库，README有npx skills add一键安装和手动安装教程
2. **ClawHub平台**：打开ClawHub Skill页LibTV API Skills，跟着页面提示安装

### 配置access_key两种方式

1. **对话式授权**：把access_key发给Agent，收到"key已添加"确认
2. **环境变量**：`export LIBTV_ACCESS_KEY="你的密钥"`

## 什么时候用

| 场景 | 用这个工具 |
|------|-----------|
| 创建LibTV项目+画布 | ✅ |
| 在画布中建分组和节点 | ✅ |
| 上传参考图并命名 | ✅ |
| 触发生图/生视频 | ✅ |
| 查询进度+定位失败节点 | ✅ |
| 重试失败节点 | ✅ |
| 画布工具（三视图/九宫格/高清/扩图） | ✅ |
| 简单即梦CLI生视频 | ❌ 用即梦生视频工具 |

## 怎么调用

### 核心命令速查

```bash
libtv login web                    # 登录
libtv project use <UUID>           # 绑定项目
libtv group create <分组名>        # 创建分组
libtv node create -t text          # 创建文本节点
libtv node create -t video         # 创建视频节点
libtv upload <文件>                # 上传素材
libtv image shortcut list          # 列出生图快捷场景
libtv model search <关键词>        # 搜索模型
```

### 节点类型

| 类型 | 说明 |
|------|------|
| text | 文本节点 |
| image | 图片节点 |
| video | 视频节点 |
| video-clip | 视频片段节点 |
| audio | 音频节点 |
| script | 脚本节点 |
| storyboard | 故事板节点 |

### 全流程创作（8阶段）

1. **剧本** → 生成3个故事方向，选最适合短视频的一版
2. **剧本细化** → 扩展成完整剧本，标题+人物表+场景表+对白动作
3. **分镜** → 拆6-10个Unit，每个写画面/景别/动作/情绪/声音/时长
4. **视觉资产** → 角色/场景/道具参考图prompt，标注跨Unit一致性
5. **Prompt** → 每个Unit的图片prompt+视频prompt（必须继承分镜语言）
6. **LibTV画布** → 创建项目+分组+节点+连接依赖
7. **生成** → 先参考图→再Unit图片→最后Unit视频
8. **质检修复** → 检查一致性，找失败节点，最小修复方案

### 已有画布诊断

1. 列出画布主要分组和节点
2. 找空节点、失败节点、无结果URL的节点
3. 检查视频节点是否有上游参考图、prompt是否说明图用途
4. 判断失败原因（审核/模型/素材/引用/prompt）
5. 给出最小补救方案
6. 用户确认后执行修复

### 生成时间参考

| 场景 | 时间 |
|------|------|
| 1分钟视频 | 15-30分钟 |
| 高峰时间 | 可能1小时左右 |
| 建议视频时长 | 控制在3分钟内 |
| 验收等待 | 30分钟后 |

## 注意事项

- 🔴🔴🔴 **凡是和LibTV画布/项目/节点/模型/素材相关的操作，一律通过libtv CLI完成**，不要自己捏造HTTP请求或绕到网页端步骤
- 🔴🔴 **项目/分组范围**：先执行`libtv project use <项目UUID>`写入`.libtv/project.json`，之后大多数子命令省略`-p`即使用该项目
- 🔴🔴 **有参考视频时消耗积分更多**
- 🔴🔴 **Skill版本**：2026.4.2更新，支持seedance 2.0+仿真人人像，修复画布放置和视频编辑问题

### CLI行为约定速查

| 行为 | 说明 |
|------|------|
| -s vs -u | -s=单条输出（字段值），-u=详细输出（表格），多数命令默认-s |
| 拍平规则 | 输出自动拍平为单行文本，嵌套对象→字段=值，数组→编号:值 |
| 拒写键 | system/hidden/计算字段不输出（如project_id/status计算值） |
| 管道约定 | 命令输出可直接grep/findstr/filter，格式稳定 |
| 确保模式 | 失败自动重试1次，间隔2秒；重试仍失败→报错退出 |
