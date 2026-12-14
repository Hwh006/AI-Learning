---
type: entity
title: 可嵌入与扩展的智能体运行底座（Pi Agent）
aliases: [Pi Agent]
entity_type: 工具
sources: [sources/AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力.md, sources/2026-10-28-Agent操作电脑的工具分层讲解.md, "sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: draft
lifecycle: unknown
corroboration: 多源
tags: ["Pi Agent", "Agent Harness", "运行底座", "扩展边界", "插件扩展", "SDK嵌入"]
---

# 可嵌入与扩展的智能体运行底座（Pi Agent）

> 课程以四层与扩展边界描述的轻量Agent Harness。

## 是什么

课程以四层与扩展边界描述的轻量Agent Harness。 本页只登记课程说法。〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 定位 | 可嵌入/扩展底座，非万能业务成品 | 〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕 |
| 四层 | pi-ai / pi-agent-core / pi-coding-agent / 上层产品 | 〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕 |
| 旁路模块 | pi-tui终端界面；业务工具可接不是默认全有 | 〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕 |
| 原生课内13项 | 模型切换/Thinking/图文/多轮工具/串并行/文件/Bash/Skills/Extensions/会话/压缩/接口/观测 | 〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕 |
| 课内默认缺9项 | 浏览器/企业库/消息/定时/DB/长期用户记忆/完整权限/内建沙箱/默认子Agent | 〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕 |

本轮补充：Pi的接入层次，限七项目视频作者描述；不据此认定当前版本或运行效果。[Agent开发架构转写稿，第 55 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:55>) [Agent开发架构转写稿，第 57 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:57>)

## 素材中的定位

- EXTRACTED：分层实例补 [[智能体运行时的组装执行与记录]]；图 [[OpenClaw]] 为上层产品例而非已核当前依赖。原生/缺失均课程列表，实际版本/接口/功能需另核。〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕

- 视频将bash、read、write、edit称为出厂四个核心工具，说明通用命令加文件封装可组成极简骨架；没有版本或真实安装证明。原稿中的近音不新增为别名。〔电脑工具分层讲解 第 12 段「[180] 会把这些…」〕

### 2026-11-09：Pi的接入层次

EXTRACTED（七项目视频）：作者强调Pi内置基础Loop和read/write/edit/bash四类工具，Extensions可介入工具前后、上下文与压缩，亦可覆盖工具实现；SDK用于嵌入自己的应用。若原Loop不适合，可改开源核心，但不把源码改造当默认接入。只有极简基础也意味着需要开发者组织更多上层能力。[Agent开发架构转写稿，第 55 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:55>) [Agent开发架构转写稿，第 57 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:57>) [Agent开发架构转写稿，第 59 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:59>) 插件、SDK和源码分别对应给现有CLI加能力、自己的产品、核心机制变化，详见[[Agent插件扩展SDK嵌入与源码改造的选择方法]]；与[[Claude Agent SDK]]和[[Deep Agents]]的默认起点差异见[[预制执行机制与开放核心改造的Harness选择]]。

- EXTRACTED（本视频的复用例）：作者说[[OpenClaw]]早期通过Pi SDK复用执行能力构建个人助手。这里用来解释“上层产品复用底座”，没有给依赖版本，不能认定当前仍采用相同架构。[Agent开发架构转写稿，第 57 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:57>)

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-10-28-Agent操作电脑的工具分层讲解]] | 视频将bash、read、write、edit称为出厂四个核心工具，说明通用命令加文件封装可组成极简骨架；没有版本或真实安装证明 | [180]秒起及相关段，完整音轨未逐句听校 |
| [[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] | 课程以四层与扩展边界描述的轻量Agent Harness。 | 〔[[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]] 产品定义/四层图/两能力清单〕 |
| [[2026-11-09-Agent开发框架运行时与七项目选型讲解]] | Pi的接入层次；专名根据标题/语义与既有实体核对 | [Agent开发架构转写稿，第 55 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:55>) [Agent开发架构转写稿，第 57 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:57>) [Agent开发架构转写稿，第 59 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:59>) [Agent开发架构转写稿，第 89 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:89>) [Agent开发架构转写稿，第 91 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:91>) [Agent开发架构转写稿，第 93 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:93>) |

## 生命周期

当前状态：未知（unknown）。依据：本轮仅核对课程材料，未查当前版本、接口、价格或维护状态。最近变动：2026-10-23登记本课程用法，素材未给版本变更记录。

2026-11-09补充本视频中的定位；未查官方版本与变更记录，生命周期仍为未知。

## 相关

- [[智能体运行时的组装执行与记录]]
- [[OpenClaw]]
- [[AI产品经理知识星球第16章-16.24-Pi运行底座与上层能力]]

- [[2026-10-28-Agent操作电脑的工具分层讲解]]
- [[Agent电脑操作通道的分层选择方法]]

- [[Agent开发架构的分层与组合]]：先区分架构层次与产品场景，再核对本对象默认机制。

