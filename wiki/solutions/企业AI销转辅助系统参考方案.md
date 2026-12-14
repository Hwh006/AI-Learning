---
type: solution
title: 企业AI销转辅助系统参考方案
status: draft
sources: [sources/2026-11-11-AI帮企业赚钱的销转系统讲解.md]
tags: ["AI赚钱", "AI销转", "销售培养", "客户经营"]
case_origin: 外部
---
# 企业AI销转辅助系统参考方案

> 解析视频作者提出的企业销售辅助体系：以原有数据、企业工作流和人员培养支撑客户经营，前端保持单一对话习惯。

## 一、这是什么方案

### 业务场景与痛点

外·视频《AI怎么帮企业赚钱？「销转篇」》的参考设计，作者称给客户效果不错，但未提供客户身份和测量记录。本页还原这份提案，不能当作用户真实交付。网销在微信/企微私域，面销有档案、方案和面谈辅助，电销可语音辅助；口述70%/20%/10%没有统计口径，网销和面销可混合。[AI怎么帮企业赚钱？「销转篇」，第 13 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:13>) [AI怎么帮企业赚钱？「销转篇」，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:15>) [AI怎么帮企业赚钱？「销转篇」，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:15>)

### 核心角色与职责

| 角色 | 职责 |
|---|---|
| 销售人员 | 客户沟通、问答、方案与人类换位思考/温度；参与考核演练 |
| 主管对话层 | 理解意图、对话、分派任务、调度上下文和流程 |
| Worker/子Agent | 执行具体指令，不直接把所有窗口暴露给销售 |
| 管理人员/部门 | 使用网页中台看记录总结、token、销售进度并管理 |
| 业务系统 | ERP产品物流、CRM客户、业财业务财务数据 |

[AI怎么帮企业赚钱？「销转篇」，第 33 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:33>) [AI怎么帮企业赚钱？「销转篇」，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:37>) [AI怎么帮企业赚钱？「销转篇」，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:25>)

## 二、方案怎么运转

### 业务流程与状态

原文未给正式状态枚举，以下按动作与产物还原而非编造数据库状态：

| 输入 | 动作 | 输出与后续 |
|---|---|---|
| 企业客户、产品、策略与激励 | 经原系统/知识库和MCP提供上下文 | 供当次销售工作流使用，缺权威事实则需补证 |
| 客户加微信后的阶段与问题 | 执行招呼、激活、触达、答疑、邀约和会谈SOP | 客户经营动作和沟通记录，原文未给状态转移合同 |
| 客户方案需求 | 按方案制作SOP辅助制作 | 供销售使用的方案，效果好坏未定义量表 |
| 新人能力与培养规则 | 技巧学习、入门考核、问答、实战演练、晋升筛选淘汰 | 人才培养结果，不由“系统已装好”推出能力已提升 |
| 销售在单IM窗口提出请求 | 主管理解并派执行层，调用相应流程和上下文 | 中台记录与后台管理，入口保持一致 |
| 业绩进度/客户信息 | 手机卡片消息，大屏呈现 | 轻量了解；需要完整细节才进电脑后台 |

[AI怎么帮企业赚钱？「销转篇」，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:25>) [AI怎么帮企业赚钱？「销转篇」，第 27 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:27>) [AI怎么帮企业赚钱？「销转篇」，第 31 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:31>) [AI怎么帮企业赚钱？「销转篇」，第 37 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:37>)

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 结合客户与产品给答复 | [[销售AI上下文的业务系统接入与策略配置]]按系统来源提供事实和政策 |
| 复制公司已有优质做法 | 企业级Skill/插件封装经营与培养SOP |
| 单窗交付任务 | [[多智能体协作拓扑与调度职责]]区分主管与执行层，入口不等于后台数量 |
| 看团队和个人进度 | BI中台、公司屏、手机提醒各有阅读场景 |

[AI怎么帮企业赚钱？「销转篇」，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:25>) [AI怎么帮企业赚钱？「销转篇」，第 29 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:29>) [AI怎么帮企业赚钱？「销转篇」，第 33 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:33>)

### 数据对象与字段

原文给业务对象：客户档案/记忆、产品手册、营销策略、激励政策、业绩进度、聊天总结、token消耗和团队排名。没有精确schema、权限、关系基数、进度/奖励计算公式，不补造字段名和接口参数。ERP/CRM/业财是示例来源，不是强制三套软件。[AI怎么帮企业赚钱？「销转篇」，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:19>) [AI怎么帮企业赚钱？「销转篇」，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:19>)

## 三、边界与保障

### 系统协作与边界

层次为上下文→企业工作流→中台管理→IM单窗口→硬件呈现；主管/Worker是中台Harness的分工，不能由语音近似词推定论文实现。按公司定制数据接口、销售SOP和中台功能；作者把IM接入、主管执行底座和推送相对视为可复用，但没有接入成本证明。[AI怎么帮企业赚钱？「销转篇」，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:43>) [AI怎么帮企业赚钱？「销转篇」，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:43>) [AI怎么帮企业赚钱？「销转篇」，第 43 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:43>)

### AI 能力与评估

AI辅助客户档案整理、客户方案、私域/电话沟通、案例问答与实战演练；人负责换位思考与带温度的动作。数据准备依赖企业已有客户案例、经验、产品与流程。60→80→100/120是作者目标表达，没有评分量表、样本、对照或收入数据；不写成准确率、人员替代率或收益。[AI怎么帮企业赚钱？「销转篇」，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:9>) [AI怎么帮企业赚钱？「销转篇」，第 45 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:45>) [AI怎么帮企业赚钱？「销转篇」，第 47 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:47>) [AI怎么帮企业赚钱？「销转篇」，第 21 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:21>)

## 四、怎么落地、还缺什么

### 版本拆分与取舍

作者以现成手机为主要装备，录音/播放/显示是能力需求，大屏和电脑分别承接团队呈现和管理，不先假设要另买硬件。具体 [[手机入口与新增销售设备的采用取舍]]。人才培养与上下文/工作流是相互支撑的维度，不是只做技术就完成销售转化。[AI怎么帮企业赚钱？「销转篇」，第 35 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:35>) [AI怎么帮企业赚钱？「销转篇」，第 39 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706392522079096100-602e5a32eef1.md:39>)

提炼（INFERRED）：可把定制合同分为企业数据与业务流程、可复用交互/分派底座、现场呈现与培养验收；这只是依据原文的可执行核对，不是作者已公开的工程接口。

### 待确认清单

- 目标企业的客户档案、产品、策略和激励分别以哪套系统为准，谁可读取和更改？
- 从招呼、激活、邀约到成交，各阶段进入/退出条件和失败分支由谁确认？
- AI建议、主动发送或实际业务写入的权限与复核边界是什么？
- 如何定义培养前后能力、成交结果和收益的口径，才能验证作者的目标而非引用分数修辞？
- 中台和手机推送如何处理记录隐私、事实过期、失败重试和无消息重复提醒？

### 相关

- [[销售AI上下文的业务系统接入与策略配置]]：事实与策略输入。
- [[多智能体协作拓扑与调度职责]]：入口与执行层分工。
- [[企业AI销转系统的能力拆分与定制边界核对方法]]：定制范围与能力核对。
- [[销售AI入口的推送与后台分工设计方法]]：手机/大屏/后台的呈现分工。
- [[2026-11-11-AI帮企业赚钱的销转系统讲解]]：原文证据与识别限制。
