# openclaw.cmd 缺失修复

> 来源：个人排查经验

## 问题

ClawPanel 隔离旧 npm 全局 OpenClaw 后，`openclaw.cmd` 被重命名，导致命令行无法启动 OpenClaw。

## 解决方案

在 npm 全局目录创建包装脚本 `openclaw.cmd`：

```cmd
@echo off
D:\ClawPanel\clawpanel.exe openclaw %*
```

## 要点

- 包装脚本的作用是将命令转发给 ClawPanel 管理的 OpenClaw
- 路径要根据实际 ClawPanel 安装位置调整
- 创建后命令行 `openclaw` 命令恢复正常