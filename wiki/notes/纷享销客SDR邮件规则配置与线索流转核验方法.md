---
type: note
note_type: methodology
title: 纷享销客SDR邮件规则配置与线索流转核验方法
status: draft
version: 1
searchable: true
created: 2026-11-14
sources: [sources/纷享销客SDR邮件Agent（2025-10-11帮助页）.md]
tags: [纷享销客, SDR邮件Agent, 跟进规则配置, 线索池流转, 邮件审核, 结果核验]
author: human
---
# 纷享销客SDR邮件规则配置与线索流转核验方法
> 在规划SDR邮件培育时，对照跟进规则、负责人路由、评分去向与审核列表逐项核验，避免把帮助截图的样例值当成租户配置。

## 适用场景与问题
适用于已进入纷享销客SDR智能工作台配置的团队，需要核对自动写邮件由谁负责、不同评分结果去向、审核邮件如何处理。该方法整理自页面标注日期2025-10-11的帮助页；页面没有证明当前租户已开通或配置完成。[SDR邮件Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:13>) [SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)

## 确认配置范围与入口
帮助页给出的路径是营销通 > 系统设置 > 营销插件 > SDR智能工作台，跟进规则是核心配置。按实际组织规则确认跟进节奏、回复风格和语言，以及目标线索池和评分达标/未达标后的去向。帮助页还要求前往在线客服设置完成接待相关配置。它没有说明接待配置具体字段或启用条件。[SDR邮件Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:9>) [SDR邮件Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:13>) [SDR邮件Agent原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:29>)

## 核对责任路由与结果去向
检查实际测试线索是否进入已配置的跟进池，并核对SDR负责人字段：字段为空时帮助页描述为公共机器人跟进并可自动写邮件；字段为员工时员工跟进，机器人不再写邮件。若需要验证两种分支，可在获得业务授权的测试数据上分别检查负责人字段与生成结果；这是基于原文条件的核验建议（INFERRED），不是帮助页要求的操作。[SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)

跟进步骤完成后，按配置检查分值达标和未达标所指向的线索池。帮助页只给出销售线索池、沉睡线索池作为例子，没有给出评分算法、达标阈值或转池具体执行主体；核验时应读取实际设置，不能把截图中的BANT或60分照搬为标准值。[SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) [SDR邮件Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:23>)

## 核对人工审核路径
若组织决定开启审核，可核对规则触发后邮件是否进入审核列表，再检查点击邮件后是否可编辑修改并执行审核。截图还展示审批通过、内容优化、保存/取消等操作，但不说明拒绝、退回、重生成或发送失败处理规则。不要仅凭截图中的草稿、待确认或发送成功行认定租户已有相同状态。[SDR邮件Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>) [SDR邮件Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>)

![跟进动作和审核开关配置项](../assets/fxiaoke-help/sdr-email-agent-20251011/image-03.png)
图中可见跟进池、分值结果去向、时间与首次动作、审核开关。应核对控件是否存在及租户配置值，不把示例值视作默认值。[SDR邮件Agent原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:19>)

![审核列表的邮件状态字段](../assets/fxiaoke-help/sdr-email-agent-20251011/image-07.png)
列表展示邮件处理状态、AI创建、机器人类型、人工确认及操作等字段，可用于核对邮件进入审核列表后的可见记录；示例行不是租户事实。[SDR邮件Agent原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:35>)

![邮件详情的审核与优化入口](../assets/fxiaoke-help/sdr-email-agent-20251011/image-08.png)
详情面板显示邮件正文和“审批通过”“内容优化”入口，跟进计划列出示例状态。用于定位审核和查看位置，不证明邮件真实发送。[SDR邮件Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:39>)

![邮件内容编辑与改写建议弹窗](../assets/fxiaoke-help/sdr-email-agent-20251011/image-09.png)
弹窗提供可编辑主题、正文与内容优化建议，以及重新生成、保存和取消控件；结果是否采用由人工操作，帮助页未提供效果验证。[SDR邮件Agent原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:41>)

## 失效边界
- 页面未定义评分算法、阈值、退回路径、发送失败恢复、员工接管后的自动动作或审核拒绝规则；这些问题需向当前产品配置或管理员核实。
- BANT、60分、工作日时段、字段勾选、知识空间与邮件状态只属于截图示例。
- 2025-10-27公告的灰度状态只记录该公告日期，不作为2025-10-11帮助页状态或当前租户状态的依据。[2025年10月AI产品更新说明原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:64>)

## 相关
- [[纷享销客SDR邮件Agent线索培育机制]]：解释规则输入、负责人路由、评分转池和审核机制。
- [[纷享销客SDR Agent与员工线索跟进的责任边界]]：查看路由分支的职责判据。
- [[纷享销客SDR Agent]]：核对产品对象及其已读来源。
- [[纷享销客SDR邮件Agent（2025-10-11帮助页）]]：查看完整截图与逐字来源。

## 版本历史
| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-14 | 依据2025-10-11帮助页整理配置与结果核验路径 | 首次起草，保留样例值与未说明规则的边界 |
