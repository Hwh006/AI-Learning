---
type: comparison
title: 纷享销客客户情报Agent单类型与多类型组合查询边界
comparison_type: select
sources: [sources/纷享销客-情报信息CLI清单与选用指南.md]
status: draft
tags: [纷享销客, 客户情报Agent, actionType, actionTypes, 单类型查询, 组合查询, company, risk, ip]
---
# 纷享销客客户情报Agent单类型与多类型组合查询边界

> 只查一种数据类型时使用单类型命令；同一company、risk或ip类别内需要多种类型时使用conc组合查询。

## 对比表

| 维度 | 单类型查询 | 多类型组合查询 | 判据 |
|---|---|---|---|
| 一次调用覆盖对象 | 指定一种企业信息、风险或知识产权类型 | 在同一个company、risk或ip类别内传入多个类型 | 先明确本次需要多少种同类信息；原文没有把不同顶层类别合并为一个组合命令。[情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) [情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>) |
| 入参字段 | `actionType`指定一种类型 | `actionTypes`传入多个类型标识 | 实际请求要一个标识还是多个标识，决定对应参数字段。[情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) [情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>) |
| company命令示例 | `sharecrm intelligence company enterprise-basic-information`等单类型命令 | `sharecrm intelligence company conc` | 已确定只查一种企业信息时用单类型；要一次查企业工商、股东、投资等多类时用company conc。[情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>) [情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) |
| risk命令示例 | `sharecrm intelligence risk enterprise-risk` | `sharecrm intelligence risk conc` | 已确定一类风险时用enterprise-risk；要一次排查多类风险时用risk conc。[情报信息 CLI 清单与选用指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:107>) [情报信息 CLI 清单与选用指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:108>) |
| ip命令示例 | `sharecrm intelligence ip intellectual-property` | `sharecrm intelligence ip conc` | 只查一种知识产权信息用单类型；需多类知识产权信息时用ip conc。[情报信息 CLI 清单与选用指南原文，第 133 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:133>) [情报信息 CLI 清单与选用指南原文，第 134 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:134>) |
| 已明确列出的类别 | company、risk、ip各有单类型命令；上市公司清单列出listed_company单类型命令 | company、risk和ip表有conc组合命令 | 不能把三类组合模式外推到手册未列出conc的类别。[情报信息 CLI 清单与选用指南原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:127>) [情报信息 CLI 清单与选用指南原文，第 133 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:133>) |

## 单类型查询的适用边界

当目标已经收敛为一种企业信息、某一种风险或某一类知识产权时，选择对应类别的单类型命令。企业工商信息、单类风险和专利/商标等具体信息均有相应命令；不需额外读取同一类别中的其他类型时，原文把单类型调用作为适用路径。[情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) [情报信息 CLI 清单与选用指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:108>)

## 多类型组合查询的适用边界

当一次请求需要同一类别下多个信息类型时，选择对应类别的conc命令。原文说明company、risk和ip组合查询会通过actionTypes提交多个类型标识，并行查询并分别返回所选类型结果；每个conc只覆盖该类别表中列出的范围。[情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>)

## 怎么选

- 若只需一个company信息类型、一个risk类型或一个ip类型，则使用该类别的单类型命令，以`actionType`限定具体类型。[情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>)
- 若需同一company、risk或ip类别中的多种类型，则使用对应的`conc`命令，以`actionTypes`列出本次所需范围。[情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>)
- 若需求横跨不同顶层类别，例如工商信息加司法风险，手册没有说明跨类别组合调用；应分别核对各类别命令和参数，不把多个目录误写成一次已被证明的调用。[情报信息 CLI 清单与选用指南原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:65>) [情报信息 CLI 清单与选用指南原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:93>)
- 若属于listed类别，当前手册列出`sharecrm intelligence listed listed_company`单类型入口，没有在本页明确给出listed的conc组合命令；不能推断其不存在，也不能把其他类别命令套用到上市公司。[情报信息 CLI 清单与选用指南原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:127>)

## 判据来源

判据所依据的完整目录和CLI表见[[纷享销客-情报信息CLI清单与选用指南]]。


| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 一次调用覆盖对象 | [情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) [情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>) | EXTRACTED |
| 入参字段 | [情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) [情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>) | EXTRACTED |
| company命令示例 | [情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>) [情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>) | EXTRACTED |
| risk命令示例 | [情报信息 CLI 清单与选用指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:107>) [情报信息 CLI 清单与选用指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:108>) | EXTRACTED |
| ip命令示例 | [情报信息 CLI 清单与选用指南原文，第 133 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:133>) [情报信息 CLI 清单与选用指南原文，第 134 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:134>) | EXTRACTED |
| 已明确列出的类别 | [情报信息 CLI 清单与选用指南原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:127>) [情报信息 CLI 清单与选用指南原文，第 133 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:133>) | EXTRACTED |

## 相关

- [[纷享销客客户情报Agent后台情报CLI目录与字段映射机制]]：查看完整命令类别与后台目录字段。
- [[纷享销客客户情报Agent中国大陆与Global情报CLI适用边界]]：先判断目标主体对应哪套目录。
- [[纷享销客客户情报Agent]]：查看具名Agent及帮助页来源记录。
- [[纷享销客-情报信息CLI清单与选用指南]]：回查命令表、用途和原文限制。
- [[纷享销客客户情报Agent在Skill设计中的CLI发现方法]]：从业务问题提出CLI查询并核对候选。
