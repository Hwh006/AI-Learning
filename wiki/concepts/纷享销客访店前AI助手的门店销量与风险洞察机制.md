---
type: concept
title: 纷享销客访店前AI助手的门店销量与风险洞察机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-消费品AI访销大脑.md]
tags: [纷享销客, 消费品, AI访销大脑, 门店销量, 销售达成, 欠款, 动销风险]
---
# 纷享销客访店前AI助手的门店销量与风险洞察机制
> 访店前助手按单店历史销量、当月达成、销售策略和风险提示提供拜访准备信息。

## 是什么

访店前AI助手用于业代开始拜访某门店之前，提供本店历史销量、本月销售达成、销量策略以及欠款与动销风险信息。

## 有什么用

业代可复习门店基本面，并将历史/当前销量和门店周边信息作为拜访准备参考；AI建议本身不是已经核实的商机。

## 怎么运作

1. 历史月销量卡展示本店过往月销量。[消费品AI访销大脑原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:85>)
2. 本月达成卡分析本店当月销售订单。[消费品AI访销大脑原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:91>)
3. 策略卡依据本店历史数据和公网数据，提及促销、本店近半年前五畅销品、附近3公里畅销品及附近1公里未来1至2周活动。[消费品AI访销大脑原文，第 97 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:97>) [消费品AI访销大脑原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:102>) [消费品AI访销大脑原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:104>)
4. 风险卡使用近半年欠款和近一个月动销数据（退货、换货产品）提醒关注铺货。[消费品AI访销大脑原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:110>)

![门店历史月销量](../assets/fxiaoke-help/fdef-image-09.png)
截图按去年同期、上月、半年平均和半年最高展示销量摘要。

![本月销量达成情况](../assets/fxiaoke-help/fdef-image-10.png)
界面展示本月订单金额和目标进度，数字为示例。

![本店销量策略卡](../assets/fxiaoke-help/fdef-image-11.png)
界面显示促销、畅销品和天气/周边信息建议，并注明公网信息入口。

![本店风险预警](../assets/fxiaoke-help/fdef-image-12.png)
风险卡展示欠款订单样例及金额。

## 怎么用

进入目标门店前，按需要查看历史月销量和本月订单达成；如使用销量策略或风险卡，逐项核对其时间范围和空间范围，不把不同卡片的距离合并。访线路线机会见[[纷享销客访线前AI助手的目标路线与机会风险机制]]。

## 适用场景

适用于业代开始拜访某家门店之前，需要了解该店销售表现、周边商品机会或欠款/动销风险的场景。

## 容易混的点

访店前策略卡的“附近3公里畅销品”和“附近1公里活动”是不同范围，不能合并成统一半径。正文的近一个月动销数据具体包括退货和换货产品；截图值不代表通用门店状态。

## 失效边界

帮助页未说明销售数据更新频率、公网来源、商品推荐排序、欠款确认机制或建议转化率。卡片所述范围仅适用于各自信息：本店近半年畅销品仅指材料所述前五商品，附近区域畅销品另看3公里；周边活动为附近1公里、未来1至2周；风险卡看近半年欠款与近一个月退货/换货动销。

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [消费品AI访销大脑原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:75>) [消费品AI访销大脑原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:85>) [消费品AI访销大脑原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:91>) | 门店前助手和销量卡片 | EXTRACTED |
| [消费品AI访销大脑原文，第 97 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:97>) [消费品AI访销大脑原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:102>) [消费品AI访销大脑原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:104>) | 销量策略输入和周边范围 | EXTRACTED |
| [消费品AI访销大脑原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:110>) | 欠款及近一个月动销提醒 | EXTRACTED |

## 相关

- [[纷享销客访线前AI助手的目标路线与机会风险机制]]
- [[纷享销客消费品AI访销大脑业代工作场景方案]]
- [[纷享销客消费品AI访销大脑]]
- [[纷享销客-消费品AI访销大脑]]
