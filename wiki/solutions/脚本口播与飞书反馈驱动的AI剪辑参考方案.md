---
type: solution
title: 脚本口播与飞书反馈驱动的AI剪辑参考方案
tags: ["AI剪辑", "全自动成片工作流", "脚本口播", "飞书反馈", "协作审片"]
sources: ["sources/2026-11-18-脚本口播到AI剪辑及飞书协作审片教程.md"]
status: draft
case_origin: 外部
---

# 脚本口播与飞书反馈驱动的AI剪辑参考方案

> 作者大师的双输入制作实例：脚本与口播进入AI制作，先打磨开头，再用共享文档增量审片，困难的表达交人工工程处理。

## 一、这是什么方案

### 业务场景与痛点

外·作者公开团队从脚本、口播到成片的制作流程。本条只有口播由本人录制，其余称交AI；开篇3天上线对人工至少一周、上期30万人观看，均为口述背景。另称配套材料可供两小时练习，没有实际文档或同任务运行记录，不能据此计算普适速度提升。[AI全自动成片工作流完整转写稿，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:9>) [AI全自动成片工作流完整转写稿，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:9>) [AI全自动成片工作流完整转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:15>)

### 核心角色与职责

| 角色 | 当前实例的动作 |
|---|---|
| 创作者 | 准备脚本和口播、提供画面说明与调色参考、确认开头、整理审片意见、必要时人工编辑 |
| cloud（ASR称呼） | 读取文档资源、设计分镜、处理调色与声音、制作并按更新意见修改 |
| 同事 | 在共享飞书文档共同提出修改意见，不要求每人安装同一客户端 |
| 分镜Skill与音乐/音效资源 | 为制作提供风格或声音输入；正式仓库、音乐站及项目身份未核 |

外·这是作者口述分工，未取得执行配置；不能把“cloud”直接当本项目已接入的产品接口。[AI全自动成片工作流完整转写稿，第 11 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:11>) [AI全自动成片工作流完整转写稿，第 35 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:35>)

## 二、方案怎么运转

### 业务流程与状态

| 输入/当前阶段 | 动作 | 实际产物或继续条件 |
|---|---|---|
| 双列脚本、口播视频 | 文档左列口播词、右列画面要求；交AI读取 | 脚本与对应素材，未写画面说明时由AI自行理解分镜 |
| 口播原片、已调色图片 | 按 [[参考帧约束口播视频调色]] 调整全片 | 调色结果；原文未给算法和逐镜头匹配阈值 |
| 脚本、[[大师AnimationStyle（视频提及Skill）]]、声音输入 | 设计分镜、处理BGM时长与音效 | 开头试作和后续剪辑内容 |
| 前30秒样片 | 先调视觉细节、叙事趣味、动画表现 | 创作者认为细节合适后才延展全片，见 [[先验开头样片再延展全片的AI视频制作方法]] |
| 初版视频、时间/问题/截图表 | 提交局部或全局意见，AI每10分钟查更新 | 持续修改；同事可同步提意见，见 [[以时间截图反馈和文档增量检查组织AI审片的方法]] |
| 难理解的幽默/梗 | 要求导出可编辑工程 | 分段视频、字幕、配音分别整理后人工修改 |

外·上表是口述动作关系，不是已取得的软件状态机。作者称2至3轮后可高度可用，没有统一通过条件；渲染可能数小时，不保证10分钟就完成一轮。[AI全自动成片工作流完整转写稿，第 11 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:11>) [AI全自动成片工作流完整转写稿，第 11 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:11>) [AI全自动成片工作流完整转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:29>) [AI全自动成片工作流完整转写稿，第 33 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:33>) [AI全自动成片工作流完整转写稿，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:37>) [AI全自动成片工作流完整转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:43>)

### 关键动作与功能点

| 创作者动作 | 对应AI/工具能力 | 条件与缺口 |
|---|---|---|
| 给画面要求和参考 | 依据脚本设计分镜、按图片调色 | 不写要求时AI自行判断，不等于已经符合个人审美 |
| 给音乐或授权浏览器找音乐 | 按主题找BGM、处理成与影片同长 | 需已登录站点；作者称无拼接感，未核实际音频 |
| 用表格标出问题 | 按位置、截图和意见修改 | 普遍问题打全局标签；未给任务去重/回执实现 |
| 持续审片与共享意见 | 周期读取飞书更新 | 10分钟是本例指令，不是后台自动能力已验证 |
| 改用数字人或不露脸路线 | 数字人、全动画及本人声音配音 | 是可选分支，不要求三种方式全做 |
| 无法靠意见修正幽默时接管 | 导出剪映语境的工程与分离素材 | ASR“简映”，项目格式与导入兼容性未说明 |

外·BGM可直接给附件；作者也称先在浏览器登录音乐会员网站，再让AI按主题下载。示例中的趣多多、open voice、facebookI等均未核，不在本页编造下载器或接口。[AI全自动成片工作流完整转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:21>) [AI全自动成片工作流完整转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:21>) [AI全自动成片工作流完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:25>) [AI全自动成片工作流完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:25>)

### 数据对象与字段

外·明确对象为双列脚本、口播视频、已调色图片、BGM/音效、开头样片、初版成片、审片表、分段视频/字幕/配音和可编辑工程。审片表给出“时间、问题、截图”和全局问题标签；脚本给出口播词/画面要求两列。未给JSON schema、文件命名规则、版本关联、数据库基数或完成状态字段。[AI全自动成片工作流完整转写稿，第 11 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:11>) [AI全自动成片工作流完整转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:31>) [AI全自动成片工作流完整转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:31>) [AI全自动成片工作流完整转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:43>)

## 三、边界与保障

### 异常与逆向流程

外·原片直接交AI美颜调色不好时，用已调色图片约束；模型生成音乐不合适时改用外部音乐输入；初版细节问题进入反馈收尾；梗与幽默反复提意见仍难理解时导出工程人工改。气口问题称有优化提示词，但当前未取得提示本体，不能从效果宣称反造配置。[AI全自动成片工作流完整转写稿，第 17 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:17>) [AI全自动成片工作流完整转写稿，第 17 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:17>) [AI全自动成片工作流完整转写稿，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:19>) [AI全自动成片工作流完整转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:43>) [AI全自动成片工作流完整转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:43>)

提炼（INFERRED）：每次修订应能对应具体版本和问题范围，修后回看实际片段；视频没有说明自动任务锁、失败重试、并发合并或逐意见完成回执。

### 系统协作与边界

外·共享文档是团队反馈入口，AI浏览器访问已登录音乐站是取音乐的另一输入路径，制作结果最后可交编辑器。文档读取方式、账号权限、音乐站地址、工程兼容性和发布接口均未给。作者的“审片工作台”称后续可能整理开放，不能作为本次可使用服务。[AI全自动成片工作流完整转写稿，第 35 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:35>) [AI全自动成片工作流完整转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:21>)

此例不同于 [[口播视频SRT与设计文件到预览审片的产线方案]]：后者讲已有SRT/design、多岗位交接与预览，本例讲录制口播、调色参考和共享反馈轮转；不将两位作者的实现拼成同一个系统。

### AI 能力与评估

外·AI承担调色、分镜、音乐处理和修改；人提供素材、开头验收、审片与表达判断。数字人分支的照片按 [[数字人首帧照片的姿态手部与牙齿核对方法]] 检查；不露脸分支是Skill画面加本人声纹配音，声纹场景避免过多语气提示词。数字模型名C大3.5、真版3.8flash、cos white3等未核，不给正式产品能力结论。[AI全自动成片工作流完整转写稿，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:37>) [AI全自动成片工作流完整转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:39>) [AI全自动成片工作流完整转写稿，第 41 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:41>)

作者推荐标题所称opus5.5的med，认为再提高强度不改善；ASR有多个模型拼写，缺配置、输入和评分，不能当通用模型选型建议。哪些继续给AI、哪些人工接管见 [[人工选题审稿与AI制片执行的职责边界]]。[AI全自动成片工作流完整转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:27>)

### 指标与验证

外·时间口径包括作者3天上线、对照人工至少一周、练习可在两小时出可看版本；审片称2至3轮，渲染可能数小时。小号“好开头数据差很多”无指标、样本及控制条件；不露脸全流程例称最高1600赞，没有曝光分母或运行证据，既不证明因果，也不保证本例无人参与。[AI全自动成片工作流完整转写稿，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:9>) [AI全自动成片工作流完整转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:15>) [AI全自动成片工作流完整转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:29>) [AI全自动成片工作流完整转写稿，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:37>) [AI全自动成片工作流完整转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:39>)

## 四、怎么落地、还缺什么

### 版本拆分与取舍

外·当前教程明确先做前30秒、再全片、再反馈收尾。真人录制、数字人、纯动画配音是按拍摄与露出条件选择的分支；全自动发布仅作者另一示例的口述，本页没有发布回执或授权契约。最终仍承认较多人力投入。[AI全自动成片工作流完整转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:27>) [AI全自动成片工作流完整转写稿，第 11 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:11>) [AI全自动成片工作流完整转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:39>) [AI全自动成片工作流完整转写稿，第 45 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7708680539380813075-d4c0e639df77.md:45>)

### 待确认清单

- 配套飞书文档、原脚本、口播素材和气口优化提示词的实际地址及版本是什么？
- [[大师AnimationStyle（视频提及Skill）]] 的正式仓库、安装方式、八种风格名称与适用输入是什么？
- 标题opus5.5对应什么正式模型，med及强度参数怎样设置和评测？
- 共享意见如何关联视频版本、记录已经处理的反馈，并避免多人或多轮覆盖？
- BGM与音效具体来自哪些项目，如何核对实际配乐时长、衔接和场景匹配？
- 导出“简映”工程的格式、分段素材定位和编辑器导入结果是什么？
- 数字人首帧与本人声纹的建议适用于哪些实际模型和素材？

### 相关

- [[2026-11-18-脚本口播到AI剪辑及飞书协作审片教程]]：完整原话、数值和不确定专名。
- [[参考帧约束口播视频调色]]：调色参考机制。
- [[先验开头样片再延展全片的AI视频制作方法]]、[[以时间截图反馈和文档增量检查组织AI审片的方法]]、[[数字人首帧照片的姿态手部与牙齿核对方法]]：开头验收、协作审片与首帧筛选。
- [[人工选题审稿与AI制片执行的职责边界]]：人机职责与人工接管。
