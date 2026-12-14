---
type: source
title: 纷享销客-Agent-Studio概述-20260810
source_path: raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md
sha256: 37dc64aa096d6b839b66e633bc982919d8a1323fdcbc644f37e195ffa5fe4c7f
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-13
status: draft
tags: [纷享销客, Agent Studio, Agent Loop, Agent运行架构, SubAgent发现]
---
# 纷享销客-Agent-Studio概述-20260810

## 核心观点

页面标注日期为2026-08-10。帮助页将纷享Agent描述为基于“规划—执行—判断”Agent Loop、支持在云端安全沙箱自主运行的CRM业务Agent；Agent Studio是企业管理员配置、管理、发布企业内Agent的管理后台。帮助页列出企业管理员、业务负责人、业务配置人员、运维人员四类使用角色及关注点和典型操作，但没有给出角色授权矩阵。页面还称企业内部Agent可作为SubAgent被ShareAgent发现和调用，并将描述字段作为main Agent第一眼判断是否寻找该Agent的依据；未给出发现算法或租户当前状态。[Agent Studio概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:4>) [Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) [Agent Studio概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:15>) [Agent Studio概述原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:21>) [Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>)

## 材料主题与事实

| 主题 | 页面明确内容 | 原文位置 |
|---|---|---|
| 页面范围 | 标题为Agent Studio概述，页面标注日期为2026-08-10。 | [Agent Studio概述原文，第 1 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:1>) [Agent Studio概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:4>) |
| 纷享Agent运行描述 | 正文称Agent基于“规划—执行—判断”Agent Loop，支持在云端安全沙箱自主运行任务，并面向销售、管理、运营人员通过自然语言完成复杂CRM业务操作。未提供Sandbox隔离验证、任务成功标准、性能或服务等级。 | [Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) |
| Agent Studio定位 | Agent Studio是纷享销客Agent管理后台，用于企业管理员可视化、低代码配置、管理和发布企业内Agent。 | [Agent Studio概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:15>) |
| 使用角色 | 企业管理员关注AI治理、权限、合规，典型操作含多版本发布、开关Agent和维护技能库；业务负责人关注是否解决业务问题，配置Prompt并绑定技能与知识库；业务配置人员创建自定义Skill、调整Agent设定；运维人员查看事件日志和工具调用链。表格为关注点与典型操作，不等于权限矩阵。 | [Agent Studio概述原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:19>) [Agent Studio概述原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:21>) [Agent Studio概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:22>) [Agent Studio概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:23>) [Agent Studio概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:24>) |
| SubAgent发现 | 页面称所有纷享企业内部Agent都可作为SubAgent被ShareAgent（main Agent）发现并调用；描述字段概述Agent定位，通常用一两句话说明它做什么，作为main Agent第一眼判断是否寻找它的依据。 | [Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>) |

## 证据摘录

### Agent运行架构

- 「纷享 Agent 基于"规划—执行—判断"的 Agent Loop 架构，支持在云端安全沙箱（Sandbox）中自主运行任务，帮助企业一线销售、管理人员及运营人员通过自然语言完成复杂的 CRM 业务操作。」[Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) 〔§纷享 Agent 架构〕
  可用于支持：帮助页对Loop、云端Sandbox和目标业务范围的文字描述；不证明沙箱隔离规格或实际运行效果。

### Agent Studio与角色

- 「用于让企业管理员以可视化、低代码的方式配置、管理和发布企业内的智能体（Agent）。」[Agent Studio概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:15>) 〔§什么是 Agent Studio〕
  可用于支持：Agent Studio的管理后台定位与配置、管理、发布用途。
- 「企业级 AI 治理、权限、合规」[Agent Studio概述原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:21>) 〔§谁需要使用 Agent Studio〕
  可用于支持：企业管理员关注点，不证明页面定义的权限实现。
- 「配置 Agent 设定（Prompt）、绑定技能与知识库」[Agent Studio概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:22>) 〔§谁需要使用 Agent Studio〕
  可用于支持：业务负责人典型操作。
- 「创建自定义 Skill、调整 Agent 设定」[Agent Studio概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:23>) 〔§谁需要使用 Agent Studio〕
  可用于支持：业务配置人员典型操作。
- 「查看事件日志、查询工具调用链」[Agent Studio概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:24>) 〔§谁需要使用 Agent Studio〕
  可用于支持：运维人员典型操作。

### Agent发现机制

- 「所有的纷享企业内部 Agent，都可以作为 SubAgent 被 ShareAgent（main Agent）发现并调用。」[Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>) 〔§Agent 发现机制〕
  可用于支持：帮助页所述SubAgent范围及ShareAgent发现/调用关系；不证明当前租户状态或每次调用结果。
- 「字段是对整个 Agent 定位的概述，通常用一两句话回答」[Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>) 〔§Agent 发现机制〕
  可用于支持：描述字段的概述用途及其在main Agent判断中的帮助页口径；不说明唯一匹配条件或算法。

## 图片与界面说明

![纷享Agent运行架构分层示意](../assets/fxiaoke-help/c5eb/image-01.png)

画面标题为“Agent架构图”，副标题称企业级Agent运行时架构覆盖用户入口、Agent Loop、支撑服务、能力层与数据层。图中从上到下分出用户层、入口层、Harness运行时、运行时支撑服务、能力层、企业数据层及底层LLM；入口层并列ShareAgent全局对话入口和各业务AI独立入口，运行时Loop画出Plan、Run、Judge与未完成回到Plan的循环。支撑服务框列出云端Sandbox、记忆/上下文、定时任务、权限/审计/监控；能力层展示平台工具、sharecrm CLI、SubAgent和个人/企业/市场Skill。这些文字是图示可见信息，不等于正文逐项保证其实际实现、权限配置或部署状态。[Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

![Agent Studio中的Agent Card与描述字段](../assets/fxiaoke-help/c5eb/image-02.png)

截图显示Studio的“发现”区域，左侧导航含基本信息、技能、知识库管理、上下文管理、发现、事件日志；中间Agent Card包含名称、版本号、描述文本框及技能卡片；右侧为调试预览。红框突出描述字段，说明其在Agent卡片配置界面的位置；页面中示例Agent名、版本状态与技能内容属于截图样例，不代表每个Agent的字段配置或当前租户状态。[Agent Studio概述原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:30>)

## 素材的可用边界

该source只记录页面标注日期为2026-08-10的帮助页。正文没有给出Agent Loop各阶段的数据契约、停止规则、失败重试、Sandbox隔离方式与安全验证、性能或可用性指标；角色表不等于实际权限矩阵；描述字段是判断线索，不代表唯一发现条件或调用成功。架构图和界面图只用于说明图上可见分层与控件，不用于推断产品当前部署、启用状态或内部实现。

## 相关

- [[纷享销客Agent Loop与运行架构分层机制]]：查看Loop文字描述与运行架构图示边界。
- [[纷享销客Agent Studio]]：查看Agent Studio产品实体与角色范围。
- [[纷享销客ShareAgent]]：查看ShareAgent对象与发现入口。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段与SubAgent发现机制。
- [[纷享销客]]：回查纷享销客AI产品帮助资料。
