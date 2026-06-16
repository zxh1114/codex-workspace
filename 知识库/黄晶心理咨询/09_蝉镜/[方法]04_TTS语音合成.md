# 蝉镜TTS语音合成

## 一、创建语音合成任务

### V1版本

```http
POST /open/v1/create_audio_task
```

⚠️ V1的`text`参数是**字符串**，但V1已不推荐使用。V2的`text`是对象格式。

### V2版本（推荐）

```http
POST /open/v1/create_audio_task_v2
```

V2支持音色转换、取消字幕打轴等增强功能。

### 请求参数

| 字段 | 必传 | 说明 |
|------|------|------|
| audio_man | ✅ | 声音ID（公共声音人或定制声音人的id） |
| speed | ✅ | 语速，0.5-2.0 |
| text | ✅ | 文本内容对象 `{text: "富文本", plain_text: "原文本"}` ⚠️ V1是字符串，V2是对象，不可混用 |
| pitch | | 音调（定制声音有效） |
| language_boost | | 语言增强 |
| prompt_audio | | 通过文件上传接口得到的参考音频ID |
| aigc_watermark | | 是否添加AIGC水印 |
| callback | | 回调地址 |
| mss | | 参数 |
| width / height / font_size | | 字幕相关尺寸 |

**响应：** `data` 返回 `task_id`

### 文本长度限制

单次TTS文本**不超过4000字**

---

## 二、查询语音合成任务状态

```http
POST /open/v1/audio_task_state
```

```json
{ "task_id": "任务ID" }
```

### 响应关键字段

| 字段 | 说明 |
|------|------|
| status | 任务状态 |
| full | 完整音频信息（duration/path/url） |
| slice | 分片音频列表 |
| subtitles | 字幕时间轴（可能有延迟，用key兜底） |
| text | 文本内容 |
| plain_text | 纯文本 |

---

## 三、公共声音人列表

```http
GET /open/v1/list_common_audio
```

| 参数 | 说明 |
|------|------|
| page | 页码 |
| size | 每页数量 |

**返回字段：**

| 字段 | 说明 |
|------|------|
| id | 声音ID |
| name | 名称 |
| gender | 性别 |
| lang | 语言 |
| grade | 等级 |
| speed | 语速 |
| pitch | 音调 |
| audition | 试听音频 |
| desc | 描述 |

---

## 四、定制声音

### 4.1 创建定制声音

```http
POST /open/v1/create_customised_audio
```

| 字段 | 必传 | 说明 |
|------|------|------|
| name | ✅ | 声音名称 |
| url | ✅ | 音频文件URL |
| callback | | 回调地址 |
| denoise_flag | | 降噪 |
| language | | 语种，默认cn |
| language_boost | | 语言增强 |
| model_type | | 模型类型 |

### 4.2 获取定制声音列表

```http
POST /open/v1/list_customised_audio
```

### 4.3 获取定制声音详情

```http
GET /open/v1/customised_audio?id={{id}}
```

**关键字段：**

| 字段 | 说明 |
|------|------|
| status | 1=制作中，2=成功，4=失败 |
| progress | 0-100 |
| audio_path | 音频路径 |
| type | 类型 |

### 4.4 删除定制声音

```http
POST /open/v1/delete_customised_audio
```

```json
{ "id": "声音ID" }
```

---

## 黄晶IP项目使用建议

1. **音色选择**：优先选用"中年女声/知性女声"类公共声音，或直接克隆黄晶本人声音
2. **语速建议**：口播视频建议 1.0-1.2，太快观众跟不上
3. **文本分段**：超过4000字需分段合成，再用FFmpeg拼接
4. **字幕**：V2版本支持关闭自动字幕打轴，后续手动用FFmpeg烧录更灵活
