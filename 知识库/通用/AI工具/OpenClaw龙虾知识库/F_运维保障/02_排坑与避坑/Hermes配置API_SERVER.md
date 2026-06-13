# Hermes 配置 API_SERVER

> 来源：个人排查经验

## 问题

Hermes Agent 默认未启用 API Server，需要手动配置。

## 解决方案

在 Hermes 配置中设置：

```
API_SERVER_ENABLED=true
API_SERVER_KEY=<你的密钥>
```

## 要点

- API_SERVER_KEY 自定义设置，用于鉴权
- 启用后 API 端口为 8642
- WebUI 端口为 9119
- 配置后需重启 Hermes 服务