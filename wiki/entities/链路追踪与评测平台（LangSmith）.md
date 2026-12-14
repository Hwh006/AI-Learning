---
type: entity
title: 链路追踪与评测平台（LangSmith）
tags: ["LangSmith", "LangChain"]
sources: [sources/2026-01-09-Anthropic智能体评测工程.md, sources/AI产品经理知识星球第十三章-评估工具.md]
status: draft
aliases: [LangSmith]
entity_type: 产品
lifecycle: unknown
corroboration: 多源
---

# 链路追踪与评测平台（LangSmith）

> 与LangChain集成的链路追踪、数据集及评测平台。

## 是什么

提供tracing、离线与在线evaluations以及dataset management，与LangChain生态紧密集成。〔外·智能体评测 §Appendix: Eval frameworks〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 名称 | LangSmith | 原文附录 |
| 材料时点 | 2026-01-09发表，2026-09-29采集 | 原网页与raw元信息 |
| 能力边界 | 素材没有展开具体API、部署版本或收费。 | 〔外·智能体评测 §Appendix: Eval frameworks〕 |
| 原文提供的官网入口 | [官方入口](https://docs.langchain.com/langsmith/evaluation) | 原文链接，未作为本次新增取证来源 |
| 第十三章工具表入口 | `https://docs.smith.langchain.com/evaluation/concepts`（当前正式raw完整转录；未核现行访问） | [[AI产品经理知识星球第十三章-评估工具]]〔§13.4 市面上的评估工具〕 |

## 素材中的定位

- EXTRACTED：当前第13.4正式raw以 LangSmith 为表名，完整URL为 `https://docs.smith.langchain.com/evaluation/concepts`；本节不提供功能/版本/价格或服务可用性验证，旧前缀截断不再是当前raw状态。〔[[AI产品经理知识星球第十三章-评估工具]] §13.4 市面上的评估工具〕

- 已有LangChain技术栈并需要追踪和数据集管理时，文章将其列作候选。原文同时强调框架只能加速实现，最终质量依赖任务与grader，选框架不应挤占设计题目的投入。〔外·智能体评测 §Appendix: Eval frameworks〕

## 出现记录

本页已登记多篇来源；本轮第13.4只提供名称/链接，其他文章来源的能力仍按其自身证据归属，未核当前状态。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-01-09-Anthropic智能体评测工程]] | 与LangChain集成的链路追踪、数据集及评测平台。 | 〔外·智能体评测 §Appendix: Eval frameworks〕 |
| [[AI产品经理知识星球第十三章-评估工具]] | 当前正式raw表列LangSmith与完整evaluation/concepts链接，未给新产品能力或版本。 | 〔AI产品经理知识星球第十三章-评估工具 §13.4 市面上的评估工具〕 |

## 生命周期

当前状态：未知（unknown）。依据：本页只核对2026-01-09的文章及其抓取版本，没有访问该产品当前发行或停用记录。最近变动：素材未说明改名、停用或版本更新，不据旧文宣称当前仍支持全部能力。

## 相关

- [[2026-01-09-Anthropic智能体评测工程]]：描述来源。
- [[Agent可信评测体系建设方法]]：框架在整体工程中的位置。
- [[Agent评测的任务、轨迹与结果]]：需要承载的评测对象。
