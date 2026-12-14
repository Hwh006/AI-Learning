---
type: entity
title: 生成意图查询的推荐框架（GPT4Rec）
tags: [GPT4Rec, 个性化推荐, 用户意图]
sources: [sources/AI产品经理知识星球第十四章-14.5LLM电商推荐.md]
status: draft
aliases: [GPT4Rec]
entity_type: 论文
lifecycle: unknown
corroboration: 单源
---

# 生成意图查询的推荐框架（GPT4Rec）

> 课程引用的生成式个性化推荐框架，用用户行为历史生成语义 Query。

## 是什么

第十四章材料引用题名为 “A Generative Framework for Personalized Recommendation and User Interests Interpretation” 的 GPT4Rec，并将其思路概括为由用户行为历史生成中间语义层，再以 Query 检索匹配商品。本页只按课程引用记录，论文细节未独立核验。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 材料给出的全称 | GPT4Rec: A Generative Framework for Personalized Recommendation and User Interests Interpretation | EXTRACTED〔14.5 §2方案1〕 |
| 材料概括的方法 | 根据用户行为历史生成意图 Query，再召回匹配商品 | EXTRACTED〔14.5 §2方案1〕 |
| 来源数量 | 单源 | EXTRACTED |

## 素材中的定位

- 输入行为历史、产中间意图Query后仍检索商品，不是直接凭空生成商品清单；职责与 [[LLM辅助特征与端到端推荐模型的选择]] 对照，接入主线 [[LLM辅助推荐系统的特征构建与链路接入]]。课中没有基座型号/训练/检索器细节，不因名字含GPT4认必用GPT-4。〔[[AI产品经理知识星球第十四章-14.5LLM电商推荐]] §2方案1；后句缺口INFERRED〕

- 被用作“生成 + 检索”融合语义理解与推荐系统结构的例子；不代表课程已验证其线上效果。EXTRACTED〔14.5 §2方案1〕

## 出现记录

单源：该名称仅在第十四章电商推荐材料中出现。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第十四章-14.5LLM电商推荐]] | 通过用户行为历史生成用户意图 Query，再检索匹配商品。 | 〔14.5 §2方案1〕 |

## 生命周期

当前状态：未知（unknown）。依据：材料只给出题名和简要方法概述，未核验论文发表、代码或项目维护状态。最近变动：素材未提供。

## 相关

- [[LLM辅助推荐系统的特征构建与链路接入]]
- [[AI产品经理知识星球第十四章-14.5LLM电商推荐]]

- [[LLM辅助特征与端到端推荐模型的选择]]：与该同源页共享来源证据，并补足相邻链路。
