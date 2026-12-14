---
type: concept
title: 纷享销客移动端列表摘要卡片的AI摘要机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年08月】AI产品更新说明.md]
tags: [纷享销客, 移动端列表页, AI摘要, 报表解读, 固定条件数据, Summary字段, 字段映射]
---
# 纷享销客移动端列表摘要卡片的AI摘要机制

> 移动端列表摘要可呈现报表或固定条件数据的AI解读，也可展示销售记录Summary字段。

## 是什么

公告描述两类列表解读输入：报表数据和列表页固定条件数据；销售记录列表卡片另可展示AI Summary字段。输出可为HTML嵌入或独立容器卡片。[AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:239>) [AI产品更新说明原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:255>)

## 有什么用

让移动端列表卡片呈现洞察摘要或销售记录摘要字段，减少使用者逐条查看记录的需要。公告中的效率/时间提升属于产品主张，未提供测量口径。[AI产品更新说明原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:239>) [AI产品更新说明原文，第 252 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:252>)

## 怎么运作

1. 选择报表数据或列表页固定条件数据作为解读对象；销售记录摘要由Summary字段展示。
2. 对Agent洞察打开“生成AI洞察摘要”开关。
3. 在洞察结果存储中，把AI洞察字段映射到本对象文本字段。
4. 在列表页摘要布局中显示绑定的本对象BI摘要字段；高级布局适用。[AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 251 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:251>) [AI产品更新说明原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:263>) [AI产品更新说明原文，第 267 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:267>) [AI产品更新说明原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:271>)

## 怎么用

配置时选Agent洞察并打开摘要开关，建立AI洞察字段与对象文本字段映射，再在列表摘要布局中显示所绑定的摘要字段。图25为开关，图26为字段映射弹窗，图27为移动端列表卡片布局预览。[AI产品更新说明原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:263>) [AI产品更新说明原文，第 267 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:267>) [AI产品更新说明原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:271>)

## 适用场景

适用于报表解读、固定条件列表洞察，或在移动端销售记录卡片显示摘要字段。示例中的区域、产品线和商机结论仅为原文示例，不代表实际经营结论。[AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:239>)

## 容易混的点

报表解读与固定条件列表解读是公告列出的两种输入方式；销售记录Summary字段展示是另一项列表卡片需求。列表高级布局的AI洞察组件也能生成洞察卡片，但其设置描述侧重组件与洞察方式，不等同于本页的摘要字段映射流程。[AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:239>) [AI产品更新说明原文，第 221 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:221>) [AI产品更新说明原文，第 223 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:223>) [AI产品更新说明原文，第 267 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:267>)

## 失效边界

公告宣称决策效率提升30%、销售复盘时间缩短50%，未给样本、基准或计算方法；只能记录为公告主张。字段映射步骤没有证明各租户均已完成部署。[AI产品更新说明原文，第 246 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:246>) [AI产品更新说明原文，第 252 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:252>) [AI产品更新说明原文，第 267 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:267>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-【26年08月】AI产品更新说明]] [AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:239>) [AI产品更新说明原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:255>) | 两类解读输入、销售记录摘要和交付形式 | 帮助页说明；其中结论为示例 |
| [[纷享销客-【26年08月】AI产品更新说明]] [AI产品更新说明原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:263>) [AI产品更新说明原文，第 267 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:267>) [AI产品更新说明原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:271>) | 摘要开关、字段映射及列表布局步骤 | 帮助页明示 |
| [[纷享销客-【26年08月】AI产品更新说明]] [AI产品更新说明原文，第 246 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:246>) [AI产品更新说明原文，第 252 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:252>) | 30%和50%提升主张 | 未提供测量口径 |

## 相关

移动端列表摘要的输入、配置和显示字段可从[[纷享销客-【26年08月】AI产品更新说明]]回查。该机制与列表页AI洞察组件都面向列表呈现，但不能互换其配置步骤。

## 图片与界面说明

![AI摘要字段映射配置](../assets/fxiaoke-help/778e-image-26.png)
映射弹窗为结果文本、AI产物和AI摘要分别选择目标字段，展示洞察结果与对象字段之间的绑定配置。

![移动端列表摘要字段布局](../assets/fxiaoke-help/778e-image-27.png)
移动端客户卡片预览显示客户名称、成交状态、地址、负责人和AI摘要字段；右侧为字段显隐及显示样式配置。
