---
type: source
title: 纷享销客-Agent-Studio用户操作指南-20260811
source_path: raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md
sha256: fb019cab4c616375369fd5fa338ac1e4eec338136ecd52a9526ba8d10064f195
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-12
status: draft
tags: [纷享销客, Agent Studio, Agent调试, Agent版本, SubAgent发现, ShareAgent]
---
# 纷享销客-Agent-Studio用户操作指南-20260811

## 核心观点

页面标注日期为2026-08-11。指南描述Agent Studio用户如何调试和发布Agent：调试预览区可查看当前草稿版本回复、Agent Loop过程中的思考内容和工具链调用信息，切换顶栏版本会立即改变调试区版本，也支持Mock上下文会话测试；Agent可管理多个版本，使用中版本代表用户端正在生效的版本，操作者可以把非使用中版本切为使用中、复制新版本调试或删除非使用中版本。指南还称，企业内部Agent可作为SubAgent被ShareAgent发现并调用，main Agent以描述字段作为是否调用的判断依据，页面建议描述清晰准确。该帮助页未提供发现算法、权限校验、审批、回滚或当前租户状态。[Agent Studio用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:4>) [Agent Studio用户操作指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:13>) [Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

## 材料主题与事实

| 主题 | 页面明确内容 | 原文位置 |
|---|---|---|
| 页面范围 | 指南面向在Agent Studio中调试与发布Agent的操作人员；页面标注日期为2026-08-11。 | [Agent Studio用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:4>) [Agent Studio用户操作指南原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:7>) |
| 调试预览 | 实时对话展示当前草稿Agent回复、Agent Loop思考内容及工具链调用信息；切换顶栏版本会立即改变调试区版本；支持Mock上下文会话测试。 | [Agent Studio用户操作指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:13>) [Agent Studio用户操作指南原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:14>) [Agent Studio用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:15>) |
| 多版本状态与操作 | 使用中版本是用户端正在生效的版本；可将其他版本切换为使用中、复制版本用于调试，或删除非使用中版本。 | [Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) [Agent Studio用户操作指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:25>) [Agent Studio用户操作指南原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:26>) [Agent Studio用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:27>) |
| ShareAgent发现SubAgent | 页面称所有企业内部Agent可作为SubAgent被ShareAgent发现并调用；描述字段是main Agent判断是否调用的依据，指南建议描述清晰准确。 | [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) |

## 证据摘录

### 调试预览区

- 「输入问题即可看到当前草稿版本 Agent 的回复、Agent Loop 过程中的思考内容和工具链的调用信息」[Agent Studio用户操作指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:13>) 〔§调试预览区〕
  可用于支持：输入问题后可观察当前草稿版本回复、Loop思考内容和工具调用信息。
- 「顶栏切换版本后，调试区立即生效」[Agent Studio用户操作指南原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:14>) 〔§调试预览区〕
  可用于支持：调试预览区跟随顶栏切换的版本立即改变。
- 「支持 Mock 上下文内容进行会话测试」[Agent Studio用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:15>) 〔§调试预览区〕
  可用于支持：该指南列出Mock上下文会话测试能力；原文未定义Mock格式和生产环境一致性。

### 多版本发布

- 「Agent 支持多版本管理。在顶栏可切换编辑版本，「使用中版本」代表在用户端正在生效的版本。」[Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) 〔§多版本发布〕
  可用于支持：帮助页定义的使用中版本与用户端生效状态，以及可切换编辑版本的说明。
- 「非使用中版本显示此按钮，点击后当前版本切换为使用中版本，对用户生效」[Agent Studio用户操作指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:25>) 〔§多版本发布〕
  可用于支持：将非使用中版本切换为当前用户端生效版本的动作。
- 「基于当前版本复制为新版本，用于调试，调试完成后切换为使用中并发布」[Agent Studio用户操作指南原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:26>) 〔§多版本发布〕
  可用于支持：以现有版本复制新版本、在新版本调试、再切换发布的帮助页流程。
- 「删除非使用中的 Agent 版本」[Agent Studio用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:27>) 〔§多版本发布〕
  可用于支持：页面描述的删除对象范围，不能扩大为可以删除使用中版本。

### Agent发现

- 「所有企业内部 Agent 都可作为 SubAgent 被 ShareAgent 发现并调用。「描述」字段是 main Agent 判断是否调用的依据，请确保描述清晰准确。」[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) 〔§Agent 发现〕
  可用于支持：帮助页说明的SubAgent范围、ShareAgent发现/调用关系、描述字段在main Agent调用判断中的作用与描述建议；不表示描述是唯一条件或完整调用算法。

## 图片与界面说明

![调试预览与事件日志界面](../assets/fxiaoke-help/953e-image-01.png)

截图中左侧导航选中“事件日志”，中间列表显示Session ID、Trace ID、会话开始/持续时间和Token消耗等列，底部显示分页；右侧同时显示调试预览与对话过程，文本中可见技能、工具调用步骤和输入框。图片有助于定位预览面板与事件信息表的相邻界面；表格中展示的时间和Token值只是画面内容，不是产品上限或普遍性能结果。[Agent Studio用户操作指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:17>)

![Agent多版本下拉列表](../assets/fxiaoke-help/953e-image-02.png)

截图显示基本信息页顶栏的Version 1下拉框和“已启用”状态标记，列表还列出Version2至Version6；顶栏可见编辑、复制新建和退出操作。画面说明版本选择器及状态标签所在位置，不证明某一租户的当前版本或该版本已对真实用户生效。[Agent Studio用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:29>)

![Agent发现卡片和描述字段](../assets/fxiaoke-help/953e-image-03.png)

截图中“发现”导航被选中，中心区域显示Agent Card的名称、版本号、描述文本框及Skills卡片；右侧是调试预览区域。红框强调描述文本框，说明描述内容在Agent配置界面中的位置；卡片中的具体Agent名称、描述示例和Skills清单仅是截图样例，不外推到所有Agent。[Agent Studio用户操作指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:35>)

## 素材的可用边界

本页只记录帮助页标注日期为2026-08-11的说明。页面未说明Mock上下文格式、测试与生产数据一致性、版本审批/灰度/回滚、版本保留周期、SubAgent发现与匹配算法、描述字段解析方式、权限检查及租户启用条件。截图中的当前版本标记、会话记录、Token值和Agent Card仅为该截图可见内容，不代表当前租户状态或普遍限制。

## 相关

- [[纷享销客新版Agent Builder配置与调试机制]]：查看Agent Studio配置与调试机制。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段作为调用判断依据的机制边界。
- [[纷享销客Agent新版本复制、调试与生效方法]]：查看多版本复制、调试和生效步骤。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：查看首次配置流程和描述字段的配置目的。
- [[纷享销客Agent Studio]]：查看Agent Studio产品对象。
- [[纷享销客ShareAgent]]：查看ShareAgent入口对象。
- [[纷享销客]]：通过品牌实体回查产品资料。
