---
type: concept
title: 纷享销客访线前AI助手的目标路线与机会风险机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-消费品AI访销大脑.md]
tags: [纷享销客, 消费品, AI访销大脑, 访销目标, 路线规划, 机会洞察, 欠款风险]
---
# 纷享销客访线前AI助手的目标路线与机会风险机制
> 访线前助手围绕当日目标与拜访路线提供建议；路线分析按是否已有路线分支，机会与风险卡片再补充沿线信息。

## 是什么

访线前AI助手面向业代当天拜访开始前。帮助页列出目标建议、今日路线规划、机会洞察和风险预警等追问卡片；内部计算过程和数据接口未披露。

## 有什么用

业代可在访销开始前了解当日目标进度、路线历史销售表现及沿线潜在促销、新店和风险信息，作为拜访准备参考。

## 怎么运作

1. 今日目标建议卡结合系统目标、时间进度和销售进度，并结合企业知识库给下一步行动。[消费品AI访销大脑原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:27>)
2. 已设今日路线时分析其历史销量并给策略；未设路线时由用户先选择拜访片区，系统规划路线，再分析历史销量并给策略。[消费品AI访销大脑原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:35>) [消费品AI访销大脑原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:45>)
3. 机会卡列促销、新店、产品建议及周边活动；天气/节假日看未来1至2周，社会活动范围为门店附近1公里。[消费品AI访销大脑原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:51>) [消费品AI访销大脑原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:56>)
4. 风险提醒关注未回款门店及路线上的流失风险；截图标“流失风险”，正文将条件对象写为“合作流水门店”，条件是连续拜访3次未下单或超过30天未下单，原文/图片用词差异需保留。[消费品AI访销大脑原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:64>) [消费品AI访销大脑原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:65>)

![今日目标建议卡](../assets/fxiaoke-help/fdef-image-03.png)
截图显示月目标、当前进度、差距和今日建议金额；数值为示例。

![已有路线的拜访路线分析](../assets/fxiaoke-help/fdef-image-04.png)
界面可见路线门店数、上次销量、历史平均/最高值和路线地图；数值为样例。

![片区选择与无路线规划](../assets/fxiaoke-help/fdef-image-05.png)
用户选片区后可查看地图和已选门店，并加入今日拜访计划。

![访线机会点结果](../assets/fxiaoke-help/fdef-image-06.png)
结果展示促销、新店、商品及活动建议，不代表机会已被业务确认。

![访线风险预警](../assets/fxiaoke-help/fdef-image-07.png)
画面展示欠款和未下单风险提醒；截图门店/金额为样例。

## 怎么用

打开今日目标建议卡核对目标进度和当日建议；路线卡先按是否已设置今日路线分支，再核对对应路线的历史销量。需要沿线机会或风险提示时查看对应卡片，并按卡片自己的时间和距离条件理解结果。已有/无路线分支见[[纷享销客访销AI助手已设路线与片区规划边界]]。

## 适用场景

适用于业代当天拜访开始前，需要准备目标进度、路线表现、沿线机会或路线风险信息的工作场景。

## 容易混的点

路线建议不等于必须执行的排班流程；该助手是一个独立场景，不要求与访店前、下单或拜访总结助手全部串行使用。机会提示也不等于促销资格或新店已确认。风险正文称“合作流水门店”，图片称“流失风险”，保留这一措辞差异。

## 失效边界

帮助页未披露路线算法、机会排序、活动数据来源、风险卡是否自动核验回款状态或建议准确率。具体数值仅限于对应卡片：社会活动范围为附近1公里，天气/节假日看未来1至2周；未下单风险条件是连续拜访3次或超过30天，不能外推成所有分析的统一阈值。

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [消费品AI访销大脑原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:15>) [消费品AI访销大脑原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:27>) | 场景与目标卡输入/输出 | EXTRACTED |
| [消费品AI访销大脑原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:35>) [消费品AI访销大脑原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:45>) | 已设路线与无路线处理 | EXTRACTED |
| [消费品AI访销大脑原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:51>) [消费品AI访销大脑原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:56>) [消费品AI访销大脑原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:65>) | 机会范围与风险条件 | EXTRACTED |

## 相关

- [[纷享销客访销AI助手已设路线与片区规划边界]]
- [[纷享销客消费品AI访销大脑业代工作场景方案]]
- [[纷享销客消费品AI访销大脑]]
- [[纷享销客-消费品AI访销大脑]]
