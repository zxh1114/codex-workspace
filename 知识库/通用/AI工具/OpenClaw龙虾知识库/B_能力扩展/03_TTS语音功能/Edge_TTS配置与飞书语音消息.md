# Edge TTS 配置与飞书语音消息

> 来源：鱼皮万字干货教程

## 第1步：开启工具

在 Agent 工具管理中开启 `TTS` 和 `MESSAGE` 工具

## 第2步：配置 TTS

修改 `openclaw.json` 追加：

```json
"messages": {
  "tts": {
    "auto": "off",
    "provider": "edge",
    "edge": {
      "enabled": true,
      "voice": "zh-CN-XiaoxiaoNeural",
      "lang": "zh-CN"
    }
  }
}
```

或用命令行：
```bash
openclaw config set messages.tts.edge.voice "zh-CN-XiaoxiaoNeural"
openclaw config set messages.tts.edge.lang "zh-CN"
openclaw gateway restart
```

## 第3步：飞书发语音气泡的关键步骤

> 飞书只对 `.opus` 扩展名的音频以语音气泡消息方式发送，否则当作文件附件。

发送以下提示词给小龙虾：

```
如果要发语音消息，必须执行以下步骤：
1. 先用 TTS 工具生成音频（会得到一个 MEDIA: 路径）
2. 执行 ffmpeg 命令将音频文件转为 .opus 格式（首次需安装）
3. 调用 message 工具发送 .opus 文件，从而让我通过飞书收到语音气泡消息
请先用语音跟我打个招呼："你好"
如果任务正常执行，把这套流程保存到长期记忆中。
```

## 要点

- TTS 负责**文本→语音**，但生成的格式不一定是 opus
- 飞书语音气泡**必须是 .opus 格式**
- ffmpeg 下载慢可到官网手动下载