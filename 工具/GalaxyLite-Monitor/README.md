# 银河云 Lite 自动检测与重启

## 目标
降低银河云 Lite 断线后没人处理的问题：定时检测网络，连续失败后重启银河云 Lite，并写入日志。

## 已识别信息
| 项 | 值 |
|---|---|
| 主进程 | `GalaxyLite` |
| 主程序路径 | `D:\软件\GalaxyLite\GalaxyLite.exe` |
| 相关进程 | `GalaxyLite`、`GalaxyLiteCore`、`GalaxyLiteHelperService` |
| 日志路径 | `C:\Users\Administrator\Desktop\GalaxyLite-Monitor.log` |
| 脚本路径 | `D:\codex工作区\工具\GalaxyLite-Monitor\GalaxyLite-Monitor.ps1` |

## 脚本行为
1. 检测 `https://www.gstatic.com/generate_204`。
2. 间隔 5 秒检测两次。
3. 两次都失败才重启银河云 Lite。
4. 只关闭银河云 Lite 相关进程，不处理 Clash、Codex、VS Code、Docker、WSL。
5. 重启后等待 20 秒，再检测一次。
6. 全部写入桌面日志。

## 手动测试
在 PowerShell 里运行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "D:\codex工作区\工具\GalaxyLite-Monitor\GalaxyLite-Monitor.ps1"
```

## 创建 Windows 任务计划
建议先手动测试通过，再创建任务计划。

```powershell
$Action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument '-NoProfile -ExecutionPolicy Bypass -File "D:\codex工作区\工具\GalaxyLite-Monitor\GalaxyLite-Monitor.ps1"'
$Trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 3) -RepetitionDuration (New-TimeSpan -Days 3650)
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
Register-ScheduledTask -TaskName "GalaxyLite-Monitor" -Action $Action -Trigger $Trigger -Settings $Settings -Description "Monitor network and restart Galaxy Lite when checks fail twice."
```

## 查看任务

```powershell
Get-ScheduledTask -TaskName "GalaxyLite-Monitor"
```

## 删除任务

```powershell
Unregister-ScheduledTask -TaskName "GalaxyLite-Monitor" -Confirm:$false
```

## 注意
- 如果银河云 Lite 重启后还需要手动点连接，脚本只能重启软件，不能保证自动连接。
- 如果后续软件路径变化，只改脚本里的 `$ExePath`。
- 如果进程名变化，只改 `$ProcessNames`。
