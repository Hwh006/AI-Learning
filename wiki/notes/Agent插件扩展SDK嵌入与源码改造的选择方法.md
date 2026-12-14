---
type: "note"
title: "Agent插件扩展SDK嵌入与源码改造的选择方法"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
note_type: "methodology"
author: "human"
version: 1
searchable: true
created: "2026-11-09"
tags: ["插件扩展", "SDK嵌入", "源码改造", "Pi Agent"]
---

# Agent插件扩展SDK嵌入与源码改造的选择方法

> 已经看中一个Agent底座时，按要交付的产品形态和机制改动，选择插件扩展、SDK嵌入或源码改造。

## 本组知识点目录

[[Agent开发起点与控制权的选型方法]]先解决选哪个开发起点；当前页只解决选定之后怎么接。例子使用[[Pi Agent]]，不意味着所有项目都提供同样的三套接口。

三种接法讨论的是[[AgentHarness的自主任务执行环境]]的使用目标，而非三层架构演进本身；抽象关系从[[Agent开发架构的分层与组合]]回读。

## 先说明要改变的对象

EXTRACTED：作者分三种目标：扩展现有Agent、把能力嵌入自己的产品、深改核心机制。插件、SDK、源码分别回答不同问题，拥有自己的产品不等于自研Harness。[Agent开发架构转写稿，第 87 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:87>) [Agent开发架构转写稿，第 93 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:93>) [Agent开发架构转写稿，第 95 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:95>)

INFERRED：把“我要自己的Agent”改写为明确的对象和交付物：用户继续在原CLI工作，只增加一个动作？用户进入自己的界面，由业务系统调度Agent？还是现有循环无法表达必须执行的控制逻辑？同时出现多个目标时可组合接入，不能只用产品名字或“自主可控”选最深层改造。

## 保留现有产品，用插件或Skill补能力

EXTRACTED：若继续用Pi CLI，仅要加代码检查或生成PR描述，作者建议通过Extensions/Skills补功能；产品主体还是Pi。扩展还可在工具前后介入、处理上下文或压缩，并覆盖工具实现，但不据此认为整个核心Loop已换成自己的一套。[Agent开发架构转写稿，第 57 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:57>) [Agent开发架构转写稿，第 89 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:89>)

INFERRED：先列新增行为的输入、何时触发、工具结果怎样进入原流程，再核对公开扩展点。能在现有产品中实现且不用接管会话/循环，就在这一层完成。若缺的是自己的产品入口和业务状态，继续堆插件不能代替SDK集成；若缺的是底层循环语义，则需明确接口到底拦在哪里，不能把扩展接口不足归因于提示词不够长。

## 独立产品，用SDK复用执行底座

EXTRACTED：视频假设创业团队做自己的编程产品，已有界面、用户管理和业务逻辑，需让Agent读写代码、运行命令和测试。作者建议用Pi SDK接入自己产品，不从零写核心。这个创业团队是解释性场景，并非用户经历。[Agent开发架构转写稿，第 91 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:91>) [Agent开发架构转写稿，第 95 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:95>)

INFERRED：由自己的产品承接用户入口、业务任务和结果呈现，核对SDK能否提供所需会话、工具与执行调用。保存的是接口和责任划分，不是把CLI换皮就宣布拥有完整调度、记忆、权限系统。若业务目标能在公开接口中完成，维持复用；若需要的内部策略无法通过接口表达，转到下一分支核实缺口。

## 核心行为不适配，才进入源码或可替换内核

EXTRACTED：若Pi原循环根本不适合目标执行机制，作者才谈直接改开源代码；这不是普通加工具或做自己UI所必需的步骤。[Agent开发架构转写稿，第 59 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:59>) [Agent开发架构转写稿，第 93 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:93>)

更深控制也不总是“fork源码”：[[DeepSeek Harness]]在本材料中连Loop都作为插件替换，而Pi强调保留小内核、通过扩展或源码进入。[Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>) [Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>) 因而应在[[预制执行机制与开放核心改造的Harness选择]]区分策略模块、核心插件与源码分叉，不能把开放程度写成一个二元开关。

INFERRED：先写出公开接口不能完成的最小机制差异，再核对能否用可替换组件实现。只有差异确实落在不可扩展核心且仍决定任务能否完成，才承担源码维护；否则回到插件或SDK。改动后需检查原工具结果回填、暂停恢复与会话行为是否仍满足自己的任务合同，本轮未运行这些项目来证明兼容。

## 失效边界

三种接法是目标到层次的判断，不是必经升级阶梯。SDK也可能暴露扩展接口，插件化架构也有不可任意改变的契约；如果实际项目没有某种接口，本页不会使它凭空具备。视频没有具体SDK函数、版本、调用示例或维护成本数据，落地前需核实对应版本。

## 来源与证据

[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]的“三种接入目标”及Pi、DeepSeek Harness摘录支撑EXTRACTED内容；需求拆解、接口缺口核验和改后验证为INFERRED，不能作为视频作者已完成实践。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-09 | 用三类交付目标区分扩展、嵌入和核心改造 | 区分开发目标；本次补概念入口和逐行引用，行动规则不变 |
