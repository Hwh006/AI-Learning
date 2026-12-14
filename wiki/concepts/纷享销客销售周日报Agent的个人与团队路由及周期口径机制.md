---
type: concept
title: 纷享销客销售周日报Agent的个人与团队路由及周期口径机制
concept_type: 机制
sources: [wiki/sources/纷享销客-销售周日报-Agent帮助页.md]
status: draft
tags: [纷享销客, 销售周日报Agent, 个人报表, 团队报表, ISO周, 日志日期]
---
# 纷享销客销售周日报Agent的个人与团队路由及周期口径机制

> 按请求对象和管理信号分流个人/团队报表，再将日报、ISO周报和自然月报映射到一致查询及日志日期。

## 是什么

该机制先判断请求关注单人还是多人/管理视角，再识别日报、周报或月报周期。个人与团队分别对应不同预设Skill；周期又决定查询窗口、标题与日志日期。它不决定数据是否有权限，权限由CRM访问范围另行约束。

## 有什么用

明确路由和周期可避免个人报表出现团队排名，也避免团队报表漏掉AE；日期口径一致后，报表标题、查询窗口与CRM日志日期才能相互对应。

## 怎么运作

先解析人员范围：提到“我”或单名销售，使用个人报表；团队、部门、区域、多个AE、排名、跨AE风险或主管介入属于团队管理信号。普通“本周销售周报”在没有团队信号时走个人报表。然后识别时间表达：日报按自然日，周报按ISO周一至周日，月报按自然月。“周日报”按周报理解。最后同口径生成标题、查询和日志日期：日报记录当天，周报记录ISO周日，月报记录月末。

## 怎么用

请求中写清单人或团队/区域/AE范围及报表周期；检查返回报表的人员范围与周期标题。团队报表默认先用用户明确给出的AE列表，其次团队、区域、行业组或经理下属范围，最后才使用当前管理者上下文。

## 适用场景

用户仅需复盘个人工作或提出没有管理视角的普通销售周报时走个人报表；涉及团队结果、AE对比或主管介入时走团队报表。

## 容易混的点

周期路由不同于数据权限：选到团队报表不等于有权读取所有AE；也不同于CRM取数批次，周期确定后才据范围与信息缺口查询数据。

## 失效边界

用户范围含糊、团队名单缺失或权限不足时，不能把“有数据的AE”当完整团队。企业自定义销售周规则需按租户确认，不能把手册给出的ISO周覆盖到所有企业自定义口径。周报不能用滚动7天替代ISO周。

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:32>) | 个人与团队各自绑定的预设Skill与适用场景 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:37>) | 个人报表的默认请求信号 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:62>) | 团队报表的适用对象及管理信号 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:242>) | 普通销售周报无管理信号时的个人路由判据 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 259 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:259>) | 日报、周报、月报的周期表达 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 260 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:260>) | ISO周及日志时间对应值 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:264>) | “周日报”按周报理解 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 266 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:266>) | 标题、查询与保存需使用一致日期口径 | EXTRACTED |

## 相关

[[纷享销客销售周日报Agent]] · [[纷享销客销售周日报Agent个人与团队报表路由边界]] · [[纷享销客销售周日报Agent的CRM分批取数与数据覆盖机制]] · [[纷享销客销售周日报Agent的报表交付与CRM日志确认边界]] · [[纷享销客-销售周日报-Agent帮助页]]
