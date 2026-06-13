# 进化Skill与设置指南（务实版）

> 更新：2026-05-26 — 从218行精简至此
>
> 原则：已装的好好用，没验证过的不推荐装

---

## 已装且在用的（2个，够了）

### 🟢 self-improving-agent

- 位置：`~/.workbuddy/skills/self-improving-agent/`
- 做什么：从错误中学习，记录教训，避免重复犯错
- 触发：自动，不用管
- 价值：**实际在用，真正有用**

### 🟢 proactive-agent

- 位置：`~/.workbuddy/skills/proactive-agent/`
- 做什么：主动行动，预判需求，WAL协议防记忆丢失
- 触发：自动，不用管
- 价值：**实际在用，真正有用**

---

## 已装但效果待观察的（1个）

### 🟡 ontology（知识图谱）

- 位置：`~/.workbuddy/skills/ontology/`
- 做什么：把碎片知识变成关联网络
- 价值：概念好，但实际使用场景少——知识库6大类结构已经够用
- 建议：留着观察，不强求使用

---

## 不推荐装的（2个）

### 🔴 Hermes GEPA进化

- 是什么：ICLR 2026 Oral论文，遗传-帕累托提示进化算法
- 为什么不装：**与WorkBuddy兼容性未验证**，只有Phase1（优化SKILL.md），原始设计面向Hermes Agent
- 如果将来验证兼容了再说

### 🔴 Self-Evolving DGM（Darwin Gödel Machine）

- 是什么：让AI自主改进自己的代码
- 为什么不装：风险高，兼容性未知，"让AI改自己代码"这事情失控风险大
- 除非有充分测试环境，否则不碰

---

## 定时任务（Free Agent）

WorkBuddy自带 `automation_update` 工具，可以创建定时任务：

```
# 示例：每日知识自学习
- name: "每日知识自学习"
- scheduleType: "recurring"
- rrule: "FREQ=DAILY;BYHOUR=9"
- prompt: "搜索最新的OpenClaw技能推荐，整理到知识库"
```

**注意事项**：
- 无人值守≠完全失控——关键节点留人工审批
- 持续运行=持续消耗Token——控制频率
- 从简单任务开始，别上来就搞复杂的

---

## 实际有效的进化设置

| 设置 | 怎么做 | 效果 |
|------|--------|------|
| 被纠正就记 | 直接编辑MEMORY.md | 不重复犯错 |
| 新知识归类 | 6大类+技能总清单 | 不混乱 |
| 冗余就删 | 3问标准判断 | 不臃肿 |
| 抖音搜索学习 | douyin-search.js脚本 | 持续获取新知识 |
| 定时任务 | automation_update | 你不在时也能干简单活 |
