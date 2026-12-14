---
type: source
title: 纷享销客-Agent-Studio常见问题-20260810
source_path: raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md
sha256: 827bb8057cc313c26a56caa02cd1421f245baf91d14fa0844fcd189c6a074623
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-12
status: draft
tags: [纷享销客, Agent Studio, Agent调试, 版本发布, ShareAgent, 事件日志]
---
# 纷享销客-Agent-Studio常见问题-20260810

## 核心观点

页面标注日期为2026-08-10的Agent Studio FAQ回答四个Agent使用和管理问题：在设计器右侧的调试预览区输入问题，可看到当前草稿回复、Agent Loop过程中的思考内容和工具链调用信息，也支持Mock上下文会话测试；发布新版本时，先复制当前版本，在新版本调试和修改，最后切换为使用中版本并对用户生效；ShareAgent通过Agent描述字段判断是否调用，描述应简要说明Agent功能和适用场景；事件日志需在Agent基本信息中开启，再从设计器左侧菜单查看历次Query记录与工具调用详情。帮助页没有说明Mock格式、版本回滚、ShareAgent发现算法或日志留存和权限。[Agent Studio常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:4>) [Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) [Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>) [Agent Studio常见问题原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:19>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 材料主题与事实

| FAQ主题 | 页面说明 | 原文位置 |
|---|---|---|
| 回复调试 | 从设计器右侧调试预览区输入问题，可查看草稿Agent回复、Agent Loop过程思考内容和工具链调用信息；支持Mock上下文会话测试。 | [Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) |
| 发布新版本 | 复制当前版本创建新版本，在新版本中调试和修改，点击“使用此版本”后切换为使用中版本并对用户生效。 | [Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) [Agent Studio常见问题原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:14>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>) |
| ShareAgent发现线索 | ShareAgent通过Agent描述字段判断是否调用；描述需准确、简要写出功能和适用场景。 | [Agent Studio常见问题原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:19>) |
| 运行日志 | Agent基本信息中开启事件日志后才会记录；设计器左侧事件日志菜单可查看历次Query运行记录和工具调用详情。 | [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>) |

## 证据摘录

### 调试预览

- 「在 Agent 设计器右侧的调试预览区输入问题，即可看到当前草稿版本 Agent 的回复、Agent Loop 过程中的思考内容和工具链的调用信息。」 [Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) 〔§如何调试 Agent 的回复效果？〕
  可用于支持：调试预览区的输入入口及可观察的回复、Loop过程与工具调用信息。
- 「支持 Mock 上下文内容进行会话测试。」 [Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) 〔§如何调试 Agent 的回复效果？〕
  可用于支持：帮助页列出Mock上下文会话测试能力，但没有定义数据结构和生产环境边界。

### 版本与发现

- 「基于当前版本创建一个新版本。」 [Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) 〔§如何发布 Agent 的新版本？〕
  可用于支持：新版本以当前版本为基础复制创建。
- 「在新版本中进行调试和修改。」 [Agent Studio常见问题原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:14>) 〔§如何发布 Agent 的新版本？〕
  可用于支持：修改和调试发生在新版本中。
- 「将其切换为使用中版本，对用户生效。」 [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>) 〔§如何发布 Agent 的新版本？〕
  可用于支持：点击对应入口后切换使用中并对用户生效。
- 「ShareAgent 通过描述字段判断是否调用该 Agent，描述应简明扼要地说明 Agent 的功能和适用场景。」 [Agent Studio常见问题原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:19>) 〔§Agent 无法被 ShareAgent 发现怎么办？〕
  可用于支持：帮助页明确描述字段在ShareAgent判断是否调用Agent时的作用以及描述内容建议。

### 事件日志

- 「可查看该 Agent 历次 Query 的运行记录与工具调用详情。」 [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>) 〔§如何查看 Agent 的运行日志？〕
  可用于支持：事件日志中帮助页列出的记录内容。
- 「需要在 Agent 基本信息中开启事件日志后才会记录。」 [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>) 〔§如何查看 Agent 的运行日志？〕
  可用于支持：开启事件日志是产生记录的前提。

## 素材的可用边界

本页只记录标注日期为2026-08-10的FAQ内容，不能证明当前Agent Studio界面、租户功能开通或某个Agent的实际生效版本。原文没有交代Mock上下文格式和来源、调试内容向谁可见、版本审批/灰度/回滚、ShareAgent调用判断的完整算法，以及事件日志的保存期限、访问权限和字段定义。

## 相关

- [[纷享销客新版Agent Builder配置与调试机制]]：查看Agent配置与调试能力，并区分不同帮助页给出的具体预览描述。
- [[纷享销客Agent运行事件日志的开启与查看机制]]：查看事件日志开启前提和历史记录入口。
- [[纷享销客Agent新版本复制、调试与生效方法]]：按FAQ操作创建和切换新版本。
- [[纷享销客Agent Studio与ShareAgent的职责边界]]：查看后台管理与前台Agent发现/调用的职责边界。
- [[纷享销客Agent Studio]]：查看管理后台产品资料。
- [[纷享销客ShareAgent]]：查看ShareAgent产品资料。
- [[纷享销客]]：回查品牌级产品入口。
