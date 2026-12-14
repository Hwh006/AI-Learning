---
type: "entity"
title: "Deep Agents"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
aliases: ["Deep Agents"]
entity_type: "工具"
lifecycle: "unknown"
corroboration: "单源"
tags: ["Deep Agents", "LangChain", "LangGraph", "中间件", "执行环境"]
---

# Deep Agents

> 视频中可组合策略和运行后端的Agent Harness。

## 是什么

作者将其列为综合任务类Harness，强调默认执行系统与策略模块可组合；正式名称来自视频标题。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 组成 | 作者说LangChain提供Loop，LangGraph承担状态和恢复，之上组合规划、上下文、文件和子Agent | [Agent开发架构转写稿，第 47 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:47>) |
| 中间件 | 可替换压缩策略，在模型前调整上下文与工具 | [Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) |
| 运行后端 | 可按需求选择本地文件、远程代码执行与持久存储 | [Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) |
| 代价 | 环境和策略组合增加技术选择及维护 | [Agent开发架构转写稿，第 53 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:53>) |

## 素材中的定位

- EXTRACTED：面向需按客户调整数据存储或执行环境的企业Agent，作者认为后端组合更有价值；代价是要决定如何搭配执行策略和运行环境。与[[Pi Agent]]从更小内核起步不同，见[[预制执行机制与开放核心改造的Harness选择]]。本页不把中间件可换解释为所有内部对象任意替换，也未核具体版本参数。 [Agent开发架构转写稿，第 47 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:47>) [Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) [Agent开发架构转写稿，第 51 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:51>) [Agent开发架构转写稿，第 53 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:53>)

## 出现记录

本条为单源登记；其余本轮核读素材未提供新增独立说明。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-11-09-Agent开发框架运行时与七项目选型讲解]] | 组合Framework/Runtime能力、策略中间件与运行后端 | [Agent开发架构转写稿，第 47 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:47>) [Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) [Agent开发架构转写稿，第 51 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:51>) [Agent开发架构转写稿，第 53 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:53>) |

## 生命周期

当前状态：未知。依据：本轮仅完整读取视频转写，没有核对官方仓库、版本或服务状态；作者描述不等于当前规格。最近变动：2026-11-09登记本素材中的定位，不能据此认定项目当日发布或升级。

## 相关

- [[智能体运行时的组装执行与记录]]：三层抽象的组合。
- [[Agent开发起点与控制权的选型方法]]：按任务和控制需求选起点。
- [[预制执行机制与开放核心改造的Harness选择]]：复用与开放策略取舍。
- [[Pi Agent]]：轻量内核的另一种起点。

- [[Agent开发架构的分层与组合]]：先区分架构层次与产品场景，再核对本对象默认机制。

