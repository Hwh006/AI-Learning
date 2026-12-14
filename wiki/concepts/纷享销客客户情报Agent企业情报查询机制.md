---
type: concept
title: 纷享销客客户情报Agent企业情报查询机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-客户情报Agent帮助页.md, sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, 客户情报Agent, 企业情报查询, 主体确认, 招投标, 司法风险]
---
# 纷享销客客户情报Agent企业情报查询机制
> 企业情报查询从自然语言问题识别查询主题和企业主体，在六类情报中选择能力并返回带查询口径和来源说明的结果。

## 是什么

这是客户情报 Agent 中的企业情报查询能力。它支持工商经营、市场动态、上市公司、司法风险、知识产权和特殊组织六类企业情报。

## 有什么用

把跨情报入口的查询、主体核验、筛选、去重和字段整理汇总到一次自然语言查询中；返回内容同时标示查询口径和来源，便于用户判断结论适用范围。

## 怎么运作

用户描述企业和要查的主题；系统识别意图并确认主体，在六类能力中选择匹配范围；随后执行查询、筛选、去重和字段整理，返回结论、口径、关键记录、解读和来源。遇到主体不唯一、字段缺失、数据冲突或空结果时提示待确认事项和数据覆盖范围。

## 怎么用

在客户情报 Agent 中添加预设技能 sfa-intelligence-query；用户提出具体企业和问题后，检查返回的主体、口径、关键记录和来源说明，不能将模糊匹配或空结果当作确定事实。

## 适用场景

适用于拜访前核实股东与招投标、跟进商机时查询企业经营、市场新闻、上市财务、司法风险或知识产权等明确事实。

## 容易混的点

这是对外部企业情报的查询，不等同 CRM 内部对象检索或销售记录关联。生成的摘要/解读应结合来源和查询范围理解，不能把覆盖不足的结果当作全量事实。

## 失效边界

主体不唯一、数据字段缺失、数据源冲突或无返回结果均需按系统提示保留待核范围。公告列举 6 类情报能力，但没有承诺各类来源覆盖率、更新频率或所有企业均有数据。

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [【26年10月】AI产品更新说明原文，第 366 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:366>) | 自然语言意图、主体确认及六类能力范围 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 368 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:368>) | 查询处理步骤、结果结构及异常提示 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 388 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:388>) | 添加预设技能的配置入口 | EXTRACTED |


### 2026-11-05帮助页补充：主体确认与查询/报告边界

大陆与Global能力的分流取决于具体企业主体；名称、官网、地区和集团层级用于消歧。跨境集团需按实体分别判断，海外办公室或集团共享官网不足以确认主体归属。查询属于独立事实入口，不是报告的固定前置步骤；单项查询默认直接返回文字、列表或表格，并带主体、时间、来源和实际覆盖。

证据定位：[客户情报Agent帮助页原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:30>)；[客户情报Agent帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:38>)；[客户情报Agent帮助页原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:46>)；[客户情报Agent帮助页原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:99>).

## 相关

- [[纷享销客-客户情报Agent帮助页]]

- [[纷享销客客户情报Agent]]
- [[纷享销客会议中的业务数据识别与匹配呈现机制]]
- [[纷享销客]]
- [[纷享销客-【26年10月】AI产品更新说明]]

- [[纷享销客客户情报Agent专题报告与主报告编排机制]]
- [[纷享销客客户情报Agent中国大陆与Global能力适用边界]]
- [[纷享销客客户情报AgentGlobal关键人员分析机制]]
- [[纷享销客客户情报Agent客户产业链分析机制]]
- [[纷享销客客户情报Agent客户合作历史分析机制]]
- [[纷享销客客户情报Agent客户行业分析机制]]
## 图片与界面说明

![企业情报查询示例](../assets/fxiaoke-help/9ed0-image-34.jpg)
对话示例展示企业风险信息查询意图及返回内容，具体事实须看结果中的口径和来源说明。 [【26年10月】AI产品更新说明原文，第 384 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:384>)

![情报查询技能配置](../assets/fxiaoke-help/9ed0-image-35.png)
Agent技能配置页包含 sfa-intelligence-query 预设技能入口。 [【26年10月】AI产品更新说明原文，第 390 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:390>)


## 图片与界面说明

![客户情报Agent应用入口](../assets/fxiaoke-help/客户情报Agent/8b6e-image-03.png)
Agent应用输入区可选择客户情报Agent和模型，截图中尚无查询结果；它说明入口，不证明当前租户可用。[客户情报Agent帮助页原文，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:165>)
