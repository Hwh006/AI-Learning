---
type: concept
title: "Agent开发架构的分层与组合"
concept_type: "架构"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
tags: ["Agent开发", "Framework", "Runtime", "Harness", "架构演进"]
---

# Agent开发架构的分层与组合

> 以基础能力、可恢复执行和自主任务环境三个层次理解开发起点，并说明它们如何组合。

## 是什么

EXTRACTED：视频用Framework、Runtime、Harness描述Agent开发抽象的演进。Framework把模型、工具、知识与数据等基础能力封装起来；Runtime进一步管理多步执行的顺序、分支和状态；Harness围绕自主任务循环提供更完整的上下文、文件、权限等运行支持。三者分别回答不同工程问题，不是三个只能择一的产品类别。[Agent开发架构转写稿，第 13 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:13>)；[Agent开发架构转写稿，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:19>)；[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>)；[Agent开发架构转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:27>)

本页只讲层次和组合；每层的完整机制分别进入[[AgentFramework的基础能力封装]]、[[AgentRuntime的状态与可恢复执行]]和[[AgentHarness的自主任务执行环境]]。[[智能体运行时的组装执行与记录]]保留具体源码中Agent、Loop、Turn、Session等对象的组装执行，不把作者的三层抽象与某项目内部类逐个等同。

## 有什么用

这套区分帮助看清自己还缺的是基础接入、执行治理，还是自主任务的整套运行环境。同样叫“开发Agent”，订单查询、需要中断恢复的选品任务、自主研究公司的系统，可能需要不同开发起点；如果只比较框架名称和功能数量，就容易把没有用到的复杂机制一并引入。[Agent开发架构转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:15>)；[Agent开发架构转写稿，第 17 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:17>)；[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>)；[Agent开发架构转写稿，第 99 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:99>)

## 怎么运作

### 三层各自补什么

| 层次 | 主要解决的问题 | 作者强调的能力 | 原文例子及边界 |
|---|---|---|---|
| [[AgentFramework的基础能力封装|Framework]] | 每个应用都重复接模型、工具、知识输入 | 调用封装、工具接入、数据处理、结果回填 | 订单查询接接口和提示规则；没有因此保证持久状态恢复。[Agent开发架构转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:15>) |
| [[AgentRuntime的状态与可恢复执行|Runtime]] | 复杂任务如何按流程推进并保留进度 | 顺序/分支、状态保存、暂停确认、中断恢复 | 选品任务读取信息、库存价格佣金、评分和输出；状态具体怎么保存仍取决于实现。[Agent开发架构转写稿，第 17 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:17>)；[Agent开发架构转写稿，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:19>) |
| [[AgentHarness的自主任务执行环境|Harness]] | 开放任务让模型自主探索时，整套运行如何被支撑 | Loop、上下文、规划、文件、权限、子Agent与停止 | 公司研究的搜索和分析步骤不完全预列；自主不等于取消边界。[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>)；[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>) |

### 组合而非淘汰

作者以[[Deep Agents]]复用LangChain基础循环和LangGraph状态恢复为例：较完整的运行系统可以建立在基础组件和持久执行之上。封装层次升高，变化的是开发者从哪里开始、哪些机制已被提供，而不是低层职责消失。2022/2023、2024、2025是作者给出的历史节点，本轮未独立核验发布史。[Agent开发架构转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:27>)；[Agent开发架构转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:29>)；[Agent开发架构转写稿，第 47 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:47>)

## 怎么用

先用层次区分问题：基础工具已连通但流程失败后无法续接，缺口偏执行状态；流程能恢复但自主长任务的上下文、文件、权限无法组织，缺口偏Harness。此处是按职责定位缺口的INFERRED使用方式，不是所有项目必须采用的固定分层。具体选型步骤见[[Agent开发起点与控制权的选型方法]]，现成机制与开放控制权的取舍见[[预制执行机制与开放核心改造的Harness选择]]。

## 适用场景

适合解释某个底座帮开发者完成了什么，以及复杂性来自接入、执行状态还是自主运行。任务简单时Framework依然有价值；要求严格流程和状态时Runtime仍可作为起点；需要自主探索且持续执行时再评估Harness。一个系统可以同时包含这些职责。[Agent开发架构转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:31>)；[Agent开发架构转写稿，第 95 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:95>)；[Agent开发架构转写稿，第 97 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:97>)

## 容易混的点

- 演进不等于淘汰：组合关系说明新层仍可能复用旧层。[Agent开发架构转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:27>)；[Agent开发架构转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:29>)
- 场景分类不等于架构层次：综合任务、编码、长期助手说的是默认优化；DeepSeek的插件化又是控制权设计轴。七项目事实从[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]进入，不把分类当排他能力边界。[Agent开发架构转写稿，第 33 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:33>)；[Agent开发架构转写稿，第 35 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:35>)；[Agent开发架构转写稿，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:37>)
- “Runtime”职责不等于某个源码对象：本页是抽象解释，[[智能体运行时的组装执行与记录]]才展开具体项目的Loop、Session与事件记录。

## 失效边界

本页依据1条视频的作者解释，不是经过验证的统一行业标准。没有给暂停恢复、权限、停止或上下文压缩的通用API、故障率和成本数字；不能据职责表认定某个当前版本全部支持。标题2028不用于认定发布年，作者分期也保留未核状态。

## 来源与证据

| 来源与位置 | 提供的说法 | 置信度 |
|---|---|---|
| [Agent开发架构转写稿，第 11 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:11>)；[Agent开发架构转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:27>)；[Agent开发架构转写稿，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:29>) | 三阶段、相互复用与开发起点的变化 | EXTRACTED |
| [Agent开发架构转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:15>)；[Agent开发架构转写稿，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:19>)；[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>) | 三层的核心职责与例子 | EXTRACTED |
| [Agent开发架构转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:31>)；[Agent开发架构转写稿，第 95 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:95>)；[Agent开发架构转写稿，第 97 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:97>) | 简单任务、严格流程和自主复杂任务的使用条件 | EXTRACTED |

完整原话与未核事项见[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]；正文中把职责用于诊断缺口的做法已标为INFERRED。

## 相关

- [[AgentFramework的基础能力封装]]：基础能力的独立说明。
- [[AgentRuntime的状态与可恢复执行]]：执行流、状态和恢复。
- [[AgentHarness的自主任务执行环境]]：自主任务的完整运行支持。
- [[Agent开发起点与控制权的选型方法]]：按任务与控制需求选型。
- [[Deep Agents]]：视频所用的组合例子。
