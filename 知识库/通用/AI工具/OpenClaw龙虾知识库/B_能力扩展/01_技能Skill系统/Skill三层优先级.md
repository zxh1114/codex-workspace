# Skill 三层优先级

> 来源：小龙虾实战站教程

## 优先级机制

安装同名 Skill 时，优先级从高到低覆盖：

```
1️⃣ 工作区 skills（项目专属）
   路径：workspace/skills/
   优先级：最高，覆盖同名全局/内置技能

2️⃣ 全局 skills（用户级别）
   路径：~/.openclaw/skills/
   优先级：中等

3️⃣ 内置 skills（官方默认）
   路径：npm 包内置
   优先级：最低，作为基础能力兜底
```

## 实际用法

- 想要为**特定项目定制** Skill 行为 → 放在 `workspace/skills/`
- 想要**所有项目共用** → 放在 `~/.openclaw/skills/`
- 内置 Skill 不需要手动管理，作为兜底

## 要点

- 同名 Skill 高优先级会**完全覆盖**低优先级，不是合并
- 优先在 `~/.openclaw/skills/` 全局安装，需要定制时才用工作区覆盖