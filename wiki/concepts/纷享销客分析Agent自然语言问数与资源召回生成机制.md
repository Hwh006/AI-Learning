---
type: concept
title: 纷享销客分析Agent自然语言问数与资源召回生成机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-分析Agent.md]
tags: [纷享销客, 分析Agent, 自然语言问数, 统计图召回, 资源生成]
---
# 纷享销客分析Agent自然语言问数与资源召回生成机制
> 分析Agent先按自然语言或语音需求检索已有统计图和业务分析资源；未找到合适图表时，按用户提供的指标、时间和维度生成图表。

## 是什么

这是纷享销客分析Agent将问句转为既有分析资源或新统计图的产品机制。它包括统计图召回、报表/拼表/驾驶舱打开，以及未命中时的新图生成。该机制讲产品行为，不推断其内部使用何种模型、语义层或查询语言。

## 有什么用

业务用户可用一句话查找已配置的图表或资源；当已有图表不满足需求时，可要求Agent按指标、时间范围和分析维度生成图表。生成后可全屏查看、预览、保存、继续问AI洞察或追问。[分析Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:44>)

## 怎么运作

1. 输入文本或语音描述分析需求。系统从开箱预置图表库和租户自定义统计图中寻找匹配图表；产品帮助没有披露检索算法或匹配阈值。[分析Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:37>)
2. 若有匹配统计图，返回图表，可全屏查看或进入详情；若没有合适图表，则根据用户描述的指标、时间范围和维度生成新图。[分析Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:44>)
3. 用户可在图表基础上查看AI洞察、保存生成图表或继续追问。该帮助页没有说明生成失败率、查询口径执行保证或模型内部过程。[分析Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:44>)
4. 对“打开某报表/拼表/驾驶舱”一类请求，Agent可以返回对应资源卡片并打开详情。报表统计表和拼表统计表可召回，报表交叉表暂不支持；召回打开时不能同步用自然语言改数据范围。[分析Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:120>) [分析Agent原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:297>)

## 怎么用

提问时给出业务对象、时间范围、指标、分析维度或过滤条件，并在首次结果不符时补充统计口径或展示维度。图表提问可采用“时间范围 + 指标 + 维度”结构，但这只是帮助页给出的表达建议，不保证召回或生成准确。[分析Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:47>) [分析Agent原文，第 279 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:279>)

![会话中召回统计图](../assets/fxiaoke-help/a62c-image-03.png)
图中会话返回统计图及其图表操作入口，用户可查看详情或全屏。截图里的图表内容属于界面示例。[分析Agent原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:94>)

![生成统计图的会话结果](../assets/fxiaoke-help/a62c-image-04.png)
图中展示对话生成的统计图结果；图表数字是示例值，不代表真实经营结果。[分析Agent原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:107>)

## 适用场景

- 用户需要用自然语言定位已有统计图、报表、拼表或驾驶舱。
- 已有统计图不足以回答问题，需要按明确的指标、时间和维度生成新统计图。
- 用户已经打开报表或拼表，可以在详情页自行调整筛选条件。

## 容易混的点

- 统计图召回与统计图生成是两种分支：已有图表适配时先返回既有图表，否则才生成新图。
- 报表、拼表、驾驶舱的“打开资源”不等同于在问句中改变资源数据范围；后者不支持。
- AI可见是资源进入Agent调用范围的管理条件，不会替代原有功能权限和数据权限校验，详见[[纷享销客分析Agent资源AI可见与既有权限校验机制]]。

## 失效边界

帮助页建议补足对象、时间、指标、维度和口径，但没有给出准确率、覆盖率或失败诊断规则。缺少合适的既有图表时能否生成，也依赖请求信息；应检查返回图表是否匹配所需指标、时间、维度，必要时追问。报表交叉表不能召回，报表/拼表打开过程不能同步自然语言改数据范围。[分析Agent原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:116>) [分析Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:137>)

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [分析Agent原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:42>)、[分析Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:44>)、[分析Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:47>)、[分析Agent原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:118>) | 指标条件筛选、图表召回/生成及追问建议 | EXTRACTED |
| [分析Agent原文，第 122 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:122>)、[分析Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:137>)、[分析Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:138>)、[分析Agent原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:297>) | 业务分析资源召回、类型与范围限制 | EXTRACTED |

## 相关

- [[纷享销客分析Agent问数与结果核对方法]]
- [[纷享销客分析Agent资源AI可见与既有权限校验机制]]
- [[纷享销客分析Agent的AI洞察结果与入口机制]]
- [[纷享销客-分析Agent]]
