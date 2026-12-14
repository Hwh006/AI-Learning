---
type: note
title: Agent裁判的人工校准与训练评测隔离方法
tags: ["Agent-as-a-Judge", "人工校准", "reward judge"]
status: draft
sources: ["sources/2026-10-09-淘宝直播数字人Harness感知训练实践.md"]
note_type: methodology
author: human
version: 1
searchable: true
created: 2026-10-13
---

# Agent裁判的人工校准与训练评测隔离方法

> 裁判承担业务事实验证时，把裁判自身的迭代、人工尺度和训练/测试隔离一并核对。

## 本组知识点目录

- [[Harness非训练迭代与回归早停方法]]：Harness改动如何回归。
- [[动态Harness训练数据与故障恢复设计方法]]：训练数据与故障环境。
- 当前页：Judge Harness校准和角色/数据隔离。
- [[低并发Agent的MTP适配与推理长度控制方法]]：部署时质量与延迟同测。

## 适用场景与问题

不是只看“回答像不像对”，而要校验商品信息、虚假承诺和观众意图时，作者把Judge也做成Agent：Skills承载评分规则，Tools核验商品事实，Hooks检查过程。本文3个模型投票打分，不能把一个模型分数当多数投票结果。EXTRACTED。〔外·淘宝直播HAT §图7 Judge Agent自进化过程〕

## 人工标签先作为校准参照

多位标注员独立标注合规处理后的真实交互，再分析Judge与人分歧，修改裁判Harness并重新校准。Accuracy二值，惩罚事实错误、无依据商品声明与虚假承诺；Effectiveness取0/0.5/1，看是否满足意图和提供信息。EXTRACTED。〔外·淘宝直播HAT §▐5.1 Benchmark介绍〕

INFERRED：同一条保留输入、工具证据、人工标签、Judge标签、分歧理由与配置版本，先检查证据和尺度，再改规则。若分歧源于人标规则不一致，不能靠增加Judge提示强行追某一标签。已有[[在线评测人工校准与四层归因方法]]更详细区分数据、Prompt、Rubric和Agent问题；该页来自购物助手，不能把其SQL和在线调度写成本数字人项目实现。

## 用独立数据和角色防止调优结果冒充验收

作者明确reward judge与最终评测judge不能是同一个模型，校准集只用于Judge校准，不用于模型评测。Judge校准集同时用于Harness非训练优化；因此测试集更需分离。T1真实业务、T2 Harness变体、T3生成多样场景、T4通用IFEval互补；1500条进化实验则500开发/1000测试。EXTRACTED。〔外·淘宝直播HAT §图7 Judge Agent自进化过程〕 〔外·淘宝直播HAT §图8 HAT模型在Harness更新后能直接follow新的指令，Fixed-Harness SFT模型则表现较差〕

INFERRED：登记每份数据用于训练、Judge校准、Harness开发还是最终测试，并核查版本和去重；本文给出原则没有泄漏审计实现。裁判强度、数据用途与多数投票策略都属于评测配置，不能只记录业务模型checkpoint。

## 怎样判断校准有效

原文Accuracy一致率81.54→90.46%，Effectiveness63.70→82.2%。这测的是和人一致，不是业务Agent准确率。图img_018的曲线与星标多数投票需区分，不能把每轮单Judge曲线和最终投票混成一种评法。正文说6轮，图横轴到17，已在[[2026-10-09-淘宝直播数字人Harness感知训练实践]]登记冲突，不能宣布“6轮达到最终结果”已核实。EXTRACTED及冲突记录。

## 完成判据与失效边界

能够回读每种评分的尺度、人工对照、校准用途和最终评测角色。INFERRED：分Accuracy与Effectiveness报告错检/漏检或分歧分布，不能只报综合一致率掩盖业务风险。作者未给人标规模、投票平局处理、置信区间或生产统一门槛；90.46%不能照搬为所有Judge验收标准。实例见[[直播数字人互动与动态Harness训练设计方案]]。

## 来源与版本

依据[[2026-10-09-淘宝直播数字人Harness感知训练实践]]，局部动作EXTRACTED；记录与检查连接INFERRED。关联旧在线评测页仅作读者入口，不凑多源结论；draft。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-10-13 | 裁判Harness、人工一致率、角色和数据隔离 | 本实例有独立校准与评测边界 |
