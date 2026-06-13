# LibTV 问题索引

> 快速查找：遇到问题时，按关键词在本文搜索即可定位到答案所在的文件和段落。

---

## 一、安装与登录

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么在Windows上一键安装LibTV CLI？ | scripts/install.md | Windows节：PowerShell执行install-libtv-cli.ps1，或双击install-libtv-cli.bat |
| 怎么在macOS/Linux上一键安装LibTV CLI？ | scripts/install.md | chmod +x后执行install-libtv-cli.sh，默认装到~/.libtv/libtv |
| 安装脚本的默认安装目录是什么？能自定义吗？ | scripts/install.md | LIBTV_CLI_INSTALL_DIR环境变量，默认~/.libtv（Windows为%USERPROFILE%\.libtv） |
| 安装后libtv不在PATH里怎么办？ | scripts/install.md | macOS/Linux：脚本自动追加PATH到shell profile；Windows：脚本写入用户Path环境变量；重开终端生效 |
| 怎么跳过安装脚本修改PATH/profile？ | scripts/install.md | 设置LIBTV_CLI_SKIP_PROFILE=1或LIBTV_CLI_PROFILE=/dev/null |
| 怎么直接指定本地libtv可执行文件跳过下载？ | scripts/install.md | 设置LIBTV_CLI_BINARY=<绝对路径>，优先级最高，跳过下载与解压 |
| 怎么安装指定版本的LibTV CLI？ | scripts/install.md | 下载对应版本skill zip → 整目录替换 → cd进skill目录 → LIBTV_CLI_VERSION=<版本号>执行install脚本 |
| 安装指定版本时为什么要设置LIBTV_CLI_VERSION？ | scripts/install.md | 不设置时脚本会拉latest/manifest.json取版本，未必等于你下载的skill版本；必须显式传入确保libtv和skill文档版本一致 |
| 安装指定版本时为什么要整目录替换skill？ | scripts/install.md | unzip -o/Expand-Archive -Force只覆盖同名文件不会清理旧版独有文件；整目录替换确保skill与zip内容严格1:1 |
| 安装脚本从哪里下载zip包？URL格式是什么？ | scripts/install.md | https://liblibai-web-static.liblib.cloud/cli/<version>/<zip>，version从latest/manifest.json动态解析 |
| 各平台下载的zip文件名是什么？ | scripts/install.md | macOS-arm64→libtv-macos-arm64.zip，Windows-amd64→libtv-windows-amd64.zip等 |
| 安装完成后下一步做什么？ | scripts/install.md | 执行libtv --help，然后按SKILL.md中的libtv login完成登录 |
| 怎么用浏览器登录？ | commands/login.md | libtv login web --open（自动打开浏览器）或libtv login web（手动复制链接） |
| 浏览器登录在远端/无桌面环境怎么用？ | commands/login.md | 不加--open，复制stderr里的登录链接到有浏览器的设备打开 |
| 怎么覆盖登录URL前缀？ | commands/login.md | LIBTV_LOGIN_WEB_URL='https://…/zh' libtv login web，或LIBTV_LOGIN_WEB_PATH改路径 |
| 怎么用手机号登录？ | commands/login.md | libtv login phone -p 13800138000（发短信），再libtv login phone -p 13800138000 -c 123456（带验证码） |
| 手机号登录遇到人机验证怎么办？ | commands/login.md | stderr会提示，拿到浏览器验证payload后带--captcha <json>重跑第1步 |
| 怎么退出登录？ | commands/logout.md | libtv logout（默认目录）或LIBTV_CONFIG_DIR="$HOME/.libtv-dev" libtv logout（自定义目录） |
| 退出登录后stdout返回什么？ | commands/logout.md | JSON: {credentialsPath, loggedOut: true}，凭据文件不存在也以已登出处理 |
| 怎么切到其他账号？ | commands/logout.md | libtv logout → 再libtv login web或login phone |
| 怎么切换到独立凭据目录？ | examples/auth/config-dir.md | 设置LIBTV_CONFIG_DIR环境变量，如LIBTV_CONFIG_DIR="$HOME/.libtv-dev" |
| LIBTV_CONFIG_DIR影响什么？ | examples/auth/config-dir.md | 只影响本机状态写入位置（凭据+项目/分组绑定），不影响网络请求 |
| 怎么还原到默认凭据目录？ | examples/auth/config-dir.md | unset LIBTV_CONFIG_DIR |
| 怎么获取和配置access_key？ | 飞书文档2_LibTV_skill使用指南.md / [方法]LibTV画布工具.md | Liblib.TV官网登录→头像→账户设置复制access_key；对话式授权或环境变量export LIBTV_ACCESS_KEY="***" |
| 怎么安装LibTV Skill？ | 飞书文档2_LibTV_skill使用指南.md | 两种方式：GitHub仓库libtv-labs/libtv-skills的npx skills add / ClawHub平台一键安装 |

## 二、账号管理

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么查看当前登录用户信息？ | commands/account.md | libtv account info：输出user/activeAccount/teamId/accountsCount |
| 怎么列出所有可切换账户？ | commands/account.md | libtv account list（别名ls）：返回accounts数组含accountId/accountName/accountType/isActive |
| 怎么切换到团队/个人账户？ | commands/account.md | libtv account use <accountId或accountName>；纯数字按accountId，非数字按accountName精确匹配 |
| 切换账户后项目列表跟随哪个空间？ | commands/account.md | 默认跟随当前生效账户的团队空间；--team-id 0强制查个人项目 |
| 同名账户怎么切换？ | commands/account.md | 同名accountName命中多个会报错，改用accountId |

## 三、项目管理

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么创建画布项目？ | commands/project.md | libtv project create <项目名> [-d 描述] [--cover-url 封面] [-t 团队ID] |
| 怎么列出我的项目？ | commands/project.md | libtv project list [-p 页码] [-s 每页条数] [-o 排序] [--name 关键字] |
| project list的-p是项目UUID还是页码？ | commands/project.md | ⚠️ 是页码，不是UUID；勿与libtv node -p混淆 |
| 怎么绑定当前目录到某个项目？ | commands/project.md | libtv project use <项目UUID>，写入.libtv/project.json |
| 怎么解除项目绑定？ | commands/project.md | libtv project unuse，删除.libtv/project.json |
| 怎么查看画布结构（节点+边）？ | commands/project.md | libtv project [UUID]，输出精简JSON含节点id/展示名/类型/位置 |
| 项目/分组范围机制是什么？ | SKILL.md / [索引]LibTV文档地图.md | 先libtv project use <UUID>写入.libtv/project.json，后续命令省略-p即使用该项目；libtv group use绑定分组 |

## 四、分组管理

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么列出画布上的分组？ | commands/group.md | libtv group list：返回所有普通分组的groupNodeKey/展示名/子节点数量 |
| 怎么新建一个空分组？ | commands/group.md | libtv group create "分组名"：已有同名普通分组则报错；无绑定来源时action=create_empty |
| 怎么新建分组并绑定子节点？ | commands/group.md | libtv group create "分组名" --node "图A" --node "图B"：action=create_bind |
| 怎么幂等地查询/创建分组？ | commands/group.md | libtv group "分组名"：有就查询/绑定，没有就建并绑定；与create的区别是create在已有同名时报错 |
| 怎么绑定当前目录到某个分组？ | commands/group.md | libtv group use "分组名"：写入.libtv/project.json的groupNodeKey |
| 怎么解除分组绑定？ | commands/group.md | libtv group unuse：清除groupNodeKey，保留projectUuid |
| 怎么整组触发生成？ | commands/group.md | libtv group "分组名" --run：整组按顺序执行，进度约每3分钟一条 |
| 父组下有同名分组怎么消歧义？ | commands/group.md | libtv group use "子组A" -g "父组" |
| 绑定分组后libtv node的行为有什么变化？ | commands/group.md | 列表/按名解析/更新/删改/连线等都只在该分组的子节点范围内进行；新建节点也默认挂到该分组下 |

## 五、节点管理（通用）

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么创建节点？ | commands/node.md | libtv node create <展示名> -t <类型> [--prompt 文本] [-s key=value] |
| 怎么查询节点？ | commands/node.md | libtv node <展示名或id>（无写参数时仅查询） |
| 怎么列出画布节点？ | commands/node.md | libtv node list [-g 分组] |
| 怎么删除节点？ | commands/node.md | libtv node delete <节点>，同时删除全部连线 |
| node create和默认子命令有什么区别？ | commands/node.md | create只新建（同名报错）；默认子命令已存在则更新、否则新建 |
| `-s/--set` 和 `-u/--update` 有什么区别？ | node-types/README.md | -s写data.params（生成器参数），-u写data顶层（节点属性） |
| `-s` 的拍平规则是什么？ | node-types/README.md | config.settings/advancedSettings字段可拍平写顶层，CLI自动归位 |
| `-u` 明确拒写哪些键？ | node-types/README.md | params/name/label/type/action/taskInfo/prevTaskInfo/generatorType/isStale |
| 怎么改节点展示名？ | node-types/README.md | 用--name，-u name=…会被拒绝 |
| 怎么触发生成？ | commands/node.md | libtv node <节点> --run |
| --prompt和-s prompt=…同时用会怎样？ | commands/node.md | --prompt后写入并覆盖-s prompt=… |
| 怎么连接节点（确保模式）？ | commands/node.md | --left <上游>：无则建边、已有则不变，不会删除未在列表中的已有边 |
| 怎么增量追加/移除入边？ | commands/node.md | --left-add <上游>追加 / --left-rm <上游>移除 |
| --left和--left-add能同时用吗？ | commands/node.md | 不能，同一次命令里只允许一种模式 |
| 怎么用管道串联上游？ | commands/node.md | 上游stdout的nodeKey通过stdin连到下游左侧，如：libtv node "上游" \| libtv node "下游" |
| prompt里怎么引用已连线的图片/视频？ | commands/node.md | {{Image 1}}/{{Image 2}}引用图片，{{Video 1}}/{{Video 2}}引用视频，编号代表连线中的第N个 |
| 节点坐标怎么设？ | commands/node.md | --x <n> --y <n>，有分组时为组内相对坐标 |
| Seedance 2.0合规校验是什么？ | commands/node.md | properties.portrait=true且autoCompliance.enable=true时，CLI会校验上游图片是否带assetId |

## 六、节点类型详解

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| LibTV画布支持哪些节点类型？ | node-types/README.md | text/image/video/audio/script/storyboard/video-clip |
| 哪些节点类型CLI不支持创建/更新/运行？ | node-types/README.md | custom/group等类型不支持libtv node操作 |
| 各类型`-u`常用可写的data顶层字段有哪些？ | node-types/README.md | text→content, image→rotateAngle/alt/url, video→url/poster, script/storyboard→rows/title/viewMode等 |
| libtv model search支持哪些type？ | node-types/README.md | 只接受text/image/video/audio/script/storyboard六个 |

### text节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| text节点有什么用途？ | node-types/text.md | 文本生成：剧情/旁白/结构化说明，也支持图→文/视频→文多模态 |
| text节点常用生成器参数有哪些？ | node-types/text.md | prompt/model/count/modeType/settings/advancedSettings |
| text节点的modeType有哪些？ | node-types/text.md | image2text/video2text等多模态槽位，用--set modeType=image2text |
| text节点`-u`能改什么属性？ | node-types/text.md | content(string[])，节点展示的文本条目 |
| 怎么把text节点连到image节点做提示词来源？ | node-types/text.md | 把text节点连到image左侧后触发--run |
| aurora-3-prime/qwen-3-vl-flash模型有settings/advancedSettings吗？ | node-types/text.md | config中无settings/advancedSettings数组，仅properties顶层能力 |

### image节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| image节点有什么用途？ | node-types/image.md | 文生图、图生图/参考图，同时承载展示产物和URL |
| image节点常用生成器参数有哪些？ | node-types/image.md | prompt/model/count/settings/advancedSettings |
| nebula-ultra模型的参数怎么写？ | node-types/image.md | quality(1K/2K/4K), ratio(auto/1:1/16:9等), searchable(联网开关) |
| image节点`-u`能改哪些属性？ | node-types/image.md | rotateAngle/alt/showGenerator/url/originalUrl/scriptRowHiddenUuid |
| 怎么做图生图/参考图？ | node-types/image.md | libtv upload建image资源节点，再用--left或管道连到本节点左侧 |
| 图片九宫格Slash快捷怎么用？ | node-types/image.md / commands/image.md | libtv image shortcut list抄scene/label，再libtv image shortcut <scene\|label> -n <源图节点> |
| Slash快捷的gridType决定什么？ | commands/image.md | 4/9/16/25走原地改图，其它走右侧新建节点 |
| Slash快捷源节点有什么要求？ | commands/image.md | 必须是image类型且具备参考图（入边或自身有http(s)图） |

### video节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| video节点有什么用途？ | node-types/video.md | 按modeType产出视频：文生/图生/首尾帧/多图参考/视频参考/音频驱动/全能参考 |
| video节点的modeType常见枚举有哪些？ | node-types/video.md | text2video/singleImage2video/frames2video/image2video/video2video/videoEdit2video/audio2video/mixed2video |
| Seedance 2.0(star-video2)模型的参数怎么写？ | node-types/video.md | ratio/resolution/duration/enableSound(在settings), search_enabled(在advancedSettings) |
| video节点`-u`能改哪些属性？ | node-types/video.md | url(string[])/poster(string)/scriptRowHiddenUuid(string) |
| 怎么做视频的参考图/参考视频/音频驱动？ | node-types/video.md | libtv upload建资源节点，--left或管道连到本节点左侧，类型与条数由modeType约束 |

### audio节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| audio节点有什么用途？ | node-types/audio.md | 音频/语音生成：配音、BGM、纯乐器 |
| audio节点常用生成器参数有哪些？ | node-types/audio.md | prompt/model/scene/count/settings/advancedSettings |
| vocal-v3模型的参数怎么写？ | node-types/audio.md | voice=…(或voice_id), stability=0/0.5/1, duration=60000(或music_length_ms) |
| vocal-music模型的duration怎么设？ | node-types/audio.md | duration→music_length_ms，毫秒枚举如30000/60000 |
| mureka-8模型怎么生成纯乐器BGM？ | node-types/audio.md | instrumental=1（originalField: force_instrumental） |
| audio节点`-u`能改什么属性？ | node-types/audio.md | 主要是url(string[])，其他由上传/任务链路写入 |

### script节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| script节点有什么用途？ | node-types/script.md | 承载剧情/结构化文本工作流，节点本体是分镜表(data.rows) |
| script节点常用生成器参数有哪些？ | node-types/script.md | prompt/model/count/scene/settings/advancedSettings |
| scriptText模型和scriptImage模型有什么区别？ | node-types/script.md | scriptText侧是剧情/结构化文本模型，scriptImage侧是图片模型 |
| script节点`-u`能改哪些属性？ | node-types/script.md | rows/title/viewMode/shotColumns/activeViewId/sourceType/scriptModel/linkedImageGroupId/imageGenConfig |
| 怎么从script节点生成分镜图组？ | node-types/script.md / commands/script.md | libtv script storyboard <脚本>，在右侧新建分镜图组、按行派生image子节点 |
| script storyboard要求脚本节点有什么前置条件？ | commands/script.md | 必须已有分镜行（data.rows），无行时报错"没有可分镜的行"，需先libtv node "<脚本>" --run |
| script storyboard怎么覆盖分镜图模型？ | commands/script.md | -s model=seedream-4 -s aspectRatio=16:9，浅合并到已有imageGenConfig |

### storyboard节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| storyboard节点和script节点有什么关系？ | node-types/storyboard.md | 共用一套生成器数据结构，data.type恒为script，React Flow type区分 |
| storyboard节点常用生成器参数？ | node-types/storyboard.md | 与script一致：prompt/model/count/scene/settings/advancedSettings |
| storyboard节点`-u`能改哪些属性？ | node-types/storyboard.md | 与script一致：rows/title/viewMode/shotColumns等 |

### video-clip节点

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| video-clip节点有什么用途？ | node-types/video-clip.md | 视频合成：把若干video/audio上游素材按时间线组合成一条视频 |
| video-clip节点和video节点有什么区别？ | node-types/video-clip.md | video-clip不走model+schema校验，核心编辑对象在data顶层，params做JSON patch浅合并 |
| video-clip节点`-u`能改哪些属性？ | node-types/video-clip.md | cropRange/clipTimelineData/saveToNodeOnComplete/url/poster |
| video-clip能用libtv model search查模型吗？ | node-types/video-clip.md | 不能，video-clip不在可选--type枚举内 |
| video-clip的上游素材怎么准备？ | node-types/video-clip.md | libtv upload或libtv node create -t video/audio建资源节点，连到左侧，id写进clipTimelineData |
| video-clip的`-s/--set`能用吗？ | node-types/video-clip.md | 不做schema校验，具体可填键以网页合成面板为准，新建默认params为{} |

## 七、素材上传

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么上传素材到画布？ | commands/upload.md | libtv upload <显示名> -f <文件路径> [-t image/video/audio] [-g 分组] |
| 上传时文件类型怎么指定？ | commands/upload.md | -t image/video/audio；不写则按文件后缀猜测 |
| 上传后怎么连到下游节点？ | commands/upload.md | 管道串联：libtv upload "参考图" -f ./a.png \| libtv node "剧情" |
| 上传的节点坐标怎么设？ | commands/upload.md | --x/--y，有分组时为组内相对坐标 |

## 八、模型管理

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 怎么搜索可用模型？ | commands/model.md | libtv model search [关键词] [--type 节点类型] |
| 怎么列出某类型下所有模型？ | commands/model.md | libtv model search --type image（无关键字即列出全部） |
| 怎么查看模型完整schema？ | commands/model.md | libtv model <modelKey>，输出完整tool_spec schema |
| model search的匹配规则是什么？ | commands/model.md | modelKey全等→modelName不区分大小写子串包含→仅--type时返回全部 |
| model默认子命令匹配不到会怎样？ | commands/model.md | 全等匹配到多个不同modelKey时返回409错误，需改用唯一modelKey |
| script/storyboard的model search有什么特殊？ | commands/model.md | --type script/storyboard会同时扫scriptText与scriptImage两类模态 |

## 九、模型Schema详解

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 模型schema的properties里各子字段是什么意思？ | model-schema/schema.md | §1.1 常见参数项子字段（displayName/default/enum/component/originalField等） |
| properties中的key与config是什么关系？哪些参数会出现在设置面板？ | model-schema/schema.md | §1.2 被config.settings或config.advancedSettings列出的key才进设置区 |
| prompt、count、modeType等顶层key各自代表什么？ | model-schema/schema.md | §1.3 常见顶层key（prompt/count/modeType/magic/styles等） |
| properties内部嵌套的rules和顶层rules有什么区别？ | model-schema/schema.md | §1.4 嵌套rules：properties内部的rules由该property/业务模块自行解释，不是顶层schema.rules |
| modeType.items的结构是什么？min和max分别控制什么？ | model-schema/schema.md | §2.1 items结构：key=逻辑输入模态，value=[minCount,maxCount]二元组 |
| 视频模型有哪些输入模态（modeType items key）？ | model-schema/schema.md | §2.2 text2video/singleImage2video/frames2video/image2video/video2video/videoEdit2video/audio2video/mixed2video |
| 图片模型的modeType items有哪些？ | model-schema/schema.md | §2.3 image2image，无参考图时常等效text2image |
| 文本模型的modeType items有哪些？ | model-schema/schema.md | §2.4 image2text/video2text |
| 音频模型有modeType.items吗？ | model-schema/schema.md | §2.5 很多音频模型没有modeType.items，入边/媒体条数由rules与画布连接规则约束 |
| config的settings和advancedSettings分别控制什么？ | model-schema/schema.md | §3 settings=基础设置区key列表，advancedSettings=高级设置区key列表 |
| config.settings可以是按modeType切换的吗？ | model-schema/schema.md | §3 settings可以是string[]或Record<modeType,string[]>，视频模型常见按modeType切换 |
| config.generateTypes是干什么的？ | model-schema/schema.md | §3 创建生成任务时与taskType/checkpoint等相关的数值映射，不用于画布连线条数判断 |
| 顶层rules的作用是什么？怎么判断是否允许生成？ | model-schema/schema.md | §4 对象数组，判断当前是否允许发起生成（如按钮是否可点） |
| 单条rules的require/mode/forModeTypes/message各是什么意思？ | model-schema/schema.md | §4.1 require=需要的输入类型，mode=all/any，forModeTypes=仅特定模态下生效，message=不满足时的提示 |
| 多条rules之间是什么逻辑关系？ | model-schema/schema.md | §4.2 规则与规则之间逻辑AND，单条内部由mode决定AND(all)或OR(any) |
| rules中require的各类型分别何时满足？ | model-schema/schema.md | §4.3 prompt=有非空提示词，image=有参考图，video/audio=对应列表非空，media=图/视频/音频任一存在 |
| schema.rules不存在、空数组、非空分别是什么行为？ | model-schema/schema.md | §4.4 不存在=套用内置默认规则，空数组=显式无约束，非空=只使用数组内规则 |
| modeType.items和顶层rules的分工是什么？ | model-schema/schema.md | §5 modeType.items管控数量与能力，rules管控是否允许生成，二者可同时存在 |

## 十、管道与工作流

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 管道（NDJSON）串联的核心约定是什么？ | examples/pipes/README.md | 上游stdout吐NDJSON，下游读stdin取nodeKey/newNodeKey，用&&钉死顺序 |
| stdout和stderr分别输出什么？ | examples/pipes/README.md | stdout=业务结果JSON/NDJSON；stderr=进度/上传百分比/生成轮询，前缀[run]/[upload]等 |
| 怎么抑制某支流的NDJSON不流到外层管道？ | examples/pipes/README.md | create尾部加>/dev/null |
| 怎么在管道后段再次引用早先建好的节点？ | examples/pipes/README.md | libtv node "<名字>"（不传写参数）只查询并吐一行NDJSON |
| -p/-g与stdin的关系是什么？ | examples/pipes/README.md | stdin的nodeKey用作上游节点引用，不会覆盖-p/-g |
| 怎么一条命令建节点+连上游+触发生成？ | examples/workflow/all-in-one.md | libtv node create -t text --name 剧情 --prompt "…" --set model=… --left 参考图 --run |
| 怎么只连线不改参？ | examples/workflow/connect-only.md | --left确保模式 / --left-add增量追加 / --left-rm增量移除 |
| 怎么修改已有节点的生成参数？ | examples/workflow/update-params.md | -s改生成参数（data.params），-u改节点属性（data顶层），两者可混合 |
| 怎么建分组→绑定子节点→整组执行？ | examples/workflow/group-batch-run.md | libtv group create → libtv group use -r → libtv group <组> --node … --run |
| 怎么上传资源→建文本节点→连边→触发生成？ | examples/workflow/create-and-run.md | libtv upload → libtv node create → libtv node --left → libtv node --run |

## 十一、常见错误与排查

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| 试图用-u写data.params被拒绝 | examples/workflow/common-errors.md | ❌ -u params.prompt="走起"；✅ 用--set prompt="走起" |
| 试图用-u改key被拒绝 | examples/workflow/common-errors.md | ❌ -u key=new-key；key禁止改，需删除重建 |
| 同一命令同时写--left与--left-add被拒绝 | examples/workflow/common-errors.md | ❌ --left A --left-add B（模式冲突）；✅ --left A --left B 或 --left-add B |
| --set写到不属于当前节点类型schema的键被拒绝 | examples/workflow/common-errors.md | ❌ text节点--set ratio=16:9；查该类型接受哪些键：libtv model search --type text |
| 未登录或凭据过期 | examples/workflow/common-errors.md | ❌ 401/AUTH_*；✅ libtv login web --open |
| 未绑定项目又没给-p | examples/workflow/common-errors.md | ❌ PROJECT_NOT_BOUND；✅ libtv project use <UUID> 或临时-p <UUID> |
| 登录失败怎么排查？ | 飞书文档2_LibTV画布操作指南.md | 检查网络连接→确认API密钥正确→查看登录日志 |
| 节点创建失败怎么排查？ | 飞书文档2_LibTV画布操作指南.md | 确认节点名称唯一→检查文件大小限制→确认文件格式支持 |
| 工作流运行失败怎么排查？ | 飞书文档2_LibTV画布操作指南.md | 检查节点连接→查看工作流日志→确认依赖节点已创建 |
| 怎么查看系统/错误日志？ | 飞书文档2_LibTV画布操作指南.md | libtv logs system / libtv logs user / libtv logs error |
| 并行&多进程写同一条管道会怎样？ | commands/group.md | 单行JSON可能被交错或截断；重要流水线请&&顺序执行 |
| script storyboard报"没有可分镜的行" | commands/script.md | 脚本未run、无分镜行；先libtv node "<脚本>" --run |
| Slash快捷源节点不是image类型 | commands/image.md | 报错提示"-n必须解析到画布上的image类型节点" |
| Slash快捷源节点没有参考图 | commands/image.md | 报错提示需"参考图"（无入边且自身无http(s)图） |
| Slash快捷label重名 | commands/image.md | 改用scene，如"多机位九宫格"的scene（见libtv image shortcut list的items[].scene） |

## 十二、画布全流程与诊断

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| LibTV画布全流程创作分哪几步？ | [方法]LibTV画布工具.md | 8阶段：剧本→剧本细化→分镜→视觉资产→Prompt→画布→生成→质检修复 |
| 画布结构怎么划分？ | [方法]LibTV画布工具.md | 输入区(需求/素材) / 规划区(脚本/分镜/设定) / 生产区(图片/视频/重跑/成片) |
| 已有画布怎么诊断？ | [方法]LibTV画布工具.md | 列分组节点→找空/失败/无URL节点→检查视频节点上游→判断失败原因→最小补救方案 |
| 生成视频要等多久？ | [方法]LibTV画布工具.md | 1分钟视频15-30分钟；高峰期可能1小时；建议视频3分钟内；30分钟后验收 |
| 推荐什么Agent模型？ | 飞书文档2_LibTV_skill使用指南.md | GPT5.4、Claude 4.6、Gemini3.1、GLM5、Kimi2.5；不支持多模态理解的模型无法使用 |
| 工作流没放在画布上怎么办？ | 飞书文档2_LibTV_skill使用指南.md | 询问Agent"请确认是否把整个生成工作流创建在了画布上"；如果没有会重试 |
| Skill最新版本更新了什么？ | 飞书文档2_LibTV_skill使用指南.md | 2026.4.2：支持seedance2.0+仿真人人像、修复画布放置问题、优化视频编辑和图生视频一致性 |
| 默认视频模型是什么？ | [方法]LibTV画布工具.md | seedance 2.0（也支持kling O3/3.0） |
| 有参考视频时积分消耗更多吗？ | [方法]LibTV画布工具.md | 🔴🔴 有参考视频时消耗积分更多 |
| 积分消耗怎么算？ | 飞书文档1_LibTV_CLI使用指南.md | 按画布内各模型积分规则；CLI本身不消耗，但触发生成/分析节点消耗积分 |
| 失败会扣算力吗？ | 飞书文档1_LibTV_CLI使用指南.md | 以LibTV当前产品规则为准，失败/审核拦截可能有返还机制但非固定承诺 |
| 生成任务很慢怎么办？ | 飞书文档1_LibTV_CLI使用指南.md | 查节点状态而非重复提交；后台等待；30分钟后验收 |
| 我需要学命令行吗？ | 飞书文档1_LibTV_CLI使用指南.md | 不用，让Agent代劳，你只负责看结果和提修改意见 |
| 为什么一定要把过程放到画布？ | 飞书文档1_LibTV_CLI使用指南.md | 画布是"工作记忆"，节点/分组/项目关系清晰，方便后续调整和团队协作 |

## 十三、文档导航

| 问题/场景 | 答案文件 | 关键段落/关键词 |
|-----------|---------|----------------|
| LibTV CLI命令怎么分类查找？ | [索引]LibTV_CLI命令.md | 账号管理/项目管理/分组管理/节点管理/素材生图分镜模型 六大类 |
| 查找具体命令用法用什么工具？ | [索引]LibTV_CLI命令.md | 用命令参考索引；画布全流程操作用LibTV画布工具调用方法 |
| 怎么快速找到某类文档？ | [索引]LibTV文档地图.md | 文档地图按分类索引：安装/认证/项目管理/分组管理/节点管理/素材上传/生图/分镜/模型/节点类型/管道/工作流案例 |
| 文档与CLI --help不一致以谁为准？ | SKILL.md | 以libtv --help与libtv <子命令> --help为准；不一致时以CLI实际输出为准并修订文档 |
| examples目录有哪些案例分组？ | examples/README.md | workflow/(工作流串联), node-types/(按节点类型), auth/(账号登录), pipes/(管道嵌套) |
| 执行案例前需要满足哪些通用前置条件？ | examples/README.md | 已登录、已project use绑定项目、可选group use绑定分组 |
| 🔴🔴🔴 核心原则是什么？ | SKILL.md / [索引]LibTV文档地图.md | 凡是和LibTV画布/项目/节点/模型/素材相关的操作，一律通过libtv CLI完成，不要自己捏造HTTP请求或绕到网页端步骤 |
