# macOS / Linux 部署

> 来源：官方文档 + 社区教程

## 方法

1. 打开终端
2. 执行对应系统的一键脚本：
   ```bash
   # macOS
   curl -fsSL https://get.openclaw.ai | bash
   
   # Linux
   curl -fsSL https://get.openclaw.ai | bash
   ```
3. 自动完成全部部署流程
4. 启动：`openclaw start`
5. 浏览器打开 `http://localhost:18789`

## 要点

- macOS 可能需要先安装 Xcode Command Line Tools：`xcode-select --install`
- Linux 推荐使用 Ubuntu 20.04+ 或 Debian 11+
