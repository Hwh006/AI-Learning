---
type: note
note_type: methodology
title: 纷享销客ShareAgent会话任务表达与结果确认方法
tags: [纷享销客, ShareAgent, 任务表达, 会话结果核对, CRM写入确认]
sources: [sources/纷享销客-ShareAgent概述-20260811.md, sources/纷享销客-ShareAgent快速上手-20260810.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客ShareAgent会话任务表达与结果确认方法

> 按“明确任务—检查返回—确认CRM动作—继续追问”使用ShareAgent，避免把生成结果误当成已经写入CRM。

## 适用场景与问题

适用于终端用户首次发起ShareAgent任务，尤其是需要查看客户卡片、分析结果或文件，或任务可能写入CRM的场景。[[纷享销客-ShareAgent快速上手-20260810]]把“管理员已在业务功能权限中分配ShareAgent角色”和“用户能在Web主导航看到ShareAgent入口”列为前提；这是该帮助页的访问条件，不证明当前租户的实际授权。[ShareAgent快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:9>) [ShareAgent快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:10>) 帮助页提供的是通用操作说明和客户简报示例，不是某个真实客户任务的实施记录。[ShareAgent概述原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:41>) [ShareAgent概述原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:42>)

## 把目标说清楚

提交前把对象、目标、输出形式和后续动作写明。[[纷享销客-ShareAgent快速上手-20260810]]用“为某客户生成PDF客户简报”说明这一结构；它是表达建议，不是保证结果准确的提示模板，也没有规定必须包含客户编号、时间范围等未提及字段。[ShareAgent快速上手原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:23>)[ShareAgent概述原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:50>)

![ShareAgent推荐指令示例表](../assets/fxiaoke-help/a7f9-shareagent-overview/image-05.png)

图中按查客户、看商机、建记录、出文档、查周报、查简报和查情报列出指令示例，包括查询最近跟进、询问商机健康与风险、提出创建商机、生成销售管道摘要、查询周报或客户尽调等。截图展示的是建议表达，不是实际任务结果；此截图与2026-08-11概述页对应图片字节相同（SHA-256一致），本页按快速上手页原图保存并引用。[ShareAgent概述原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:52>) [ShareAgent快速上手原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:25>)

## 建会话并检查结果

1. 进入ShareAgent并新建会话，提交明确需求，发送后等待处理。[ShareAgent概述原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:41>) [ShareAgent概述原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:43>)
2. 查看返回的客户卡片、分析结果或文件产物，核对其是否符合目标；右侧详情区用于查看CRM对象、文件和任务结果。[ShareAgent概述原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:44>)
3. 若需要调整，完成当前执行后继续追问，例如把客户简报重点改成次日拜访要问的问题；不要把多轮对话自动视为CRM数据已写入。[ShareAgent概述原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:46>)

![ShareAgent工作台界面分区说明](../assets/fxiaoke-help/a7f9-shareagent-overview/image-01.png)

图中表格把ShareAgent侧栏、会话区和右侧详情区分开：侧栏提供新建、历史和快捷入口，会话区承载需求与交互，右侧展示CRM详情、文件预览、生成结果和任务历史。它帮助定位检查结果的界面区域，不证明特定任务的内容正确。[ShareAgent概述原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:17>)

![ShareAgent处理过程及用户检查点](../assets/fxiaoke-help/a7f9-shareagent-overview/image-04.png)

图中以识别意图、拆解任务、调用能力、返回结果、沉淀复用说明过程，并提示用户核实对象/业务目标、是否需要手动指定Skill、返回字段是否正确及是否需要下载或同步CRM。该表是帮助页的用户指引，不代表内部自动化架构已独立验证。[ShareAgent概述原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:35>)

## 需要CRM写入时先确认动作

若结果涉及CRM写入，先检查字段，再明确选择新建、保存或取消。只有用户选择相应动作后，才把本次处理推进到帮助页所描述的写入步骤；返回一张客户卡片、分析结果或文件本身不能证明已创建或保存CRM记录。[ShareAgent概述原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:45>)

## 失效边界

帮助页没有提供意图错误时的更正流程、字段校验规则、写入权限、失败重试、撤销或回滚步骤，也未说明“新建”“保存”分别如何触发后台状态。遇到字段不清、对象不确定或写入结果未确认时，应停留在核对状态并依据实际页面确认；不能从示例推断系统已执行成功。

## 相关

- [[纷享销客-ShareAgent快速上手-20260810]]：回查角色入口前提、首次会话步骤与推荐指令示例。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：了解Skill经ShareCRM CLI执行CRM对象操作的另一份帮助页说明；该页不替代本方法的字段确认步骤。
- [[纷享销客ShareAgent]]：查看ShareAgent具名产品及已核读使用入口。
- [[纷享销客ShareAgent指定Skill与指定智能体调用边界]]：查看斜杠Skill与指定智能体模式的边界。
- [[纷享销客-ShareAgent概述-20260811]]：回查操作步骤、请求表达建议及截图。
- [[纷享销客]]：查看品牌产品与帮助页索引。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 整理首次会话、请求表达、结果检查与CRM写入确认方法 | 按2026-08-11帮助页给出的用户步骤起草，未补未说明的后台执行规则 |
