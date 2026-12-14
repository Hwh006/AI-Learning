---
type: note
note_type: methodology
title: 纷享销客销售周日报Agent的配置与发布校验方法
tags: [销售报表Agent配置, 个人团队路由, CRM字段映射, 数据权限, 指标口径, 发布校验]
sources: [wiki/sources/纷享销客-销售周日报-Agent帮助页.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-11
---
# 纷享销客销售周日报Agent的配置与发布校验方法

> 按报表角色、路由、CRM字段、权限、口径、风险和输出逐层配置，再用真实个人/团队样例检查失败分支后发布；这是帮助页方法，尚无真实租户实施记录。

## 来源与适用范围

此流程适用于[[纷享销客销售周日报Agent]]，取自[[纷享销客-销售周日报-Agent帮助页]]的管理员配置指南，作为draft保留。原文没有客户实施、部署或测试结果；本页整理的是文档给出的配置建议，不代表产品已按此配置，也不代表发布已发生。

## 配置步骤

### 先定义角色与路由

同时挂载个人与团队Skill，确定各自角色范围。将“我”、个人销售、普通销售周报等请求路由到个人报表；团队、部门、区域、多个AE、AE对比和主管介入路由到团队报表。默认普通销售周报进入个人周报，“周日报”归为周报。准备边界请求逐一验证，而不是只测一个标准样例。[销售周日报 Agent帮助页原文，第 648 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:648>) [销售周日报 Agent帮助页原文，第 684 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:684>) [销售周日报 Agent帮助页原文，第 695 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:695>)

### 先确认对象与字段，再查询

对日志、销售记录和商机等核心对象执行字段描述，确认API名及字段存在后再查询。按实际指标缺口触发订单/回款、日程/外勤或客户/线索/联系人等补充对象；每次计划写明对象、时间窗、人员过滤、时间字段、选择字段和查询上限。查询失败不得表述为无数据。[销售周日报 Agent帮助页原文，第 734 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:734>) [销售周日报 Agent帮助页原文，第 735 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:735>) [销售周日报 Agent帮助页原文，第 753 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:753>) [销售周日报 Agent帮助页原文，第 770 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:770>)

### 核实读取范围与日志写入权限

用个人账号验证本人可见数据范围，用管理账号验证团队覆盖；缺少成员、权限不足、无数据和查询失败分别记录。CRM日志写入权限需单独配置；确认员范围、写权限和对象必填项，不要将读取权限推为写入权。[销售周日报 Agent帮助页原文，第 787 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:787>) [销售周日报 Agent帮助页原文，第 789 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:789>) [销售周日报 Agent帮助页原文，第 797 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:797>)

### 统一周期、指标与风险规则

日报按自然日、周报按ISO周或企业确认的销售周、月报按自然月；标题、查询和日志保存日期保持同一范围。确认目标完成率分子分母、成交/回款字段、Pipeline计算及深度阶段定义。手册数值是预设基准，可按企业口径调整；用真实样例核对计算、风险事实和行动字段。[销售周日报 Agent帮助页原文，第 818 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:818>) [销售周日报 Agent帮助页原文，第 827 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:827>) [销售周日报 Agent帮助页原文，第 837 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:837>) [销售周日报 Agent帮助页原文，第 1020 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:1020>)

### 验证输出和写入门槛

检查Markdown正文完整展示，HTML与Markdown使用同一人员范围和周期且关键结论一致。团队HTML页签可组织经营、AE、客户风险和管理行动。检查日志预览字段及周期日期；未收到明确保存指令、仍需修改、范围不清或用户无写权限时，不写CRM日志。[销售周日报 Agent帮助页原文，第 882 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:882>) [销售周日报 Agent帮助页原文，第 890 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:890>) [销售周日报 Agent帮助页原文，第 602 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:602>) [销售周日报 Agent帮助页原文，第 638 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:638>)

### 发布前的通过条件

原文列出的发布检查包括个人/团队路由正确，周期一致，字段确认，权限范围符合，风险判断有事实依据，行动规则符合配置，保存需要用户明确确认。测试失败时继续使用当前已验证版本并按失败项修正；本帮助页没有记录具体租户是否完成上述测试或发布。[销售周日报 Agent帮助页原文，第 934 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:934>) [销售周日报 Agent帮助页原文，第 945 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:945>) [销售周日报 Agent帮助页原文，第 952 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/8d9b-销售周日报-Agent/article.md:952>)

## 相关机制

路由及日期见[[纷享销客销售周日报Agent的个人与团队路由及周期口径机制]]；CRM字段、查询批次与覆盖见[[纷享销客销售周日报Agent的CRM分批取数与数据覆盖机制]]；指标风险见[[纷享销客销售周日报Agent的指标口径与风险阈值]]；输出和保存确认见[[纷享销客销售周日报Agent的报表交付与CRM日志确认边界]]。

## 失效边界

- 未核实目标租户的对象、字段、枚举或权限时，不能按示例值直接发布。
- 测试数据未覆盖个人/团队、周期边界、权限不足、查询失败、无数据、预览修改和未确认等分支时，测试结果不足以证明发布安全。
- 预设指标和风险数值不是行业基准；配置值要由企业确认。
- 当前预设Skill是否可复制、租户是否实际执行本方法及发布结果仍未知。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-11 | 根据管理员配置指南整理为draft校验方法 | 尚无租户实施与验证记录 |
