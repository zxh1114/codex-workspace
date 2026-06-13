# LibTV image two 生图工作流

> 版本：v1.0  
> 日期：2026-06-11  
> 状态：备用路径，当前主路径已切换为即梦  
> 项目：出口管制宣教视频

---

## 一、当前结论

> 2026-06-11决策更新：当前项目不走故事版，不用LibTV作为主生图路径。LibTV仅保留为备用工具链记录；实际底图生成使用即梦CLI一张一张生成。

| 工具 | 当前状态 | 结论 |
|---|---|---|
| HyperFrames | 可通过 `C:\Program Files\nodejs\npx.cmd` 调用CLI；已初始化工程并通过检查 | 负责后期包装和视频渲染 |
| 即梦 / Dreamina | 可通过本机CLI调用；余额9737 credit，VIP为maestro | 负责即梦图像/视频生成 |
| LibTV / image two | CLI可用，账号已登录，`lib-image-2`模型可用 | 作为当前主生图路径 |
| 本地Python/PIL | 已验证可用 | 负责文字、HUD、图标包装合成 |

---

## 二、已验证信息

### CLI路径

```powershell
C:\Users\Administrator\.libtv\libtv.EXE
```

### 账号状态

已登录账号：

```text
微信用户5fe3a5
```

会员状态：

```text
进阶版VIP 连续包月，有效
```

### 模型

```text
lib-image-2
```

已确认支持参数：

| 参数 | 可用值 |
|---|---|
| ratio | 16:9、1:1、9:16等 |
| resolution | 1K、2K、4K |
| quality | low、medium、high |
| count | 1、2、4 |

### Dreamina / 即梦

CLI路径：

```powershell
C:\Users\Administrator\.dreamina_cli\dreamina\dreamina.exe
```

已确认：

```text
credit: 9737
vip: maestro
```

常用命令：

```powershell
& "C:\Users\Administrator\.dreamina_cli\dreamina\dreamina.exe" user_credit

& "C:\Users\Administrator\.dreamina_cli\dreamina\dreamina.exe" text2image `
  --prompt="提示词" `
  --ratio=16:9 `
  --resolution_type=2k `
  --model_version=4.5 `
  --poll 60
```

说明：

- Dreamina生成会消耗credit。
- 当前作为即梦风格图、视频生成备用路径。
- 风格参考图主路径仍优先使用LibTV `lib-image-2`。

### HyperFrames

Node路径：

```powershell
C:\Program Files\nodejs\node.exe
```

npx路径：

```powershell
C:\Program Files\nodejs\npx.cmd
```

已确认版本：

```text
hyperframes 0.6.91
```

已初始化工程：

```text
03_视觉设计\hyperframes包装样张
```

已通过：

```powershell
npm run check
```

检查结果：

```text
lint: 0 errors, 0 warnings
validate: no console errors
inspect: 0 layout issues
```

说明：

- HyperFrames不是AI生图工具。
- 它用于确定性包装、字幕、动效、视频渲染。
- 后续可承接“文字/HUD包装动态化”和成片合成。

---

## 三、项目绑定状态

已创建LibTV画布项目：

```text
出口管制宣教视频
```

项目UUID：

```text
66a649201cd246a5b64ee52d2b0b2d8a
```

当前本地目录已绑定：

```text
C:\Users\Administrator\Documents\出口管制宣教视频
```

绑定文件：

```text
.libtv/project.json
```

已创建并绑定默认分组：

```text
风格参考图
```

分组NodeKey：

```text
495b0ab9-a3de-4040-8a0a-b9c42e9fa229
```

---

## 四、已创建风格参考图节点

已创建图片节点，但未触发生图：

```text
E1_S3_01_集装箱透视蓝图
```

节点ID：

```text
251b927a-39d1-4cf2-9fd7-b9616a51447b
```

已创建首批S1-S6全部节点：

| 节点 | ID | 状态 |
|---|---|---|
| E1_S1_01_港口电影写实 | d16f45d5-7783-481f-aedb-0183dec8a624 | 未生成 |
| E1_S2_01_工厂写实油画 | 796d3e75-8bb6-4e80-ae99-0795373ee685 | 未生成 |
| E1_S3_01_集装箱透视蓝图 | 251b927a-39d1-4cf2-9fd7-b9616a51447b | 未生成 |
| E1_S4_01_数据全息地球 | f9b2c5a4-7da3-491b-9217-55c2a5747695 | 未生成 |
| E1_S5_01_纸面法典 | 45d31dc9-2bb0-4aea-a35e-6bc7b51328be | 未生成 |
| E1_S6_01_货物检测HUD | e2a1626d-ec42-42a2-a614-5944a2289443 | 未生成 |

说明：

- 已写入提示词
- 已写入 `lib-image-2`
- 已写入 `16:9 / 4K / high / count=1`
- 未使用 `-r`
- 因此没有消耗生成额度

---

## 五、常用命令

### 查看账号

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" account info
```

### 查看模型参数

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" model lib-image-2
```

### 查看当前目录绑定

```powershell
Get-Content -Raw -Encoding UTF8 ".libtv\project.json"
```

### 查看节点列表

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" node list
```

### 创建图片节点但不生成

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" node create "E1_S3_01_集装箱透视蓝图" `
  -t image `
  --prompt "工程蓝图风格，深蓝色背景，集装箱线框透视图，内部精密设备以爆炸拆解方式悬浮展开，白金勾线，幽绿荧光点缀，技术制图质感，线条清晰，右侧留出后期信息标注空间，不生成可读中文文字，不出现真实品牌，不出现人物，16:9横屏，电影级画质，超高清" `
  -s model=lib-image-2 `
  -s ratio=16:9 `
  -s resolution=4K `
  -s quality=high `
  -s count=1
```

### 触发已有节点生成

会消耗生成额度，执行前需确认。

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" node "E1_S3_01_集装箱透视蓝图" -r
```

### 创建并立即生成

会消耗生成额度。

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" node create "E1_S3_01_集装箱透视蓝图" `
  -t image `
  --prompt "提示词" `
  -s model=lib-image-2 `
  -s ratio=16:9 `
  -s resolution=4K `
  -s quality=high `
  -s count=1 `
  -r
```

### 下载节点图片

```powershell
& "C:\Users\Administrator\.libtv\libtv.EXE" download `
  -n "E1_S3_01_集装箱透视蓝图" `
  -o "C:\Users\Administrator\Documents\出口管制宣教视频\03_视觉设计\风格参考图" `
  --without-ai-watermark `
  --vip
```

---

## 六、推荐制作流程

### 第一步：创建节点，不生成

先把S1-S6六张图的节点全部创建好，检查提示词和参数。

### 第二步：确认额度

确认可以消耗LibTV生成额度后，再逐张触发 `-r`。

### 第三步：下载底图

下载到：

```text
03_视觉设计\风格参考图
```

### 第四步：本地后期包装

使用Python/PIL把中文标题、HUD框、图标、提示标签叠加到图上。

### 第五步：输出包装效果样张

输出到：

```text
04_包装效果样张
```

### 第六步：动态包装和成片合成

进入HyperFrames工程：

```powershell
Set-Location "C:\Users\Administrator\Documents\出口管制宣教视频\03_视觉设计\hyperframes包装样张"
npm run check
npm run render
```

---

## 七、注意事项

1. Windows PowerShell里不要使用 Bash heredoc：`python - <<'PY'`。
2. 运行Python片段使用 `python -c "..."` 或临时 `.py` 文件。
3. 查找图片不要全盘递归扫缓存目录，避免超时。
4. AI底图不负责生成正式中文文字。
5. 中文、法规名称、字幕、HUD信息全部后期合成。
6. 生图前先创建节点检查参数，确认后再 `-r`。

---

## 八、当前推荐工具分工

| 环节 | 主工具 | 说明 |
|---|---|---|
| 风格参考图 | LibTV `lib-image-2` | 已建S1-S6节点，确认后即可生成 |
| 即梦风格图/视频 | Dreamina CLI | 适合Seedream/Seedance路径 |
| 文字包装静态样张 | Python/PIL | 中文准确、修改快 |
| 动态包装/成片 | HyperFrames | 已建工程并通过check |
| 网页操作兜底 | Browser/Chrome | 登录、授权、异常确认时使用 |
