---
type: entity
title: 容器化Agent评测框架（Harbor）
tags: ["Harbor", "容器化评测"]
sources: [sources/2026-01-09-Anthropic智能体评测工程.md]
status: draft
aliases: [Harbor]
entity_type: 工具
lifecycle: unknown
corroboration: 单源
---

# 容器化Agent评测框架（Harbor）

> 容器化Agent评测框架，组织任务、评分器与规模化试验。

## 是什么

面向容器环境执行Agent任务，提供跨云供应商规模化运行trial的基础设施，以及task和grader的标准格式。〔外·智能体评测 §Appendix: Eval frameworks〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 名称 | Harbor | 原文附录 |
| 材料时点 | 2026-01-09发表，2026-09-29采集 | 原网页与raw元信息 |
| 能力边界 | Terminal-Bench 2.0通过Harbor registry提供，可与自定义套件一起运行。 | 〔外·智能体评测 §Appendix: Eval frameworks〕 |
| 原文提供的官网入口 | [官方入口](https://harborframework.com/) | 原文链接，未作为本次新增取证来源 |

## 素材中的定位

- 需要统一任务格式、容器环境和大规模试验时，文章将其列为基础设施候选。原文同时强调框架只能加速实现，最终质量依赖任务与grader，选框架不应挤占设计题目的投入。〔外·智能体评测 §Appendix: Eval frameworks〕

## 出现记录

本页为单源记录，未据其他素材补充能力或现状。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-01-09-Anthropic智能体评测工程]] | 容器化Agent评测框架，组织任务、评分器与规模化试验。 | 〔外·智能体评测 §Appendix: Eval frameworks〕 |

## 生命周期

当前状态：未知（unknown）。依据：本页只核对2026-01-09的文章及其抓取版本，没有访问该产品当前发行或停用记录。最近变动：素材未说明改名、停用或版本更新，不据旧文宣称当前仍支持全部能力。

## 相关

- [[2026-01-09-Anthropic智能体评测工程]]：描述来源。
- [[Agent可信评测体系建设方法]]：框架在整体工程中的位置。
- [[Agent评测的任务、轨迹与结果]]：需要承载的评测对象。
