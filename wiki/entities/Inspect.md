---
type: entity
title: Inspect
tags: ["安全评测", "Inspect", "评测框架"]
sources: ["sources/2026-11-14-Anthropic强安全评测构建方法.md"]
status: draft
aliases: ["Inspect framework"]
entity_type: 工具
lifecycle: unknown
corroboration: 单源
---

# Inspect

> 英国AI Security Institute的开源评测框架，承接运行、记录与判分。

## 是什么

英国AI Security Institute的开源评测框架，承接运行、记录与判分。EXTRACTED，仅以原文介绍为范围。[Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>)

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 职责 | 英国AI Security Institute的开源评测框架，承接运行、记录与判分。 | [Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>) |
| 关系 | Petri建立在Inspect上；不是两条互斥评测路线。 | [Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>) |
| 本次证据 | 2026-11-13官方文章提及，未安装运行，也未独立检查当前版本。 | [Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>) |

## 素材中的定位

- 原文在可复现记录一节建议复用现成工具：[[Petri]]与本对象形成底层框架/上层多轮测试关系。共享运行机制不能代替有效构念、裁判和报告。[Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>) [Building strong safety evaluations，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:151>)

## 出现记录

单源，其余素材未提及本页新增事实。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-11-14-Anthropic强安全评测构建方法]] | 英国AI Security Institute的开源评测框架，承接运行、记录与判分。 | [Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>) |

## 生命周期

当前状态：unknown。2026-11-13文章说明其开源定位，2026-11-14归档；未探测当前版本、运行环境与维护状态，不把原文介绍当生产可用性检查。

## 相关

- [[Petri]]：直接工具关系。
- [[安全评测的预注册配对比较与不确定性报告方法]]：可复现配置记录。
- [[多轮安全情景模拟与整段判分方案]]：多轮测试参考实例，并非宣称其内部工具实际基于本对象。
- [[2026-11-14-Anthropic强安全评测构建方法]]：来源证据。
