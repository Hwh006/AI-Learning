---
type: "comparison"
title: "预制执行机制与开放核心改造的Harness选择"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
comparison_type: "select"
tags: ["Harness", "技术选型", "控制权", "上下文策略"]
---

# 预制执行机制与开放核心改造的Harness选择

> 默认循环、上下文和工具机制已满足任务时，优先复用预制机制；必须改变内部策略或执行核心时，才选择开放对应层的实现并承担维护。

A指以Claude Agent SDK为例的预制执行机制及有限控制点；B指以Deep Agents、Pi或DeepSeek Harness为例，开放所需策略、扩展、核心插件或源码的路径。B内部层次不同，本页不把它们视为同一接口合同。比较的是同一任务应采用的开发起点，不是给七个项目排总分。

此处比较[[AgentHarness的自主任务执行环境]]的默认机制与控制权；Framework、Runtime和Harness的组合关系见[[Agent开发架构的分层与组合]]，不将架构层次与某产品内部模块等同。

## 对比表

| 维度 | A：复用预制执行机制 | B：开放所需策略或核心改造 | 判据 |
|---|---|---|---|
| 默认工作方式 | 接受现成循环、会话、上下文等，再加业务工具与控制点 | 选择可组合的策略/后端，或从小内核继续组织 | 目标任务能否在默认机制和已确认扩展接口内完成 |
| 上下文策略 | 可补提示/上下文、在控制点介入，视频不主张可任意接管组装压缩 | Deep Agents中间件等允许替换相应处理策略 | 是否必须改变压缩或调用前上下文处理本身，而非仅新增一段信息 |
| 执行核心 | 不以任意替换完整Loop为目标 | Pi可深改源码，DeepSeek Harness将Loop作为可替换插件 | 必要机制差异是否落在公开接口不能表达的Loop核心 |
| 存储与执行环境 | 本视频没有给A的完整后端替换合同，不能断言全无此能力 | 视频明确强调Deep Agents可组合本地文件、远程执行与持久存储 | 特定客户的存储/执行要求能否由已核实接口支持；未核实则先取证 |
| 团队维护投入 | 在认可预制机制时减少基础系统设计 | 需自行选择组合、调试并维护所改层 | 是否确有控制缺口且团队愿意持续承担相应决策与维护 |
| 产品入口 | 可用SDK做自己产品，拥有UI不要求换内核 | 自有UI也能嵌入开放底座；深改内核是额外理由 | 判断依据应是执行机制缺口，不能仅是要自有界面/用户管理 |

## A的适用边界

已认可[[Claude Agent SDK]]在视频描述的默认工作方式，需求主要是业务工具、Hook和提示等控制点时，A可让开发从较完整起点开始。若任务必须采用完全不同的Loop或完整接管压缩，而现有接口不支持，A不再满足该条件。作者对初学者的推荐是意见，不是成功率或生产成熟度证明。[Agent开发架构转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:39>) [Agent开发架构转写稿，第 41 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:41>) [Agent开发架构转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:43>) [Agent开发架构转写稿，第 45 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:45>)

## B的适用边界

只改策略或环境时先看[[Deep Agents]]等对应层；想从轻量循环组织工作方式时看[[Pi Agent]]；确需替换核心Loop时核对[[DeepSeek Harness]]的插件边界或源码路径。开放某一层并不等于每层都可随意换，且不能忽略新增设计调试维护。[Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) [Agent开发架构转写稿，第 51 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:51>) [Agent开发架构转写稿，第 53 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:53>) [Agent开发架构转写稿，第 59 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:59>) [Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>) [Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>) [Agent开发架构转写稿，第 85 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:85>)

## 怎么选

1. 若代表任务的必要机制均已由默认能力或公开控制点覆盖，优先选A，不为“更自由”单独承担核心改造。
2. 若已确定必须替换上下文策略或执行/存储后端，而A的已核实接口无法满足，则选开放该层的B；不因此直接进入源码。
3. 若必要差异确实是Loop本身且现有接口无法表达，则选可替换Loop插件或可维护源码的B，具体接法见[[Agent插件扩展SDK嵌入与源码改造的选择方法]]。
4. 若理由只是要自己的UI、用户和业务系统，不能推出需要改核心；先选满足执行要求的SDK复用路径。
5. 若候选的实际接口尚未核实，则先取证该缺口，不能把“未讲到”推成“不支持”。任务本身仅需接入或严格状态流时，退回[[Agent开发起点与控制权的选型方法]]判断Framework/Runtime，避免强行二选一Harness。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 默认工作方式 | EXTRACTED：作者以默认机制与控制权区分选型。[Agent开发架构转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:39>) [Agent开发架构转写稿，第 53 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:53>) [Agent开发架构转写稿，第 83 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:83>) [Agent开发架构转写稿，第 99 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:99>) | INFERRED |
| 上下文策略 | EXTRACTED：Claude控制点与Deep Agents策略替换的对比；“是否必须改策略”是INFERRED操作化。[Agent开发架构转写稿，第 41 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:41>) [Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) | INFERRED |
| 执行核心 | EXTRACTED：Pi源码和DeepSeek Loop插件；不可把两条实现路径混成一种。[Agent开发架构转写稿，第 59 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:59>) [Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>) [Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>) [Agent开发架构转写稿，第 93 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:93>) | INFERRED |
| 存储与执行环境 | EXTRACTED仅确认作者对Deep Agents的描述；A未提供合同，取证规则为INFERRED。[Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) [Agent开发架构转写稿，第 51 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:51>) | INFERRED |
| 团队维护投入 | EXTRACTED：灵活性增加决策、开发和维护；没有成本数字。[Agent开发架构转写稿，第 51 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:51>) [Agent开发架构转写稿，第 53 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:53>) [Agent开发架构转写稿，第 85 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:85>) | INFERRED |
| 产品入口 | EXTRACTED：独立产品可以SDK嵌入，不等于自写Harness。[Agent开发架构转写稿，第 87 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:87>) [Agent开发架构转写稿，第 91 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:91>) [Agent开发架构转写稿，第 95 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:95>) | INFERRED |

完整原话与ASR专名边界见[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]。本页没有当前版本测试数据，不作性能、价格或开源许可比较。


## 相关

- [[Agent开发起点与控制权的选型方法]]：先看任务结构是否需要Harness。
- [[Agent插件扩展SDK嵌入与源码改造的选择方法]]：选定底座后区分插件、SDK与源码。
- [[Claude Agent SDK]]：预制执行机制的代表。
- [[Deep Agents]]：策略与环境组合的代表。
- [[Pi Agent]]：小内核与扩展。
- [[DeepSeek Harness]]：核心Loop插件化。
