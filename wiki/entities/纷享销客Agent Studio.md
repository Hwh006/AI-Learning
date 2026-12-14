---
type: entity
title: 纷享销客Agent Studio
aliases: [Agent Studio]
entity_type: 产品
sources: [sources/纷享销客-AI PaaS核心术语-20260810.md, sources/纷享销客-AI PaaS概述-20260810.md, sources/纷享销客-Agent-Studio常见问题-20260810.md, sources/纷享销客-Agent-Studio快速上手-20260811.md, sources/纷享销客-Agent-Studio用户操作指南-20260811.md, sources/纷享销客-Agent-Studio管理员配置指南-20260811.md, sources/纷享销客-Agent-Studio概述-20260810.md, sources/纷享销客-AI-PaaS快速入门-20260810.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [纷享销客, Agent Studio, Agent管理后台, 低代码配置, 智能体发布]
---
# 纷享销客Agent Studio

> 纷享销客Agent的可视化低代码管理后台。

## 是什么

2026-08-10标注的帮助页把Agent Studio定义为纷享销客Agent的管理后台，可视化、低代码地配置、管理和发布企业内智能体。该概述不说明角色权限、配置范围或具体租户开通情况。[AI PaaS核心术语原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:10>)

## 关键事实

| 属性 | 已知信息 | 来源 |
|---|---|---|
| 对象类别 | 纷享销客Agent管理后台 | [AI PaaS核心术语原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:10>) |
| 帮助页描述的能力 | 可视化、低代码配置/管理/发布企业内智能体；未给出更细流程、权限角色或租户状态 | [AI PaaS核心术语原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:10>) |
| 2026-08-10 FAQ列出的设计器操作 | 右侧调试预览可查看当前草稿Agent回复、Loop过程思考内容和工具调用，支持Mock上下文测试；发布新版本时复制当前版本后在新版本调试，切换使用中版本后对用户生效；事件日志需先开启再查看。限FAQ说明，不推当前租户状态或Mock生产等价性。 | [Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) [Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>) |
| 2026-08-11快速上手帮助页的访问与发布说明 | 企业管理员需开启Agent Studio权限，用户需具备管理员或配置人员角色；设计器入口为管理后台中的AI平台管理→Agent Studio→Agent；按基本信息、Skill、知识库、调试预览的次序配置后，可发布为使用中版本并对用户生效。限帮助页说明，不代表当前租户权限或实际生效状态。 | [Agent Studio快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:9>) [Agent Studio快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:10>) [Agent Studio快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:14>) [Agent Studio快速上手原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:22>) [Agent Studio快速上手原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:23>) [Agent Studio快速上手原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:24>) [Agent Studio快速上手原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:25>) [Agent Studio快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:26>) |
| 2026-08-11用户操作指南 | 指南称调试区随顶栏选择立即切换版本并支持Mock上下文；使用中版本表示用户端正在生效，可复制调试或删除非使用中版本；企业内Agent可作为ShareAgent的SubAgent，描述字段是main Agent判断是否调用的依据。仅限该日页面说法，不推租户状态或发现算法。 | [Agent Studio用户操作指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:13>) [Agent Studio用户操作指南原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:14>) [Agent Studio用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:15>) [Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) [Agent Studio用户操作指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:25>) [Agent Studio用户操作指南原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:26>) [Agent Studio用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:27>) [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) |
| 2026-08-11管理员指南配置范围 | 页面标注日期2026-08-11的帮助页列出Agent基本信息/模型/欢迎语、Skill、知识库、上下文和事件日志等设计器区，并定义使用中版本为用户端生效版本；限帮助页说明，不推当前租户状态。 | [Agent Studio管理员配置指南原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:34>) [Agent Studio管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:35>) [Agent Studio管理员配置指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:36>) [Agent Studio管理员配置指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:37>) [Agent Studio管理员配置指南原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:38>) [Agent Studio管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:22>) |

| 2026-08-10帮助页列出的使用角色 | 企业管理员关注治理/权限/合规，操作含多版本发布、开启/关闭Agent、维护企业技能库；业务负责人关注业务问题是否解决，配置Prompt并绑定技能/知识库；业务配置人员创建自定义Skill并调整Agent设定；运维人员查看事件日志、查询工具调用链。该表仅列关注点和典型操作，不是细粒度权限矩阵。 | [Agent Studio概述原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:21>) [Agent Studio概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:22>) [Agent Studio概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:23>) [Agent Studio概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:24>) |

## 素材中的定位

- 2026-08-10帮助页的能力地图将Agent Studio列为智能体编排平台，并称其以可视化、低代码方式配置、管理和发布企业内Agent；架构段把它定位为负责编排的管理后台。该页面没有补充实际角色权限、租户开通状态或配置细节。[AI PaaS概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:4>) [AI PaaS概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:15>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>)
- 管理后台定义：这份术语表将Agent Studio定位为纷享销客Agent的可视化低代码配置、管理与发布后台；阅读具体Agent配置说明时可用作后台名称线索，但这一定义不提供角色权限或完整配置步骤。[AI PaaS核心术语原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:10>)

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[纷享销客-AI PaaS核心术语-20260810]] | 单源；目前仅核读这份标注日期为2026-08-10的术语表，其余相关素材尚未核验。帮助页称Agent Studio是纷享销客Agent管理后台，可视化低代码配置、管理和发布企业内智能体。 | [AI PaaS核心术语原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:10>) |

| [[纷享销客-AI PaaS概述-20260810]] | 第二份已核读帮助页标注日期为2026-08-10，将Agent Studio称为智能体编排平台和后台编排者；两份帮助页均未说明租户实际开通、角色权限或具体配置流程。 | [AI PaaS概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:4>) [AI PaaS概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:15>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) |

| [[纷享销客-Agent-Studio常见问题-20260810]] | 页面标注日期为2026-08-10，记录设计器调试预览和Mock上下文、复制发布新版本、事件日志的开启前提与查看范围；不表示当前租户已启用这些功能。 | [Agent Studio常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:4>) [Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>) |

| 素材 | 说法 | 位置 |
|---|---|---|
| [[纷享销客-Agent-Studio快速上手-20260811]] | 页面标注日期为2026-08-11；记录访问前提、设计器入口及配置后切换为使用中版本的帮助页说明。 | [Agent Studio快速上手原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:4>) [Agent Studio快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:9>) [Agent Studio快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:10>) [Agent Studio快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:14>) [Agent Studio快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:26>) |

| [[纷享销客-Agent-Studio用户操作指南-20260811]] | 第三份已核读的2026-08-11帮助页，补充调试区跟随版本切换、用户生效版本定义、非使用中版本操作范围，并说明Agent描述与ShareAgent SubAgent发现调用的关系。 | [Agent Studio用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:4>) [Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-Agent-Studio管理员配置指南-20260811]] | 页面标注日期2026-08-11；补充设计器分区、基本字段、Skill/知识库/变量和事件日志的帮助页说明；不代表当前租户已开启或配置。 | [Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) |

| [[纷享销客-Agent-Studio概述-20260810]] | 页面标注日期为2026-08-10；除既有后台定义外，列出企业管理员、业务负责人、业务配置人员、运维人员的关注点及典型操作；仅为帮助页角色描述，不代表实际授权矩阵。 | [Agent Studio概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:4>) [Agent Studio概述原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:21>) [Agent Studio概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:22>) [Agent Studio概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:23>) [Agent Studio概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:24>) |

## 生命周期

当前生命周期和租户开通状态未知。当前状态：生命周期及租户开通情况未知。当前已核读的AI PaaS核心术语帮助页仅给出Agent Studio类别和概述职能；队列中其他可能涉及该名称的材料尚未核验，不能据此判定当前发布状态。[AI PaaS核心术语原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:10>)

| [[纷享销客-AI-PaaS快速入门-20260810]] | 页面标注日期为2026-08-10；帮助页列出Agent名称/API Name/系统提示词/模型/欢迎语、企业Skill与知识库绑定、调试预览和发布为使用中版本的快速配置路径；不证明当前租户开通或发布状态。 | [AI PaaS快速入门原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:16>) [AI PaaS快速入门原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:22>) [AI PaaS快速入门原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:23>) [AI PaaS快速入门原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:29>) |

## 相关
- [[纷享销客-Agent-Studio用户操作指南-20260811]]：回查版本切换、删除范围和调试预览说明。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段与SubAgent发现机制。
- [[纷享销客-Agent-Studio快速上手-20260811]]
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]

- [[纷享销客-AI PaaS核心术语-20260810]]
- [[纷享销客-AI PaaS概述-20260810]]
- [[纷享销客-Agent-Studio常见问题-20260810]]
- [[纷享销客Agent运行事件日志的开启与查看机制]]
- [[纷享销客Agent新版本复制、调试与生效方法]]
- [[纷享销客AI PaaS]]
- [[纷享销客Agent Studio与ShareAgent的职责边界]]
- [[纷享销客ShareAgent]]
- [[纷享销客新版Agent Builder配置与调试机制]]
- [[纷享销客分析Agent]]
- [[纷享销客]]：通过纷享销客品牌实体回查该产品能力在品牌帮助资料中的定位。
- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：回查管理员指南的设计器分区、字段与版本说明。
- [[纷享销客Agent Studio企业Skill创建、挂载与版本管理机制]]：查看企业Skill的挂载和保存版本机制。
- [[纷享销客Agent Studio企业Skill创建、导入与版本更新方法]]：按帮助页列出的Skill管理动作操作。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：查看操作库与CLI配置细节。
- [[纷享销客Agent上下文变量来源与KV注入机制]]：查看系统、渠道和自定义变量机制。
- [[纷享销客-Agent-Studio概述-20260810]]：查看该帮助页的Agent Studio定义与角色表。
- [[纷享销客Agent Loop与运行架构分层机制]]：查看帮助页所示Agent运行Loop与层次图。
- [[纷享销客-AI-PaaS快速入门-20260810]]：回查快速配置、调试和发布帮助页。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：查看从新建到首次发布的操作方法。
