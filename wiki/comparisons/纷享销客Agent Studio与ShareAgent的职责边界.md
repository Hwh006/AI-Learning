---
type: comparison
title: 纷享销客Agent Studio与ShareAgent的职责边界
comparison_type: partition
sources: [sources/纷享销客-AI PaaS概述-20260810.md, sources/纷享销客-Agent-Studio常见问题-20260810.md, sources/纷享销客-AI-PaaS快速入门-20260810.md]
status: draft
tags: [纷享销客, Agent Studio, ShareAgent, 后台编排, 前台对话, Agent职责边界]
---
# 纷享销客Agent Studio与ShareAgent的职责边界

> 两者在帮助页中分别承担后台编排和前台对话入口职责，并共同构成“后台编排 + 前台对话”闭环。

## 对比表

| 维度 | Agent Studio | ShareAgent | 判据 |
|---|---|---|---|
| 所在位置 | 管理后台 | 前台入口、统一对话工作台 | 查看当前任务是在管理后台进行编排，还是从对话入口提出业务请求。[AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) [AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) |
| 主要职责 | 负责创建、配置、调试和发布企业内Agent；能力地图进一步说明可视化、低代码配置与管理 | 作为有权限人员发起会话的Web端入口，文档称其识别意图并发现可用SubAgent处理请求 | 任务是从后台管理、配置或发布Agent时对应Studio；任务是从Web会话入口提交需求时对应ShareAgent。[AI PaaS概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:15>) [AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) [Agent Studio常见问题原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:19>) [AI PaaS快速入门原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:16>) [AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>) |
| 协作关系 | 在Agent Studio完成创建、配置和调试后，可发布使用中版本 | 有权限用户进入ShareAgent新建会话并输入需求；帮助页称其识别意图并发现可用SubAgent | 快速入门串联了后台配置发布与前台调用，但没有说明二者间API、部署、状态交接或权限实现。[AI PaaS快速入门原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:29>) [AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) |

## Agent Studio 的适用边界

当任务是可视化、低代码地配置、管理或发布企业内Agent时，帮助页将Agent Studio列为相应的管理后台能力。页面没有说明具体可配置字段、管理员角色、权限层级或发布后的运行状态。[AI PaaS概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:15>)

## ShareAgent 的适用边界

当任务是通过统一对话工作台发现或调用企业内SubAgent、处理业务请求时，帮助页将ShareAgent列为前台入口。2026-08-10标注的Agent Studio FAQ还称ShareAgent通过Agent的“描述”字段判断是否调用，并建议描述简明说明功能和适用场景；这提供了描述字段这一调用线索，但没有定义发现算法、优先级或完整路由规则。[Agent Studio常见问题原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:19>)[AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>)

## 边界规则

- 若当前任务是管理、编排、配置或发布Agent，则阅读Agent Studio相关说明。
- 若当前任务是从对话入口发现或调用SubAgent处理请求，则阅读ShareAgent相关说明。
- 若一个业务同时涉及Agent配置发布和用户对话调用，则按帮助页所述理解为后台与前台职责配合；文档没有说明二者之间的API、部署、状态交接或权限实现。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 所在位置 | [AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) | EXTRACTED |
| 主要职责 | [AI PaaS概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:15>) [AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) [AI PaaS快速入门原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:16>) [AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>) | EXTRACTED |
| 协作关系 | [AI PaaS快速入门原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:29>) [AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) | INFERRED |

## 相关

- [[纷享销客-Agent-Studio常见问题-20260810]]：查看ShareAgent描述字段调用线索的日期限定FAQ证据。
- [[纷享销客-AI-PaaS快速入门-20260810]]：回查2026-08-10帮助页串联的后台发布与用户侧调用步骤。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看帮助页明确的发现调用表述及未知机制边界。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：查看从Agent配置发布延伸到用户侧调用的方法。
- [[纷享销客Agent Studio]]
- [[纷享销客ShareAgent]]
