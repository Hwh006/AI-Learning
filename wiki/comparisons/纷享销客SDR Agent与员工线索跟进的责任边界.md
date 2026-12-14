---
type: comparison
title: 纷享销客SDR Agent与员工线索跟进的责任边界
comparison_type: partition
status: draft
sources: [sources/纷享销客SDR邮件Agent（2025-10-11帮助页）.md]
tags: [纷享销客, SDR Agent, 线索跟进, SDR负责人, 公共机器人, 员工跟进, 邮件审核]
---
# 纷享销客SDR Agent与员工线索跟进的责任边界
> 在线索进入配置的机器人跟进池后，SDR负责人字段为空时走公共机器人；字段为员工时由员工跟进且机器人停止写邮件。

## 对比表
| 维度 | SDR公共机器人 | 员工跟进 | 判据 |
|---|---|---|---|
| 路由前提 | 线索进入配置的跟进线索池，SDR负责人字段为空。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 线索的SDR负责人字段为员工。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 负责人字段当前值为空还是员工，决定材料所述跟进主体。 |
| 跟进主体 | 由SDR Agent公共机器人跟进。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 由员工跟进。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 原文明确列出的角色是公共机器人或员工。 |
| 邮件写作 | 帮助页明确当前支持机器人自动写邮件。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 机器人不再写邮件；原文未说明员工是否使用同一自动写信能力。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 仅机器人分支有明确自动写邮件表述，员工分支不能推为相同能力。 |
| 评分后流转 | 完成跟进步骤后按分值达标与否转入不同线索池，示例为销售线索池/沉睡线索池；未限定仅机器人分支。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 原文也未把评分转池排除在员工跟进之外；具体执行主体和阈值未说明。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | 保留帮助页对完成跟进后的共同描述，不补造责任归属。 |
| 人工审核 | 若开启审核，机器人所写邮件进入审核列表，可点击编辑并审核。[SDR邮件Agent帮助页原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>) [SDR邮件Agent帮助页原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>) | 原文未说明员工跟进邮件是否进入同一审核队列。 | 审核开关是独立于负责人路由的配置，员工路径的审核规则未说明。 |

## SDR公共机器人的适用边界
适用于线索进入已配置跟进池且负责人字段为空的条件。帮助页称此时由公共机器人跟进并可自动写邮件；是否开启审核另行配置。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) [SDR邮件Agent帮助页原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>)

## 员工跟进的适用边界
当SDR负责人字段为员工时，原文将跟进主体切换为员工，并明确机器人不再写邮件。材料没有进一步说明员工跟进的邮件撰写方式、评分动作或是否沿用机器人审核流程。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)

## 边界规则
先检查线索是否进入配置的跟进池，再读取SDR负责人字段：字段为空时归入公共机器人路径；负责人为员工时归入员工跟进路径。不要把“员工跟进”推成机器人继续写邮件，也不要把可选审核开关误写为负责人字段的取值条件。跟进规则完成后的评分转池是原文另述的结果，阈值与责任归属仍待核。[SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) [SDR邮件Agent帮助页原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>)

## 判据来源
本表判据来自[[纷享销客SDR邮件Agent（2025-10-11帮助页）]]所述SDR负责人字段分支、跟进后评分转池及审核开关。

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 路由前提 | [SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | EXTRACTED |
| 跟进主体 | [SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | EXTRACTED |
| 邮件写作 | [SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | EXTRACTED |
| 评分后流转 | [SDR邮件Agent帮助页原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) | EXTRACTED |
| 人工审核 | [SDR邮件Agent帮助页原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>) [SDR邮件Agent帮助页原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>) | EXTRACTED |

## 相关
- [[纷享销客SDR邮件Agent线索培育机制]]：查看路由、评分转池和邮件生成如何组成完整机制。
- [[纷享销客SDR Agent]]：查看具名产品能力边界。
- [[纷享销客SDR邮件规则配置与线索流转核验方法]]：查看如何核验实际池配置、负责人路由和审核列表。
- [[纷享销客SDR邮件Agent（2025-10-11帮助页）]]：回到原文和截图证据。
