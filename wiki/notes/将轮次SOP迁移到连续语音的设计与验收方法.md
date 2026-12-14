---
type: note
title: 将轮次SOP迁移到连续语音的设计与验收方法
status: draft
sources: [sources/2026-11-11-OpenAI连续语音SOP与业务状态控制示例.md]
tags: ["连续语音", "SOP迁移", "打断处理", "通话验收"]
note_type: methodology
author: human
version: 1
searchable: true
created: 2026-11-11
---
# 将轮次SOP迁移到连续语音的设计与验收方法

> 将原先按话轮完成的SOP改为允许随时打断和改口的语音流程时，明确每步完成证据，并检验真实业务状态。

## 适用场景与问题

后台工作期间用户仍会讲话，原来“说完一轮再执行”的稳定性假设失效。输入是原SOP、业务读写工具及其成功/失败定义；需要改的是完成条件与后台检查，不能只重写prompt。机制边界见 [[链式语音与连续语音的流程控制边界]]。[Build a voice agent that follows an SOP，第 336 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:336>)

## 把流程步骤改写成可核验的完成条件

EXTRACTED：逐步问什么才算完成；prompt告诉语音模型何时委派、哪些事实必须从backend取得。INFERRED操作化：列每个步骤的当前对象、需要的事实、可写动作、用户需听到和接受的条款，以及真实回执；缺哪一项就保留未完成。普通查询和退款/补发分别定义，不把“模型说完成”当store效果。看 [[连续语音订单查询返款与损坏补发方案]] 的查询转报损、报价和补发。[Build a voice agent that follows an SOP，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:25>)

## 把随时改口和多个触发器纳入控制器

对每个转写更新跟踪一次工作，日志记录原生、Decisions或静默fallback的实际起因；结果返回时核新发言、转写和业务版本。先保存再取下一题，失败时保留已成功部分；未知条件不得因静默超时自动确认。具体字段和回执ID留在 [[实时语音交接的去重过期淘汰与回执恢复]]，业务暂停/取消落在 [[ATS可用时间访谈的答案保存与确认方案]]。这些是可并行核查的机制，不是每个请求都必须依次触发三路。[Build a voice agent that follows an SOP，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:291>) [Build a voice agent that follows an SOP，第 321 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:321>)

## 把用户实际听到的内容列入提交检查

后端文本合规不足以证明语音offer正确。把真实条款证据、完整接受语义和代码可核事实分开；议价、打断、审查不可用与新话语到达时都要有停止写入路径。具体方法见 [[语音条款播报证据与同意写入门禁]]，不要再在本页复制所有条款。[Build a voice agent that follows an SOP，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:208>)

## 用反例、接收端证据和业务账本验收

EXTRACTED：文章给完整通话与时间线作为检查方式。INFERRED验收编排：分别回放旧查询迟到、报损、反报价、漏播条款、报价被打断、一次多答、附条件、改口、模糊/明确取消、保存后下题失败与回执丢失。核三类结果：用户实际听到什么、app.route/source/revision是哪一版、最终账本保存/创建/取消几次。不能用一次模型文字回答代替三项检查。[Build a voice agent that follows an SOP，第 338 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:338>)

作者两类后端实验分母、时间口径见 [[连续语音订单查询返款与损坏补发方案]]，不得把68/68与142/142相加成一个生产成功率。示例离线reference与真实麦克风调用分开，本次没有执行这些复现或对九段录音逐句听校。[Build a voice agent that follows an SOP，第 216 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:216>) [Build a voice agent that follows an SOP，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:55>)

## 失效边界

新页为draft方法草稿，工程验收表是基于原例的INFERRED操作化，未经用户验证。1.8秒是示例参数，退款金额、ATS选项、模型成绩都不是其他业务默认值。若接收端播报证据、工具状态契约或请求幂等不明，先保留对应未确认条件，不声称只改prompt便可上线。

## 相关

- [[链式语音与连续语音的流程控制边界]]：迁移前核架构差异。
- [[连续语音订单查询返款与损坏补发方案]]：订单场景与测试口径。
- [[ATS可用时间访谈的答案保存与确认方案]]：访谈完整流程与异常。
- [[2026-11-11-OpenAI连续语音SOP与业务状态控制示例]]：素材证据与限制。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-11 | 从官方SOP语音实例起草完成条件、并发控制、条款证据和验收方法 | 保留原例事实，显式标注迁移操作化 |
