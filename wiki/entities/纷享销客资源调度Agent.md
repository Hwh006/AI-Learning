---
type: entity
title: 纷享销客资源调度Agent
aliases: [资源调度 Agent, 资源调度Agent]
entity_type: 产品
sources: [sources/纷享销客-【26年08月】AI产品更新说明.md, sources/纷享销客-资源调度Agent帮助页-20261013.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [纷享销客, 服务通, 资源调度Agent, 工程师推荐, 智能派单, 手动派单]
---
# 纷享销客资源调度Agent

> 服务通中用于在派单候选范围内推荐和排序工程师的具名Agent。

## 是什么

资源调度Agent是服务通中的具名派单推荐能力。2026-08公告介绍其灰度发布时点；2026-10帮助页说明管理员启用与配置、派单员查看推荐和回查结果。两份材料描述不同日期的帮助口径，均不证明当前租户已开通或启用。[AI产品更新说明原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:60>) [AI产品更新说明原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:62>) [AI产品更新说明原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:65>)

## 关键事实

| 属性 | 已核实内容 | 来源 |
|---|---|---|
| 产品归属 | 服务通，功能分类为AI现场服务 | [AI产品更新说明原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:64>) |
| 候选范围 | 仅对既有规则筛选出的合格工程师排序，不扩展工程师范围 | [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) |
| 使用方式 | 自动派单规则可选Agent作派单决策；手动派单规则可开启AI推荐 | [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) |
| 配置维度 | 技能、SLA、距离、可用性、负载 | [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) |
| 推荐信息 | 匹配度、距离、负载、推荐理由和风险提示 | [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) |
| 发布范围与门槛 | 一期支持内部工程师；推荐分低于60分不展示 | [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>) |
| 留痕与兜底 | 推荐、最终指派与采纳结果记录到AI派单建议对象；无结果、异常或超出规则范围时回退原派单逻辑且不阻断 | [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>) |
| 帮助页配置 | 自动派单规则将Agent作为派单决策，手动派单规则可按工程师范围开启AI推荐；两条路径均只在规则候选内作用 | [资源调度Agent帮助页原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:17>) [资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:109>) |
| 帮助页适用范围 | 2026-10-13帮助页说本期仅推荐企业内部工程师，服务组、服务商及服务商工程师除外 | [资源调度Agent帮助页原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:48>) [资源调度Agent帮助页原文，第 216 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:216>) |

## 素材中的定位

- 管理员可在Agent管理启用资源调度Agent，再配置自动派单规则中的动态匹配、评分维度和兜底规则；手动派单可设置工程师范围并启用AI推荐。配置细节见[[纷享销客资源调度Agent的工程师推荐与派单兜底机制]]。[AI产品更新说明原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:93>) [AI产品更新说明原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:96>) [AI产品更新说明原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:99>)
- 派单员进入工单“指派工程师”节点后可查看推荐、采纳推荐或从合规候选中改选，并可在AI派单建议查询中回查结果。[AI产品更新说明原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:107>)
- 2026-10帮助页补充管理员启用、自动派单/手动推荐规则配置、指派节点复核以及结果查询字段；详见[[纷享销客-资源调度Agent帮助页-20261013]]和[[纷享销客资源调度Agent配置与派单结果核验方法]]。[资源调度Agent帮助页原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:58>) [资源调度Agent帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:127>)

## 出现记录

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-【26年08月】AI产品更新说明]] | 公告介绍候选范围、评分维度、推荐信息、留痕方式和回退条件。 | [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>) |
| [[纷享销客-资源调度Agent帮助页-20261013]] | 帮助页介绍开通/启用前提、自动派单和手动推荐配置、内部工程师范围、派单员复核及AI派单建议结果查询；这是页面日期口径。 | [资源调度Agent帮助页原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:4>) [资源调度Agent帮助页原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:35>) [资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:109>) [资源调度Agent帮助页原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:176>) |

已核读两份素材，且各自日期与说明范围分别保留；队列中其他材料尚待核验，不能据此判断其是否提及。

## 生命周期

当前状态：未知。2026-08公告记载当时处于灰度；2026-10帮助页将企业开通、管理员启用作为使用前提。这两项均为来源时点的说明，未说明当前租户实际状态。[AI产品更新说明原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:4>) [AI产品更新说明原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:62>)

## 图片与界面说明

![资源调度Agent管理界面](../assets/fxiaoke-help/778e-image-05.png)
左侧导航包含技能、知识库、上下文和事件日志等区域，中间显示Agent名称、设定与模型，右侧是ShareAgent调试预览；图中展示管理与调试界面，不代表线上租户状态。

![智能派单候选推荐](../assets/fxiaoke-help/778e-image-07.jpg)
工单节点的推荐卡展示匹配度、距离、负载、理由/风险和立即指派按钮，下方有其他候选；分数和工单均为截图示例。

![资源调度Agent管理员启用与配置入口](../assets/fxiaoke-help/resource-scheduling-agent-20261013/image-01.png)
画面展示Agent管理中的资源调度Agent设置入口与名称/角色信息，用于定位管理员配置操作；不表示租户已启用。[资源调度Agent帮助页原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:69>)

![AI派单建议回查结果表](../assets/fxiaoke-help/resource-scheduling-agent-20261013/image-08.png)
表格列出推荐与最终指派、采纳和结果状态等字段，说明产品提供结果回查界面；示例数据不是实际工单记录。[资源调度Agent帮助页原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:180>)

## 相关
- [[纷享销客]]：返回品牌产品索引。

- [[纷享销客资源调度Agent的工程师推荐与派单兜底机制]]：候选筛选、推荐、留痕与回退机制。
- [[纷享销客-【26年08月】AI产品更新说明]]：2026-08公告原文和时点说明。
- [[纷享销客-资源调度Agent帮助页-20261013]]：2026-10帮助页原文、操作和界面证据。
- [[纷享销客自动派单与手动派单AI推荐的职责边界]]：查看两种规则路径的责任分工。
- [[纷享销客资源调度Agent配置与派单结果核验方法]]：查看配置、测试和结果回查步骤。
