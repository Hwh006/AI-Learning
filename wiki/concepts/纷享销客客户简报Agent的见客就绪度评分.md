---
type: concept
title: 纷享销客客户简报Agent的见客就绪度评分
concept_type: 指标
status: draft
sources: [sources/纷享销客-客户简报Agent帮助页-20260810.md]
tags: [纷享销客, 客户简报Agent, 见客就绪度, 信息完整度, 痛点匹配度, 竞争风险]
---
# 纷享销客客户简报Agent的见客就绪度评分

> 帮助页给出一个会前就绪度构成和分档，用于决定补信息、缩小目标或考虑延期；没有验证其预测效果。

## 是什么

文档将综合就绪度写为信息完整度35%、痛点匹配度35%、竞争风险反向30%，再根据商机概率对CRM赢率作小幅调整。分项涉及客户、决策链、互动、痛点和财务信号、产品匹配度、竞品阶段与关系准备度。[客户简报Agent帮助页原文，第 572 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:572>) [客户简报Agent帮助页原文，第 578 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:578>)

## 有什么用

衡量对象：本页记录的“见客就绪”是会前信息准备度，不是成交概率。口径：帮助页列出的3个加权分项和小幅CRM赢率调整；方向与分档：分高代表准备充分，分档建议见下表。它不能证明会议有效、预测成交或提供统计校准后的结果。


它把会前准备状态压缩为便于阅读的等级：80–100为就绪，60–79为准备中，40–59为不足，0–39为危险；文档分别建议按计划推进、补信息、缩小会议目标或考虑延期/先补证据。[客户简报Agent帮助页原文，第 580 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:580>) [客户简报Agent帮助页原文，第 585 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:585>)

## 怎么运作

衡量对象是会前信息就绪情况；口径由上述三项加权并附商机赢率小幅调整。分高表示材料准备更充分，分档建议可改变补信息、缩小目标或延期的判断，但文档数据不能证明评分能预测成交或已通过校准。

1. 查看客户、决策链、互动、痛点和财务信号的完整度。
2. 评估痛点证据与产品匹配程度。
3. 纳入竞品阶段、关系对比和竞争准备，并按反向项进入综合分。
4. 按帮助页所列等级解释准备状态；商机概率只作小幅调整。

该文档未公开子项归一公式或赢率调整的具体算法，因此不能从权重反推出完整评分实现。[客户简报Agent帮助页原文，第 572 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:572>) [客户简报Agent帮助页原文，第 578 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:578>)

## 怎么用

把分数作为补充准备提示，继续查看最高风险、缺失证据和今日目标；不要只凭总分决定是否拜访，也不能将帮助页分档当作已验证的成功率预测。[客户简报Agent帮助页原文，第 267 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:267>) [客户简报Agent帮助页原文，第 269 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:269>)

## 适用场景

此指标专用于见客前客户简报。其他简报可能呈现客户健康度或关系温度，但原文没有说它们共用见客就绪度分数。[客户简报Agent帮助页原文，第 206 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:206>) [客户简报Agent帮助页原文，第 572 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:572>)

## 容易混的点

- “就绪”分数是准备状态标签，不是商机赢率；CRM赢率仅作为文档所称的小幅调整。
- 权重和阈值是帮助页明确写出的规则，不等于经过校准的统计模型。
- 截图中的60分是示例，不构成真实客户数据或模型效果证据。

## 失效边界

没有训练/验证样本、计算子公式、量表校准或使用效果数据；因此只可复述该帮助页规则，不能宣称分数能预测成交。[客户简报Agent帮助页原文，第 578 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:578>) [客户简报Agent帮助页原文，第 582 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:582>)

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [[纷享销客-客户简报Agent帮助页-20260810]]；[评分构成，第 572 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:572>)、[权重，第 578 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:578>)、[分档，第 582 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:582>) | 衡量对象、构成口径与分档建议 | EXTRACTED；未验证效果 |


分项及权重见[客户简报Agent帮助页原文，第 572 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:572>) [客户简报Agent帮助页原文，第 578 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:578>)，等级建议见[客户简报Agent帮助页原文，第 580 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:580>) [客户简报Agent帮助页原文，第 585 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:585>)。截图实际可见60分和“准备中”圆环，见source图片说明；该值是示例。

## 相关

- [[纷享销客客户简报Agent的关键人关系温度量表]]

- [[纷享销客客户简报Agent]]

- [[纷享销客-客户简报Agent帮助页-20260810]]
- [[纷享销客标准客户360与见客前简报的场景边界]]
- [[纷享销客客户简报Agent四类客户经营简报实例]]
