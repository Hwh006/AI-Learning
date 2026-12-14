---
type: "note"
title: "Agent开发起点与控制权的选型方法"
sources: ["sources/2026-11-09-Agent开发框架运行时与七项目选型讲解.md"]
status: "draft"
note_type: "methodology"
author: "human"
version: 1
searchable: true
created: "2026-11-09"
tags: ["Agent开发", "Framework", "Runtime", "Harness", "技术选型", "控制权"]
---

# Agent开发起点与控制权的选型方法

> 在要开发Agent但尚未确定底座时，先确定任务执行结构和必须控制的机制，再选择最接近需求的开发起点。

## 本组知识点目录

当前页处理开发起点与底座选择。选定底座后，[[Agent插件扩展SDK嵌入与源码改造的选择方法]]继续判断是在现有工具内扩展、嵌入产品还是修改内核。三层定义与关系见[[Agent开发架构的分层与组合]]；具体执行对象见[[智能体运行时的组装执行与记录]]，核心控制权的取舍见[[预制执行机制与开放核心改造的Harness选择]]。

## 先判断任务缺的是什么

EXTRACTED：先识别任务需要哪一类支持，再选开发起点。

- 需要把模型、业务工具和数据接起来时，从[[AgentFramework的基础能力封装]]核对基础能力。订单查询是作者的简单例子。[Agent开发架构转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:15>)
- 步骤有依赖、需暂停确认或失败续接时，从[[AgentRuntime的状态与可恢复执行]]核对执行流和状态。选品例子强调这些职责。[Agent开发架构转写稿，第 17 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:17>)；[Agent开发架构转写稿，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:19>)
- 需要围绕目标自主搜索、验证、分析并持续调整路径时，从[[AgentHarness的自主任务执行环境]]核对完整运行环境。公司研究是作者的开放任务例子。[Agent开发架构转写稿，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:21>)；[Agent开发架构转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:23>)；[Agent开发架构转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:25>)

三者可以组合，演进并不淘汰前者；具体关系见[[Agent开发架构的分层与组合]]。[Agent开发架构转写稿，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:27>)；[Agent开发架构转写稿，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:31>)

INFERRED：先把自己的目标、已有步骤、需要暂停的地方、失败后应保留的结果写清。得到的是任务约束，而非为了套三分类编造流程。若需求还只是“做一个Agent”，目前不足以判断需不需要复杂的执行系统，应先补能完成何种任务及结果怎样使用。

## 按默认机制找候选，不把场景标签当硬边界

下表依据音轨重组，不是对视频画面表格的抄录。EXTRACTED：通用与编码类已有大量重叠，个人助手还包含消息入口和调度；DeepSeek Harness的插件化则是另一条设计轴。[Agent开发架构转写稿，第 33 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:33>) [Agent开发架构转写稿，第 35 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:35>) [Agent开发架构转写稿，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:37>)

| 候选 | 默认起点与改变选择的条件 | 依据 |
|---|---|---|
| [[Claude Agent SDK]] | 默认机制认可、主要补业务工具和Hook时可复用；若需完全不同的Loop/压缩，则核实公开接口缺口。 | [Agent开发架构转写稿，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:43>) |
| [[Deep Agents]] | 需组合上下文策略、存储和执行环境且愿意维护时；不把可定制写成所有层均可换。 | [Agent开发架构转写稿，第 49 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:49>) |
| [[Pi Agent]] | 想从小Loop自行组织工作方式时；默认四工具之外的高级能力要计建设维护。 | [Agent开发架构转写稿，第 59 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:59>) |
| [[OpenCode]] | 需要现成编码工作机制时；非编码业务需计角色、提示和工具的适配成本。 | [Agent开发架构转写稿，第 65 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:65>) |
| [[OpenClaw]] | 需要消息渠道、会话路由和定时持续服务时；单次任务可能不需要完整系统。 | [Agent开发架构转写稿，第 71 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:71>) |
| [[Hermes Agent]] | 需要持续沉淀偏好和任务经验时；错误经验和审批条件仍要核对。 | [Agent开发架构转写稿，第 73 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:73>) |
| [[DeepSeek Harness]] | 确需研究或替换核心Loop时；需要理解内部机制并维护模块组合。 | [Agent开发架构转写稿，第 81 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:81>) |

每个项目的完整机制和限制由实体页承接，表中条件来自本视频，而非当前版本实测。

## 把控制需求落到具体改动

EXTRACTED：工具、上下文和子Agent这些功能名不足以区分项目；自由度越高，自己承担的设计、调试和维护越多。应问“默认做到哪”和“我要控制到哪”，再做[[预制执行机制与开放核心改造的Harness选择]]。[Agent开发架构转写稿，第 83 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:83>) [Agent开发架构转写稿，第 85 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:85>) [Agent开发架构转写稿，第 99 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:99>)

INFERRED：逐项写出目标改动，例如“加库存查询工具”“调用前阻止未授权操作”“换上下文压缩策略”“把整个Loop换掉”。分别核对候选是配置、公开扩展点、可组合模块，还是只能改源码支持。不能把存在Hook等同于可控制所有内部机制，也不能把开源等同于不用维护。形成一份默认可用项、需扩展项、接口缺口和维护责任的对照；缺口未核实前保留候选，不宣称已支持。

## 用任务检验起点，再决定接法

EXTRACTED：作者用Pi说明，给现有CLI加代码检查/PR描述与把Pi作为自己产品底层，是不同开发目标；拥有自己的界面、用户和业务任务不要求自己重写循环。[Agent开发架构转写稿，第 87 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:87>) [Agent开发架构转写稿，第 89 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:89>) [Agent开发架构转写稿，第 91 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:91>) [Agent开发架构转写稿，第 95 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7704500449094339875-ca0beac7a3d7.md:95>)

INFERRED：用自己的代表性任务核对能否得到所需产物、在要求的位置暂停、识别失败并接着已有状态继续，以及所需改动能否通过已确认接口完成。这里是选型验证建议，不是本视频的实测结果。若默认机制满足且仅补业务工具，先复用；若明确的策略/后端缺口会影响任务，选择支持该层修改的候选；若连任务结构都未稳定，先缩小验证对象，避免用改内核代替澄清需求。确认底座后进入[[Agent插件扩展SDK嵌入与源码改造的选择方法]]，不把“先选底座”和“如何接入”混成一个问题。

## 失效边界

[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]是唯一新增原始来源，项目能力为作者说法，未核当前版本、许可、部署要求、价格和基准。模型/工具接入、受控状态流、自主探索可以同在一个系统；上面的判断不能强迫全系统只能属于一种架构。没有真实任务试验，不能宣布某项目更快、更便宜或生产可靠。

## 来源与证据

EXTRACTED范围是作者的分类、项目机制和三种接法；约束清单与代表任务验证是本页明确标记的INFERRED执行化整理。完整摘录及专名误差见[[2026-11-09-Agent开发框架运行时与七项目选型讲解]]。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-09 | 任务结构、默认机制、控制缺口和验证分开判断 | 从视频提炼选型方法；本次补全概念入口和逐行证据，行动规则不变 |
