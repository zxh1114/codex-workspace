复制页面
## OpenAI 身份验证
在使用 OpenAI 模型时，Codex 支持两种登录方式
* 使用 ChatGPT 登录以获取订阅访问权限
* 使用 API 密钥登录以获取基于用量的访问权限
Codex 云端版需要使用 ChatGPT 登录。Codex CLI 和 IDE 扩展支持上述两种登录方式。
您的登录方式也决定了适用的管理控制和数据处理策略。
* 使用 ChatGPT 登录后，Codex 的使用遵循您的 ChatGPT 工作区权限、RBAC（基于角色的访问控制）以及 ChatGPT Enterprise 的保留和驻留设置。
* 使用 API 密钥时，使用情况则遵循您的 API 组织所设定的保留和数据共享设置。
对于 CLI，当没有可用会话时，“使用 ChatGPT 登录”是默认的身份验证路径。
### 使用 ChatGPT 登录
当您从 Codex 应用、CLI 或 IDE 扩展使用 ChatGPT 登录时，Codex 会打开一个浏览器窗口供您完成登录流程。登录完成后，浏览器会将访问令牌返回给 CLI 或 IDE 扩展。
如果您的环境已提供 ChatGPT 访问令牌，CLI 可以直接从标准输入 (stdin) 读取它。
```
printenv CODEX_ACCESS_TOKEN | codex login --with-access-token
```
### 使用 API 密钥登录
您也可以使用 API 密钥登录 Codex 应用、CLI 或 IDE 扩展。请从 [OpenAI 控制面板](https://platform.openai.com/api-keys) 获取您的 API 密钥。
OpenAI 会通过您的 OpenAI Platform 账户按标准 API 费率对 API 密钥的用量计费。请参阅 [API 定价页面](https://openai.com/api/pricing/)。
依赖 ChatGPT 点数的功能（例如[快速模式](/codex/speed)）仅在您使用 ChatGPT 登录时可用。如果您使用 API 密钥登录，Codex 则使用标准 API 定价。
我们建议在程序化的 Codex CLI 工作流（例如 CI/CD 作业）中使用 API 密钥进行身份验证。请勿在不受信任或公共环境中使用 Codex。
### 使用 Codex 访问令牌进行企业自动化
在 ChatGPT Enterprise 工作区中，管理员可以允许授权成员创建 Codex 访问令牌，用于受信任的非交互式 Codex 本地工作流。当自动化需要访问 ChatGPT 工作区、ChatGPT 管理的 Codex 权益，或者在无需浏览器登录的情况下使用企业工作区控制时，请使用访问令牌。
访问令牌旨在用于受信任的脚本、调度程序和私有 CI 运行器。对于通用的 OpenAI API 调用，请继续使用平台 API 密钥。
有关设置步骤、权限、轮换和吊销指南，请参阅 [访问令牌](/codex/enterprise/access-tokens)。
## 保护您的 Codex 云端账户
Codex 云端版直接与您的代码库交互，因此它需要比许多其他 ChatGPT 功能更强的安全性。请启用多重身份验证 (MFA)。
如果您使用社交登录提供商（Google、Microsoft、Apple），则无需在 ChatGPT 账户上强制启用 MFA，但您可以在您的社交登录提供商处进行设置。
有关设置说明，请参阅：
* [Google](https://support.google.com/accounts/answer/185839)
* [Microsoft](https://support.microsoft.com/en-us/topic/what-is-multifactor-authentication-e5e39437-121c-be60-d123-eda06bddf661)
* [Apple](https://support.apple.com/en-us/102660)
如果您通过单点登录 (SSO) 访问 ChatGPT，则贵组织的 SSO 管理员应为所有用户强制执行 MFA。
如果您使用邮箱和密码登录，则必须在访问 Codex 云端版之前在您的账户上设置 MFA。
如果您的账户支持多种登录方式且其中之一是邮箱和密码，即使您使用其他方式登录，也必须先设置 MFA 才能访问 Codex。
## 登录缓存
当您使用 ChatGPT 或 API 密钥登录 Codex 应用、CLI 或 IDE 扩展时，Codex 会缓存您的登录详情，并在您下次启动 CLI 或扩展时重复使用。CLI 和扩展共享相同的缓存登录信息。如果您从其中任何一个注销，则下次启动时需要重新登录。
Codex 将登录详情以明文文件形式缓存于 `~/.codex/auth.json` 或您的操作系统特定凭据存储中。
对于使用 ChatGPT 的会话，Codex 会在使用过程中自动刷新令牌，因此活跃会话通常无需再次通过浏览器登录即可持续进行。
## 凭据存储
使用 `cli_auth_credentials_store` 控制 Codex CLI 存储缓存凭据的位置：
```
# file | keyring | auto
cli_auth_credentials_store = "keyring"
```
* `file`：将凭据存储在 `CODEX_HOME`（默认为 `~/.codex`）下的 `auth.json` 中。
* `keyring`：将凭据存储在操作系统的凭据存储中。
* `auto`：在可用时使用操作系统凭据存储，否则回退到 `auth.json`。
如果您使用基于文件的存储，请像对待密码一样对待 `~/.codex/auth.json`：因为它包含访问令牌。请勿提交它、粘贴到工单中或在聊天中分享。
## 强制执行登录方式或工作区
在托管环境中，管理员可能会限制用户的身份验证方式。
```
# Only allow ChatGPT login or only allow API key login.
forced_login_method = "chatgpt" # or "api"
# When using ChatGPT login, restrict users to a specific workspace.
forced_chatgpt_workspace_id = "00000000-0000-0000-0000-000000000000"
```
如果活动的凭据与配置的限制不匹配，Codex 会将用户注销并退出。
这些设置通常通过托管配置而非按用户设置来应用。请参阅 [托管配置](/codex/enterprise/managed-configuration)。
## 登录诊断
直接执行 `codex login` 会在您配置的日志目录下写入一个专用的 `codex-login.log` 文件。当您需要调试浏览器登录或设备代码错误，或者在技术支持要求提供登录相关日志时，请使用该文件。
## 自定义 CA 证书包
如果您的网络使用企业 TLS 代理或私有根 CA，请在登录前将 `CODEX_CA_CERTIFICATE` 设置为 PEM 证书包。当 `CODEX_CA_CERTIFICATE` 未设置时，Codex 会回退到 `SSL_CERT_FILE`。相同的自定义 CA 设置适用于登录、常规 HTTPS 请求和安全 WebSocket 连接。
```
export CODEX_CA_CERTIFICATE=/path/to/corporate-root-ca.pem
codex login
```
## 无头设备 (Headless) 上的登录
如果您正在通过 Codex CLI 登录 ChatGPT，在某些情况下，基于浏览器的登录 UI 可能无法正常工作：
* 您在远程或无头环境中运行 CLI。
* 您的本地网络配置阻止了 Codex 在登录后用于将 OAuth 令牌返回给 CLI 的本地主机 (localhost) 回调。
在这些情况下，请优先使用设备代码身份验证（测试版）。在交互式登录 UI 中，选择 \*\*Sign in with Device Code\*\*（使用设备代码登录），或直接运行 `codex login --device-auth`。如果设备代码身份验证在您的环境中无法使用，请使用其中一种回退方法。
### 推荐：设备代码身份验证（测试版）
1. 在您的 ChatGPT 安全设置（个人账户）或 ChatGPT 工作区权限（工作区管理员）中启用设备代码登录。
2. 在运行 Codex 的终端中，选择以下选项之一：
* 在交互式登录 UI 中，选择 **Sign in with Device Code**。
* 运行 `codex login --device-auth`。
3. 在浏览器中打开链接，登录，然后输入一次性代码。
如果服务器未启用设备代码登录，Codex 将回退到标准的基于浏览器的登录流程。
### 回退方案：本地认证并复制身份验证缓存
如果您可以在装有浏览器的机器上完成登录流程，则可以将缓存的凭据复制到无头机器上。
1. 在可以使用基于浏览器登录流程的机器上，运行 `codex login`。
2. 确认登录缓存存在于 `~/.codex/auth.json`。
3. 将 `~/.codex/auth.json` 复制到无头机器上的 `~/.codex/auth.json`。
请像对待密码一样对待 `~/.codex/auth.json`：因为它包含访问令牌。请勿提交它、粘贴到工单中或在聊天中分享。
如果您的操作系统将凭据存储在凭据存储中而不是 `~/.codex/auth.json` 中，此方法可能不适用。请参阅 [凭据存储](#credential-storage) 了解如何配置基于文件的存储。
通过 SSH 复制到远程机器：
```
ssh user@remote 'mkdir -p ~/.codex'
scp ~/.codex/auth.json user@remote:~/.codex/auth.json
```
或者使用避免 `scp` 的一行命令：
```
ssh user@remote 'mkdir -p ~/.codex && cat > ~/.codex/auth.json' < ~/.codex/auth.json
```
复制到 Docker 容器中：
```
# Replace MY_CONTAINER with the name or ID of your container.
CONTAINER_HOME=$(docker exec MY_CONTAINER printenv HOME)
docker exec MY_CONTAINER mkdir -p "$CONTAINER_HOME/.codex"
docker cp ~/.codex/auth.json MY_CONTAINER:"$CONTAINER_HOME/.codex/auth.json"
```
如需在受信任的 CI/CD 运行器上使用此模式的更高级版本，请参阅 [在 CI/CD 中维护 Codex 账户授权（高级）](/codex/auth/ci-cd-auth)。该指南说明了如何让 Codex 在常规运行期间刷新 `auth.json`，并为下一次作业保留更新后的文件。对于自动化而言，API 密钥仍然是推荐的默认方式。
### 回退方案：通过 SSH 转发本地主机回调
如果您可以在本地机器和远程主机之间转发端口，则可以通过隧道连接 Codex 的本地回调服务器（默认为 `localhost:1455`）来使用标准的基于浏览器的流程。
1. 从本地机器启动端口转发：
```
ssh -L 1455:localhost:1455 user@remote
```
2. 在该 SSH 会话中，运行 `codex login` 并按照本地机器上显示的地址操作。
## 替代模型提供商
当您在配置文件中定义 [自定义模型提供商](/codex/config-advanced#custom-model-providers) 时，可以选择以下身份验证方法之一：
* **OpenAI 身份验证**：设置 `requires_openai_auth = true` 以使用 OpenAI 身份验证。您可以选择使用 ChatGPT 登录或 API 密钥。当您通过 LLM 代理服务器访问 OpenAI 模型时，这非常有用。当 `requires_openai_auth = true` 时，Codex 会忽略 `env_key`。
* **环境变量身份验证**：设置 `env_key = "<ENV_VARIABLE_NAME>"` 以使用名为 `<ENV_VARIABLE_NAME>` 的本地环境变量中的提供商特定 API 密钥。
* **无身份验证**：如果您未设置 `requires_openai_auth`（或设为 `false`）且未设置 `env_key`，Codex 将假定提供商不需要身份验证。这适用于本地模型。