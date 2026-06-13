复制页面
使用“智能体技能”通过特定任务能力来扩展 Codex。一项技能会封装指令、资源和可选脚本，以便 Codex 能够可靠地执行工作流。技能基于[开放智能体技能标准](https://agentskills.ac.cn)构建。
技能是用于可重用工作流的创作格式。插件是用于在 Codex 中分发可重用技能和应用的安装单元。使用技能来设计工作流本身，当你希望其他开发者安装它时，可将其打包为[插件](/codex/plugins/build)。
技能在 Codex 命令行界面 (CLI)、IDE 扩展和 Codex 应用程序中均可用。
技能利用**渐进式披露**来高效管理上下文：Codex 起初只获取每项技能的名称、描述和文件路径。只有在 Codex 决定使用某项技能时，才会加载完整的 `SKILL.md` 指令。
Codex 会在上下文中包含一份可用技能的初始列表，以便为任务选择合适的技能。为了避免占用过多提示词空间，该列表被限制在模型上下文窗口的约 2% 以内（或在上下文窗口未知时限制为 8,000 字符）。如果安装了大量技能，Codex 会优先缩短技能描述。对于极其庞大的技能集，某些技能可能会从初始列表中剔除，Codex 将显示警告。
此配额仅适用于初始技能列表。当 Codex 选中某项技能时，它仍会读取该技能完整的 SKILL.md 指令。
技能是一个包含 `SKILL.md` 文件以及可选脚本和引用的目录。`SKILL.md` 文件必须包含 `name`（名称）和 `description`（描述）。
* my-skill/  
+ SKILL.md    必需：指令 + 元数据
+ scripts/    可选：可执行代码
+ references/    可选：文档资料
+ assets/    可选：模板、资源
+ agents/  
- openai.yaml    可选：外观与依赖项配置
## Codex 如何使用技能
Codex 可以通过两种方式激活技能：
1. **显式调用：**直接在提示词中包含该技能。在 CLI/IDE 中，运行 `/skills` 或输入 `$` 来提及某项技能。
2. **隐式调用：**当你的任务与技能的 `description`（描述）匹配时，Codex 可以自动选择该技能。
由于隐式匹配依赖于 `description`，请撰写简洁的描述，并明确其作用范围与界限。将关键用例和触发词放在前面，这样即使描述被截断，Codex 仍能匹配到该技能。
## 创建技能
优先使用内置创建工具
```
$skill-creator
```
创建工具会询问技能的功能、触发时机，以及是仅保留指令形式还是包含脚本。默认选项为“仅指令”。
你也可以通过创建包含 `SKILL.md` 文件的文件夹来手动创建技能。
```
---
name: skill-name
description: Explain exactly when this skill should and should not trigger.
---
Skill instructions for Codex to follow.
```
Codex 会自动检测技能更改。如果更新未生效，请重启 Codex。
## 技能保存位置
Codex 会从仓库、用户、管理员和系统位置读取技能。对于仓库，Codex 会从当前工作目录向上扫描至仓库根目录中的每一个 `.agents/skills` 文件夹。如果两项技能名称相同，Codex 不会合并它们；两者都可以出现在技能选择器中。
| 技能范围 | 地点 | 建议用途 |
| --- | --- | --- |
| `仓库 (REPO)` | `$CWD/.agents/skills`  当前工作目录：你启动 Codex 的位置。 | 如果你身处代码仓库或开发环境，团队可以将与工作文件夹相关的技能存入其中。例如，仅与某个微服务或模块相关的技能。 |
| `仓库 (REPO)` | `$CWD/../.agents/skills`  当你从 Git 仓库内部启动 Codex 时，该文件夹位于当前工作目录的上一级。 | 如果你所在的仓库包含嵌套文件夹，组织可以将与父文件夹中共享区域相关的技能存入其中。 |
| `仓库 (REPO)` | `$REPO_ROOT/.agents/skills`  当你从 Git 仓库内部启动 Codex 时，位于最高层的根文件夹。 | 如果你所在的仓库包含嵌套文件夹，组织可以将与使用该仓库的每个人相关的技能存入其中。这些作为根技能，适用于仓库中的任何子文件夹。 |
| `用户 (USER)` | `$HOME/.agents/skills`  存入用户个人文件夹的任何技能。 | 用于管理与用户相关且适用于该用户可能工作的任何仓库的技能。 |
| `管理员 (ADMIN)` | `/etc/codex/skills`  存入机器或容器中共享系统位置的任何技能。 | 用于 SDK 脚本、自动化，以及存入机器上每个用户均可使用的默认管理员技能。 |
| `系统 (SYSTEM)` | 由 OpenAI 随 Codex 捆绑提供。 | 对广大用户有用的通用技能，例如“技能创建者”和“计划技能”。每个人启动 Codex 时均可使用。 |
Codex 支持软链接技能文件夹，并在扫描这些位置时会追踪软链接目标。
这些位置仅用于创作和本地发现。如果你希望在单个仓库之外分发可重用技能，或将其与应用集成进行可选捆绑，请使用[插件](/codex/plugins/build)。
## 通过插件分发技能
直接的技能文件夹最适合本地创作和仓库级的工作流。如果你想分发可重用的技能、将两个或多个技能捆绑在一起，或者将技能与应用集成一同发布，请将其打包为[插件](/codex/plugins/build)。
插件可以包含一项或多项技能。它们还可以选择性地在一个包中捆绑应用映射、MCP 服务器配置和演示资源。
## 安装用于本地使用的精选技能
若要为自己的本地 Codex 设置添加除内置技能之外的精选技能，请使用 `$skill-installer`。例如，要安装 `$linear` 技能：
```
$skill-installer linear
```
你也可以提示安装程序从其他仓库下载技能。Codex 会自动检测新安装的技能；如果某项技能未显示，请重启 Codex。
请将其用于本地设置和实验。若要分发你自己的可重用技能，建议使用插件。
## 启用或禁用技能
在 `~/.codex/config.toml` 中使用 `[[skills.config]]` 条目可以在不删除技能的情况下将其禁用：
```
[[skills.config]]
path = "/path/to/skill/SKILL.md"
enabled = false
```
修改 `~/.codex/config.toml` 后请重启 Codex。
## 可选元数据
添加 `agents/openai.yaml` 以在 [Codex 应用](/codex/app)中配置 UI 元数据、设置调用策略，并声明工具依赖项，从而获得更流畅的技能使用体验。
```
interface:
display_name: "Optional user-facing name"
short_description: "Optional user-facing description"
icon_small: "./assets/small-logo.svg"
icon_large: "./assets/large-logo.png"
brand_color: "#3B82F6"
default_prompt: "Optional surrounding prompt to use the skill with"
policy:
allow_implicit_invocation: false
dependencies:
tools:
- type: "mcp"
value: "openaiDeveloperDocs"
description: "OpenAI Docs MCP server"
transport: "streamable_http"
url: "https://developers.openai.ac.cn/mcp"
```
`allow_implicit_invocation`（默认值：`true`）：设为 `false` 时，Codex 不会根据用户提示词隐式调用该技能；显式 `$skill` 调用仍然有效。
## 最佳实践
* 保持每项技能专注于单一工作。
* 除非需要确定性行为或外部工具，否则优先使用指令而非脚本。
* 编写具有明确输入和输出的命令式步骤。
* 针对技能描述测试提示词，以确认触发行为是否正确。
更多示例，请参见 [github.com/openai/skills](https://github.com/openai/skills) 和 [智能体技能规范](https://agentskills.ac.cn/specification)。