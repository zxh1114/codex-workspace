# 自定义 Skill 开发

> 来源：小龙虾实战站教程

## 标准目录结构

```
skill-name/
├── SKILL.md          # 必需！包含 YAML 元数据
├── scripts/          # 可执行脚本（可选）
├── references/       # 参考资料（可选）
└── assets/           # 资源文件（可选）
```

## SKILL.md 必须包含的 YAML 元数据

```yaml
---
name: skill-name
description: 技能的功能描述
trigger: 触发条件描述
---
```

三个字段（name、description、trigger）**缺一不可**！

## Skill 加载流程

```
扫描 SKILL.md 元数据
        ↓
注入环境变量与 API Key
        ↓
构建系统提示词（注入到 LLM 上下文）
        ↓
Agent 执行任务（调用 Skill 中的指令/脚本）
        ↓
执行完成后恢复环境
```

## 要点

- SKILL.md 是 Skill 的灵魂，没有它 Skill 无法被识别
- 可以用 `skill-creator` Skill 让 AI 帮你自动生成新 Skill
- 脚本放在 `scripts/` 下，参考资料放在 `references/` 下
