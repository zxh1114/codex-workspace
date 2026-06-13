复制页面
如果您通过 Codex CLI、IDE 扩展程序或 Codex Web 使用 Codex，也可以通过编程方式对其进行控制。
在以下情况下使用 SDK：
* 将 Codex 控制作为 CI/CD 流水线的一部分
* 创建您自己的代理，使其能够与 Codex 交互以执行复杂的工程任务
* 将 Codex 构建到您自己的内部工具和工作流程中
* 在您自己的应用程序中集成 Codex
## TypeScript 库
TypeScript 库提供了一种在应用程序内部控制 Codex 的方法，该方法比非交互模式更加全面且灵活。
请在服务端使用该库；它需要 Node.js 18 或更高版本。
### 安装
要开始使用，请通过 `npm` 安装 Codex SDK
```
npm install @openai/codex-sdk
```
### 用量
与 Codex 开启一个对话线程，并运行您的提示（prompt）。
```
import { Codex } from "@openai/codex-sdk";
const codex = new Codex();
const thread = codex.startThread();
const result = await thread.run(
"Make a plan to diagnose and fix the CI failures"
);
console.log(result);
```
再次调用 `run()` 以在同一线程中继续，或通过提供线程 ID 来恢复之前的对话线程。
```
// running the same thread
const result = await thread.run("Implement the plan");
console.log(result);
// resuming past thread
const threadId = "<thread-id>";
const thread2 = codex.resumeThread(threadId);
const result2 = await thread2.run("Pick up where you left off");
console.log(result2);
```
欲了解更多详情，请查看 [TypeScript 仓库](https://github.com/openai/codex/tree/main/sdk/typescript)。
## Python 库
Python SDK 目前处于实验阶段，可通过 JSON-RPC 控制本地 Codex 应用服务器。它需要 Python 3.10 或更高版本，以及开源 Codex 仓库的本地副本。
### 安装
在 Codex 仓库根目录下，以可编辑模式安装 SDK
```
cd sdk/python
python -m pip install -e .
```
如需手动使用本地 SDK，请传入 `AppServerConfig(codex_bin=...)` 以指定本地 `codex` 二进制文件，或者使用仓库中的示例和 Notebook 引导程序。
### 用量
启动 Codex，创建线程，并运行提示
```
from codex_app_server import Codex
with Codex() as codex:
thread = codex.thread_start(model="gpt-5.4")
result = thread.run("Make a plan to diagnose and fix the CI failures")
print(result.final_response)
```
当您的应用程序已经是异步环境时，请使用 `AsyncCodex`
```
import asyncio
from codex_app_server import AsyncCodex
async def main() -> None:
async with AsyncCodex() as codex:
thread = await codex.thread_start(model="gpt-5.4")
result = await thread.run("Implement the plan")
print(result.final_response)
asyncio.run(main())
```
欲了解更多详情，请查看 [Python 仓库](https://github.com/openai/codex/tree/main/sdk/python)。