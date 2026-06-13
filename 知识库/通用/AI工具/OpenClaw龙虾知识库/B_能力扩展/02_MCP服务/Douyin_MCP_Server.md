# Douyin MCP Server

> 来源：萱焱科创教程 + 博客园

## 功能

让 OpenClaw 通过 MCP 协议控制抖音账号，实现视频上传等操作。

## 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/lancelin111/douyin-mcp-server.git
cd douyin-mcp-server
npm install

# 2. 构建 MCP 服务
cd mcp-server
npm install
npm run build
```

## 配置

```bash
# 添加到 mcporter
mcporter config add douyin --command "node" --arg "mcp-server路径"
```

## 使用

```bash
# 扫码登录抖音账号
mcporter call douyin.douyin_login

# 发布视频
mcporter call douyin.douyinuploadvideo videoPath:"视频.mp4" title:"标题"
```

## 要点

- 登录时需要用抖音App扫码授权
- MCP 服务后台需保持运行状态
- 支持批量上传视频