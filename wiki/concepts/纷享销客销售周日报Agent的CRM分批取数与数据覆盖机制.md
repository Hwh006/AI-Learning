---
type: concept
title: 纷享销客销售周日报Agent的CRM分批取数与数据覆盖机制
concept_type: 机制
sources: [wiki/sources/纷享销客-销售周日报-Agent帮助页.md]
status: draft
tags: [纷享销客, 销售周日报Agent, CRM取数, 分批查询, 数据权限, 数据覆盖]
---
# 纷享销客销售周日报Agent的CRM分批取数与数据覆盖机制

> 先确认对象字段并读取核心CRM事实，仅在特定问题触发时补查其他对象；把查询失败、权限不足与无数据分开呈现。

## 是什么

该机制描述周期报表所依赖的数据源顺序、查询批次、人员范围和覆盖状态。它是手册给出的配置与查询建议，不是对某租户接口实现的证明。

## 有什么用

按批次查询让日志、销售记录和商机等核心事实优先，避免无目的地读取所有对象。覆盖状态说明结论来自空数据还是未访问、权限受限或查询出错。

## 怎么运作

先用字段描述确认对象API和字段，绝不猜字段。核心批次读取日志、销售记录和商机；成交/回款不能判断或用户要求明细时触发订单与回款查询；承诺、会议、拜访或待办无法判断时查日程/外勤；缺客户、线索、联系人、行业或状态时再扩展。每次计划需明确对象、时间窗、人员过滤、时间字段、选择字段和查询上限。个人只读本人可见数据，团队读取需覆盖成员范围；CRM日志写权限另行授权。将结果分成已读取、无数据、权限不足、未触发查询、查询失败。

## 怎么用

核查每条结论关联的数据对象与周期；只有命中条件才执行补充批次；对查询结果记录覆盖状态。字段不存在时先describe；查询错误或权限问题需显式披露。

## 适用场景

个人或团队销售周期报表需要从CRM多对象汇总事实、判断数据覆盖并解释缺口时。

## 容易混的点

未触发查询不等于无数据；查询失败不等于业务为空；权限不足不是数据为零。数据权限也不同于日志写入权限。

## 失效边界

手册把取数安排为5个批次：A字段确认、B核心事实、C成交/回款、D承诺/活动、E扩展上下文；C至E仅在信息缺口触发时执行。对象API名、字段、查询限制、员工ID和日志必填项仍须在当前租户核验。手册没有实际连接器执行结果；不要把建议批次称为已部署的系统架构。 [销售周日报 Agent帮助页原文，第 987 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:987>) [销售周日报 Agent帮助页原文，第 992 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:992>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 727 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:727>) | 手册配置CRM数据源字段映射的章节 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 727 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:727>) | CRM对象及API名称和数据用途表 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 735 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:735>) | 字段未确认不猜测且查询失败不等于无数据 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 753 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:753>) | Batch A至E触发条件表 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 787 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:787>) | 先字段确认、核心查询、按需补查并记录覆盖状态 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 789 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:789>) | 个人/团队读取范围和写权限分离 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 1076 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:1076>) | 覆盖状态分类 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 1078 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:1078>) | 已读取、无数据、权限不足、未触发、失败的解释 | EXTRACTED |

## 相关

[[纷享销客销售周日报Agent]] · [[纷享销客销售周日报Agent的个人与团队路由及周期口径机制]] · [[纷享销客销售周日报Agent的指标口径与风险阈值]] · [[纷享销客销售周日报Agent的报表交付与CRM日志确认边界]] · [[纷享销客-销售周日报-Agent帮助页]]
