---
type: entity
title: 规范框架（OpenSpec）
tags: ["OpenSpec", "spec", "delta", "change"]
sources: ["sources/2026-09-16-货拉拉AI编码组织提效实践.md"]
status: draft
aliases: ["OpenSpec", "Fission-AI OpenSpec"]
entity_type: 工具
lifecycle: unknown
corroboration: 单源
---

# 规范框架（OpenSpec）

> 文章采用的规范增量框架，以change与Delta追溯存量变更。

## 是什么

本文将OpenSpec（Fission-AI）描述为spec/delta结构：先约定要造什么，每次变更一个change目录，以Delta记录存量增量。这里只登记2026-09-16文章描述，不作官方最新功能清单。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 文中归属 | Fission-AI | EXTRACTED〔货拉拉AI编码实践 §开篇〕（原文四、第二阶段） |
| 载体 | spec / delta；每次变更一个change目录 | EXTRACTED〔货拉拉AI编码实践 §开篇〕（原文四、第二阶段） |
| 用途 | 存量工程变更追溯 | EXTRACTED〔货拉拉AI编码实践 §开篇〕（原文四、第二阶段） |

## 素材中的定位

- 货拉拉大量存量代码需要追溯每次增量，因此采用其结构；其与Skill方法载体的联合使用见 [[OpenSpec与Superpowers的职责边界]]。 **EXTRACTED**〔货拉拉AI编码实践 §开篇〕（原文四、第二阶段）

## 出现记录

单源：本页仅登记这篇文章，其余素材未提及该对象的独立事实。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-09-16-货拉拉AI编码组织提效实践]] | 文章采用的规范增量框架，以change与Delta追溯存量变更。 | 〔货拉拉AI编码实践 §开篇〕（原文四、第二阶段） |

## 生命周期

当前状态：未知（unknown）。依据：单一2026-09-16文章证明当时在该案例中的使用/描述，未核实2026-10-07生产状态或最新版本。最近变动：素材未提供版本变更、改名或停用信息。

## 相关

- [[OpenSpec与Superpowers的职责边界]]
- [[规范驱动开发与增量变更（SDD）]]
- [[AI编码规范驱动与研发工作台设计方案]]
