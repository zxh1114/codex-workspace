---
name: HyperFrames视频生成
type: method
description: 用 HyperFrames 插件或 CLI 以 HTML/CSS/JS 生成视频的方法
when_to_use: 需要把网页、动画、字幕、图表或产品介绍包装成 MP4 视频时
prerequisites: [Node.js 22+, FFmpeg, Codex插件或HyperFrames CLI]
produces: [视频工程, composition HTML, MP4视频]
downstream: [视频制作, 运营发布]
---

# HyperFrames 视频生成

## 作为谁

项目执行者、视频包装执行者、自动化视频模板设计者。

## 做什么

用 HyperFrames 把 HTML/CSS/JavaScript 写成可预览、可渲染的视频。它更像“代码化视频包装工具”，适合做产品宣传片、标题动画、字幕视频、图表动画、网站转视频、批量视频模板。

## 什么时候用

- 需要快速生成短视频包装、开场标题、片尾 CTA。
- 需要把网页或数据图表转成视频。
- 需要可复用的视频模板，而不是手工剪辑一次性成片。
- 需要 Codex 根据文字需求生成视频工程。

不适合：
- 真人拍摄剪辑主流程。
- 数字人口播生成本身。
- 复杂素材创作。素材可由其他工具生成，HyperFrames 负责包装和渲染。

## 安装方式

作为 Codex Skill 安装：

```bash
npx skills add heygen-com/hyperframes
```

作为 CLI 使用：

```bash
npx hyperframes init my-video
cd my-video
npx hyperframes preview
npx hyperframes render
```

## 核心工作流

1. 明确视频目标：主题、时长、画幅、风格、结构、素材。
2. 创建视频工程：生成 composition HTML。
3. 编写画面：用 HTML/CSS/Tailwind 组织视觉元素。
4. 编写动画：可用 GSAP、Anime.js、Lottie、Three.js、WAAPI 或 CSS 动画。
5. 设置时间线：用 `data-start`、`data-duration`、`data-track-index` 控制元素出现时间和轨道。
6. 本地预览：运行 `npx hyperframes preview`。
7. 渲染导出：运行 `npx hyperframes render` 输出 MP4。

## 常用命令

| 命令 | 用途 |
|------|------|
| `npx hyperframes init my-video` | 创建视频工程 |
| `npx hyperframes preview` | 本地预览 |
| `npx hyperframes render` | 渲染视频 |
| `npx hyperframes add flash-through-white` | 添加白闪转场组件 |
| `npx hyperframes add instagram-follow` | 添加社媒关注组件 |
| `npx hyperframes add data-chart` | 添加数据图表组件 |

## 给 Codex 的提示词模板

```text
用 HyperFrames 创建一个视频工程：
主题：
时长：
画幅：
风格：
结构：
素材：
动画要求：
输出要求：先生成 composition HTML，再预览，最后渲染 MP4。
```

示例：

```text
用 HyperFrames 做一个 15 秒竖屏视频。
主题：AI短剧制作工作流。
画幅：1080x1920。
结构：开场痛点 4 秒，方案展示 7 秒，结尾行动号召 4 秒。
风格：高级、克制、科技感。
动画：用 GSAP 做文字入场和图表增长。
输出：生成工程，运行 preview，确认后 render。
```

## 和其他工具的分工

| 工具 | 分工 |
|------|------|
| 即梦/图像工具 | 生成图片、角色图、场景图、视频片段 |
| LibTV/剪辑工具 | 处理画布、素材、剪辑合成 |
| HyperFrames | 用代码组织动画、字幕、图表、网页画面并渲染 MP4 |
| 发布工具 | 上传、标题、封面、数据追踪 |

## 注意事项

- HyperFrames 是插件也是技能型工具：在 Codex 里可按插件调用，在知识库里按“方法/Skill”管理。
- 使用前确认 Node.js 22+ 和 FFmpeg 可用。
- 当前线程未必已启用 HyperFrames 插件；如果插件不可用，可先按 CLI 方法生成工程。
- 复杂视频先写分镜，不要直接堆动画。
- 批量视频要把变量抽成数据表，例如标题、卖点、CTA、图片路径。
- 生成视频前必须预览，确认画面不空、文字不溢出、素材路径有效。

## 产出放哪

- 通用工具方法：`知识库/项目管理/基础/[方法]HyperFrames视频生成.md`
- 项目视频工程：放到对应项目目录的视频制作或发布素材子目录。
- 最终 MP4：按项目交付规范放入成片或发布目录。

## 来源

- HyperFrames GitHub：`https://github.com/heygen-com/hyperframes`
- HyperFrames 插件清单：`https://github.com/heygen-com/hyperframes/blob/main/.codex-plugin/plugin.json`
- Codex 插件说明：`https://developers.openai.com/codex/plugins`

## 检查项

- [ ] 是否明确视频主题、时长、画幅、风格？
- [ ] 是否生成 composition HTML？
- [ ] 是否设置元素时间线？
- [ ] 是否完成本地预览？
- [ ] 是否确认文字不溢出、画面不空、素材可加载？
- [ ] 是否渲染 MP4？
- [ ] 是否把工程和成片放到项目目录？
