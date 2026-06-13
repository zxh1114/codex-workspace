# 降级模型 Fallback

> 来源：鱼皮万字干货教程

## 方法

```bash
# 添加备用降级模型
openclaw models fallbacks add 提供商/模型

# 查看模型状态（含 fallback 信息）
openclaw models status
```

## 原理

主力模型出问题时（欠费、服务挂了、限流），OpenClaw 会自动切到降级模型继续工作。

## 配置建议

| 主力模型 | 推荐降级模型 |
|----------|-------------|
| claude-opus-4-6 | zai/glm-5 或 deepseek-chat |
| moonshot/kimi-k2.5 | zai/glm-5 |
| 讯飞星辰 | 阿里百炼 qwen |

## 要点

- 至少配1个降级模型，确保7×24小时可用
- 降级模型建议选择**便宜稳定**的，不需要很强
- 可以添加多个降级模型，按优先级依次尝试