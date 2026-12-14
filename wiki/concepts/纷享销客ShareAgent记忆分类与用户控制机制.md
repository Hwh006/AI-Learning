---
type: concept
concept_type: 机制
title: 纷享销客ShareAgent记忆分类与用户控制机制
aliases: []
tags: [纷享销客, ShareAgent, 身份记忆, 系统记忆, UserAgent记忆, 记忆编辑, 记忆删除]
sources: [sources/纷享销客-ShareAgent用户操作指南-20260811.md, sources/纷享销客-ShareAgent概述-20260811.md]
status: draft
---
# 纷享销客ShareAgent记忆分类与用户控制机制

> 页面标注日期为2026-08-11的帮助页把ShareAgent记忆分成身份、系统和UserAgent三类，并称用户可以查看、编辑或删除部分记忆。

## 是什么

这是帮助页展示的ShareAgent终端用户记忆管理界面和内容分类。页面把记忆用途描述为帮助ShareAgent持续理解用户身份、偏好和近期任务；同时区分三类记忆所展示的信息范围。[ShareAgent用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>)

## 有什么用

帮助页称用户可查看、编辑或删除部分记忆，以避免过期偏好影响结果。页面没有承诺所有记忆都支持这三种操作，也没有给出修改后何时生效或删除后如何处理的规则。[ShareAgent用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>)

## 怎么运作

帮助页表格列出三类记忆：

| 界面类别 | 帮助页列出的内容 | 控制范围 |
|---|---|---|
| 身份记忆 | 岗位、工作方式、沟通偏好。 | 截图显示身份记忆文本区；页面未逐项说明可编辑字段或保存过程。 |
| 系统记忆 | 当前任务、短期上下文、长期沉淀信息。 | 截图注明系统自动记录、仅供查看；不把该说明扩展为完整的内部写入机制。 |
| UserAgent记忆 | 业务偏好、工具策略、常用术语和近期临时记录。 | 截图展示分类标签和记录卡片，卡片旁有编辑、删除图标；正文仅承诺“部分记忆”可操作。 |

[ShareAgent用户操作指南原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:41>) [ShareAgent用户操作指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:42>) [ShareAgent用户操作指南原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:43>)

![ShareAgent记忆管理界面](../assets/fxiaoke-help/8629/image-03.png)

图中可见身份记忆文本区域、系统记忆自动记录/只供查看说明及展开的短期记忆内容；下方UserAgent记忆区域包含All、Fresh、Recently、Idiom、Source、ToolStrategy、AntiPattern、Custom、user等筛选标签和多张记录卡片，卡片旁显示编辑与删除图标。图中具体客户、销售等示例文字不作为通用记忆内容；截图也不证明所有卡片均能编辑或删除。[ShareAgent用户操作指南原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:45>)

## 怎么用

用户可先按界面类别识别需要回看的信息：身份记忆对应岗位、工作方式与沟通偏好；系统记忆对应当前任务和上下文；UserAgent记忆展示偏好、工具策略、术语和近期记录。需要纠正或清理时，页面称用户可以对“部分记忆”查看、编辑或删除；具体对象以当前界面提供的控件为准，不据帮助页推导全部类别的操作权限。[ShareAgent用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>)

## 适用场景

适用于ShareAgent终端用户查看产品界面所列的个人与系统记忆类别，并定位当前可用的记忆控制入口。它记录的是产品帮助页说明，不替代对记忆准确性、写入来源或保存生命周期的核验。

## 容易混的点

- 三类名称是帮助页的界面分类，不能据此断言后台只有三个存储层或固定数据结构。
- 系统记忆在截图中写明由系统自动记录、仅供查看；这不等于它的全部写入、检索或保留规则已公开。[ShareAgent用户操作指南原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:45>)
- 正文只说用户可以管理“部分记忆”；截图中出现编辑/删除图标不证明每一条记忆都可编辑或删除。
- 个人知识空间另被标注为已规划、即将上线，不应并入当前记忆界面的既有能力。[ShareAgent用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:27>)

## 失效边界

本页依据页面标注日期为2026-08-11的帮助页。该页描述三类记忆，但没有说明三类之外是否存在其他记录、记忆的写入触发、检索优先级、保存期限、跨端同步或用户删除后的数据处理；“部分记忆”没有列出具体范围。不能仅凭该截图判断当前租户页面或权限状态。[ShareAgent用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:4>) [ShareAgent用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>)

## 来源与证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-ShareAgent用户操作指南-20260811]]；[原文第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>) | 记忆用途、三类记忆名称和用户可管理部分记忆的说明。 | EXTRACTED；页面日期限定 |
| [[纷享销客-ShareAgent用户操作指南-20260811]]；[原文第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:41>) [原文第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:42>) [原文第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:43>) | 身份、系统、UserAgent记忆所列内容范围。 | EXTRACTED；页面日期限定 |
| [[纷享销客-ShareAgent用户操作指南-20260811]]；[原文第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:45>) | 界面中系统记忆只读说明、UserAgent标签/卡片及编辑删除控件。 | OBSERVED；仅限该图画面 |

### ShareAgent概述帮助页补充（页面标注日期2026-08-11）

该帮助页说明记忆用于持续理解用户身份、偏好和近期任务，列出身份记忆、系统记忆和UserAgent记忆，并将查看、编辑或删除的范围明确限定为“部分记忆”。[ShareAgent概述原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:82>)

![ShareAgent概述帮助页记忆管理界面](../assets/fxiaoke-help/a7f9-shareagent-overview/image-08.png)

截图显示身份记忆文本区、系统记忆“由系统自动记录、仅供查看”说明，以及带筛选标签的UserAgent记忆卡片与编辑/删除图标。图中文字包含演示内容，本页不复制为用户或业务事实；截图不证明所有记忆都可编辑或删除。[ShareAgent概述原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:90>)

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:82>) | 帮助页说明的记忆用途、三类名称及“部分记忆”控制范围。 | EXTRACTED；页面日期限定 |
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:90>) | 记忆管理页面中的类别、筛选标签和操作图标。 | OBSERVED；不扩展到所有记忆 |

## 相关

- [[Agent记忆生命周期与用户控制]]：查看跨产品的记忆类别、用户控制与生命周期讨论；该通用机制不代表ShareAgent的内部实现。
- [[纷享销客ShareAgent个人设定与输出风格配置机制]]：区分个人设定和记忆管理。
- [[纷享销客ShareAgent]]：查看具名产品及已核读入口。
- [[纷享销客]]：回查纷享销客帮助资料索引。
- [[纷享销客-ShareAgent用户操作指南-20260811]]：回查来源原文和截图。
- [[纷享销客-ShareAgent概述-20260811]]：回查该帮助页对记忆分类和记忆管理截图的补充。
