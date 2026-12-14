---
type: concept
title: 纷享销客AI开放平台三类接入能力与角色分工机制
concept_type: 机制
sources: [sources/纷享销客-AI开放平台概述-20261027.md, sources/纷享销客-AI开放平台核心术语-20261027.md]
status: draft
tags: [纷享销客, AI开放平台, MCP服务, CLI工具, 智能机器人, 角色分工]
---
# 纷享销客AI开放平台三类接入能力与角色分工机制

> 记录AI开放平台如何通过MCP、CLI和即时通讯机器人提供CRM能力入口，以及管理员、终端用户和AI客户端的职责；依据2026-10-27帮助页，不代表当前租户开通或执行状态。

## 是什么

帮助页把AI开放平台描述为将CRM工具与知识标准化开放给AI客户端的产品入口，并列出MCP服务、CLI工具、智能机器人三类接入能力。它同时将管理员、终端用户和AI客户端放在不同职责位置。本页只整理该帮助页的产品能力概览；MCP授权、CLI操作和机器人平台配置细节分别由专门页面承接。[AI 开放平台概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:15>) [AI 开放平台概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:23>) [AI 开放平台概述原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:35>)

## 有什么用

这个概览帮助读者先判断AI客户端要以什么形态接入CRM，再找到MCP、命令行或即时通讯机器人对应的专门配置材料。页面列举了查询客户、推进商机和处理审批作为接入目标；这些是帮助页所述用途，不是调用成功率或当前产品可用状态的承诺。[AI 开放平台概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:16>)

## 怎么运作

能力入口由调用形态区分：MCP使用标准连接协议面向云端SaaS Agent；CLI以本地命令行面向本机安装的Agent；智能机器人作为即时通讯入口，页面列举企业微信、飞书和钉钉。帮助页称三类能力可以同时使用并按团队习惯分别开通，因此它们不是必须互斥的单选模块。[AI 开放平台概述原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:21>) [AI 开放平台概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:25>) [AI 开放平台概述原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:26>) [AI 开放平台概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:27>) [AI 开放平台概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:29>)

职责按参与环节划分：企业管理员开通服务、配置授权范围并分配工具；终端用户授权连接并用自然语言提问；AI客户端按MCP或CLI规范调用工具。机器人作为即时通讯入口的详细配置及其平台差异参见 [[纷享销客智能机器人与ShareAgent对接机制]]。[AI 开放平台概述原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:35>) [AI 开放平台概述原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:36>) [AI 开放平台概述原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:37>)

2026-10-27术语页把Agent办公平台定义为承载AI Agent的云端平台，把连接器定义为其中封装MCP接入的插件；同页将ShareAgent称为纷享销客智能体产品，把企业微信、飞书和钉钉中的机器人入口单独列为“智能机器人”。这些是帮助页的术语分组，不展开实际部署或产品实现关系。[AI开放平台核心术语原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:21>) [AI开放平台核心术语原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:22>) [AI开放平台核心术语原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:23>) [AI开放平台核心术语原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:24>)

## 怎么用

先确认AI客户端运行位置和员工日常入口，再按帮助页的场景建议初选：云端SaaS客户端看MCP，本机安装Agent看CLI，员工主要在即时通讯中工作看智能机器人。随后回到各自配置/使用页面核对许可、权限、客户端兼容和实际操作步骤；本概览不足以替代这些检查。[AI 开放平台概述原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:41>) [AI 开放平台概述原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:43>) [AI 开放平台概述原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:44>) [AI 开放平台概述原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:45>)

## 适用场景

当需要在通用云端AI助手、本机Agent或员工常用即时通讯入口中触达CRM业务能力时，可用本页快速定位候选接入形态。三类能力可以并用；如果团队需要多个入口，不应把帮助页的场景建议误读成全企业只能启用其中一种。[AI 开放平台概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:29>)

## 容易混的点

- 能力分类不是配置指南：本页未展开MCP授权、CLI安装或机器人接入步骤，应转到相应页面。
- 角色表是职责概览，不是完整权限矩阵；不能据此推断具体员工可调用哪些工具。
- 三类能力可以并用，不能把“按场景选择”推成相互排斥或固定部署顺序。[AI 开放平台概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:29>) [AI 开放平台概述原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:35>)

## 失效边界

页面没有提供开通套餐、授权矩阵、客户端版本兼容、调用效果或运行可靠性数据。三类能力的当前租户状态需要在对应管理入口核验；选择建议只根据帮助页写明的运行环境/工作入口使用，不据此判断性能、成本或业务效果。[AI 开放平台概述原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:41>) [AI 开放平台概述原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/be4a-AI-开放平台概述/article.md:43>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-AI开放平台概述-20261027]] | 2026-10-27帮助页对平台目的、三类接入、并用关系、角色分工与场景选择建议的概览；没有租户状态或效果证据。 | EXTRACTED |
| [[纷享销客-AI开放平台核心术语-20261027]] | 2026-10-27帮助页对MCP/CLI及Agent、连接器、ShareAgent/智能机器人术语归属的简要定义；不提供完整兼容或实现矩阵。 | EXTRACTED |

## 相关

- [[纷享销客-AI开放平台概述-20261027]]：回查本次能力和角色概览的帮助页原文。
- [[纷享销客-AI开放平台核心术语-20261027]]：回查MCP、CLI、Agent办公平台、连接器及ShareAgent/机器人相关术语定义。
- [[本地CLI与远程MCP的接入选择]]：按客户端形态查看选择条件。
- [[纷享销客MCP服务开通、授权与调用边界机制]]：查看MCP服务机制和授权边界。
- [[纷享销客智能机器人与ShareAgent对接机制]]：查看机器人接入平台、会话支持和配置边界。
- [[纷享销客MCP服务]]：查看具名MCP服务实体。
- [[纷享销客ShareAgent]]：查看即时通讯机器人关联的具名产品。
- [[纷享销客]]：回到品牌帮助页索引。
