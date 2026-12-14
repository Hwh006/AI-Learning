---
type: concept
title: 纷享销客资源调度Agent的工程师推荐与派单兜底机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年08月】AI产品更新说明.md, sources/纷享销客-资源调度Agent帮助页-20261013.md]
tags: [纷享销客, 服务通, 工程师候选筛选, 智能派单, 评分模型, 推荐解释, 派单兜底]
---
# 纷享销客资源调度Agent的工程师推荐与派单兜底机制

> 在原派单规则筛出的工程师范围内综合评分、解释并留痕；异常时回退原派单逻辑。

## 是什么

这是服务通派单中的候选推荐机制。规则先确定符合派单条件的工程师，Agent只在该集合内给出首选和候选排序，并记录推荐与最终指派结果。[AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>)

2026-10-13帮助页进一步说明管理员配置和派单员操作：自动派单规则可将资源调度Agent设为派单决策；手动派单规则则由管理员先设定工程师范围，再开启AI推荐。两条配置路径都不扩大现有候选范围。[资源调度Agent帮助页原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:17>) [资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>)

## 有什么用

将多个合格工程师按技能、SLA、距离、可用性和负载等维度综合呈现，并提供匹配度、理由和风险，使派单员有可查看的建议；公告称该机制也会记录采纳情况，供后续回查。[AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:107>)

## 怎么运作

1. 输入既有规则筛选出的工程师候选集，不扩展候选范围。
2. 管理员按技能、SLA、距离、可用性和负载配置评分模型；公告未给各维度计算公式。
3. Agent输出首选与候选排序，以及匹配度、距离、负载、推荐理由和风险提示；推荐分低于60分时不展示。
4. 派单员可采纳建议或从合规候选中改选；推荐、最终指派和采纳结果进入AI派单建议对象。
5. Agent无结果、异常或结果超出规则范围时回退原派单逻辑，不阻断流程。[AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:107>) [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>)

## 怎么用

管理员须先确认企业已开通资源调度Agent、具备派单规则配置权限，并在Agent管理中启用；工单指派人员还需要工单指派权限。帮助页要求工单补充客户、服务地址、预约时间和技能等信息，但未说缺少字段会阻断推荐。[资源调度Agent帮助页原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:35>) [资源调度Agent帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:38>) [资源调度Agent帮助页原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:47>)

自动派单路径：在自动派单规则中将指派对象设为工程师、指派模式设为动态匹配、派单决策选为资源调度Agent，配置评分模型并选择异常兜底规则。评分维度可包括技能、SLA、距离、可用性和负载；相对重要性按企业派单策略设置，评分用于候选排序，不修改资格规则。[资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:76>) [资源调度Agent帮助页原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:78>) [资源调度Agent帮助页原文，第 80 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:80>) [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:95>)

手动派单路径：先配置可指派工程师范围，再打开AI推荐并配置评分模型。历史手动规则默认关闭推荐；关闭后仍按原方式由派单员选择工程师，系统不调用资源调度Agent。[资源调度Agent帮助页原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:109>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>) [资源调度Agent帮助页原文，第 113 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:113>) [资源调度Agent帮助页原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:117>)

派单员在工单的指派工程师节点查看自动加载的首选推荐及更多候选，核对匹配度、距离、负载、理由和风险后，再采纳推荐或从符合规则的工程师中另选。采纳或另选后系统完成指派并回填人员、时间和状态；采纳失败时不修改原指派结果，可继续手动处理。[资源调度Agent帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:127>) [资源调度Agent帮助页原文，第 144 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:144>) [资源调度Agent帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:150>) [资源调度Agent帮助页原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:156>) [资源调度Agent帮助页原文，第 164 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:164>) [资源调度Agent帮助页原文，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:165>)

结果从“派单/质检 AI 结果查询 > AI 派单建议”回查，核对推荐人、最终指派人、是否采纳和结果状态；必要时再对照流程日志。[资源调度Agent帮助页原文，第 172 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:172>) [资源调度Agent帮助页原文，第 174 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:174>) [资源调度Agent帮助页原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:177>)

## 适用场景

适用于既有工单规则已圈定候选工程师、派单时需要综合多个维度比较并保留推荐与采纳记录的场景。公告一期仅支持内部工程师。[AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>)

## 容易混的点

Agent只负责对既有条件筛出的候选工程师排序，不替代规则筛选，也不扩大工程师权限范围。低分不展示与无结果/异常时回退是两种不同边界：前者是不显示推荐，后者是恢复原派单逻辑。[AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>)

## 失效边界

- 2026-08-29公告给出低于60分不展示的阈值；2026-10-13帮助页只写“分数过低”时不展示，没有给出数字。两份材料口径分别保留，不据此推定通用阈值或当前版本。[AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>) [资源调度Agent帮助页原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:136>)
- 两份材料均将推荐范围限定在规则已有候选；帮助页进一步说明当前仅推荐企业内部工程师，不包括服务组、服务商或服务商工程师。[资源调度Agent帮助页原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:48>) [资源调度Agent帮助页原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:54>)
- 评分权重、姓名、分数和工单字段均为界面示例；材料未提供计算公式、默认权重、推荐准确率或效果测量方法。[资源调度Agent帮助页原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:96>) [资源调度Agent帮助页原文，第 105 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:105>)
- Agent未启用或推荐失败时规则可不展示选项或维持原工程师列表；自动规则还可设置异常兜底，帮助页未证明当前租户已开通或启用。[资源调度Agent帮助页原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:66>) [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:137>)

## 图片与界面说明

![自动派单规则中的工程师、动态匹配与派单决策设置](../assets/fxiaoke-help/resource-scheduling-agent-20261013/image-02.png)
画面展示自动派单表单中的指派对象、匹配模式、决策和兜底字段；它说明配置位置，不证明截图中的字段当前已在租户启用。[资源调度Agent帮助页原文，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:88>)

![手动派单规则中的候选范围和AI推荐开关](../assets/fxiaoke-help/resource-scheduling-agent-20261013/image-04.png)
画面展示工程师范围条件、AI推荐开关和评分入口，帮助区分手动路径的候选设定与推荐开关。[资源调度Agent帮助页原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:121>)

![指派节点的推荐摘要和更多候选入口](../assets/fxiaoke-help/resource-scheduling-agent-20261013/image-05.png)
推荐卡显示匹配度、距离、负载和立即指派操作，下方可展开更多候选；数值为截图示例。[资源调度Agent帮助页原文，第 140 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:140>)

![AI派单建议的结果字段](../assets/fxiaoke-help/resource-scheduling-agent-20261013/image-08.png)
表格可见派单方式、推荐人员、最终指派、采纳与结果状态字段，说明推荐后可回查结果。[资源调度Agent帮助页原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:180>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-【26年08月】AI产品更新说明]] [AI产品更新说明原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:73>) [AI产品更新说明原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:109>) | 候选筛选边界、评分维度、推荐展示、记录和回退条件 | 帮助页明示；效果主张未独立验证 |
| [[纷享销客-资源调度Agent帮助页-20261013]] [资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>) | 自动派单与手动推荐各自的规则前提、人工决策位置、失败保留原派单路径和结果字段 | 2026-10-13帮助页明示；截图示例不代表当前配置 |
| [[纷享销客-【26年08月】AI产品更新说明]] [AI产品更新说明原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:93>) [AI产品更新说明原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:107>) | 管理员配置入口和派单员查看/采纳/回查路径 | 帮助页明示 |

## 相关

该机制是具名资源调度Agent的具体工作方式。操作条件、规则和界面见[[纷享销客-资源调度Agent帮助页-20261013]]与[[纷享销客资源调度Agent配置与派单结果核验方法]]；自动/手动规则边界见[[纷享销客自动派单与手动派单AI推荐的职责边界]]；产品条目见[[纷享销客资源调度Agent]]。
