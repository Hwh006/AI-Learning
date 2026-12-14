---
type: comparison
title: 纷享销客销售周日报Agent个人与团队报表路由边界
comparison_type: partition
sources: [wiki/sources/纷享销客-销售周日报-Agent帮助页.md]
status: draft
tags: [纷享销客, 销售周日报Agent, 个人报表, 团队报表, 请求路由, 人员范围]
---
# 纷享销客销售周日报Agent个人与团队报表路由边界

> 单人复盘或无团队管理信号的普通销售周报走个人报表；涉及多人、组织范围、AE比较或主管介入时走团队报表。

## 对比表

| 维度 | 个人报表 | 团队报表 | 判据 |
|---|---|---|---|
| 请求主体 | “我”、个人或单个销售人员 | 团队、部门、区域、行业组或多个AE | 请求是单人还是组织/多人范围。[销售周日报 Agent帮助页原文，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:240>) |
| 管理视角 | 个人执行、客户商机复盘、个人下一步 | AE对比、跨AE风险、主管介入和团队行动 | 是否要求横向比较、排名或主管管理动作。[销售周日报 Agent帮助页原文，第 241 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:241>) |
| 默认规则 | 无团队管理信号的普通“销售周报”默认个人周报 | 明确团队信号或多人管理需求时团队路由 | 普通销售周报是否包含团队、部门、主管或多个AE信号。[销售周日报 Agent帮助页原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:242>) [销售周日报 Agent帮助页原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:37>) |
| 范围确定 | 用户指定姓名/员工ID优先；“我”用当前人员上下文 | 明确AE列表优先，其次团队/区域/行业组/经理下属范围 | 是否需汇总多人，团队名单是否已明确。[销售周日报 Agent帮助页原文，第 251 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:251>) [销售周日报 Agent帮助页原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:253>) |
| 结果结构 | 单人承诺对账、风险和个人行动 | 团队整体、AE异常、客户商机和主管管理行动 | 结果是否需要团队聚合及管理行动。[销售周日报 Agent帮助页原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:32>) [销售周日报 Agent帮助页原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:33>) |

## 个人报表的适用边界

请求主体是本人或单个销售人员，目标为复盘个人执行、客户或商机时，使用个人报表；普通“本周销售周报”没有团队管理信号时也按个人报表处理。报表不应出现团队排名或主管资源协调动作。[销售周日报 Agent帮助页原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:37>) [销售周日报 Agent帮助页原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:242>)

## 团队报表的适用边界

请求涉及团队、部门、区域、多个AE、AE对比、排名、跨AE风险或主管介入时，使用团队报表。需要核对完整AE清单；团队报表不能退化为若干个人报表的拼接。[销售周日报 Agent帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:62>) [销售周日报 Agent帮助页原文，第 241 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:241>) [销售周日报 Agent帮助页原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:219>)

## 边界规则

先问报表服务的对象是单人还是组织范围；若只需一个人的经营复盘，走个人报表。若请求出现团队管理信号或要求比较多个AE，走团队报表，并明确名单/组织范围。普通销售周报在没有团队信号时按个人路由。数据权限是否覆盖所选人员是独立检查，不能因路由为团队就假定全部可读。[销售周日报 Agent帮助页原文，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:240>) [销售周日报 Agent帮助页原文，第 241 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:241>) [销售周日报 Agent帮助页原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:242>) [销售周日报 Agent帮助页原文，第 789 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:789>)

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 请求主体 | [销售周日报 Agent帮助页原文，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:240>) | EXTRACTED |
| 管理视角 | [销售周日报 Agent帮助页原文，第 241 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:241>) | EXTRACTED |
| 默认规则 | [销售周日报 Agent帮助页原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:242>) | EXTRACTED |
| 范围确定 | [销售周日报 Agent帮助页原文，第 251 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:251>) [销售周日报 Agent帮助页原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:253>) | EXTRACTED |
| 结果结构 | [销售周日报 Agent帮助页原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:32>) [销售周日报 Agent帮助页原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:33>) | EXTRACTED |

## 相关

[[纷享销客销售周日报Agent的个人与团队路由及周期口径机制]] · [[纷享销客销售周日报Agent的个人周期复盘机制]] · [[纷享销客销售周日报Agent的团队复盘与AE覆盖机制]] · [[纷享销客销售周日报Agent的CRM分批取数与数据覆盖机制]] · [[纷享销客销售周日报Agent]] · [[纷享销客-销售周日报-Agent帮助页]]
