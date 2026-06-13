# Computer Use 电脑操作能力经验

## 结论

当前环境已经跑通 Computer Use 基础链路：

- 能初始化 Windows 操作运行时
- 能列出可操作应用和窗口
- 能启动记事本
- 能读取窗口可访问元素树
- 能识别焦点元素

但要注意：本次跑通依赖的是对 Codex 插件缓存脚本做的临时兼容补丁，不代表官方运行包已经正常。长期方案仍应优先更新或重建官方插件运行时缓存。

本次验证窗口：

- 应用：记事本
- 窗口标题：无标题 - 记事本
- 焦点：编辑 文本编辑器

## 下次直接调用流程

先通过 `tool_search` 搜索：

```text
node_repl js JavaScript execution
```

拿到 `mcp__node_repl.js` 后执行：

```js
if (!globalThis.sky) {
  const { setupComputerUseRuntime } = await import("C:/Users/Administrator/.codex/plugins/cache/openai-bundled/computer-use/26.608.12217/scripts/computer-use-client.mjs");
  await setupComputerUseRuntime({ globals: globalThis });
}

globalThis.apps = await sky.list_apps();
nodeRepl.write(JSON.stringify(
  apps.slice(0, 20).map(app => ({
    id: app.id,
    displayName: app.displayName,
    isRunning: app.isRunning,
    windowCount: app.windows?.length ?? 0,
    windows: (app.windows ?? []).slice(0, 3).map(w => ({
      id: w.id,
      title: w.title
    }))
  })),
  null,
  2
));
```

只要能返回应用列表，就说明电脑操作通道可用。

## 选择窗口模板

```js
globalThis.targetAppMatches = apps.filter((candidate) =>
  /notepad|记事本/i.test(`${candidate.id} ${candidate.displayName ?? ""}`)
);

if (targetAppMatches.length !== 1) {
  nodeRepl.write(JSON.stringify(targetAppMatches.length ? targetAppMatches : apps, null, 2));
  throw new Error("需要唯一目标应用，请缩小匹配条件");
}

globalThis.targetApp = targetAppMatches[0];

if (!targetApp.windows?.length) {
  await sky.launch_app({ app: targetApp.id });
  for (let attempt = 0; attempt < 10; attempt += 1) {
    await new Promise((resolve) => setTimeout(resolve, 1000));
    globalThis.apps = await sky.list_apps();
    globalThis.targetApp = apps.find((candidate) => candidate.id === targetApp.id);
    if (targetApp?.windows?.length) break;
  }
}

if (!targetApp?.windows?.length) {
  throw new Error("目标应用没有可操作窗口");
}

globalThis.targetWindow = await sky.get_window(targetApp.windows[0]);
await sky.activate_window({ window: targetWindow });
globalThis.state = await sky.get_window_state({
  window: targetWindow,
  include_screenshot: false,
  include_text: true
});
globalThis.targetWindow = state.window;

nodeRepl.write(JSON.stringify({
  window: targetWindow,
  focused: state.accessibility?.focused_element,
  preview: state.accessibility?.tree?.split("\n").slice(0, 30)
}, null, 2));
```

## 常用动作

点击坐标：

```js
await sky.click({ window: targetWindow, x: 400, y: 300 });
```

输入文本：

```js
await sky.type_text({ window: targetWindow, text: "Computer Use OK" });
```

按键：

```js
await sky.press_key({ window: targetWindow, key: "Control_L+s" });
await sky.press_key({ window: targetWindow, key: "Return" });
```

滚动：

```js
await sky.scroll({
  window: targetWindow,
  x: 500,
  y: 500,
  scrollX: 0,
  scrollY: 600
});
```

重新截图或取元素树：

```js
globalThis.state = await sky.get_window_state({
  window: targetWindow,
  include_screenshot: true,
  include_text: false
});
globalThis.targetWindow = state.window;
```

## 本次故障原因

第一次初始化时报错：

```text
Package subpath './dist/project/cua/sky_js/src/targets/windows/internal/computer_use_client_base.js'
is not defined by "exports" in .../@oai/sky/package.json
```

原因：

- 插件脚本导入了 `@oai/sky` 的内部子路径
- 当前 `@oai/sky/package.json` 只导出了主入口 `"."`
- Node ESM 会阻止未在 `exports` 中声明的包内子路径导入
- 内部文件实际存在，只是不能用包子路径导入

问题性质：

- 不是账号问题
- 不是 VS Code 问题
- 不是项目目录问题
- 不是普通 Codex 代理能力问题
- 更像是 Codex Desktop 附带的 Computer Use 插件和 `@oai/sky` Windows runtime 版本不匹配或打包导出规则缺失

## 本次修复

修改文件：

```text
C:/Users/Administrator/.codex/plugins/cache/openai-bundled/computer-use/26.608.12217/scripts/computer-use-client.mjs
```

将原导入：

```js
import { WindowsComputerUseClientBase } from "@oai/sky/dist/project/cua/sky_js/src/targets/windows/internal/computer_use_client_base.js";
```

改为文件 URL 导入：

```js
import { WindowsComputerUseClientBase } from "file:///C:/Users/Administrator/AppData/Local/OpenAI/Codex/runtimes/cua_node/2f053e67fec2d258/bin/node_modules/@oai/sky/dist/project/cua/sky_js/src/targets/windows/internal/computer_use_client_base.js";
```

修复后，`sky.list_apps()` 已成功返回 Windows 应用列表。

此修复属于临时绕过：

- 没有修改 `@oai/sky/package.json`
- 没有修改 `node_modules` 的 `exports`
- 只改了插件缓存脚本的一行导入
- Codex 更新、重装、清缓存后可能被覆盖

## 官方优先修复顺序

如果要恢复到官方干净状态，优先按以下顺序处理。

第一步，更新 Codex：

```powershell
winget upgrade Codex -s msstore
```

然后执行 Codex CLI 更新：

```powershell
& "$env:LOCALAPPDATA\OpenAI\Codex\bin\07133f975a59dbd9\codex.exe" update
```

第二步，只重建 Computer Use / 插件运行时缓存。

先关闭 Codex，再备份重命名缓存目录：

```powershell
$ts = Get-Date -Format yyyyMMdd-HHmmss

Rename-Item "$env:LOCALAPPDATA\OpenAI\Codex\runtimes" "runtimes.bak-$ts" -ErrorAction SilentlyContinue
Rename-Item "$env:USERPROFILE\.codex\plugins\cache\openai-bundled" "openai-bundled.bak-$ts" -ErrorAction SilentlyContinue
Rename-Item "$env:USERPROFILE\.codex\.tmp\bundled-marketplaces" "bundled-marketplaces.bak-$ts" -ErrorAction SilentlyContinue
```

不要动这些文件：

```text
.codex/auth.json
.codex/sessions
.codex/logs_2.sqlite
```

第三步，重新打开 Codex Desktop：

```powershell
Start-Process "explorer.exe" "shell:AppsFolder\OpenAI.Codex_2p2nqsd0c76g0!App"
```

再测试 Computer Use。

## 反馈给官方的内容

如果清缓存、更新后仍失败，可以把下面内容用于反馈：

```text
Computer Use fails to initialize on Windows.

Error:
Package subpath './dist/project/cua/sky_js/src/targets/windows/internal/computer_use_client_base.js'
is not defined by "exports" in ...\@oai\sky\package.json

Diagnosis:
Codex main app and CLI work. Computer Use entry exists, but the bundled @oai/sky package appears to have an exports/runtime version mismatch.
```

## 注意事项

- 优先用 Computer Use 的 `sky` API，不要用 PowerShell 模拟鼠标键盘。
- 不建议手动修改 `@oai/sky/package.json` 或 `node_modules` 的 `exports`。
- 插件缓存补丁只作为临时绕过，不作为长期稳定依赖。
- 不操作 Windows 终端、PowerShell、CMD。
- 涉及发送消息、上传文件、提交表单、删除数据、登录权限、支付、安装软件等动作，必须先确认。
- 每次窗口状态变化后，重新调用 `get_window_state()`，再继续使用元素索引。
- 坐标点击必须基于最近一次截图，不能凭空猜。
- 如果提示用户输入被检测到，先重新获取窗口状态，不要强行连续操作。

## 当前残留

本次测试启动过一个空白记事本窗口。关闭动作未确认成功，后续如看到“无标题 - 记事本”，可以手动关闭，或在明确确认后再由 Computer Use 关闭。
