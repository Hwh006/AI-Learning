---
type: entity
title: DeepSeek 智能体运行框架（DeepSeek Harness）
aliases: ["DSH", "DeepSeek Harness"]
entity_type: 产品
lifecycle: unknown
corroboration: 多源
sources: [sources/AI产品经理知识星球第16章-16.25-DSH运行契约与产品配置分层.md, "sources/2026-08-16-DeepSeekHarness架构拆解01.md", "sources/2026-08-17-DeepSeekHarness架构拆解02.md", "sources/2026-08-19-DeepSeekHarness源码解析03.md", "sources/2026-08-21-DeepSeekHarness源码解析04.md", "sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: draft
tags: ["DeepSeek Harness", "DSH", "Harness", "插件生命周期", "Loop插件", "控制权"]
---

# DeepSeek 智能体运行框架（DeepSeek Harness）

> 基于插件组合的智能体运行系统。

## 是什么

基于插件组合的智能体运行系统，覆盖模型、工具、审批、会话与产品入口。Loop自身按同一插件机制挂载，能力按Definition、Provider与Consumer组合；公共Agent接口让入口不依赖具体驱动。EXTRACTED：〔外·架构01 第 6 段「工具和模型之间的关系…」〕 〔外·架构02 第 5 段「所以从这张图上面我们…」〕 〔外·源码03 第 5 段「它是其他插件可以操作…」〕

## 关键事实


| 属性 | 值 | 来源 |
|---|---|---|
| 运行边界 | Agent领域能力与产品组合 | 〔外·架构01 第 6 段「工具和模型之间的关系…」〕 |
| 验证状态 | 未安装运行；视频描述不是功能测试 | 本轮证据边界 |

| 公共运行接口 | Agent注册服务、factory与Agent/dispose句柄 | 〔外·源码03 第 5 段「它是其他插件可以操作…」〕 〔外·源码03 第 6 段「然后注册服务会把工作…」〕 |

| 工程扩展 | Adapter、ToolContract、Policy/Guard、Scope及Subagent/Workflow分工 | 〔外·源码04 第 5 段「其实我们可以先看一下…」〕 〔外·源码04 第 12 段「我们就不需要去修改a…」〕 |

本轮补充：包括Loop的插件控制权，限七项目视频作者描述；不据此认定当前版本或运行效果。[Agent开发架构转写稿，第 77 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:77>) [Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>)

## 素材中的定位

- 课程新增四入口和五层图，运行 [[智能体运行时的组装执行与记录]]、持久事实/客户端投影 [[会话事件日志与派生视图]]；公共底座到产品配置 [[产品版本能力包客户补丁与会话预设的分层配置]] 分Profile/Bundle/Patch/Preset。安装npx句仅记录不执行，五层标题为原raw助手归纳，源码版本/接口效果未核。〔[[AI产品经理知识星球第16章-16.25-DSH运行契约与产品配置分层]] §1—3/两图〕

- 场景与理由：作者用它展示组装、执行与记录怎样形成完整Agent产品。〔外·架构01 第 6 段「工具和模型之间的关系…」〕

### 2026-11-09：包括Loop的插件控制权

EXTRACTED（七项目视频）：模型、工具、Session以及Agent Loop均被作者列为可替换插件；与只加业务工具不同，目标可以是组合不同Agent或试验执行机制。[Agent开发架构转写稿，第 77 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:77>) [Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>) 作者以[[Pi Agent]]保留轻量核心作对照：Pi需要深改Loop时可进入源码，而本材料强调DeepSeek Harness以插件替换Loop；这不证明两者接口兼容，也不降低组合复杂性。适合确有核心控制需求、愿意维护复杂度的团队，条件见[[预制执行机制与开放核心改造的Harness选择]]；落回开发任务见[[Agent开发起点与控制权的选型方法]]。Cordis名沿用既有资料，机器稿近音不新建别名。[Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>)

- EXTRACTED（适用与代价）：作者把研究不同Loop、搭建自己的Harness平台作为适用目标，同时强调理解内部机制、组合模块和持续维护的复杂度。普通业务Agent未必需要这么高的控制权，不能把可替换核心直接等同于更合适。[Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>)；[Agent开发架构转写稿，第 83 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:83>)

## 出现记录

四份同作者系列材料均有记录；“多源”只指素材数量，不代表独立交叉验证。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第16章-16.25-DSH运行契约与产品配置分层]] | 四入口/运行契约/事件投影及配置四归属 | 〔§1—3/两图〕 |
| [[2026-08-16-DeepSeekHarness架构拆解01]] | 基于插件组合的智能体运行系统 | 〔外·架构01 第 6 段「工具和模型之间的关系…」〕 |

| [[2026-08-17-DeepSeekHarness架构拆解02]] | Loop自身与模型、工具、审批和Web Host同样通过插件机制挂载；能力按Definition、Provider与Consumer组合。 | 〔外·架构02 第 5 段「所以从这张图上面我们…」〕 |

| [[2026-08-19-DeepSeekHarness源码解析03]] | 公共Agent接口、Turn/Step和会话重建 | 〔外·源码03 第 5 段「它是其他插件可以操作…」〕 〔外·源码03 第 12 段「日志里才出现新的完整…」〕 |

| [[2026-08-21-DeepSeekHarness源码解析04]] | 模型适配、工具契约、执行策略、能力组合、委托与编排 | 〔外·源码04 第 5 段「其实我们可以先看一下…」〕 〔外·源码04 第 11 段「结果也不需要去了解子…」〕 |
| [[2026-11-09-Agent开发框架运行时与七项目选型讲解]] | 包括Loop的插件控制权；专名根据标题/语义与既有实体核对 | [Agent开发架构转写稿，第 77 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:77>) [Agent开发架构转写稿，第 79 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:79>) [Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>) |

## 生命周期

当前状态：未知（unknown）。依据：输入是2026年8月视频的转写；未验证当前发布与维护状态。最近变动：作者在01中称当时是0.1内测版本，不作为当前版本事实。

补充核验（素材未提供官方原文，仅用于核对名称与机制边界）：本轮[官方入门文档](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/cordis-primer.md)确认Cordis是该Harness底层框架；其余视频实现细节未运行验证。

2026-11-09补充本视频中的定位；未查官方版本与变更记录，生命周期仍为未知。

## 相关

- [[Cordis插件框架]]

- [[智能体工具契约与受控执行]]
- [[子智能体委托与工作流编排]]
- [[智能体运行时的组装执行与记录]]
- [[插件服务依赖与可撤销生命周期]]
- [[插件化智能体运行设计方案]]

- [[Agent开发架构的分层与组合]]：先区分架构层次与产品场景，再核对本对象默认机制。

