---
type: comparison
title: 纷享销客自动派单与手动派单AI推荐的职责边界
comparison_type: partition
sources: [sources/纷享销客-资源调度Agent帮助页-20261013.md]
status: draft
tags: [纷享销客, 服务通, 自动派单, 手动派单, AI推荐, 工程师指派, 职责边界]
---
# 纷享销客自动派单与手动派单AI推荐的职责边界

> 自动派单规则把资源调度Agent设为派单决策；手动派单规则由派单员查看推荐并完成指派。两条路径分别由规则配置启用，均受现有工程师候选范围约束。

## 对比表

| 维度 | 自动派单规则 | 手动派单规则开启AI推荐 | 边界判据 |
|---|---|---|---|
| 配置入口 | 服务通系统设置中的自动派单规则 | 服务通系统设置中的手动派单规则 | 当前要配置的是自动派单规则还是手动派单规则。[资源调度Agent帮助页原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:76>) [资源调度Agent帮助页原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:109>) |
| Agent介入位置 | 将资源调度Agent选为派单决策 | 先设定工程师范围，再开启AI推荐 | 希望Agent作为规则中的派单决策，还是在人工选择前提供推荐。[资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>) [资源调度Agent帮助页原文，第 113 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:113>) |
| 必要配置 | 指派对象为工程师、指派模式为动态匹配；配置评分模型和异常兜底规则 | 先选全部/指定/函数过滤/条件过滤范围，再设评分模型 | 自动路径是否满足工程师+动态匹配条件；手动路径是否先明确工程师范围。[资源调度Agent帮助页原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:78>) [资源调度Agent帮助页原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:79>) [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:112>) |
| 派单员的决定位置 | 规则将Agent配置为派单决策；帮助页没有把此路径描述为指派员在推荐卡上逐项选择 | 指派节点自动展示首选与更多候选，派单员核对理由/风险后采纳或另选合格工程师 | 当前操作是否需要派单员从候选中亲自选择并完成指派；手动路径明确保留此动作。[资源调度Agent帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:127>) [资源调度Agent帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:150>) [资源调度Agent帮助页原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:156>) |
| 关闭或未选择Agent | 未选择Agent时继续原有派单决策 | 历史规则默认关闭AI推荐；关闭后按原方式人工选择 | 仅在需要启用相应AI介入方式时打开该路径；关闭后应验证原流程仍工作。[资源调度Agent帮助页原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:85>) [资源调度Agent帮助页原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:117>) [资源调度Agent帮助页原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:118>) |
| 候选边界 | 只在现有规则符合条件的工程师范围内生效 | 同样只在符合手动规则条件的工程师范围内推荐 | 若期望AI扩展工程师资格或推荐服务商工程师，两条路径都不满足该要求。[资源调度Agent帮助页原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:51>) [资源调度Agent帮助页原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:54>) |
| 结果失败时 | 管理员配置异常兜底规则；帮助页验证无推荐时检查原流程可继续 | 推荐失败时保持原工程师列表，可继续手动指派 | 检查各自失败后的原派单路径，不把“无推荐”和“回退”都解释成分数阈值。[资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:137>) [资源调度Agent帮助页原文，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:192>) |

## 自动派单规则的适用边界

当管理员配置的是自动派单规则，并且指派对象为工程师、模式为动态匹配，且希望将Agent配置为派单决策时，按此路径配置评分模型与异常兜底。帮助页没有给出额外的自动化时序或指派失败状态定义，不能从“Agent作派单决策”推演未载明行为。[资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:76>) [资源调度Agent帮助页原文，第 80 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:80>) [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>)

## 手动派单规则开启AI推荐的适用边界

当需要先限定可指派工程师范围，并由派单员在指派节点核对AI建议、采纳或另选时，配置手动派单规则并开启AI推荐。历史规则默认关闭，关闭或推荐失败时可沿原人工指派流程处理。[资源调度Agent帮助页原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:107>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>) [资源调度Agent帮助页原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:117>) [资源调度Agent帮助页原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:162>)

## 边界规则

- 两种模式可按各自规则分别配置；原文未说明是否存在跨规则的全局互斥。不要把配置路径差异解释成一个统一开关。
- 自动派单路径的判据是使用自动派单规则，并配置工程师对象、动态匹配和Agent派单决策。
- 手动推荐路径的判据是使用手动派单规则，先限定工程师范围，再由派单员在推荐结果中人工采纳或另选。
- 两条路径都不扩大规则筛选的工程师候选范围，也不改变接单、拒单和改派流程。
- 若期望推荐企业外服务商工程师，当前帮助页限定下不适用；帮助页所述范围仅为企业内部工程师。

以上边界依据帮助页明示的规则类型、配置条件和派单员操作整理。两类规则可分别配置并使用，属于partition而非全局互斥选择；不据此判断具体企业应启用哪一种。[资源调度Agent帮助页原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:17>) [资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:109>)

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 配置入口 | [资源调度Agent帮助页原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:76>) [资源调度Agent帮助页原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:109>) | EXTRACTED |
| Agent介入位置 | [资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>) [资源调度Agent帮助页原文，第 113 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:113>) | EXTRACTED |
| 必要配置 | [资源调度Agent帮助页原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:78>) [资源调度Agent帮助页原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:79>) [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:112>) | EXTRACTED |
| 派单员的决定位置 | [资源调度Agent帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:127>) [资源调度Agent帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:150>) [资源调度Agent帮助页原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:156>) | EXTRACTED |
| 关闭或未选择Agent | [资源调度Agent帮助页原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:85>) [资源调度Agent帮助页原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:117>) [资源调度Agent帮助页原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:118>) | EXTRACTED |
| 候选边界 | [资源调度Agent帮助页原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:51>) [资源调度Agent帮助页原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:54>) | EXTRACTED |
| 结果失败时 | [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:137>) [资源调度Agent帮助页原文，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:192>) | EXTRACTED |

## 相关

- [[纷享销客资源调度Agent的工程师推荐与派单兜底机制]]：理解两种路径共用的候选排序和失败兜底。
- [[纷享销客资源调度Agent配置与派单结果核验方法]]：查看配置和验收步骤。
- [[纷享销客资源调度Agent]]：查看产品入口和时点说明。
- [[纷享销客-资源调度Agent帮助页-20261013]]：查看本页各项差异的原文依据及截图。
