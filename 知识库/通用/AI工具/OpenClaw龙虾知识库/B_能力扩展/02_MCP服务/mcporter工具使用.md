# mcporter 工具使用

> 来源：萱焱科创教程

## 简介

mcporter 是 MCP 命令行工具，负责调度任务和调用 MCP 服务。

## 安装

```bash
npm install -g mcporter
```

## 常用命令

```bash
# 添加 MCP 服务配置
mcporter config add <服务名> --command "node" --arg "mcp-server路径"

# 调用 MCP 服务方法
mcporter call <服务名>.<方法名>

# 查看已配置的服务
mcporter config list
```

## 要点

- mcporter 是 OpenClaw 和 MCP 服务之间的桥梁
- 配置时需要指定 MCP 服务的启动命令和参数
- 调用方法前需确保 MCP 服务在运行状态