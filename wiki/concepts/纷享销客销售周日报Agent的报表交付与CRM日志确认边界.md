---
type: concept
title: 纷享销客销售周日报Agent的报表交付与CRM日志确认边界
concept_type: 机制
sources: [wiki/sources/纷享销客-销售周日报-Agent帮助页.md]
status: draft
tags: [纷享销客, 销售周日报Agent, Markdown报表, HTML报表, CRM日志, 保存确认]
---
# 纷享销客销售周日报Agent的报表交付与CRM日志确认边界

> Markdown与HTML是报表的两种展示形态；CRM日志写入是另一个状态，须经中文预览、明确确认和写入权限。

## 是什么

该机制规定报表如何返回、如何保持不同格式内容一致，以及何时可以写入CRM日志。HTML页面生成只代表展示内容，不证明CRM保存成功。

## 有什么用

把展示与写入分开可以避免把生成文件当作业务沉淀，也给用户在写入前检查日期、总结和计划内容的机会。

## 怎么运作

先在对话中完整展示Markdown正文；按需要生成同前缀HTML。个人与团队HTML可以采用不同结构，团队版可用经营结果、AE表现、客户风险、管理行动等页签，但Markdown与HTML应共享人员范围、周期和关键结论。写CRM日志前先显示业务类型、日期、本期总结、下期计划、心得体会及点评人预览；用户检查后发送明确保存指令。未确认、需要修改、仍有疑问、团队范围不明或无日志写入权限时，不写入，也不声称成功。

## 怎么用

核对两种格式的人员范围、周期、结论一致；确认预览日期按日报当天、周报ISO周日、月报月末；只有在用户明确保存且权限具备时确认写入结果。

## 适用场景

查看周期报表、在Web/移动端展示HTML、生成CRM日志草稿及用户确认后的日志保存。

## 容易混的点

HTML生成与CRM写入不是同一状态；保存预览也不是保存成功。团队结果范围正确不自动代表个人具有日志写入权限。

## 失效边界

帮助页保存预览列出6项字段：业务类型、时间、本期总结、下期计划、心得体会和点评人。字段和枚举仍要按当前租户确认；没有明确确认或写权限时，流程停在预览阶段，保存结果要以系统返回为准。 [销售周日报 Agent帮助页原文，第 607 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:607>) [销售周日报 Agent帮助页原文，第 614 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:614>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:574>) | Markdown在对话完整展示的要求 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 591 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:591>) | 团队HTML可按主题组织页签且须与Markdown同范围同结论 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 602 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:602>) | CRM日志保存预览字段 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 614 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:614>) | 明确保存指令示例及日期规则 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 638 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:638>) | 未确认/范围不明时禁止写入以及HTML非保存状态 | EXTRACTED |
| [[纷享销客-销售周日报-Agent帮助页]] [销售周日报 Agent帮助页原文，第 797 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:797>) | CRM写入权限需要单独授权 | EXTRACTED |

## 相关

[[纷享销客销售周日报Agent]] · [[纷享销客销售周日报Agent的CRM分批取数与数据覆盖机制]] · [[纷享销客销售周日报Agent的个人与团队路由及周期口径机制]] · [[纷享销客-销售周日报-Agent帮助页]]
