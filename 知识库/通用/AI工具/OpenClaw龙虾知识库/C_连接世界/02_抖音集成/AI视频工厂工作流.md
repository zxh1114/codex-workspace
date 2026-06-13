# AI 视频工厂工作流

> 来源：博客园 + 腾讯云教程

## 完整流程

选题关键词 → 脚本生成 → TTS语音 → AI绘图素材 → FFmpeg合成 → 动态字幕 → 封面生成

## 各步骤详解

| 步骤 | action | 使用的 Skill/工具 | 说明 |
|------|--------|-------------------|------|
| 1. 生成脚本 | `call_llm` | LLM | 输入选题，输出JSON格式脚本（含text和scene_description） |
| 2. 生成语音 | `call_skill` | `@openclaw/tts-edge` | 音色 `zh-CN-XiaoxiaoNeural`，语速1.1 |
| 3. 生成画面 | `call_skill` (loop) | `@openclaw/image-gen` | 调用DALL-E 3或SD，9:16竖版比例 |
| 4. 视频合成 | `shell_exec` | FFmpeg | 编码libx264，AAC 128k，分辨率1080x1920 |
| 5. 动态字幕 | `call_skill` | `@openclaw/auto-caption` | 基于Whisper识别，样式`douyin_popular`（花字） |
| 6. 生成封面 | `call_skill` | `@openclaw/video-thumbnail` | 截取精彩帧+大字标题 |

## 自动发布步骤（RPA方式）

| 步骤 | action | 说明 |
|------|--------|------|
| 1. 唤醒抖音APP | `airtest_start_app` | 包名 `com.ss.android.ugc.aweme` |
| 2. 关闭弹窗 | `airtest_close_popups` | 处理更新提示、活动弹窗 |
| 3. 点击"+"号 | `airtest_wait_and_click` | 定位 `btn_plus.png` |
| 4. 选择相册上传 | `airtest_click` + `airtest_select_video` | 选视频后等待5秒 |
| 5. 输入标题话题 | `airtest_input_text` | 建议用OCR辅助定位输入框 |
| 6. 设置封面 | `airtest_click` + `airtest_select_image` | 替换视频工厂生成的封面 |
| 7. 点击发布 | `airtest_click` | 定位 `btn_publish_final.png` |
| 8. 验证成功 | `airtest_assert_exists` | 检测成功Toast，失败则retry |
| 9. 返回主页 | `airtest_press_key` | 按BACK键 |

## 要点

- AI视频工厂适合批量生产内容
- RPA发布需要真机/云手机环境
- 推荐云手机服务：雷电云手机、红手指、多多云