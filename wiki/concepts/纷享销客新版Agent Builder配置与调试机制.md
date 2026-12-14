---
type: concept
title: 纷享销客新版Agent Builder配置与调试机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【25年10月】AI产品更新说明.md, sources/纷享销客-Agent-Studio常见问题-20260810.md, sources/纷享销客-Agent-Studio快速上手-20260811.md, sources/纷享销客-Agent-Studio管理员配置指南-20260811.md]
tags: [纷享销客, Agent Builder, Agent Studio, Agent开发, Topic, Action, Prompt, COT日志, 业务变量, Skill, 知识库, Agent发布]
---
# 纷享销客新版Agent Builder配置与调试机制
> 新版Agent Builder把模板创建、Agent配置、调试日志和业务变量放在统一开发界面。

## 是什么

新版Builder是AI平台管理中的Agent开发和调试入口，支持从模板创建并在一体化界面完成配置与调试。[25年10月AI产品更新说明原文，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:305>) [25年10月AI产品更新说明原文，第 313 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:313>)

## 有什么用

开发人员可在同一处配置Topic、Action、Prompt、欢迎语推荐问题和自定义业务变量，并查看每次对话的COT日志，减少在开发与调试之间切换。[25年10月AI产品更新说明原文，第 306 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:306>) [25年10月AI产品更新说明原文，第 316 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:316>)

## 怎么运作

1. 选择模板或空白创建Agent。2. 配置Topic、Action和Prompt。3. 在Builder中调试并流式查看COT log。4. 配置自定义业务变量以持久化对话上下文或执行中间值。5. 可在欢迎语中配置多个推荐问题。[25年10月AI产品更新说明原文，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:305>) [25年10月AI产品更新说明原文，第 308 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:308>) [25年10月AI产品更新说明原文，第 314 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:314>) [25年10月AI产品更新说明原文，第 317 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:317>) [25年10月AI产品更新说明原文，第 318 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:318>)

### 2026-08-11管理员指南中的设计器字段与版本

管理员指南将设计器入口列为管理后台 → AI平台管理 → Agent Studio → Agent，并将页面分为基本信息、模型信息和欢迎语区域。名称、API Name、Agent设定、类型和适用范围等字段由原文分别定义；模型区域提供模型厂商和具体模型选择，欢迎语区含标题、正文及快捷问题。该指南还把Agent设定拆为身份、能力、职责边界、工具偏好和安全规则。页面没有说明每个字段的租户权限或模型质量保证。[Agent Studio管理员配置指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:11>) [Agent Studio管理员配置指南原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:58>) [Agent Studio管理员配置指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:70>) [Agent Studio管理员配置指南原文，第 71 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:71>) [Agent Studio管理员配置指南原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:72>) [Agent Studio管理员配置指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:74>) [Agent Studio管理员配置指南原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:75>) [Agent Studio管理员配置指南原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:82>) [Agent Studio管理员配置指南原文，第 83 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:83>) [Agent Studio管理员配置指南原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:89>) [Agent Studio管理员配置指南原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:91>) [Agent Studio管理员配置指南原文，第 97 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:97>) [Agent Studio管理员配置指南原文，第 101 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:101>) [Agent Studio管理员配置指南原文，第 105 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:105>)

页面的使用中版本代表用户端正在生效的版本；管理员可把非使用中版本切换生效、复制当前版本作为新版本进行调试，或删除非使用中版本。调试区输入问题后显示当前草稿回复、Loop过程思考内容和工具链调用信息，也支持Mock上下文测试。帮助页未给出审批、灰度、回滚和测试通过判据。[Agent Studio管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:22>) [Agent Studio管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:23>) [Agent Studio管理员配置指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:24>) [Agent Studio管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:25>) [Agent Studio管理员配置指南原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:46>) [Agent Studio管理员配置指南原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:47>) [Agent Studio管理员配置指南原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:48>)

该指南侧边栏另列技能、知识库、上下文和事件日志菜单。知识库可绑定企业空间或上传产品手册、话术、PDF合同与FAQ；变量与日志的机制细节分别见[[纷享销客Agent上下文变量来源与KV注入机制]]和[[纷享销客Agent运行事件日志的开启与查看机制]]。[Agent Studio管理员配置指南原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:34>) [Agent Studio管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:35>) [Agent Studio管理员配置指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:36>) [Agent Studio管理员配置指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:37>) [Agent Studio管理员配置指南原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:38>) [Agent Studio管理员配置指南原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:263>) [Agent Studio管理员配置指南原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:264>)


## 怎么用

从“AI平台管理-Agent”进入，新建或编辑Agent进入Builder；先选模板/空白方案，再配置业务节点、变量及欢迎语，并通过调试界面检查对话过程是否符合预期。[25年10月AI产品更新说明原文，第 340 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:340>) [25年10月AI产品更新说明原文，第 342 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:342>)

### Agent Studio FAQ中的调试预览（页面标注日期2026-08-10）

另一份标注日期为2026-08-10的Agent Studio常见问题把调试预览区描述为设计器右侧入口：输入问题后，可看到当前草稿版本Agent回复、Agent Loop过程中的思考内容和工具链调用信息；也支持Mock上下文内容进行会话测试。该来源没有说明Mock数据格式、生产环境等价性或调试过程内容对终端用户的可见性，因此这里仅作为该FAQ的界面行为描述，不替代其他版本的配置机制。[Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>)



### Agent Studio用户操作指南中的调试与版本切换（页面标注日期2026-08-11）

该指南把调试预览描述为对当前草稿版本输入问题、查看Agent回复、Loop过程思考内容和工具链调用信息；顶栏切换版本后调试区立即使用所选版本，也支持Mock上下文会话测试。Mock格式、测试与生产一致性以及Loop内容对最终用户是否可见均未说明。[Agent Studio用户操作指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:13>) [Agent Studio用户操作指南原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:14>) [Agent Studio用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:15>)

该指南还把“使用中版本”定义为用户端正在生效的版本，非使用中版本可以切换生效、复制为新版本用于调试或删除。该来源只描述功能动作，不说明审批、灰度、回滚或保留策略。[Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) [Agent Studio用户操作指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:25>) [Agent Studio用户操作指南原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:26>) [Agent Studio用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:27>)

![Agent Studio事件日志列表和调试预览](../assets/fxiaoke-help/953e-image-01.png)

截图可见左侧选中事件日志导航，中间有Session ID、Trace ID、会话起止时间和Token消耗表格，右侧并排显示对话调试预览和工具使用过程。画面中的示例记录值只用于界面定位，不代表普遍的记录数量、耗时或Token上限。[Agent Studio用户操作指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:17>)

### Agent Studio快速上手页面的分栏定位（页面标注日期2026-08-11）

这份帮助页把Agent Studio的进入前提限定为企业管理员已在AI平台管理开启权限，使用者具备管理员或配置人员角色；进入路径为管理后台→AI平台管理→Agent Studio→Agent。它没有给出两种角色的权限差异，也不表示当前租户已完成开通。[Agent Studio快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:9>) [Agent Studio快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:10>) [Agent Studio快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:14>)

页面描述的最简配置次序是：填写名称、API Name、系统提示词和模型厂商/版本；从企业技能库选择Skill；绑定企业知识库或上传本地文件；在右侧调试区验证回复与工具调用；再点击“使用此版本”将其发布为使用中版本并对用户生效。此处保留帮助页所述路径，不补充未给出的验收标准或回滚动作。[Agent Studio快速上手原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:22>) [Agent Studio快速上手原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:23>) [Agent Studio快速上手原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:24>) [Agent Studio快速上手原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:25>) [Agent Studio快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:26>)

![Agent Studio设计器的分栏与预览区域](../assets/fxiaoke-help/6f28-image-01.png)

截图展示左侧模块导航、中间基本信息字段、右侧对话调试预览及顶栏版本/发布/复制新建等操作，帮助定位配置和验证入口。截图标题为ShareAgent，且显示Version 1和已启用；这些均为截图观察，不据此解释产品命名关系或当前租户状态。正文称设计器采用三栏加顶栏布局，字段与按钮明细则以截图可见内容为准。[Agent Studio快速上手原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:16>) [Agent Studio快速上手原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:18>) [Agent Studio快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:30>) [Agent Studio快速上手原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:31>) [Agent Studio快速上手原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:32>)

## 适用场景

适用于需要开发、修改或验证纷享销客Agent配置，且需要查看对话过程或保存业务中间值的场景。[25年10月AI产品更新说明原文，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:305>) [25年10月AI产品更新说明原文，第 309 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:309>)

## 容易混的点

业务变量是Agent配置中持久化上下文/中间值的功能，文章未说明底层数据库或所有Agent间共享；COT log是调试查看能力，不据此推断模型内部思维链对终端用户开放。[25年10月AI产品更新说明原文，第 308 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:308>) [25年10月AI产品更新说明原文，第 316 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:316>)

## 失效边界

页面标注为全网并说明体验变更，但没有提供模型、部署、变量作用域/过期、调试日志留存及权限规则。[25年10月AI产品更新说明原文，第 298 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:298>) [25年10月AI产品更新说明原文，第 317 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:317>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-【25年10月】AI产品更新说明]]：本页机制所用的操作条件、能力范围及边界见对应帮助原文行链接；所有界面图均为该页面标注日期2025-10-27的截图。 | 模板创建、一体化调试、COT日志、持久化业务变量与欢迎语推荐问题。 | EXTRACTED；仅记录页面标注日期为2025-10-27的帮助页说明，未独立验证后续版本或租户状态。 |
| [[纷享销客-Agent-Studio常见问题-20260810]]；[Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) | 右侧调试预览区能观察当前草稿回复、Loop过程和工具调用，并支持Mock上下文会话测试。 | EXTRACTED；限2026-08-10帮助页描述，不外推Mock数据格式或生产环境行为。 |
| [[纷享销客-Agent-Studio快速上手-20260811]] | 2026-08-11帮助页说明进入权限与导航、从基本信息到Skill/知识库/调试预览再到发布为使用中版本的流程；截图补充设计器分栏位置。界面标题和状态字段仅属截图观察，不代表当前租户状态。 | [Agent Studio快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:9>) [Agent Studio快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:10>) [Agent Studio快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:14>) [Agent Studio快速上手原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:22>) [Agent Studio快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:26>) [Agent Studio快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:30>) [Agent Studio快速上手原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:32>) |

| [[纷享销客-Agent-Studio用户操作指南-20260811]]；[Agent Studio用户操作指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:13>)；[Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) | 页面标注日期为2026-08-11，补充预览区随顶栏版本切换、Mock上下文、多版本用户生效状态及非使用中版本的复制/删除边界；未提供回滚或审批规则。 | EXTRACTED；仅为该帮助页说明，不表示当前租户状态。 |

## 图片与界面说明

![Agent模板选择页](../assets/fxiaoke-help/dbd2-image-25.png)

模板卡片与新建入口可见；对应模板启动与空白创建两类起点。

![Agent基础配置步骤](../assets/fxiaoke-help/dbd2-image-26.png)

模型、欢迎语和推荐问题字段可见；用于确认多步基础信息配置。

![Builder调试过程](../assets/fxiaoke-help/dbd2-image-27.png)

画面展示工作流节点和调试区中的过程日志；用于观察一体化调试入口，不推断未展示的内部推理机制。

![自定义业务变量列表](../assets/fxiaoke-help/dbd2-image-28.png)

变量名/值配置区可见；说明业务变量可在Builder中维护。

![Agent Studio设计器分栏和顶栏](../assets/fxiaoke-help/af31/image-01.png)

画面展示侧栏、中间配置区域、右侧调试预览以及顶部版本/发布/复制等控件，支持定位设计器界面分区。[Agent Studio管理员配置指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:15>)

![顶栏版本下拉列表](../assets/fxiaoke-help/af31/image-02.png)

版本下拉可见多个版本项及状态，说明版本选择器所在位置；不表示当前租户版本数或实际启用状态。[Agent Studio管理员配置指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:28>)

![设计器侧栏菜单](../assets/fxiaoke-help/af31/image-03.png)

菜单列出基本信息、技能、知识库、上下文和事件日志等配置入口，帮助定位各类配置分区。[Agent Studio管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:40>)

![草稿对话与工具调用预览](../assets/fxiaoke-help/af31/image-04.png)

右侧可见对话测试区与调用过程信息，用于观察当前草稿交互；截图中的示例内容不代表运行性能。[Agent Studio管理员配置指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:50>)

![Agent基本信息表单](../assets/fxiaoke-help/af31/image-05.png)

表单显示Agent身份、描述、模型或欢迎语配置区域，支持定位基本信息设置；遮挡内容不补猜。[Agent Studio管理员配置指南原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:62>)

![系统提示词编辑界面](../assets/fxiaoke-help/af31/image-06.png)

截图展示系统提示词编辑器及角色、职责、安全等说明区，帮助定位Agent行为设定入口。[Agent Studio管理员配置指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:107>)

![企业知识库绑定入口](../assets/fxiaoke-help/af31/image-19.png)

截图显示企业知识空间卡片和已关联空间示例，作用是说明知识库空间选择界面；不代表当前租户已绑定该示例空间。[Agent Studio管理员配置指南原文，第 266 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:266>)


## 相关
- [[纷享销客-Agent-Studio用户操作指南-20260811]]：回查本页新增的预览版本切换和多版本状态证据。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段与ShareAgent发现调用的独立机制。

- [[纷享销客-Agent-Studio常见问题-20260810]]：查看标注日期为2026-08-10的调试预览和Mock上下文描述。
- [[纷享销客Agent Studio]]：查看Agent管理后台实体及本FAQ所述的日期限定功能。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：按快速上手帮助页的角色前提、配置顺序和发布动作操作。
- [[纷享销客Agent运行事件日志的开启与查看机制]]：区分调试预览与历史事件日志。
- [[纷享销客Agent新版本复制、调试与生效方法]]：查看新版本复制、调试和生效步骤。
- [[纷享销客]]：通过品牌实体回查纷享销客Agent帮助资料。
- [[纷享销客分析Agent]]
- [[纷享销客ShareAgent]]
- [[纷享销客线索获取Agent]]
- [[纷享销客智能下单Agent]]
- [[纷享销客-【25年10月】AI产品更新说明]]
- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：回查设计器字段、版本和调试区的管理员帮助页说明。
- [[纷享销客Agent Studio企业Skill创建、挂载与版本管理机制]]：深入了解Skill节点的创建、挂载、启停和版本关系。
- [[纷享销客Agent Studio企业Skill创建、导入与版本更新方法]]：继续查看Skill资源的实际创建、导入和版本更新步骤。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：展开工具操作库的定义字段及其到CLI命令的映射。
