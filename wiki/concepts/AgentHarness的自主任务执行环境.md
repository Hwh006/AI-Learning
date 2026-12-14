---
type: concept
title: "AgentHarness的自主任务执行环境"
concept_type: "架构"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
tags: ["Agent开发", "Harness", "自主任务", "上下文管理", "工具权限", "Agent Loop"]
---

# AgentHarness的自主任务执行环境

> 让模型围绕目标自主推进任务，同时提供循环、上下文、文件、规划和权限等外围运行支持。

## 是什么

EXTRACTED：Agent Harness在视频中是围绕模型的一整套执行系统。基础是模型思考、提出工具调用、获得工具结果后继续判断的循环；在此之上组织上下文、规划、文件与工具权限等能力。它让开发者可以复用较完整的执行机制，再按业务扩展。[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>)

这个抽象与[[AgentFramework的基础能力封装]]、[[AgentRuntime的状态与可恢复执行]]的关系见[[Agent开发架构的分层与组合]]；具体项目的对象和代码层次仍须分别核对，不能把“围绕模型的系统”理解为一个通用固定类结构。

## 有什么用

有些目标无法在开发前枚举全部执行路径。公司研究可能根据刚发现的信息调整搜索、补查证据、决定是否写代码分析，再整理报告。如果模型自主连续执行许多步，工程问题也从“能不能调工具”扩展到上下文增长、中间结果保存、何时委派、何时停止和工具权限等。Harness用一套运行机制承接这些问题。[Agent开发架构转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:21>)；[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>)

## 怎么运作

### 目标驱动的循环

任务给出目标，模型根据当前信息判断下一步；需要工具时由执行系统调用并返回结果，模型再据新结果决定是否继续或收束。路径可以随结果调整，而不是要求开发者先列全分支。模型的自主性描述不等于宿主失去执行边界，也不意味着无需保存状态。[Agent开发架构转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:21>)；[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>)

### 循环之外的外围支持

| 问题 | 视频中强调的职责 | 不能据此推定的实现 |
|---|---|---|
| 上下文越跑越长 | 管理上下文与压缩相关机制 | 没有统一的压缩算法、预算或触发阈值 |
| 文件与中间结果放哪里 | 文件系统与中间产物组织 | 没有统一目录、持久化后端或隔离合同 |
| 任务如何展开 | 规划与必要的子Agent调用 | 没有规定所有任务必须多Agent或固定规划形式 |
| 哪些工具动作能执行 | 工具权限及运行控制 | 没有所有项目一致的授权、审批或沙箱保证 |
| 何时结束 | 明确停止与继续的运行判断 | 没有给出通用停止算法或成功判据 |

左列问题和职责来自作者讲解，右列是对本素材没有提供的信息的明确限定。[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>)；[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>)

### 公司研究例子

模型自主决定先查哪些公司产品资料、哪些信息待验证、是否代码分析以及报告组织。它说明任务计划会随发现变化；不证明所有搜索结果正确，也不构成一个已上线公司研究项目。[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>)

## 怎么用

INFERRED：先确认任务是否需要开放探索，再核对现成Harness默认提供的执行方式、上下文策略、文件后端、工具边界是否匹配业务。要补工具、换策略还是改Loop，是不同层次的改动。[[预制执行机制与开放核心改造的Harness选择]]给出默认机制与控制权的取舍；选定后进入[[Agent插件扩展SDK嵌入与源码改造的选择方法]]判断插件、SDK或源码路径，不能把“拥有自己的产品”直接等同于重写Harness。

## 适用场景

作者优先把它用于自主探索、持续执行的复杂任务。如果只需基础接入或严格的流程和状态控制，Framework/Runtime仍有价值。现成Harness符合需要时可提高开发起点；开放控制权越大，团队也承担更多设计、调试和维护。[Agent开发架构转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:29>)；[Agent开发架构转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:31>)；[Agent开发架构转写稿，第 85 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:85>)；[Agent开发架构转写稿，第 97 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:97>)

## 容易混的点

- Harness与Loop：Loop是核心循环，Harness还包括上下文、工具、文件、权限等外围支持；不能只用一段循环代码证明整套运行能力。[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>)
- Harness与长期助手产品：[[OpenClaw]]、[[Hermes Agent]]在视频里还整合渠道和调度，不只是Harness；[[Claude Agent SDK]]与[[Deep Agents]]是复用执行能力的另外起点。[Agent开发架构转写稿，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:37>)；[Agent开发架构转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:39>)；[Agent开发架构转写稿，第 47 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:47>)；[Agent开发架构转写稿，第 67 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:67>)
- 支持扩展不等于核心任意可改：[[Pi Agent]]的小内核、[[DeepSeek Harness]]的Loop插件化与预制控制点有不同边界，不能一概称“更灵活”。[Agent开发架构转写稿，第 57 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:57>)；[Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>)；[Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>)

## 失效边界

本页只承接1条视频中的抽象说明，没有实际部署、压力测试或可靠性数字。上下文、文件、权限、规划、子Agent和停止只是职责线索，不能升级成每个当前项目全部具备的默认能力。产品版本、许可、价格与适用的部署合同仍未核；标题中的2028按原题保留，不当发布年。

## 来源与证据

| 来源与位置 | 提供的说法 | 置信度 |
|---|---|---|
| [Agent开发架构转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:21>)；[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>) | 非预枚举任务与自主性带来的外围工程问题 | EXTRACTED |
| [Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>) | 模型工具循环与完整执行系统定义 | EXTRACTED |
| [Agent开发架构转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:29>)；[Agent开发架构转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:31>)；[Agent开发架构转写稿，第 85 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:85>)；[Agent开发架构转写稿，第 97 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:97>) | 开发起点、适用条件与控制权代价 | EXTRACTED |

原文及专名误差见[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]；选择和接口核对动作已标为INFERRED，不是本轮实现结果。

## 相关

- [[Agent开发架构的分层与组合]]：三层组合关系。
- [[AgentRuntime的状态与可恢复执行]]：状态与恢复的独立职责。
- [[Agent开发起点与控制权的选型方法]]：任务与底座选择。
- [[预制执行机制与开放核心改造的Harness选择]]：默认机制与开放控制权取舍。
- [[Agent插件扩展SDK嵌入与源码改造的选择方法]]：选定后如何接入。
- [[Deep Agents]]：视频中的组合实例。
