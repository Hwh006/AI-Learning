---
type: entity
title: 浏览研究基准（BrowseComp）
aliases: [BrowseComp, Browsing Competition]
entity_type: 工具
lifecycle: unknown
corroboration: 单源
sources: [sources/2025-04-10-OpenAI浏览基准BrowseComp.md]
status: draft
tags: [BrowseComp, 浏览评测]
---

# 浏览研究基准（BrowseComp）

> 面向困难网页信息查找的开源评测基准，以短答案降低判分难度。

## 是什么

BrowseComp是OpenAI于2025-04-10介绍的浏览Agent评测基准，名称来自Browsing Competition。其1,266道问题通常需要持续检索与线索组合，输出为简短、原则上唯一的答案。**EXTRACTED**。〔外·BrowseComp §开篇；§About the BrowseComp benchmark〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 发布者与日期 | OpenAI，2025-04-10 | [[2025-04-10-OpenAI浏览基准BrowseComp]]〔§开篇〕 |
| 发布规模 | 1,266题 | [[2025-04-10-OpenAI浏览基准BrowseComp]]〔§开篇〕 |
| 目标 | 难找信息的发现、事实推理、坚持和搜索创造性 | [[2025-04-10-OpenAI浏览基准BrowseComp]]〔§About the BrowseComp benchmark〕 |
| 人工验证子集 | 1,255题；解出367，匹配参考317 | [[2025-04-10-OpenAI浏览基准BrowseComp]]〔§Dataset diversity & difficulty〕 |
| 开源入口 | [simple-evals](https://github.com/openai/simple-evals) | [[2025-04-10-OpenAI浏览基准BrowseComp]]〔§开篇〕 |
| 研究论文 | [arXiv:2504.12516](https://arxiv.org/abs/2504.12516)，本页未单独ingest论文 | [[2025-04-10-OpenAI浏览基准BrowseComp]]〔§开篇〕 |

## 素材中的定位

- **外部评测实例**：与仅检索孤立事实的任务拉开难度，用[[困难检索与验证不对称]]使评分仍可操作。〔外·BrowseComp §About the BrowseComp benchmark〕 **EXTRACTED**。
- **研究实验载体**：用于观察[[推理时计算扩展与多次采样]]，并比较[[多数投票与置信度选优]]；高分不自动代表所有真实用户任务的表现。〔外·BrowseComp §Aggregation strategies leveraging additional compute〕〔外·BrowseComp §About the BrowseComp benchmark〕 **EXTRACTED**。

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2025-04-10-OpenAI浏览基准BrowseComp]] | 题目构建、人工验证、模型成绩和扩展实验 | 〔§About the BrowseComp benchmark；§Dataset diversity & difficulty；§Performance of OpenAI models〕 |

本页事实证据为单源；既有Anthropic文章仅作为查重线索，不据此补造BrowseComp的独立验证。

## 生命周期

- 当前状态：本地登记为unknown，表示没有核验当前维护状态；2025年发布时已宣布开源。
- 依据：[[2025-04-10-OpenAI浏览基准BrowseComp]]〔§开篇；§Conclusions〕。
- 最近变动：本次2026-09-29抓取原发布文章，未追踪题库版本或新增排行榜，不能把抓取日期当发布日期。

## 相关

- [[2025-04-10-OpenAI浏览基准BrowseComp]]
- [[困难检索与验证不对称]]
- [[推理时计算扩展与多次采样]]
- [[困难浏览评测集构建与验证方案]]
