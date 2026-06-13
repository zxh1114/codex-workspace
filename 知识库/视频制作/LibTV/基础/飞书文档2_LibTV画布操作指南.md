# 飞书文档2：LibTV画布操作指南

> ⚠️ 警告：部分命令与实际CLI不一致，以 `libtv --help` 为准

> 来源：https://resonate.feishu.cn/wiki/OwYKwl4xoiywU5kklrrcAyVDn7d
> 存于知识库/LibTV/，归入LibTV专用文件夹

## 画布核心功能

### 节点类型
- 文本节点（Text Node）
- 图片节点（Image Node）
- 视频节点（Video Node）
- 代码节点（Code Node）
- 画布节点（Canvas Node）

### 节点操作

#### 创建节点
```bash
libtv node create <type> --name <name> --content <content>
libtv node create text --name "剧情说明" --content "这是一段剧情说明"
libtv node create image --name "角色设定" --file ./assets/character.png
```

#### 节点连接
```bash
# 连接两个节点
libtv node connect <source-id> <target-id> --type <connection-type>

# 查看节点连接
libtv node connections <node-id>
```

#### 节点编辑
```bash
# 更新节点内容
libtv node update <node-id> --content "新内容"
libtv node update <node-id> --file new-file.png

# 删除节点
libtv node delete <node-id>
```

## 工作流管理

### 创建工作流
```bash
# 创建新工作流
libtv workflow create <workflow-name>

# 添加节点到工作流
libtv workflow add-node <workflow-id> <node-id>

# 运行工作流
libtv workflow run <workflow-id>
```

### 工作流监控
```bash
# 查看工作流状态
libtv workflow status <workflow-id>

# 查看工作流日志
libtv workflow logs <workflow-id>

# 停止工作流
libtv workflow stop <workflow-id>
```

## 资产管理

### 上传资产
```bash
# 上传图片
libtv asset upload --type image --file ./assets/image.png

# 上传视频
libtv asset upload --type video --file ./assets/video.mp4

# 上传文档
libtv asset upload --type document --file ./assets/doc.md
```

### 管理资产
```bash
# 列出所有资产
libtv asset list

# 查看资产详情
libtv asset info <asset-id>

# 删除资产
libtv asset delete <asset-id>
```

## 模板管理

### 使用模板
```bash
# 列出可用模板
libtv template list

# 使用模板创建项目
libtv project create <project-name> --template <template-name>

# 使用模板创建画布
libtv canvas create <canvas-name> --from-template <template-name>
```

### 自定义模板
```bash
# 创建自定义模板
libtv template create --name <template-name> --description "模板描述"

# 导出项目为模板
libtv template export --project <project-id> --name <template-name>
```

## 团队协作

### 邀请成员
```bash
# 邀请团队成员
libtv team invite <email> --role <role>

# 查看团队成员
libtv team list
```

### 权限管理
```bash
# 设置项目权限
libtv project permission <project-id> --role <role> --user <user-id>

# 设置画布权限
libtv canvas permission <canvas-id> --role <role> --user <user-id>
```

## 高级配置

### 环境变量
```bash
# 设置API端点
libtv config set api-endpoint https://api.libtv.example.com

# 设置超时时间
libtv config set timeout 30000
```

### 插件管理
```bash
# 列出已安装插件
libtv plugin list

# 安装插件
libtv plugin install <plugin-name>

# 卸载插件
libtv plugin uninstall <plugin-name>
```

## 故障排除

### 常见问题

#### 登录失败
- 检查网络连接
- 确认API密钥正确
- 查看登录日志

#### 节点创建失败
- 确认节点名称唯一
- 检查文件大小限制
- 确认文件格式支持

#### 工作流运行失败
- 检查节点连接
- 查看工作流日志
- 确认依赖节点已创建

### 日志查看
```bash
# 查看系统日志
libtv logs system

# 查看用户操作日志
libtv logs user

# 查看错误日志
libtv logs error
```

---
> 更多详细信息请参考：LibTV官方文档和用户手册
