---
type: concept
concept_type: 机制
title: 纷享销客Agent上下文变量来源与KV注入机制
aliases: []
tags: [纷享销客, Agent上下文, 系统变量, 渠道变量, 自定义变量, KV注入, System Prompt]
sources: [sources/纷享销客-Agent-Studio管理员配置指南-20260811.md]
status: draft
---
# 纷享销客Agent上下文变量来源与KV注入机制

> Agent Studio帮助页将上下文变量分为系统、渠道和自定义来源，并称以KV形式注入Agent的System Prompt。

## 是什么

页面把上下文描述为Agent执行任务时自动感知的环境信息，并称变量通过Key-Value形式注入System Prompt。该描述提供产品层变量来源和注入目标，不说明内部存储、拼接顺序或提示词模板实现。[Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>)

## 有什么用

把运行时环境信息和管理员配置的业务条件作为变量提供给Agent，帮助配置者区分平台产生的信息、入口携带的信息和业务自定义信息。具体变量如何被模型利用取决于实际配置；指南未给出效果指标。[Agent Studio管理员配置指南原文，第 274 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:274>) [Agent Studio管理员配置指南原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:276>) [Agent Studio管理员配置指南原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:277>) [Agent Studio管理员配置指南原文，第 278 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:278>)

## 怎么运作

| 变量来源 | 帮助页说明 | 页面列出的示例 |
|---|---|---|
| 系统变量 | 系统自动注入的运行时信息 | 当前时间、当前日期、SessionId、群聊历史、群聊消息、企业账号 |
| 渠道变量 | 不同入口带入的渠道信息 | 企信群聊信息、当前页面的对象数据信息 |
| 自定义变量 | 管理员配置的业务变量 | 自定义员工信息、自定义查询条件 |

页面只说明三类来源并通过KV注入到System Prompt，没有给出变量冲突优先级、缺失值处理或可用字段完整清单。[Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>) [Agent Studio管理员配置指南原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:276>) [Agent Studio管理员配置指南原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:277>) [Agent Studio管理员配置指南原文，第 278 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:278>)

## 怎么用

配置或排查Agent输入上下文时，先把所需信息归到系统、渠道或自定义变量之一，再核对它由平台运行时注入、入口提供还是由管理员配置。某字段是否实际存在、名称及覆盖规则应回到目标环境检查；本帮助页的示例不能替代租户字段清单。

## 适用场景

适用于理解纷享销客Agent Studio帮助页所列的上下文变量来源及其进入System Prompt的描述。Agent基本信息、欢迎语和草稿调试入口见[[纷享销客新版Agent Builder配置与调试机制]]。

## 容易混的点

- 系统变量与渠道变量均非本页明确的管理员自定义字段；自定义变量才被描述为管理员配置的业务变量。[Agent Studio管理员配置指南原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:276>) [Agent Studio管理员配置指南原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:277>) [Agent Studio管理员配置指南原文，第 278 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:278>)
- “通过KV注入System Prompt”没有说明变量会如何排序、覆盖或与历史对话拼接；不推导执行细节。[Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>)

## 失效边界

本指南未列出所有变量名称、数据类型、作用域、可空性、权限过滤或优先级。渠道示例“当前页面对象数据信息”也没有说明每种页面都提供什么对象字段。具体配置能力以目标环境和对应帮助页面为准。

## 来源与证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-Agent-Studio管理员配置指南-20260811]]；[Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>)、第 276 行至第 278 行 | 上下文变量的三类来源示例及KV注入到System Prompt的页面描述。 | EXTRACTED；限页面标注日期为2026-08-11的帮助页。 |

本机制依据标注日期为2026-08-11的Agent Studio管理员指南上下文管理段落；所列字段均为页面示例，非当前租户实测清单。[Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>) [Agent Studio管理员配置指南原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:276>) [Agent Studio管理员配置指南原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:277>) [Agent Studio管理员配置指南原文，第 278 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:278>)

## 图片与界面说明

![系统、渠道、自定义变量注入示意](../assets/fxiaoke-help/af31/image-20.png)

图示将系统/渠道/自定义变量汇入Agent上下文并连接到设定提示词，作用是说明帮助页所述的变量来源和注入方向；不推测图外的优先级规则。[Agent Studio管理员配置指南原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:272>)

## 相关

- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：回查上下文变量分类和KV注入原文。
- [[纷享销客新版Agent Builder配置与调试机制]]：查看Agent编辑和调试入口。
- [[纷享销客Agent Studio]]：查看变量配置所属的产品后台。
- [[纷享销客]]：回查品牌层帮助资料索引。
