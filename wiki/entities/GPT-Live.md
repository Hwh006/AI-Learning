---
type: entity
title: GPT-Live
status: draft
sources: [sources/2026-11-11-OpenAI连续语音SOP与业务状态控制示例.md]
tags: ["GPT-Live", "连续语音", "SOP"]
aliases: ["gpt-live-1"]
entity_type: 产品
lifecycle: unknown
corroboration: 单源
---
# GPT-Live

> 连续语音SOP示例中的语音对话模型。

## 是什么

本文的持续语音对话模型，聆听、发声与后台工作可重叠；gpt-live-1为会话中标明的模型标识。 [Build a voice agent that follows an SOP，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:39>)

## 关键事实

| 属性 | 值与范围 | 来源 |
|---|---|---|
| 会话职责 | 对话、打断处理、交接请求与说明返回事实 | [Build a voice agent that follows an SOP，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:39>) |
| 状态职责 | workflow由app运行，不能把对话输出当已写入 | [Build a voice agent that follows an SOP，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:39>) |
| 调用关系 | 商城交给[[gpt-6.1-terra]]，访谈由Luna解释及[[Decisions API]]辅助触发 | [Build a voice agent that follows an SOP，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:39>) |

## 素材中的定位

- 外·商城的查询转损坏与ATS逐题访谈都用它作为语音前端。 [Build a voice agent that follows an SOP，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:39>)

## 出现记录

单源，仅本篇原文提供上述信息，未把配套文件算作第二来源。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]] | 商城的查询转损坏与ATS逐题访谈都用它作为语音前端。 | [Build a voice agent that follows an SOP，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:39>) |

## 生命周期

当前状态：unknown。此页仅登记2026-11-03文章中的对象和用法，2026-11-11归档；未独立核实时点可用性、权限、定价或版本变动，不把示例提及当成生产状态探针。

## 相关

- [[连续语音订单查询返款与损坏补发方案]]：商城实例。
- [[语音条款播报证据与同意写入门禁]]：条款与同意检查。
- [[ATS可用时间访谈的答案保存与确认方案]]：访谈职责边界。
- [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]]：原文证据。
