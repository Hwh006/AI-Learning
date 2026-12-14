---
type: concept
title: 纷享销客PaaS自定义HTML组件的终端与页面挂载机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, PaaS, 自定义HTML组件, 终端支持, 页面设计器]
---
# 纷享销客PaaS自定义HTML组件的终端与页面挂载机制
> PaaS自定义组件可声明HTML类型、支持终端和页面设计器类型，再被加入兼容的页面设计器画布。

## 是什么

这是低代码平台中自定义HTML组件的注册与页面挂载机制。公告说明组件类型新增HTML，并可配置支持终端和页面设计器类型；对象页、应用页、自定义页、站点门户设计器可将组件拖入画布。

## 有什么用

它将生成的HTML组件纳入既有页面布局和终端配置入口，便于把行业场景页面放到对应业务页面展示。

## 怎么运作

管理员新建自定义组件，选择HTML组件类型并配置支持终端及页面设计器类型；随后在目标页面设计器中隐藏不需要的组件，将HTML组件拖入画布。组件是否可用由已配置的终端和页面类型约束。公告提到PWC Vibe Coding用于行业样板间案例，但没有描述代码生成及运行原理。

## 怎么用

先检查组件声明的终端与设计器类型；进入目标对象页、应用、自定义页或站点门户设计器，将兼容的HTML组件拖入画布并保存。不同页面需按对应设计器配置。

## 适用场景

适用于在对象页面、应用页面、自定义页面或站点门户中挂载自定义HTML界面，尤其是行业样板间页面的配置。

## 容易混的点

HTML组件是页面组件；Agent产出的HTML洞察报告是一个结果文件，AI产物组件负责把报告关联到对象，三者目的不同。PWC Vibe Coding是公告举出的样板开发背景，不代表平台HTML组件本身必然由AI生成。

## 失效边界

公告没有说明HTML安全审核、代码沙箱、浏览器兼容、接口权限或运行时版本策略。组件终端和页面设计器类型若未覆盖目标页面，不能假定可拖入。

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [【26年10月】AI产品更新说明原文，第 556 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:556>) | PWC Vibe Coding行业样板间及目标页面场景 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 560 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:560>) | 支持挂载的四类页面类型 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:570>) | 新建HTML组件时配置终端及设计器类型 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>) | 设计器中隐藏组件并将HTML组件拖入画布 | EXTRACTED |

## 相关

- [[纷享销客对象列表页AI产物组件关联与展示机制]]
- [[纷享销客对象页面AI洞察HTML产物展示机制]]
- [[纷享销客PWC行业样板页面HTML组件挂载方案]]
- [[纷享销客]]

## 图片与界面说明

![HTML组件注册配置](../assets/fxiaoke-help/9ed0-image-48.png)
新建自定义组件表单允许选择HTML组件类型，并设置支持终端和页面设计器类型。 [【26年10月】AI产品更新说明原文，第 572 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:572>)

![PC页面设计器组件库](../assets/fxiaoke-help/9ed0-image-49.png)
页面设计器组件库和中央画布提供拖入组件的编辑界面，用户可隐藏不需要的组件并配置HTML组件。 [【26年10月】AI产品更新说明原文，第 576 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:576>)
