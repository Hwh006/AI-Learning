---
type: "entity"
title: "OpenCode"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
aliases: ["OpenCode"]
entity_type: "工具"
lifecycle: "unknown"
corroboration: "单源"
tags: ["OpenCode", "Coding Agent", "Build", "Plan", "Explore"]
---

# OpenCode

> 视频中预设编码角色的Agent工具。

## 是什么

作者将反复出现的“open code”列为编码类Harness；本页归一到OpenCode，不添加ASR错误别名。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 角色 | Build负责执行修改；Plan做分析规划并默认限制普通文件改动；Explore搜索理解代码 | [Agent开发架构转写稿，第 61 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:61>) |
| 调整入口 | 可配角色提示、模型、权限，增加Agent并使用插件扩展 | [Agent开发架构转写稿，第 63 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:63>) |
| 默认优化 | 围绕代码搜索、文件修改、命令和测试的工作方式 | [Agent开发架构转写稿，第 65 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:65>) |

## 素材中的定位

- EXTRACTED：想在现成编码工作方式上加规则时，可利用它预制的角色分工。若做非编码业务，要核对是否需大幅重做工具、提示和执行习惯。作者以[[Pi Agent]]作为更小默认内核的另一选择；不是说OpenCode绝不能做通用任务。[[Agent开发起点与控制权的选型方法]]按默认适配成本判断。 [Agent开发架构转写稿，第 61 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:61>) [Agent开发架构转写稿，第 63 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:63>) [Agent开发架构转写稿，第 65 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:65>)

## 出现记录

本条为单源登记；其余本轮核读素材未提供新增独立说明。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-11-09-Agent开发框架运行时与七项目选型讲解]] | Build/Plan/Explore的分工与非编码适配边界 | [Agent开发架构转写稿，第 61 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:61>) [Agent开发架构转写稿，第 63 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:63>) [Agent开发架构转写稿，第 65 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:65>) |

## 生命周期

当前状态：未知。依据：本轮仅完整读取视频转写，没有核对官方仓库、版本或服务状态；作者描述不等于当前规格。最近变动：2026-11-09登记本素材中的定位，不能据此认定项目当日发布或升级。

## 相关

- [[Agent开发起点与控制权的选型方法]]：任务适配及默认机制。
- [[Pi Agent]]：轻量内核的替代起点。
- [[2026-11-09-Agent开发框架运行时与七项目选型讲解]]：角色说明原话及机器识别边界。

- [[Agent开发架构的分层与组合]]：先区分架构层次与产品场景，再核对本对象默认机制。

