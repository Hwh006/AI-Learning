---
type: concept
title: 纷享销客对象列表页AI产物组件关联与展示机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, AI产物, 对象列表页, 布局设计器, 报告关联]
---
# 纷享销客对象列表页AI产物组件关联与展示机制
> 对象列表布局可加入AI产物组件，管理员配置显示方式，用户再将外部情报报告关联到业务对象上下文中查看。

## 是什么

AI产物组件让 Agent 基于客户对象生成的外部新闻、工商情报或上市公司数据报告，可以在对象详情或列表页面展示。公告特指列表页布局新增组件，并分别展示 Web 与移动端的配置和关联操作。

## 有什么用

用户可以在浏览对象列表时查看并关联报告，减少跨页面查找；布局配置由管理员控制，用户按对象选择已有产物。

## 怎么运作

管理员在对象列表页布局设计器中添加 AI 产物组件并配置展示属性；前台用户进入组件，将已有 AI 产物关联到对象。移动端有独立列表布局和卡片式选择操作。该组件把产物作为对象关联数据，而不是重新生成报告。

## 怎么用

管理员先在目标对象的列表页布局中加入 AI 产物组件；随后用户在列表页组件中选择已有产物并建立关联。Web 端选择弹窗以表格展示名称、类型、作者、时间和 Agent；移动端以卡片呈现报告元数据。

## 适用场景

适用于需要在客户等对象列表上下文中浏览和关联外部情报报告的场景。

## 容易混的点

对象详情页 AI 产物组件发生在单条记录详情上下文；列表页组件发生在对象列表布局。AI 洞察 HTML 产物是另一种展示机制，不能等同于将外部报告关联到对象。

## 失效边界

公告未说明列表组件关联数量上限、权限继承规则、自动推荐或取消关联后的源文件状态。示例报告内容是界面样例，不作为实际客户数据。

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [【26年10月】AI产品更新说明原文，第 501 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:501>) | 在对象列表顶部展示基于客户对象生成的外部情报报告 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 505 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:505>) | 产物作为对象关联数据并支持详情/列表展示 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 521 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:521>) | 后台布局设计器添加列表组件 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 533 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:533>) | 前台在组件中关联已有AI产物 | EXTRACTED |

## 相关

- [[纷享销客对象详情页AI产物关联组件机制]]
- [[纷享销客对象页面AI洞察HTML产物展示机制]]
- [[纷享销客客户情报Agent企业情报查询机制]]
- [[纷享销客]]

## 图片与界面说明

![客户详情报告示例](../assets/fxiaoke-help/9ed0-image-41.jpg)
样例报告以客户详情页的报告页签展示企业健康指标与活动时间线，说明AI报告可以进入对象上下文；这是示例数据。 [【26年10月】AI产品更新说明原文，第 511 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:511>)

![Web列表组件配置](../assets/fxiaoke-help/9ed0-image-43.png)
布局设计器配置AI产物组件，显示标签和可用操作等属性。 [【26年10月】AI产品更新说明原文，第 525 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:525>)

![Web端关联产物](../assets/fxiaoke-help/9ed0-image-45.jpg)
关联弹窗表格展示报告名称、类型、作者、时间及Agent，供用户选取现有产物。 [【26年10月】AI产品更新说明原文，第 537 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:537>)
