---
type: entity
title: 深度研究功能（Claude Research）
sources: [sources/2025-06-13-Anthropic多智能体研究系统.md]
status: draft
tags: [Claude Research, 深度研究, 多智能体, 引用, 研究场景]
aliases: [Claude Research, Advanced Research]
entity_type: 产品
lifecycle: unknown
corroboration: 单源
---

# 深度研究功能（Claude Research）

> Claude中通过多个Agent协作完成开放研究的功能。

## 是什么

Research是Claude的研究功能。本文记录2025-06-13公开的系统：主Agent分析问题、规划和委派，子Agent独立搜索，最终生成附引用的研究结果。**EXTRACTED**。〔外·多智能体研究 §开篇；§Architecture overview for Research〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 产品范围 | web、Google Workspace与集成中的复杂研究 | [[2025-06-13-Anthropic多智能体研究系统]]〔外·多智能体研究 §开篇〕 |
| 主体架构 | 主Agent、专门搜索子Agent、Memory、CitationAgent | 同上〔§Architecture overview for Research〕 |
| 内部评测配置 | Opus 4作为主Agent，Sonnet 4作为子Agent | 同上〔§Benefits of a multi-agent system〕 |
| 发表时调度 | 子Agent逐批同步完成；异步为未来方向 | 同上〔§Production reliability and engineering challenges〕 |

## 素材中的定位

- **广度研究与核验场景**：产品用于广度研究、跨来源信息核验与综合。具体任务是否值得分工，先看 [[单智能体与多智能体研究的选型]]；实施过程与验证方法见 [[多智能体研究系统构建与验证方法]]（draft），不是产品当前规格。〔外·多智能体研究 §Benefits of a multi-agent system〕

![Clio呈现Research使用主题的嵌入分布](../assets/anthropic-multi-agent-research-2025-06-13/figure-3.png)

**图解（INFERRED）**：黑底彩色点簇上标注软件开发、技术内容、业务增长、学术研究、法律、金融、翻译与故障排查等主题；没有量化坐标、颜色图例或每点定义，不能从密度计算用户比例。作者图注的前五类分别为10%、8%、8%、7%、5%，但统计期、样本量和分母未说明。图注与原图来源完整保留在来源页。〔外·多智能体研究 §Conclusion〕

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2025-06-13-Anthropic多智能体研究系统]] | 研究功能架构、工程迭代、使用场景和图3 | 〔外·多智能体研究 §开篇；§Architecture overview for Research；§Conclusion〕 |

本页为单源记录，其余素材未用于补充该产品事实。

## 生命周期

- 当前状态：unknown，表示本页未核验当前版本、套餐或可用性。
- 依据：上述2025年文章证明发表时功能已存在；本次重新读取同一文章不能证明之后的运行状态。
- 最近变动：2026-09-29按用户要求重新ingest；这是知识页重建日期，不是产品版本发布日期。

## 相关

- [[多智能体深度研究设计方案]]
- [[多智能体任务委派与并行研究]]
- [[2025-06-13-Anthropic多智能体研究系统]]
