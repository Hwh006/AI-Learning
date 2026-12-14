---
type: comparison
title: OpenSpec与Superpowers的职责边界
tags: ["OpenSpec", "Superpowers", "Delta", "Skill"]
sources: ["sources/2026-09-16-货拉拉AI编码组织提效实践.md"]
status: draft
comparison_type: partition
---

# OpenSpec与Superpowers的职责边界

> 本文用OpenSpec承接存量变更追溯，用Superpowers承接可执行工程方法，两者共同进入研发流程。

## 对比表

| 维度 | OpenSpec | Superpowers | 判据 |
|---|---|---|---|
| 核心对象 | 要造什么及本次对存量的增量 | 人和AI按什么工程方法工作 | 当前缺口是变更内容/追溯，还是执行方法/团队培养 |
| 组织载体 | change目录、spec/delta | 一组SKILL.md | 待维护资产是变更差异，还是可反复运行的方法 |
| 文中约束 | 每次变更追溯到增量 | 不澄清不编码、2–5分钟任务、红绿重构TDD | 需要检查变更归属，还是方法步骤是否遵循 |

## OpenSpec的适用边界

大量存量代码需要把改动追溯到变化时，文章采用 [[OpenSpec]] 的结构。这里不据单篇文章宣布其当前全部能力；目录与Delta只是本文登记的使用方式。**EXTRACTED**〔货拉拉AI编码实践 §开篇；四〕

## Superpowers的适用边界

要把工程实践变成上千人可以照着执行的方法时，文章采用 [[Superpowers]] 的Skill载体。2–5分钟与TDD为作者对该方法集的描述，不是所有任务都必须同样切分的全局规则。**EXTRACTED**〔货拉拉AI编码实践 §开篇；四〕

## 边界规则

- 若需要回答“这次改什么、相对存量增加什么”，归spec/delta与变更追溯职责。
- 若需要回答“先澄清什么、怎样拆任务、怎样验证实现”，归可执行Skill方法职责。
- 共存接口：执行方法读取约定和增量任务，产出的实现与审查结果回到相应变更；货拉拉又接入PMIS需求、自动召回、评分回写和Trace。两者在 [[规范驱动开发与增量变更（SDD）]] 的产物链中互补。职责接口的抽象表述为 **INFERRED**，采用两者与四项系统整合是原文 **EXTRACTED**。

原文采用互补职责，没有公布排他选择条件。比较限于作者说明；框架能力与版本仍需依官方资料核实。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 核心对象 | [[2026-09-16-货拉拉AI编码组织提效实践]]〔货拉拉AI编码实践 §开篇；四、OpenSpec/Superpowers表及采用原因〕 | INFERRED |
| 组织载体 | 〔货拉拉AI编码实践 §开篇；四、对比表〕change目录、spec/delta与SKILL.md | EXTRACTED |
| 文中约束 | 〔货拉拉AI编码实践 §开篇；四、对比表〕每次变更及2–5分钟、TDD | INFERRED |

## 相关

- [[OpenSpec]]
- [[Superpowers]]
- [[规范驱动开发与增量变更（SDD）]]
- [[AI编码规范驱动与研发工作台设计方案]]
