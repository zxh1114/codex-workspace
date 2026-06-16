# 轻语IP数据库操作方案

> 通过SQLite数据库直接创建任务，作为UI自动化的备选方案。
> 优点：不需要前台操作，不移动鼠标。缺点：需要GUI启动执行。

---

## 一、数据库位置

```
C:\Users\Administrator\AppData\Roaming\aigc-human\data\aigc_human.db
```

---

## 二、关键表结构

### digital_humans（数字人表）
| 字段 | 说明 |
|------|------|
| id | 数字人UUID |
| name | 数字人名称 |

### voice_models（声音模型表）
| 字段 | 说明 |
|------|------|
| id | 声音UUID |
| name | 声音名称 |

### platform_accounts（平台账号表）
| 字段 | 说明 |
|------|------|
| id | 账号UUID |
| platform | 平台名称（抖音/小红书） |
| account_name | 账号显示名 |

### tasks（任务表）
| 字段 | 说明 |
|------|------|
| id | 任务UUID |
| title | 任务标题 |
| mode | 执行模式（background/auto） |
| status | 状态（pending/running/completed/error） |
| current_step | 当前步骤 |
| progress | 进度 |
| pipeline_data | 流水线数据（JSON） |
| settings_data | 设置数据（JSON） |
| created_at | 创建时间 |
| updated_at | 更新时间 |

---

## 三、创建任务代码

```python
import sqlite3
import json
import uuid
from datetime import datetime

def create_video_task(title, content, digital_human_id, voice_model_id):
    db_path = r'C:\Users\Administrator\AppData\Roaming\aigc-human\data\aigc_human.db'
    task_id = str(uuid.uuid4())
    now = datetime.utcnow().isoformat() + 'Z'

    pipeline_data = {
        "videoLink": "",
        "benchmarkDraft": {
            "activeTab": "extract",
            "ipBrainForm": {
                "url": "",
                "deepLearning": False,
                "sourceType": "new"
            },
            "topicForm": {
                "keyword": "",
                "customPersona": content,
                "targetAudience": ""
            },
            "freeCreationForm": {
                "productName": "",
                "sellingPoints": "",
                "targetAudience": "",
                "promotions": "",
                "persona": ""
            },
            "selectedTemplateId": "prompt_default",
            "wordCountType": "300",
            "customWordCount": 500,
            "topicWordCountType": "200",
            "topicCustomWordCount": 200
        },
        "originalContent": content,
        "digitalHumanId": digital_human_id,
        "voiceModelId": voice_model_id
    }

    settings_data = {
        "executionMode": "background",
        "autoConfig": {
            "skipConfirm": False,
            "autoNextDelay": 1000,
            "stopOnError": True,
            "notifyOnComplete": True
        }
    }

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tasks (id, title, mode, status, current_step, progress,
                         pipeline_data, settings_data, created_at, updated_at,
                         retry_count, max_retries)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (task_id, title, 'background', 'pending', 1, 0,
          json.dumps(pipeline_data, ensure_ascii=False),
          json.dumps(settings_data, ensure_ascii=False),
          now, now, 0, 3))
    conn.commit()
    conn.close()
    return task_id
```

---

## 四、查询数据

```python
def get_digital_humans():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT id, name FROM digital_humans')
    result = cursor.fetchall()
    conn.close()
    return result

def get_voice_models():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT id, name FROM voice_models')
    result = cursor.fetchall()
    conn.close()
    return result

def get_task_status(task_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT title, status, current_step, progress, error_message FROM tasks WHERE id=?', (task_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            'title': row[0], 'status': row[1],
            'current_step': row[2], 'progress': row[3], 'error': row[4]
        }
    return None
```

---

## 五、方案对比

| 维度 | UI自动化 | 数据库方案 |
|------|---------|-----------|
| 前台/后台 | 前台（移动鼠标） | 后台（写数据库） |
| 完整度 | 全流程 | 只能建任务，执行需GUI |
| 稳定性 | 中（UI变化影响） | 高（数据库结构稳定） |
| 适用场景 | 全自动流水线 | 批量建任务+手动执行 |

---

## 六、已知限制

1. **数据库建任务后需要GUI启动执行**——轻语IP不会自动轮询数据库
2. **pipeline_data结构可能随版本更新变化**——需要定期验证
3. **数据库写入时轻语IP不能在运行**——可能有锁冲突
4. **只支持创建任务，不支持控制执行过程**——无法暂停/重试

---

*最后更新：2026-06-07*
