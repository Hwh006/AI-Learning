---
type: entity
title: gpt-6.1-terra
status: draft
sources: [sources/2026-11-11-OpenAI连续语音SOP与业务状态控制示例.md]
tags: ["gpt-6.1-terra", "连续语音", "SOP"]
aliases: []
entity_type: 产品
lifecycle: unknown
corroboration: 单源
---
# gpt-6.1-terra

> 连续语音SOP示例中的商城后端和同意审查模型。

## 是什么

本文用于Blossom商城Responses后端及独立同意核验的模型标识。 [Build a voice agent that follows an SOP，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:196>)

## 关键事实

| 属性 | 值与范围 | 来源 |
|---|---|---|
| 后端职责 | 读取商城SOP并请求业务工具 | [Build a voice agent that follows an SOP，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:196>) |
| 核验职责 | 另一次无工具调用核实际offer与完整回复 | [Build a voice agent that follows an SOP，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:155>) |
| 测试边界 | 完整SOP68/68；独立同意核验142/142，两个口径不可混用 | [Build a voice agent that follows an SOP，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:202>) [Build a voice agent that follows an SOP，第 216 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:216>) |

## 素材中的定位

- 外·商城选择理由限作者SOP测试；并不等于它承担ATS访谈Luna的工作。 [Build a voice agent that follows an SOP，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:196>)

## 出现记录

单源，仅本篇原文提供上述信息，未把配套文件算作第二来源。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]] | 商城选择理由限作者SOP测试；并不等于它承担ATS访谈Luna的工作。 | [Build a voice agent that follows an SOP，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:196>) |

## 生命周期

当前状态：unknown。此页仅登记2026-11-03文章中的对象和用法，2026-11-11归档；未独立核实时点可用性、权限、定价或版本变动，不把示例提及当成生产状态探针。

## 相关

- [[连续语音订单查询返款与损坏补发方案]]：商城实例。
- [[语音条款播报证据与同意写入门禁]]：条款与同意检查。
- [[ATS可用时间访谈的答案保存与确认方案]]：访谈职责边界。
- [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]]：原文证据。
