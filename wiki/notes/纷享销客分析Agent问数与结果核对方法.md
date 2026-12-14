---
type: note
note_type: methodology
author: human
version: 1
created: 2026-11-10
title: 纷享销客分析Agent问数与结果核对方法
status: draft
sources: [sources/纷享销客-分析Agent.md]
tags: [纷享销客, 分析Agent, 问数, 结果核对, 统计口径]
---
# 纷享销客分析Agent问数与结果核对方法

## 适用场景与问题

当分析Agent没有召回预期图表、生成结果不符合问题，或用户需要沿结果继续分析时，可用这套提问和核对方法。它是该帮助页明确给出的操作建议；不代表系统能保证按提示准确理解，也不补充原文未披露的验证算法。

## 提问前补齐分析条件

按问题补足五类信息：业务对象（产品、客户、订单等）、时间范围、指标、分析维度或筛选条件，以及统计口径和图表展示维度。帮助页推荐用“时间范围 + 指标 + 维度”表达，例如“近三个月各产品的销售额趋势”。[分析Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:47>) [分析Agent原文，第 279 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:279>)

![分析Agent对话中的统计图](../assets/fxiaoke-help/a62c-image-02.png)
界面示例展示对话提出分析请求后返回统计图与洞察内容，说明用户可在一处查看问数结果。图中文字和数值仅属样例。[分析Agent原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:76>)

## 检查返回结果并继续追问

先检查图表是否回答了原问题，再核对图表指标、时间范围和展示维度是否符合预期。若没有生成预期图表，补充时间或指标后重问；若图表结果与预期不符，按帮助页建议追问明确筛选条件、统计口径或展示维度。帮助页未规定更细的核验标准，因此具体业务口径仍应由使用者结合实际问题确认。[分析Agent原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:116>) [分析Agent原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:118>)

召回图表可打开详情或全屏查看。若问句打开报表或拼表时需要改变数据范围，应在资源详情页自行调整筛选条件，不能把筛选要求与“打开资源”请求捆成一个自然语言步骤。[分析Agent原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:94>) [分析Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:137>) [分析Agent原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:297>)

## 结果不能直接作为业务事实

AI洞察可以给出总结、趋势、异常/差异识别和决策建议；页面将建议描述为供用户理解和参考的输出，没有给出效果数据、因果验证或自动执行业务行动的说明。使用时先核对图表数据范围与统计口径，再把建议作为进一步分析线索。[分析Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:51>) [分析Agent原文，第 293 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:293>)

![AI洞察结果区域](../assets/fxiaoke-help/a62c-image-08.png)
截图呈现AI洞察结果文本的位置，不证明其中示例判断经过验证。

## 失效边界

该方法无法弥补租户中不存在可召回图表、统计口径未定义、权限不足或资源被设为AI不可见等问题。自然语言提示只改善问题表达的完整度；若结果仍偏离需求，回到指标、时间、维度和筛选条件逐项核对。[分析Agent原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:61>) [分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>)

## 相关

- [[纷享销客分析Agent自然语言问数与资源召回生成机制]]
- [[纷享销客分析Agent的AI洞察结果与入口机制]]
- [[纷享销客-分析Agent]]

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-10 | 根据分析Agent帮助页整理提问和结果核对方法 | 首次起草 |
