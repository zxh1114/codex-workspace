# bibigpt-skill 学习抖音视频

> 来源：BibiGPT 官方博客

## 核心价值

小龙虾原生 `summarize` 命令只支持 YouTube，对抖音链接会报错。安装 **bibigpt-skill** 后可总结抖音视频。

## 安装

| 方式 | 操作 |
|------|------|
| ClawHub 一键安装 | 在 ClawHub 搜索「bibigpt」一键安装 |
| GitHub 手动安装 | 从 https://github.com/JimmyLv/bibigpt-skill 获取 |

> 前提：需先下载 [BibiGPT 桌面端](https://bibigpt.co/download/desktop)

## 基本使用

```bash
# 直接总结抖音视频
bibi https://www.douyin.com/video/xxxxxxxxxx

# 带章节拆分的深度总结
bibi https://www.douyin.com/video/xxxxxxxxxx --chapter
```

对话方式：
```
你：帮我总结这个抖音视频：https://www.douyin.com/video/xxxxxxxxxx
小龙虾：好的，正在调用 bibigpt-skill...
```
通常 30 秒内返回结构化内容。

## 三步学习工作流

### Step 1：bibi 一键提取
- 把抖音链接交给小龙虾，自动完成音轨提取 + AI 转写

### Step 2：智能优选总结
自动生成三类结构化内容：
- **核心摘要**：视频最值得记住的 3-5 个论点
- **深度思考问答**：针对视频内容自动生成批判性问题
- **术语解释**：专业词汇一并解释

### Step 3：探索页抖音搜索（Pro 功能）
- 路径：「新总结」→「探索」→ 输入关键词 → 搜索抖音视频 → 一键总结

## 批量学习工作流

抖音一个博主 30 条视频才构成完整认知，可批量处理：

```
你：帮我总结这 15 个抖音视频，整理成一份知识笔记：
[链接列表]

小龙虾：正在逐一处理，完成后汇总输出核心观点...
```

小龙虾自动汇总 → 输出该博主「核心观点地图」

## 要点

- 纯图文笔记暂不支持
- 直播回放需本地文件上传
- Web 端免费试用，桌面端免费使用
- 批量整理博主内容可碎片知识升级为可检索的知识体系