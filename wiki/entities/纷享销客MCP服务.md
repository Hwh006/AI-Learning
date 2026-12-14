---
type: entity
title: 纷享销客MCP服务
aliases: [MCP服务, 纷享 MCP 服务]
entity_type: 产品
sources:
  - sources/纷享销客-MCP服务常见问题-20261010.md
  - sources/纷享销客-MCP服务快速上手-20261010.md
  - sources/纷享销客-MCP服务用户操作指南-20261109.md
  - sources/纷享销客-MCP服务管理员配置指南-20261027.md
  - sources/纷享销客-MCP服务概述-20261027.md
status: draft
lifecycle: unknown
corroboration: 多源
tags: [纷享销客, MCP服务, 外部Agent, CRM工具, 连接器]
---
# 纷享销客MCP服务

> 帮助页描述的、由外部Agent调用以访问纷享CRM工具的具名服务；当前租户开通状态未知。

## 是什么

帮助中心《MCP 服务常见问题》将其称为底层调用服务：连接器用于便捷授权接入，但实际仍走纷享MCP服务。该帮助页同时说明此服务可独立于纷享AI平台开通；不据此推断具体实现架构或当前租户状态。[MCP服务常见问题原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:12>) [MCP服务常见问题原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:22>)

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 管理配置前置与边界 | 2026-10-27帮助页列出CRM/系统管理员角色和调用包/试用前置；服务配置变更针对新建连接生效。 | [MCP服务管理员配置指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:17>) [MCP服务管理员配置指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:18>) [MCP服务管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:19>) |
| 工具与授权 | 帮助页建议按部门、角色或场景拆分服务并最小化工具范围；PKCE面向OAuth客户端，User Token面向不支持OAuth的客户端。 | [MCP服务管理员配置指南原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:32>) [MCP服务管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:40>) [MCP服务管理员配置指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:42>) [MCP服务管理员配置指南原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:52>) [MCP服务管理员配置指南原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:53>) |
| 服务URL与员工交付 | 帮助页描述服务URL由企业标识和服务API Name组成，并由管理员复制交付。 | [MCP服务管理员配置指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:60>) [MCP服务管理员配置指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:61>) [MCP服务管理员配置指南原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:63>) [MCP服务管理员配置指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:68>) |
| 页面计量与验证口径 | 10万次/日/企业及叠加示例是2026-10-27页面描述；调用按工具计数且归外部Agent平台配额。帮助页建议先查工具列表再做CRM查询。 | [MCP服务管理员配置指南原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:106>) [MCP服务管理员配置指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:107>) [MCP服务管理员配置指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:108>) [MCP服务管理员配置指南原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:111>) [MCP服务管理员配置指南原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:112>) [MCP服务管理员配置指南原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:117>) [MCP服务管理员配置指南原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:119>) |
| 帮助页日期 | 2026-10-10；该日期为页面标注日期，不代表当前版本状态。 | [MCP服务常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:4>) |
| 接入前置 | 连接器不替代开通底层MCP服务；页面称MCP服务可独立于纷享AI平台开通。 | [MCP服务常见问题原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:12>) [MCP服务常见问题原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:22>) |
| 帮助页中的调用/计量说法 | 外部Agent调用，使用外部Agent平台配额；每次工具调用计一次，重复查询重复计数。 | [MCP服务常见问题原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:26>) [MCP服务常见问题原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:30>) |
| 写操作边界 | 帮助页称MCP新建或编辑CRM对象时，既有函数、验证规则与UI事件同样执行。 | [MCP服务常见问题原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:67>) |

| 概述页的协议与工具范围 | 2026-10-27帮助页将MCP描述为面向大模型与AI客户端的标准连接协议；称ShareAgent可调用工具支持通过MCP，列举多个业务领域并标注800多项。工具可见性与已开通业务模块有关，页面仅举营销通示例；数量和示意图均不代表当前工具目录、租户配置或部署结构。 | [MCP服务概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:4>) [MCP服务概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:11>) [MCP服务概述原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:36>) [MCP服务概述原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:38>) [MCP服务概述原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:54>) |

## 素材中的定位

- 2026-10-10帮助页以“MCP服务”回答连接器、试用、用量、权限及操作异常问题；本页只索引这一具名服务，机制细节见 [[纷享销客MCP服务开通、授权与调用边界机制]]，操作排查见 [[纷享销客MCP服务连接、权限与返回异常排查方法]]。[MCP服务常见问题原文，第 1 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:1>) [MCP服务常见问题原文，第 5 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:5>)

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[纷享销客-MCP服务管理员配置指南-20261027]] | 页面标注日期2026-10-27；帮助页介绍CRM/系统管理员创建MCP服务、选择最小必要工具、按客户端能力设置PKCE或User Token、交付URL，并对User Token安全和调用包/计量提出建议。列出的角色、15天试用、调用次数及90/7天令牌期限均是该页时点口径；截图为配置示例，不代表当前租户。 | [MCP服务管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:4>) [MCP服务管理员配置指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:17>) [MCP服务管理员配置指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:18>) [MCP服务管理员配置指南原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:32>) [MCP服务管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:40>) [MCP服务管理员配置指南原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:52>) [MCP服务管理员配置指南原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:53>) [MCP服务管理员配置指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:60>) [MCP服务管理员配置指南原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:93>) [MCP服务管理员配置指南原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:106>) [MCP服务管理员配置指南原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:119>) |
| [[纷享销客-MCP服务用户操作指南-20261109]] | 页面标注日期2026-11-09；帮助页描述员工可通过已上架连接器、PKCE或User Token接入MCP；共同前置为可用CRM员工账号、企业已开通服务并提供URL/授权方式。页面推荐PKCE；User Token仅面向不支持OAuth客户端且需管理员启用、员工创建个人令牌。不同客户端参数大小写有差异；90天/7天为安全建议。截图和预期连接/查询结果不证明当前租户配置或数据权限。 | [MCP服务用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:4>) [MCP服务用户操作指南原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:16>) [MCP服务用户操作指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:17>) [MCP服务用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:22>) [MCP服务用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:68>) [MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 171 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:171>) [MCP服务用户操作指南原文，第 174 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:174>) [MCP服务用户操作指南原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:285>) |
| [[纷享销客-MCP服务常见问题-20261010]] | 页面标注日期为2026-10-10；这是当前单源，其余素材尚未核读、未提及本服务。该帮助页说明连接器接入仍以前置开通MCP服务为条件，并提到外部Agent调用、使用范围及CRM数据权限问题；不证明当前租户已开通或授权。 | [MCP服务常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:4>) [MCP服务常见问题原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:12>) [MCP服务常见问题原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:26>) [MCP服务常见问题原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:50>) |

| [[纷享销客-MCP服务概述-20261027]] | 页面标注日期2026-10-27；帮助页介绍MCP协议定位和ShareAgent工具范围，称工具总量800多并举业务模块影响可见范围的示例。该数字无统计口径；不推当前工具目录或企业开通状态。 | [MCP服务概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:4>) [MCP服务概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:11>) [MCP服务概述原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:36>) [MCP服务概述原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:38>) [MCP服务概述原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:54>) |

## 生命周期

当前状态：未知（unknown）。本页引用的2026-10-10帮助材料描述服务开通与试用口径，但不提供当前版本、存续或租户开通状态依据。[MCP服务常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:4>)

## 相关
- [[纷享销客-MCP服务快速上手-20261010]]：回查2026-10-10帮助页中服务创建与首次客户端接入的流程。
- [[纷享销客创建MCP服务并完成首次客户端调用的方法]]：查看按该帮助页整理的配置和首次调用核验步骤。

- [[纷享销客]]：查看品牌帮助页索引与其它产品入口。
- [[纷享销客AI PaaS]]：查看帮助页所述MCP服务与AI PaaS的独立开通关系。
- [[纷享销客MCP服务开通、授权与调用边界机制]]：查看服务前置、外部调用与CRM权限边界。
- [[纷享销客MCP服务连接、权限与返回异常排查方法]]：按帮助页分支排查连接或数据问题。
- [[纷享销客-MCP服务常见问题-20261010]]：回查服务FAQ原文整理。
- [[纷享销客-MCP服务用户操作指南-20261109]]：回查2026-11-09帮助页的终端客户端连接步骤与令牌参数边界。
- [[纷享销客MCP的PKCE与User Token授权选择]]：按客户端OAuth支持情况比较PKCE与User Token。
- [[纷享销客MCP多客户端授权接入与个人令牌管理方法]]：查看员工侧各客户端接入步骤和令牌管理方法。

- [[纷享销客-MCP服务管理员配置指南-20261027]]：回查2026-10-27管理员配置帮助页。
- [[纷享销客MCP服务开通、授权与调用边界机制]]：查看建服、授权和调用边界机制。
- [[纷享销客MCP服务管理员配置与安全验收方法]]：查看管理员配置和安全验收步骤。
- [[纷享销客-MCP服务概述-20261027]]：回查2026-10-27帮助页的协议定位、工具范围与模块可见性说明。
- [[纷享销客-MCP服务概述-20261027]]：回查协议示意图及工具覆盖边界。
