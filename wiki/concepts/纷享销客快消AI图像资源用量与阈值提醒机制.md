---
type: concept
title: 纷享销客快消AI图像资源用量与阈值提醒机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年01月】AI产品更新说明.md]
tags: [纷享销客, 快消, AI图像资源, 配额, 用量监控, 阈值提醒]
---
# 纷享销客快消AI图像资源用量与阈值提醒机制
> 系统管理员可查看快消AI图像资源用量与配额，并为资源配置用量提醒。

## 是什么

该机制面向已购买快消AI图像智能相关产品的企业管理员。管理后台的系统资源概览提供资源用量和配额视图；管理员可配置用量提醒比例和通知人，帮助在资源消耗接近阈值时关注后续增购。[AI产品更新说明原文，第 413 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:413>) [AI产品更新说明原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:417>)

## 有什么用

管理员能够查看各资源总体消耗并设置提醒，减少因资源耗尽造成业务中断的风险；这是公告对能力目的的描述，不是实际避免中断的统计结果。[AI产品更新说明原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:417>)

## 怎么运作

1. 企业管理员购买快消AI图像智能相关产品。[AI产品更新说明原文，第 413 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:413>)
2. 在管理后台打开系统资源概览中的快消AI图像识别使用情况，查看资源配额与用量。[AI产品更新说明原文，第 425 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:425>)
3. 通过用量提醒按使用量与可用配额的比例设置阈值，并指定通知人；用量达到该比例时系统通知相关人员，每项资源每日最多提醒三次。界面中的80%只是当前示例值。[AI产品更新说明原文，第 428 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:428>)
4. 截图显示比例滑杆和80%输入值、通知人添加入口及保存/取消按钮；其中80%为画面示例，不是统一默认阈值。每项资源每日最多提醒三次是原文明确限制。[AI产品更新说明原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:429>)

## 怎么用

进入系统资源概览，先确认所购图像产品对应的资源项，再按使用量/可用配额的比例设置提醒阈值和接收人；原文说明达到阈值后通知相关人员，每项资源每日最多提醒三次。出现提醒后结合实际用量确认是否增购；80%仅为截图当前值，当前租户设置及产品配额以后台为准。[AI产品更新说明原文，第 425 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:425>) [AI产品更新说明原文，第 428 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:428>)

## 适用场景

适用于需要监控快消图像智能产品配额的企业系统管理员。[AI产品更新说明原文，第 413 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:413>)

## 容易混的点

资源消耗监控与具体图像识别业务流程是两个层次：本页讲企业资源可见性与提醒，不说明如何识别门店或识别结果准确率；参见[[纷享销客快消新增门店多因子验真机制]]。[AI产品更新说明原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:417>)

## 失效边界

截图值只代表示例租户；不能据此推断所有客户共享同一配额、用量单位或阈值。每日最多三次为界面说明中的提醒频率限制，原文未说明告警重置时点、通知失败重试及各产品的计费方式。[AI产品更新说明原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:429>) [AI产品更新说明原文，第 425 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:425>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-【26年01月】AI产品更新说明]]：可查看资源及配额的位置见[AI产品更新说明原文，第 425 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:425>)；资源预警意图见[AI产品更新说明原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:417>)、[AI产品更新说明原文，第 428 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:428>)；通知频率按截图[AI产品更新说明原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/43fb-【26年01月】AI产品更新说明/article.md:429>)。 | 仅记录帮助页标注日期为2026-01-18的公告所述能力，不外推后续版本或租户状态。 | 结构化原文 |

## 图片与界面说明

![快消AI图像资源使用面板](../assets/fxiaoke-help/43fb-image-46.png)
系统资源概览展示快消AI图像相关资源使用情况。

![资源配额和用量示例](../assets/fxiaoke-help/43fb-image-47.png)
列表显示各图像资源项目、配额及当前用量示例。

![用量提醒阈值和通知人设置](../assets/fxiaoke-help/43fb-image-48.png)
截图显示比例阈值和通知人配置区域。

## 相关

- [[纷享销客快消AI图像智能]]
- [[纷享销客-【26年01月】AI产品更新说明]]
