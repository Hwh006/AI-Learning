---
type: concept
title: 研究回合的中央记忆与工作区重建（IterResearch）
concept_type: 机制
sources: [sources/AI产品经理知识星球第16章-16.8-通义DeepResearch.md]
status: draft
tags: ["Agent", "IterResearch", "中央记忆", "工作区重建"]
---

# 研究回合的中央记忆与工作区重建（IterResearch）

> 以研究回合的核心报告重建下一工作区，工具结果回填再综合；压缩后的报告须保任务/证据，不由回合循环保证正确或无噪声。

## 是什么

16.8的深度研究模式，在多轮之间提核心Report/Central Memory再重建Workspace；不同于训练阶段AgenticCPT/SFT/RL。课内框架 [[通义DeepResearch]]。〔[[AI产品经理知识星球第16章-16.8-通义DeepResearch]] 开篇/§2〕

## 有什么用

作者称缓解长ReAct历史思考/工具观察累积，但没有上下文大小、保真/相关度/成功率受控实验；高质量与一致性是目标不保证。〔同源§2〕

## 怎么运作

Think&Act→综合重构核心Report→Clean Workspace开启下一回合。图Agent取Central Memory，ToolCall去Search/Scholar/Browsing/Python环境→ToolResponse更新Workspace→下一轮报告；Answer指FinalAnswer。正文称Answer进入综合，图出口粒度分别保，不补唯一执行时序。正文“报告唯一输入”与图Question/Report/Action/ToolResponse并列亦保待核，不能解释为丢问题/任务约束。〔[[AI产品经理知识星球第16章-16.8-通义DeepResearch]] §2与图3〕

## 怎么用

INFERRED：核每回合目标、未决问题、证据位置、已执行动作及结果在下一工作区可读，不能因旧历史清空就丢失败/约束。通用 [[长任务上下文压缩与持久笔记]] 提供压缩/笔记分工，不将其子Agent架构或触发配置移植到本图。

## 适用场景

长程多步研究需控制历史积累且可形成回合报告；原无复杂度/压缩频率/成本阈值，不按“深度”名字认所有任务需要。

## 容易混的点

工作区重建是推理/工具信息管理，不是模型每轮训练；Central Memory不自动等跨用户长期个人记忆。合成训练数据 [[AgentFounder]] 是训练前另一作用点，不把它当每回合必须运行。

## 失效边界

原证据/任务约束被摘要抹掉、报告未读回、把失败行动改写成功都可能破坏恢复，为INFERRED风险；源无报告Schema/版本/原文回读/轮数预算/失败去向或真实运行证明。

## 来源与证据

| 来源与位置 | 内容 | 类型 |
|---|---|---|
| [[AI产品经理知识星球第16章-16.8-通义DeepResearch]] §2正文/说明框/图3 | ThinkAct/综合重构/重开，CentralMemory/Workspace与工具/Answer分支 | EXTRACTED，图已读 |
| 原唯一输入与图字段、压缩缺口 | 不丢任务/证据，不能据循环认无噪声/一致 | INFERRED |

## 相关

- [[通义DeepResearch]]
- [[长任务上下文压缩与持久笔记]]
- [[AgentFounder]]

