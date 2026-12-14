---
type: solution
title: ATS可用时间访谈的答案保存与确认方案
status: draft
sources: [sources/2026-11-11-OpenAI连续语音SOP与业务状态控制示例.md]
tags: ["ATS", "可用时间访谈", "条件答案", "状态版本"]
case_origin: 外部
---
# ATS可用时间访谈的答案保存与确认方案

> 按OpenAI的可运行ATS访谈示例，保留答案、条件、版本与最终回读，允许改口并恢复迟到handoff。

## 一、这是什么方案

### 业务场景与痛点

外·只采集可开始日期Monday/Tuesday与shift偏好，并非招聘录用。来电者可一句答两题、附带条件、改口或取消；语音不中断后台处理，因此解释时看到的答案可能已经过期。[Build a voice agent that follows an SOP，第 228 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:228>)

### 核心角色与职责

| 角色 | 职责 |
|---|---|
| 候选人 | 回答、纠正、说明条件或取消 |
| [[GPT-Live]] | 一次问一道ATS正式问题，委派答案/纠正/请求，等应用给下一题 |
| [[Decisions API]] | 观察转写needs_backend_v1与condition_v1，可更新标签；迟到handoff时补触发 |
| Luna解释器 | 结合题目、记录和标签提出下一步，不在本文补具体模型ID |
| 应用控制器与ATS | claim、核版本/语义、保存、正式下一题、确认完成与回执 |

[Build a voice agent that follows an SOP，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:237>) [Build a voice agent that follows an SOP，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:240>)

## 二、方案怎么运转

### 业务流程与状态

1. ATS在通话前给day首题，GPT-Live逐题问。
2. 对当前转写统一claim后解释；只有符合当前ATS记录和语义条件才record_answer。
3. “Monday任意班”先存day→revision1→向ATS取shift题（允许either）→存either→revision2→再取confirmation。已有两项并不绕过ATS正式问题与允许值。
4. GPT-Live读回两项，说明记录availability、不确认job offer；应用核当前总结及实际播报证据，候选人确认后complete_interview(day,shift)→revision3。只听证据不全则保留答案重读。
5. 修正后使用新答案与新总结，旧解释不可覆盖；取消和故障另走下述分支。

Monday示例0:10.10handoff，0:13.26四次顺序ATS动作，0:29.00完成，均为录音坐标。[Build a voice agent that follows an SOP，第 246 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:246>) [Build a voice agent that follows an SOP，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:273>) [Build a voice agent that follows an SOP，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:273>)

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 一句多答 | 逐次保存→读正式下一题→核允许值，不重复问已给且合法的答案 |
| Tuesday但须5点前结束 | 条件和日期一起保存语义；ATS无hours不能确认，解释缺口并问是否留open |
| 原生交接缺失或迟到 | [[实时语音交接的去重过期淘汰与回执恢复]]统一三路claim、日志reason和scope检查 |
| 回读与确认 | 核完整总结已传达；保存偏好与最终完成不是同一状态 |

[Build a voice agent that follows an SOP，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:265>) [Build a voice agent that follows an SOP，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:291>)

### 数据对象与字段

ATS记录day/shift和revision；record_answer带question_id/value；complete_interview带day/shift；cancel_interview为空参数。解释scope为turn/source_event_id/revision，jobs/done用于同转写去重。save_day与after_day有不同请求ID；相同ID及参数重试返回原结果。来源未给完整schema、存储结构或关系基数。[Build a voice agent that follows an SOP，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:291>) [Build a voice agent that follows an SOP，第 307 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:307>)

## 三、边界与保障

### 异常与逆向流程

| 条件 | 处理 | 终态 |
|---|---|---|
| Tuesday需5点前下班但ATS没hours | 保留条件并澄清；重复Tuesday不解除条件 | day未确认 |
| Monday后改Tuesday | 旧工作不得覆盖新值，重新取题与总结 | 使用最新答案 |
| Maybe cancel | Decisions incomplete，不执行取消 | open |
| 明确Please cancel且后台解释stop、标签unconditional | cancel一次 | 取消，不假称完成 |
| 已存Tuesday至revision1，next_question unavailable | 说明已存、暂停；保留day，shift空 | open、无completion |
| 保存确认丢失 | 查请求receipt，同ID参数重试 | 复用原结果而非再次保存 |

该实例没有招聘跟进队列，不能把暂停说成已安排人工跟进。[Build a voice agent that follows an SOP，第 311 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:311>) [Build a voice agent that follows an SOP，第 313 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:313>) [Build a voice agent that follows an SOP，第 321 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:321>)

### 系统协作与边界

解释开始不是保存授权；缺condition标签时超时不能commit。先存答案到v1再用v1取下一题。无GPT-Livehandoff拥有该工作时，应用以session.commentary.append、delegation_id:null送下题引导，app.route保留实际触发原因。[Build a voice agent that follows an SOP，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:291>) [Build a voice agent that follows an SOP，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:305>)

### AI 能力与评估

模型承担对话、可更新转写标签和答案解释；ATS提供正式题目/允许值与真实状态，应用做去重和版本核验。核验点包括多答、条件保留、改口、两类取消、下题失败、回读证据不全以及迟到交接。未给总体生产准确率，不能从单条录音推断可靠性。

### 指标与验证

恢复录音9.32秒标签、9.68秒原生handoff被测试持有、10.96秒decisions_recovery启动、12.66秒只保存Tuesday一次。1.8秒静默是第三路兜底参数；backchannel跳过该路，不能当答案完整的通用标准。[Build a voice agent that follows an SOP，第 289 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:289>)

## 四、怎么落地、还缺什么

提炼（INFERRED）：PRD应分别描述已保存、已确认、已完成和暂停；不把字段有值一并视为整个访谈已结束。

### 待确认清单

- 目标ATS是否能提供条件所需的班次小时数，不能提供时由谁补证？
- 哪些接收端证据足以认定两项总结已实际播报？
- 实际接口如何定义revision冲突、同ID不同参数、保存成功但取题失败的重试契约？

### 相关

- [[实时语音交接的去重过期淘汰与回执恢复]]：多路触发、过期淘汰与回执恢复。
- [[语音条款播报证据与同意写入门禁]]：实际播报与明确接受的边界。
- [[Decisions API]]：标签信号的具名接口。
- [[将轮次SOP迁移到连续语音的设计与验收方法]]：迁移验收方法。
- [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]]：原文与时序证据。
