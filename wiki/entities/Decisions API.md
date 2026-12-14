---
type: entity
title: Decisions API
aliases: [OpenAI Decisions API]
entity_type: 产品
sources: [sources/2026-10-30-OpenAI Decisions API客服消息分流示例.md, sources/2026-11-11-OpenAI连续语音SOP与业务状态控制示例.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [Decisions API, 客服路由, 分类样本, 转写触发, 条件标签]
---
# Decisions API

> 官方示例中用于分类及实时转写信号判断的具名接口。

## 是什么

本页按教程正式名登记Decisions API；只以本文说明限定能力/用途，没有另核外链实现和当前可用性。

## 关键事实

| 属性 | 值与范围 | 来源 |
|---|---|---|
| 接口 | POST https://api.openai.com/v1/decisions | 原文开篇/§2 |
| 模型 | gpt-6-luna，本文时点称唯一支持 | 原文开篇 |
| 题型 | choice无序、predicate条件、score有序 | 原文§2 |
| 返回 | choice、per-choice probabilities、独立confidence，可拒答 | 原文§3—4 |
| 性能 | 约10倍由guide转述，本文未测 | 原文开篇 |

## 素材中的定位

- 明确四类责任的客服消息路由；只输出建议未接工单。〔OpenAI Decisions API客服消息分流示例 §2. Inspect the choice question and request〕

外·新增语音SOP示例：Decisions监控`needs_backend_v1`和`condition_v1`，标签随新词更新；原生交接迟到时可触发后台解释，但不授权保存、也不重复保存。详见 [[实时语音交接的去重过期淘汰与回执恢复]] 和 [[ATS可用时间访谈的答案保存与确认方案]]。[Build a voice agent that follows an SOP，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:237>) [Build a voice agent that follows an SOP，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:240>)

## 出现记录

两篇独立官方示例分别描述客服分类与实时转写触发；均保留各自范围，未核读的外链不计独立佐证。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-10-30-OpenAI Decisions API客服消息分流示例]] | 明确四类责任的客服消息路由；只输出建议未接工单 | §2. Inspect the choice question and request |

| [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]] | 转写标签可更新，恢复迟到handoff；触发不等于写入授权 | [Build a voice agent that follows an SOP，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:237>) |

## 生命周期

当前状态 `unknown`，指未独立核实实时服务/版本或完整数据的当前状态。2026-10-27文章提供上述描述，本页保留该时点范围，不声称当前访问、定价或许可变更已经验证。

## 相关

- [[2026-10-30-OpenAI Decisions API客服消息分流示例]]
- [[银行客服消息的四队列分类与人工复核示例方案]]
- [[分类接口结果的校验拒答与人工复核方法]]

- [[按承接团队定义分类队列与相邻意图边界的方法]]

- [[ATS可用时间访谈的答案保存与确认方案]]：实时转写信号的应用实例。
- [[实时语音交接的去重过期淘汰与回执恢复]]：信号去重与状态检查。
