# ClawPanel 隔离旧 npm 全局 OpenClaw

> 来源：个人排查经验

## 问题

ClawPanel（D:\ClawPanel\clawpanel.exe）安装后会将 PATH 中非其管理的旧 npm 全局 OpenClaw 隔离，重命名为 `.disabled-by-clawpanel-*.bak`。

## 现象

- 命令行执行 `openclaw` 提示找不到命令
- npm 全局目录下的 openclaw 相关文件被改名

## 解决方案

这是 ClawPanel 的设计行为，不是 Bug。如果需要同时使用：
1. 使用 ClawPanel 自带的 OpenClaw 版本
2. 或在 ClawPanel 设置中调整隔离策略

## 要点

- 不要手动把 .bak 文件改回来，ClawPanel 可能再次隔离
- 理解 ClawPanel 的包管理逻辑，避免冲突