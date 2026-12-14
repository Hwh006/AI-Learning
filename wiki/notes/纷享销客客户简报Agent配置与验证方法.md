---
type: note
note_type: methodology
title: 纷享销客客户简报Agent配置与验证方法
tags: [纷享销客, 客户简报Agent, Agent配置, Skill挂载, 意图路由, CRM字段校验, 客户Memory]
sources: [sources/纷享销客-客户简报Agent帮助页-20260810.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-11
---
# 纷享销客客户简报Agent配置与验证方法

> 按帮助页完成客户简报Agent的场景路由、数据权限、字段与输出核验，再用测试客户确认每种简报按预期返回；此方法是单一帮助页的draft，不代表当前租户已完成配置。

## 适用场景与问题

用于管理员依据纷享销客客户简报Agent帮助页搭建或复核四类简报入口。目标是确认请求路由正确、对象可读、字段与关联可用、Memory范围合规且输出保留数据覆盖状态。帮助页没有提供租户实际配置证据。[客户简报Agent帮助页原文，第 464 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:464>) [客户简报Agent帮助页原文，第 469 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:469>)

## 配置前核对

先确认执行人拥有Agent配置权限；业务人员也必须能读取目标客户及相关记录。帮助页未说明权限申请流程。[客户简报Agent帮助页原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:84>) [客户简报Agent帮助页原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:108>)

## 创建与路由

1. 在Agent配置入口创建或打开客户简报Agent。
2. 在Skill挂载区挂载四个专用Skill：见客前、标准360、高层陪访和团队交接。
3. 在意图路由配置对应触发语句，并准备四种不同任务的测试请求。
4. 管理员用测试客户验证请求命中正确的简报场景。[客户简报Agent帮助页原文，第 466 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:466>) [客户简报Agent帮助页原文，第 468 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:468>) [客户简报Agent帮助页原文，第 471 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:471>) [客户简报Agent帮助页原文，第 480 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:480>) [客户简报Agent帮助页原文，第 469 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:469>)

路由检查应覆盖例如“客户360/客户画像”“见客前/会议”“领导陪访/商机升级”“客户交接/接手”等原文短语；不能只因措辞不同就将不同业务目标并成一类。[客户简报Agent帮助页原文，第 482 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:482>) [客户简报Agent帮助页原文，第 485 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:485>)

## CRM对象、字段与权限

对照客户、商机、联系人、销售记录、竞品、合同、订单、回款、日程、外勤和人员对象，确认对象存在、API名与字段口径、客户ID关联、时间筛选能力及当前用户对象/字段权限。使用测试客户验证返回数据；客户健康、CSM预警和流失原因可能是自定义数据，先核对schema再读取。[客户简报Agent帮助页原文，第 489 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:489>) [客户简报Agent帮助页原文，第 504 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:504>) [客户简报Agent帮助页原文，第 512 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:512>)

## Memory、模式与输出

启用客户Memory后，定义可读的事件、关系变化和承诺状态；读取范围须与用户权限一致，并用测试客户核对历史事件来源。按场景配置lite、normal、full模式，再为四类简报选择对应HTML模板，启用Markdown正文、保留数据覆盖摘要，并核对桌面/移动端可读性及Markdown与HTML事实一致。[客户简报Agent帮助页原文，第 516 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:516>) [客户简报Agent帮助页原文，第 520 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:520>) [客户简报Agent帮助页原文，第 522 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:522>) [客户简报Agent帮助页原文，第 541 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:541>)

## 验收检查

- 四种测试请求各自命中对应场景。
- 首屏先显示结论与实际数据覆盖状态。
- 权限不足不被标记为无数据。
- 对象和字段取数与测试客户可复核。
- 输出区分事实、推断和未知；HTML与Markdown内容一致。
- 默认不自动写回CRM；任何写入有单独授权与用户确认。[客户简报Agent帮助页原文，第 115 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:115>) [客户简报Agent帮助页原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:190>) [客户简报Agent帮助页原文，第 601 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:601>) [客户简报Agent帮助页原文，第 602 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:602>) [客户简报Agent帮助页原文，第 603 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:603>)

## 失效边界

若对象或字段权限、schema、关联关系或Agent配置入口与帮助页不同，按本页流程无法直接确认配置完成；应以当前租户配置和实际测试结果为准。帮助页未给出错误码、回滚步骤、评测集或模型效果指标。[客户简报Agent帮助页原文，第 503 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:503>) [客户简报Agent帮助页原文，第 508 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:508>)

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-11 | 基于2026-08-10帮助页整理管理员配置与验证方法 | 首次起草 |

## 相关

- [[纷享销客-客户简报Agent帮助页-20260810]]
- [[纷享销客客户简报Agent]]
- [[纷享销客客户简报Agent的数据覆盖状态与权限语义]]
- [[纷享销客客户简报Agent四类客户经营简报实例]]
