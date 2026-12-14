---
type: entity
title: 语义层融合问数框架（Supersonic）
tags: [Supersonic, ChatBI, Headless BI, 语义查询]
sources: [sources/AI产品经理知识星球第十四章-补充腾讯Supersonic.md]
status: draft
aliases: [Chatbi-supersonic, TencentMusic Supersonic]
entity_type: 产品
lifecycle: unknown
corroboration: 单源
---

# 语义层融合问数框架（Supersonic）

> ChatBI 与 Headless BI 融合项目，课程材料链接其开源仓库。

## 是什么

本章补充材料将 Supersonic 描述为 ChatBI 与 Headless BI 融合方案，并链接到 `github.com/tencentmusic/supersonic`。本页仅记录该课程材料中的定位；仓库当前维护状态、版本和实际能力未在本次材料中核验。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 仓库地址 | `https://github.com/tencentmusic/supersonic/tree/master` | EXTRACTED〔补充腾讯Supersonic §开篇〕 |
| 材料中的产品定位 | ChatBI + Headless BI 融合 | EXTRACTED〔补充腾讯Supersonic §2〕 |
| 材料列出的组件 | Schema Mapper、Semantic Parser、Semantic Corrector、Semantic Translator | EXTRACTED〔补充腾讯Supersonic §3〕 |
| 单源状态 | 仅本章补充材料记录 | EXTRACTED |

## 素材中的定位

- Corrector的合法/冲突/默认/成本检查及示例JSON/SQL未等价之处见 [[语义查询生成后的规则校正与放行核对方法]]，并不把最近7天默认当统一策略或认已防越权。〔[[AI产品经理知识星球第十四章-补充腾讯Supersonic]] §3〕
- 素材外只打开[官方仓库](https://github.com/tencentmusic/supersonic)核身份/About定位为ChatBI+HeadlessBI；不导入当前版本能力，不克隆、部署或运行；生命周期/生产表现仍未知。

- 用于把自然语言映射为已有业务语义，生成语义查询，再由 Semantic Layer 转成物理 SQL；具体流程见 [[ChatBI与HeadlessBI融合查询方案]]。EXTRACTED〔补充腾讯Supersonic §2–3〕

## 出现记录

当前课程证据登记此补充；相邻实例有阅读引用，不据此充作另一项独立产品效果测试。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第十四章-补充腾讯Supersonic]] | 课程材料介绍 Supersonic 的语义查询链路，并提供 TencentMusic GitHub 仓库链接。 | 〔补充腾讯Supersonic §开篇、§2–3〕 |

## 生命周期

当前状态：未知（unknown）。依据：本章课程材料给出仓库链接和产品流程描述，但未核实当前仓库维护、发布或停用状态。最近变动：素材未提供。

## 相关

- [[ChatBI与HeadlessBI融合查询方案]]
- [[ChatBI指标语义层]]
- [[ChatBI分层查询生成]]

- [[ChatBI 与自然语言数据分析]]：与该同源页共享来源证据，并补足相邻链路。

- [[AI产品经理知识星球第十四章-补充腾讯Supersonic]]：与同源页共享已登记证据，并补足相邻方法、方案或实体上下文。
