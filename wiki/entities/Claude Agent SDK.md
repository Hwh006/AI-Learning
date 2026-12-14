---
type: "entity"
title: "Claude Agent SDK"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
aliases: ["Claude Agent SDK"]
entity_type: "工具"
lifecycle: "unknown"
corroboration: "单源"
tags: ["Claude Agent SDK", "Claude Code", "Agent Harness", "Hook"]
---

# Claude Agent SDK

> 视频中复用Claude Code执行机制的SDK。

## 是什么

作者把它列为综合任务类Harness：以现成执行机制为底层来开发业务Agent。名称由原视频正式标题确认；cloudag等转写不作别名。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 执行起点 | 作者说封装Claude Code的Loop、工具发现调用、Session、上下文及子Agent | [Agent开发架构转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:39>) |
| 控制点 | Hook可在工具前检查/阻止、执行后检查；可配提示、自定义工具与子Agent | [Agent开发架构转写稿，第 41 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:41>) |
| 核心边界 | 视频说不能任意替换整个循环、完全接管组装压缩或直接改写内置工具实现 | [Agent开发架构转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:43>) |

## 素材中的定位

- EXTRACTED：认可Claude Code默认方式、希望快速开发业务Agent的团队可从这里起步；接口限制正是复用机制的代价。作者推荐有一定开发能力或借助vibe coding的初学者优先考虑，是个人建议。与[[Pi Agent]]的最小内核路径不同，选择条件见[[预制执行机制与开放核心改造的Harness选择]]，不能将扩展点等同于可任意改核心。 [Agent开发架构转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:39>) [Agent开发架构转写稿，第 41 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:41>) [Agent开发架构转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:43>) [Agent开发架构转写稿，第 45 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:45>)

## 出现记录

本条为单源登记；其余本轮核读素材未提供新增独立说明。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-11-09-Agent开发框架运行时与七项目选型讲解]] | 综合任务起点、预制执行机制与控制点边界 | [Agent开发架构转写稿，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:39>) [Agent开发架构转写稿，第 41 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:41>) [Agent开发架构转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:43>) [Agent开发架构转写稿，第 45 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:45>) |

## 生命周期

当前状态：未知。依据：本轮仅完整读取视频转写，没有核对官方仓库、版本或服务状态；作者描述不等于当前规格。最近变动：2026-11-09登记本素材中的定位，不能据此认定项目当日发布或升级。

## 相关

- [[Agent开发起点与控制权的选型方法]]：任务适配与开发起点。
- [[预制执行机制与开放核心改造的Harness选择]]：默认机制与开放改造的条件。
- [[Pi Agent]]：不同默认起点的阅读入口。

- [[Agent开发架构的分层与组合]]：先区分架构层次与产品场景，再核对本对象默认机制。

