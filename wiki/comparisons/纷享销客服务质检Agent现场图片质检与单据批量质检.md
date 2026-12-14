---
type: comparison
title: 纷享销客服务质检Agent现场图片质检与单据批量质检
comparison_type: partition
sources: [sources/纷享销客-服务质检Agent-20261014.md]
status: draft
tags: [纷享销客, 服务通, 现场图片质检, 单据批量质检, 检查组, 质检规则边界]
---
# 纷享销客服务质检Agent现场图片质检与单据批量质检

> 两条质检能力可并存；现场工单照片走检查组图片项，批量检查业务单据走对象规则和业务节点。

## 对比表

| 对比维度 | 检查组现场图片质检 | 单据批量质检规则 | 判据 |
|---|---|---|---|
| 配置入口 | 服务通检查组的图片检查项，不走智能服务质检规则页。[服务质检Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:64>) [服务质检Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:65>) | 服务通系统设置→全功能配置→现场服务→智能服务质检。[服务质检Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:112>) | 要配置的页面是在检查组配置内的检查项，还是智能服务质检的规则列表。 |
| 对象与输入 | 工程师现场工单检查组中的图片字段。[服务质检Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:67>) [服务质检Agent原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:70>) | 工单、客服会话等业务对象，可选文本或图片字段并设置数据范围。[服务质检Agent原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:123>) [服务质检Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:125>) [服务质检Agent原文，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:135>) | 现场提交的是检查组照片；批量规则选择对象、范围和一个或多种检查字段。 |
| 触发方式 | 工程师提交现场工单检查组后系统自动检查图片。[服务质检Agent原文，第 195 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:195>) [服务质检Agent原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:198>) | 按规则设定的提交、审批或字段更新节点执行。[服务质检Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:157>) [服务质检Agent原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:158>) | 触发点是现场组提交，或业务单据的指定节点。 |
| 结果位置与动作 | 质检状态和说明显示在图片旁；结果不阻断工程师作业，异常需整改并由管理人员复核。[服务质检Agent原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:199>) [服务质检Agent原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:201>) [服务质检Agent原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:212>) | 结果与说明按配置写回业务对象字段，可从详情或质检结果查询；可选异常通知。[服务质检Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:168>) [服务质检Agent原文，第 222 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:222>) [服务质检Agent原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:180>) | 看结果应在图片旁即时提示，还是回写到对象字段并供事后查询。 |

## 检查组现场图片质检的适用边界

当目标是按企业服务规范检查现场照片、并在工程师提交检查组后提供图旁反馈时，配置检查组图片字段和AI质检。质检结果只作事中提示，不阻断现场作业；不合格/异常按说明整改并交管理人员复核。标准不完整或图片不能识别时，帮助页提示可能返回异常或不合格。[服务质检Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:14>) [服务质检Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:57>) [服务质检Agent原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:263>)

## 单据批量质检规则的适用边界

当目标是对工单、客服会话等对象的文本/图片字段按数据范围和业务节点检查，且需要把结果落回单据字段或查询列表时，配置批量规则。没有启用规则的对象不会产生质检记录，原有业务流程保留。[服务质检Agent原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:16>) [服务质检Agent原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:50>) [服务质检Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:229>)

## 边界规则

若要在工程师提交现场照片时显示图旁状态，则配置检查组图片质检；若要对业务对象的文本/图片字段按指定节点批量检查并回写，则配置单据规则。两条路径不是互斥套餐，而是按工作对象划分的并行能力。同一对象可分别配文本和图片规则；现场检查组图片项仍按现场流程单独配置。帮助页没有说明现场质检结果会自动映射到批量规则的主对象字段，不能将图旁状态与批量回写结果拼成一条统一链路。它也没有给出准确率或误报率，不能推断哪种路径更准确。[服务质检Agent原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:109>) [服务质检Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:138>) [服务质检Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:168>)

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 配置入口 | [服务质检Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:64>) [服务质检Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:112>) | EXTRACTED |
| 对象与输入 | [服务质检Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:67>) [服务质检Agent原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:123>) | EXTRACTED |
| 触发方式 | [服务质检Agent原文，第 195 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:195>) [服务质检Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:157>) | EXTRACTED |
| 结果位置与动作 | [服务质检Agent原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:199>) [服务质检Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:168>) | EXTRACTED |

## 相关

- [[纷享销客服务质检Agent现场图片质检机制]]
- [[纷享销客服务质检Agent单据批量规则机制]]
- [[纷享销客服务质检配置与结果核验方法]]
- [[纷享销客-服务质检Agent-20261014]]
- [[纷享销客服务质检Agent]]
