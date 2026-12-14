---
type: concept
title: 纷享销客客户情报Agent后台情报CLI目录与字段映射机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-情报信息CLI清单与选用指南.md]
tags: [纷享销客, 客户情报Agent, 情报CLI, Agent操作库, API Name, Method, 中国大陆企业情报, Global]
---
# 纷享销客客户情报Agent后台情报CLI目录与字段映射机制

> 通过后台操作目录按情报分类查找操作，并用Method和CLI核对可用于Agent或Skill的具体命令。

## 是什么

这是纷享销客CRM后台Agent操作库中的情报命令目录，以及目录字段和手册CLI之间的核对方式。它把情报操作按类别分组，并列出名称、API Name、指令、一级/二级分类、Method和CLI；这些字段各自用途不同。它解释后台怎样列出情报命令，与客户情报Agent在对话中如何根据问题查询企业信息不是同一机制。[[纷享销客客户情报Agent企业情报查询机制]]说明后者的自然语言查询、主体确认与结果边界。

## 有什么用

当管理员或Skill设计者不知道哪条情报操作对应哪种数据，或后台API Name与手册CLI名称看起来不同，可用目录的类别、操作名称、Method和CLI交叉定位。它也帮助区分大陆企业情报与Global数据的命令范围，并提醒实际可见项受租户权限和产品状态影响。

## 怎么运作

1. 具有相应后台访问权限后，进入管理后台的AI平台管理、Agent Studio和Agent操作库。原文没有列出具体权限角色。[情报信息 CLI 清单与选用指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:15>)
2. 在左侧展开“情报信息”，选择企业、市场或风险等子分类；也可用列表搜索框和来源筛选缩小候选，点操作行的详情查看单项信息。[情报信息 CLI 清单与选用指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:19>) [情报信息 CLI 清单与选用指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:21>)
3. 先用名称和指令理解操作用途，再查看所属类别、Method和CLI。API Name表示操作标识，Method表示方法名，CLI是需要核对的完整命令。[情报信息 CLI 清单与选用指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:40>) [情报信息 CLI 清单与选用指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:42>)
4. 按类别对照CLI目录：大陆企业信息目录包括company、market、risk、listed、ip和s-organization；Global对应海外企业、人员、新闻与招聘等数据。大陆company、risk和ip中出现单类型和多类型命令，分别使用actionType与actionTypes。[情报信息 CLI 清单与选用指南原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:30>) [情报信息 CLI 清单与选用指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:36>) [情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>)

![CRM后台的Agent操作库列表](../assets/fxiaoke-help/情报信息CLI清单与选用指南/image-01.png)
截图左侧的情报信息树已经展开，列出企业、市场、风险、上市公司、知识产权、特殊组织和海外B2B等分类；右侧表格可见名称、API Name、指令、来源、分类、Method、CLI和详情入口。底部显示“共57条”，仅说明截图当前列表计数，不是各租户、版本下的永久命令总量。[情报信息 CLI 清单与选用指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:24>)

## 怎么用

- 设计Skill但不清楚CLI时，先把业务场景和目标信息告诉客户情报Agent，请它列出适用CLI、可取信息和各自用途；随后按操作目录的Method和完整CLI核对命令。若已经知道要查的单一类别或多个类别，可查看[[纷享销客客户情报Agent单类型与多类型组合查询边界]]。
- 为非中国大陆企业或人员查资料时，先按对象范围查看Global目录；为中国大陆企业查工商、市场、风险、上市、IP或特殊组织信息时，在对应类别下定位命令。两类目录边界见[[纷享销客客户情报Agent中国大陆与Global情报CLI适用边界]]。
- 本帮助页列出的部分预设CLI已接入客户情报Agent；这不表示目录中每条CLI对当前租户都已开放，租户可见项还受权限、开通状态和产品版本影响。[情报信息 CLI 清单与选用指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:11>) [情报信息 CLI 清单与选用指南原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:44>)

## 适用场景

适用于核对Agent操作库中某个情报操作的类别、Method与命令，或在设计Skill时从业务信息需求出发发现适用CLI。它也适用于区分大陆与Global数据目录、核对同一类别下的单类型和多类型查询命令。

## 容易混的点

- API Name、Method和CLI是目录中的不同字段；不应把API标识当成方法名，也不能仅凭一项名称直接拼出命令。[情报信息 CLI 清单与选用指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:42>)
- 客户情报Agent的预设技能查询机制与后台操作目录不同：前者是对话中按企业问题查询和整理结果，后者用于查看命令目录、筛选操作和核对字段。CLI目录页不说明Agent如何确认企业主体或如何处理查询结果；相关机制见[[纷享销客客户情报Agent企业情报查询机制]]。
- 大陆company/risk/ip命令里的多类型组合，并不意味着所有情报类别都支持跨类别一次调用；手册单列的命令应按类别读取。

## 失效边界

- 没有相应后台访问权限时，无法按本手册步骤查看Agent操作库；权限名称和具体授权方式未说明。
- 当前租户实际可见操作受权限、开通能力和产品版本影响。手册目录和截图显示57条的状态不能当作所有租户的现状。[情报信息 CLI 清单与选用指南原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:44>)
- 页面标注日期为2026-11-05；没有给出CLI版本、租户开通记录、所有命令是否接入Agent或后端执行验证结果。
- Global批量企业或人员补全每次最多10条；该限制只见于Global批量补全，不推广到其他命令。[情报信息 CLI 清单与选用指南原文，第 166 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:166>)

## 来源与证据

原始目录与CLI清单见[[纷享销客-情报信息CLI清单与选用指南]]。


| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [情报信息 CLI 清单与选用指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:15>) [情报信息 CLI 清单与选用指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:19>) | 后台目录访问条件与分类入口 | EXTRACTED |
| [情报信息 CLI 清单与选用指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:22>) [情报信息 CLI 清单与选用指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:42>) | 操作目录字段及CLI核对方法 | EXTRACTED |
| [情报信息 CLI 清单与选用指南原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:30>) [情报信息 CLI 清单与选用指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:36>) | 大陆类别与Global目录分类映射 | EXTRACTED |
| [情报信息 CLI 清单与选用指南原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:44>) | 租户级可见范围 | EXTRACTED |
| [情报信息 CLI 清单与选用指南原文，第 166 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:166>) | Global企业批量补全上限 | EXTRACTED |
| [情报信息 CLI 清单与选用指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:24>) | 截图中的目录、字段和详情控件观察 | OBSERVED |

## 相关

- [[纷享销客客户情报Agent]]：查看产品身份、已读帮助页和日期限定能力。
- [[纷享销客客户情报Agent企业情报查询机制]]：查看客户情报Agent对话查询和结果边界。
- [[纷享销客客户情报Agent中国大陆与Global情报CLI适用边界]]：按企业/人员地域范围划分命令目录。
- [[纷享销客客户情报Agent单类型与多类型组合查询边界]]：在company、risk和ip类别内选择查询模式。
- [[纷享销客客户情报Agent在Skill设计中的CLI发现方法]]：用业务场景向Agent咨询并核对适用命令。
- [[纷享销客-情报信息CLI清单与选用指南]]：回看完整命令目录与手册证据。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：查看Agent操作库的一般分类、Method与输入输出映射；本页只讲情报类别命令目录及其字段，不把API Name、Method和CLI视为同一标识，也不推断运行调用合同。
