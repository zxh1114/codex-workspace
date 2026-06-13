# S005_银河云Lite自动检测与重启方案

## 状态
已完成

## 目标
降低银河云 Lite 断线后无人处理的问题，用 Windows 任务计划程序定时运行 PowerShell 脚本，检测网络并在连续失败后重启银河云 Lite。

## 已完成
- 已查到银河云 Lite 主进程：`GalaxyLite`。
- 已查到主程序路径：`D:\软件\GalaxyLite\GalaxyLite.exe`。
- 已创建监控脚本：`工具/GalaxyLite-Monitor/GalaxyLite-Monitor.ps1`。
- 已创建启用说明：`工具/GalaxyLite-Monitor/README.md`。

## 未自动执行的事项
未自动注册 Windows 任务计划程序。原因：该动作会改变本机定时任务和网络工具运行方式，应由用户确认后手动执行或再授权执行。

## 产出
- `工具/GalaxyLite-Monitor/GalaxyLite-Monitor.ps1`
- `工具/GalaxyLite-Monitor/README.md`
