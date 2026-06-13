---
name: 岗位Session巡查
type: proc
description: 定时巡查各岗位session的token使用情况，防止因token超限卡死
when_to_use: 每30分钟自动触发（cron）；也可手动触发
prerequisites: []
produces: [巡查报告, 压缩后的session文件, 重发的任务消息]
downstream: []
---

# 岗位Session巡查方法

## 执行者

计算机大神（sessionKey: agent:video-center:计算机大神），不调子代理，自己执行。

## 触发方式

- **自动**：Cron每30分钟触发一次，全天（包括夜间）
- **手动**：用户要求时立即执行

## 巡查逻辑

```
巡查开始
│
├─ 1. sessions_list 拉所有岗位session
│
├─ 2. 筛选：2小时内有活动的才巡查
│   ├─ updatedAt 在最近2小时以内 → 有活动 → 需要巡查
│   └─ updatedAt 超过2小时 → 无活动 → 跳过
│
├─ 3. 逐个检查每个有活动的岗位：
│   ├─ status=failed → 进入处理流程
│   ├─ totalTokens > 180000 → 进入处理流程
│   ├─ 150000 ≤ totalTokens < 180000 → 记录预警，不操作
│   ├─ totalTokens < 150000 → 跳过，不干扰
│
├─ 4. 处理流程（failed或>180K）：
│   ├─ a. 先归总当前任务：读取最后几条对话，提取正在做的事
│   ├─ b. 用compress_session.py压缩（保留近1小时对话）
│   ├─ c. 用sessions_send重发任务给该岗位
│   └─ d. 记录到巡查报告
│
└─ 5. 输出巡查报告（在本session简要列出）
```

## 阈值设定

| 状态 | 条件 | 动作 |
|------|------|------|
| 正常 | totalTokens < 150000 | 跳过，不发信息，不干扰 |
| 预警 | 150K ≤ totalTokens < 180K | 记录到巡查报告，不操作 |
| 危险 | totalTokens ≥ 180K | 归总任务→压缩→重发任务 |
| 已卡死 | status=failed | 归总任务→压缩→重发任务 |

## 关键原则

1. **正常岗位不发信息，不干扰**
2. **处理前先归总任务**，确保压缩后任务不丢失
3. **压缩后不需要重启gateway**，session文件更新后OpenClaw下次调用时自动加载
4. **只巡查有活动的岗位**，2小时内无活动的不管
5. **夜间也巡查**，电脑开着可能正在生成内容

## 压缩工具

- 工具路径：`C:\Users\Administrator\.openclaw\agents\video-center\workspace\compress_session.py`
- 使用方式：`python compress_session.py "{session文件路径}" "{保留时间点CST}"`
- 保留时间点：当前时间减1小时，格式如 `2026-06-05T19:30:00`
- 压缩前自动备份（.bak文件）

## 重发任务消息格式

```
你的上下文已压缩清理。当前任务：{从最后对话提取的任务}。请继续。
```

## 巡查报告格式

每次巡查后在本session简要列出：

```
巡查时间：19:30
| 岗位 | Token | 状态 | 动作 |
|------|-------|------|------|
| 任务中心 | 74K | done | — |
| 知识库管理员 | 155K | done | 预警 |
| 即梦操作员 | 190K | running | 归总任务→压缩→重发 |
```

## 岗位sessionKey清单

| 岗位 | sessionKey |
|------|-----------|
| 视频中心负责人 | agent:video-center:视频中心负责人 |
| 制片人 | agent:video-center:制片人 |
| 编剧 | agent:video-center:编剧 |
| 视觉设计师 | agent:video-center:视觉设计师 |
| 分镜师 | agent:video-center:分镜师 |
| 故事板设计师 | agent:video-center:故事板设计师 |
| 即梦操作员 | agent:video-center:即梦操作员 |
| 后期合成 | agent:video-center:后期合成 |
| 知识库管理员 | agent:video-center:知识库管理员 |
| 任务中心 | agent:video-center:任务中心 |
| 计算机大神 | agent:video-center:计算机大神 |

## Cron配置

- Job ID: e00bbf70-07b2-4451-8325-3f9114981ad8
- 频率: 每30分钟
- sessionTarget: current（计算机大神session）
- payload.kind: agentTurn