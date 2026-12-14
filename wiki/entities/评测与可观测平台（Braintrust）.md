---
type: entity
title: 评测与可观测平台（Braintrust）
tags: ["Braintrust", "autoevals"]
sources: [sources/2026-01-09-Anthropic智能体评测工程.md]
status: draft
aliases: [Braintrust]
entity_type: 产品
lifecycle: unknown
corroboration: 单源
---

# 评测与可观测平台（Braintrust）

> 组合离线评测、线上观测与实验跟踪的平台。

## 是什么

文章将Braintrust描述为离线evaluation、生产observability和experiment tracking的组合平台。〔外·智能体评测 §Appendix: Eval frameworks〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 名称 | Braintrust | 原文附录 |
| 材料时点 | 2026-01-09发表，2026-09-29采集 | 原网页与raw元信息 |
| 能力边界 | autoevals库包含事实性、相关性等常见评分器。 | 〔外·智能体评测 §Appendix: Eval frameworks〕 |
| 原文提供的官网入口 | [官方入口](https://www.braintrust.dev/) | 原文链接，未作为本次新增取证来源 |

## 素材中的定位

- 需要在开发时迭代又在生产观察质量的团队，可依据本文描述了解其定位。原文同时强调框架只能加速实现，最终质量依赖任务与grader，选框架不应挤占设计题目的投入。〔外·智能体评测 §Appendix: Eval frameworks〕

## 出现记录

本页为单源记录，未据其他素材补充能力或现状。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-01-09-Anthropic智能体评测工程]] | 组合离线评测、线上观测与实验跟踪的平台。 | 〔外·智能体评测 §Appendix: Eval frameworks〕 |

## 生命周期

当前状态：未知（unknown）。依据：本页只核对2026-01-09的文章及其抓取版本，没有访问该产品当前发行或停用记录。最近变动：素材未说明改名、停用或版本更新，不据旧文宣称当前仍支持全部能力。

## 相关

- [[2026-01-09-Anthropic智能体评测工程]]：描述来源。
- [[Agent可信评测体系建设方法]]：框架在整体工程中的位置。
- [[Agent评测的任务、轨迹与结果]]：需要承载的评测对象。
