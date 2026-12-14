---
type: note
title: Dreaming记忆回查纠错与分层整理方法
sources: [sources/2026-11-07-Anthropic智能体记忆组件与Dreaming研究.md]
status: draft
tags: ["Dreaming", "原始轨迹", "记忆纠错"]
note_type: methodology
author: human
version: 1
searchable: true
created: 2026-11-07
---

# Dreaming记忆回查纠错与分层整理方法

> 笔记导致重复误判或逐渐失效时，用离线计算回查原始记录，修正笔记与导航，再决定哪些内容应在下一会话常驻。

## 本组阅读入口

[[智能体分层记忆与上下文装配]] 给出四层数据流；[[记忆显著性与反馈闭环的校准方法]] 处理在线保存什么和如何验证；本页处理已写入内容的回查、重组和刷新。它与 [[经验记忆冲突更新与过期清理核对]] 的同一对象/时间/作用域判断互补，不把最近笔记自动当正确。

## 用原始轨迹打破旧笔记的自我解释

EXTRACTED：Mt.Moon案例中PokéCenter实际在入口西侧，模型错记东侧，就以为洞穴已过。走下工具没有展示的单向台阶后，又以“向西走过头”解释异常。只读旧笔记会沿错误前提继续推理。Dreaming检查原始session transcript，找到位置误记并改笔记后，模型返回洞穴并到Cerulean；未改组掉落3次后退回Pewter，无记忆组也没到下一城。图8改后在累计动作1935到达，图横轴至3000，不是1935秒或通用成功率。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can correct memory；EXTRACTED，一手文章所报实验，非本项目实测〕

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-07.png)

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-08.png)

INFERRED执行法：先定位导致当前动作的具体笔记和说法，回读支撑它的原始动作/观察，把“观察见到什么”和“模型当时怎样解释”分开。若可证误记则更正并保来源；环境已经变了则加时间/范围，不能用历史轨迹充当当前世界真相；没有足够记录就保待核，禁止仅凭模型重新讲一遍旧故事把猜测升格。

## 纠错之后再整理表示

EXTRACTED：Dreaming不止改一个值，还可从原始记录/笔记构建Wiki、合并重复、核主张、跨会话补缺口。INFERRED：先查 [[Wiki预编译与RAG按需取证的选择]] 判断任务是否受益于预组织表示；需要Wiki时按 [[Wiki健康检查的定位修订与复核方法]] 定位具体坏链、缺证、过期说法后修复。没有新证据时不为“更整洁”批量改成更确定的结论。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can build new memory representations / Thinking backward, looking forward；EXTRACTED，一手文章所报实验，非本项目实测〕

## 保持常驻层小而可下钻

将每轮都影响行动的少量可靠内容提到索引层，详情放下层留链接。错笔记一旦注入可能污染每个会话，长指令也可能降低遵从；是否常驻按 [[系统提示常驻与按需记忆检索的取舍]] 判断。INFERRED：整理后核注入的版本、实际引用能否下钻，以及下一会话是否真的读到并按修正内容行动。文章没有给本项目会话刷新的实现，不应把磁盘改了当当前Prompt已经换新。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can promote notes up the memory hierarchy；EXTRACTED，一手文章所报实验，非本项目实测〕

## 由失效风险与访问需要决定刷新节奏

在线记笔记立即可用但打断主任务；后台Dreaming可减少前台注意消耗，却存在产物尚未可用的延迟。作者仍把何时生成、如何保持最新列为开放问题，建议考虑易变信息和访问频次，不主张持续全库扫描。INFERRED：以重复失败、原证据变化、常用笔记陈旧作为待评估触发，记录整理成本与下次可用时点；没有实测不设统一每日或每周门槛。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Thinking backward, looking forward；EXTRACTED，一手文章所报实验，非本项目实测〕

## 来源与证据

[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]]〔开篇、Dreaming can correct memory、Dreaming can promote notes up the memory hierarchy、Thinking backward, looking forward，图1、6—8、13〕。Dreaming整理的是上下文知识，不更新权重；单个游戏案例不能证明所有错误都能自动纠正。轨迹回查步骤与触发策略为INFERRED，个人记忆修改仍需目标系统已有授权。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-07 | 起草原始轨迹回查、分层整理与刷新核对 | 防错误记忆被离线整理再次固化 |
