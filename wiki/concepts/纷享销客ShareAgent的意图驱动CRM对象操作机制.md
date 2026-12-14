---
type: concept
concept_type: 机制
title: 纷享销客ShareAgent的意图驱动CRM对象操作机制
aliases: []
tags: [纷享销客, ShareAgent, CRM对象操作, 意图识别, 通用Skill, ShareCRM CLI, 数据查询, 数据新建, 数据编辑]
sources: [sources/纷享销客-使用ShareAgent对客户和联系人进行业务操作.md, wiki/sources/纷享销客-ShareAgent管理员配置指南-20260810.md]
status: draft
---
# 纷享销客ShareAgent的意图驱动CRM对象操作机制

> 客户与联系人操作按“用户意图—通用对象Skill—ShareCRM CLI—执行结果”衔接；查询、新建与编辑由不同Skill承担。

## 是什么

这是帮助页描述的CRM对象操作机制：Agent按用户意图调用对应通用Skill，Skill通过ShareCRM CLI执行相关操作并返回结果。它把意图理解、对象数据操作职责和命令执行接口分层描述；原文未说明其内部规划架构或调用协议。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)

## 有什么用

该划分可用于理解Agent如何把自然语言数据请求连接到CRM记录读写：查询负责定位对象及条件，新建负责收集和校验字段，编辑负责定位已有记录和要变更的字段。帮助页列举客户、线索、联系人、商机及其他CRM对象作为适用对象。[使用ShareAgent对客户和联系人进行业务操作原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:15>) [使用ShareAgent对客户和联系人进行业务操作原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:16>) [使用ShareAgent对客户和联系人进行业务操作原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:17>)

## 怎么运作

1. Agent根据用户意图选择对应Skill。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)
2. `semantic_data_query`识别目标对象、查询条件和返回信息，并检索业务数据；`data_add`识别新建对象、收集并校验字段后创建记录；`data_edit`定位目标记录和变更字段后更新已有主对象。[使用ShareAgent对客户和联系人进行业务操作原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:15>) [使用ShareAgent对客户和联系人进行业务操作原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:16>) [使用ShareAgent对客户和联系人进行业务操作原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:17>)
3. Skill通过ShareCRM CLI执行相应操作，再返回执行结果。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)

2026-08-10管理员指南补充了Skill的入口准备：管理员可在后台绑定ShareAgent Skill，用户输入“/”可看到已绑定列表。该说明限定为绑定和列表可见入口，不说明Skill选择/执行协议，也不改变上述CRM对象操作链路。[ShareAgent管理员配置指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:33>) [ShareAgent管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:35>)

## 怎么用

阅读或整理某个操作时，可先识别它属于查询、新建还是编辑，再分别核对对象/查询条件/返回信息、待写字段及校验、目标记录及变更字段。具体客户和线索动作及其池状态边界见[[纷享销客客户与线索的公海及线索池操作边界机制]]；本页没有提供CLI参数和执行后校验步骤，因此不能据此写出具体调用指令。

## 适用场景

适用于解释ShareAgent中的客户、联系人及其他列举CRM对象的基础数据查询、新建或编辑职责。若需要某个具体业务动作的命令名称，应查该帮助页CLI目录；若需确认角色授权、调用参数或租户是否可用，需要另外的材料。

## 容易混的点

- Agent根据意图选择Skill，Skill再经CLI执行；不能把“意图理解”直接等同于命令执行，也不能把CLI目录视为Agent内部实现文档。
- `data_add`描述的是收集并校验后新建业务记录，`data_edit`描述定位已有记录并更新，两者目标状态不同。
- ShareAgent在本页作为调用入口，ShareCRM CLI作为Skill执行接口；两者不是同一对象。[[纷享销客ShareAgent]]记录入口在其他已核读资料中的不同用法；[[纷享销客ShareCRM CLI]]仅登记本页具名接口及有限范围。

## 失效边界

帮助页未说明意图歧义处理、Skill选择失败、字段校验标准、命令参数、返回结构、权限校验、失败重试、回滚或审计机制。页面中的机制链条仅支持其描述的操作分工，不证明具体执行正确率、完整Agent架构或所有CRM对象均有同样的命令实现。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)

## 来源与证据

| 断言 | 来源与位置 | 置信度 |
|---|---|---|
| Agent按意图调用Skill，Skill经ShareCRM CLI执行并返回结果 | [使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>) | EXTRACTED |
| 查询Skill负责识别对象、条件和返回信息并检索 | [使用ShareAgent对客户和联系人进行业务操作原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:15>) | EXTRACTED |
| 新建Skill收集校验字段并新建记录 | [使用ShareAgent对客户和联系人进行业务操作原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:16>) | EXTRACTED |
| 编辑Skill定位记录和变更字段并更新已有主对象 | [使用ShareAgent对客户和联系人进行业务操作原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:17>) | EXTRACTED |
| 管理员绑定ShareAgent Skill，用户输入“/”查看已绑定列表 | [ShareAgent管理员配置指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:33>) [ShareAgent管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:35>) | EXTRACTED；页面标注日期2026-08-10 |

## 相关

- [[纷享销客]]：查看产品身份及不同帮助页中记录的能力范围。

- [[纷享销客ShareAgent]]：具名Agent入口实体。
- [[纷享销客ShareCRM CLI]]：具名执行接口实体。
- [[纷享销客客户与线索的公海及线索池操作边界机制]]：查看具体客户/线索操作及状态区别。
- [[纷享销客-使用ShareAgent对客户和联系人进行业务操作]]：回查原文命令目录与摘录。
- [[纷享销客-ShareAgent管理员配置指南-20260810]]：回查管理员绑定Skill与用户列表入口的帮助页。
- [[纷享销客ShareAgent角色授权与主导航入口机制]]：查看进入ShareAgent前的角色人员和Web/App主导航入口。
- [[纷享销客ShareAgent访问入口与Skill绑定配置方法]]：按角色、入口和已绑定Skill列表执行核对。
