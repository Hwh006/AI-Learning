---
type: comparison
title: 纷享销客ShareAgent指定Skill与指定智能体调用边界
comparison_type: partition
sources: [sources/纷享销客-ShareAgent概述-20260811.md]
status: draft
tags: [纷享销客, ShareAgent, Skill, SubAgent, 调用模式, 智能体选择]
---
# 纷享销客ShareAgent指定Skill与指定智能体调用边界

> 需要选择一项Skill能力时通过斜杠列表查看；明确要调用某类SubAgent时使用指定智能体模式。帮助页未说明两种模式之间的自动转换或优先级。

## 对比表

| 维度 | 指定Skill模式 | 指定智能体模式 | 判据 |
|---|---|---|---|
| 选择入口 | 在输入框输入“/”后显示Skill列表，用户选择一项使用。 | 在输入区选择“智能体”模式，再从智能体列表选定对象。 | 当前界面弹出的是技能列表还是智能体列表；截图只呈现各自入口和示例。 [ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>) |
| 列表来源或范围 | 帮助页称列表可包含用户自己创建的Skill和系统管理员后台绑定ShareAgent的Skill。 | 帮助页给出的用途是明确调用某类SubAgent，例子包括销售助手、会议助手、BI助手和知识库助手。 | 若指定目标是列表中的Skill能力，使用Skill入口；若明确要某类SubAgent，使用智能体入口。前半为按界面选择方式归纳，适用条件不扩展到内部调用机制。[ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) |
| 页面承诺 | 选择列表中的Skill即可使用；未说明仅选择就能保证执行完成。 | 进入明确的SubAgent调用模式；帮助页未说明智能体选择后的执行保证。 | 对照用户需要指定的对象类别，不从入口名称推断权限或任务成功。[ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) |

## 指定Skill的适用边界

当用户要从可见Skill列表中选用一项技能时，斜杠入口提供用户创建或管理员绑定的候选列表。材料没有给出技能筛选、授权失败提示、参数输入协议或执行结果判据。[ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:25>)

![斜杠Skill列表入口](../assets/fxiaoke-help/a7f9-shareagent-overview/image-02.png)

截图显示输入框中的斜杠和弹出的技能列表，列表右侧有“我创建的”标识；部分名称模糊处理，不能据此整理完整技能目录。[ShareAgent概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:25>)

## 指定智能体的适用边界

当任务明确需要某类SubAgent时，帮助页建议选择智能体模式；例子是销售助手、会议助手、BI助手和知识库助手。该说明是页面给出的适用条件，不证明列表完整、自动路由算法或当前租户已经启用这些对象。[ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) [ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>)

![指定智能体模式及示例列表](../assets/fxiaoke-help/a7f9-shareagent-overview/image-03.png)

截图显示“智能体”选择器及弹出的助手列表。它支持入口与画面内容说明，不能用来推断全部可选Agent或可用权限。

## 边界规则

- 目标是列表中的Skill时，从斜杠Skill列表中选择。
- 目标是明确调用某类SubAgent时，进入指定智能体模式。
- 若用户只描述业务目标而没有指定Skill或SubAgent，帮助页未规定系统会如何在两种模式间选择；不要把这项未知规则补成自动优先级。
- 两种模式可以出现在同一ShareAgent输入界面，但帮助页未说明可否同时选定、组合次序或互相替代。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 选择入口 | [ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:25>) [ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) [ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>) | EXTRACTED |
| 列表来源或范围 | [ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) | EXTRACTED |
| 页面承诺 | [ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) | EXTRACTED |

## 相关

- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看SubAgent描述字段与后台发现调用的帮助页边界。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：查看Skill承担CRM查询、创建和编辑的另一份帮助页机制。
- [[纷享销客ShareAgent]]：查看ShareAgent的产品入口和其他已核读用法。
- [[纷享销客-ShareAgent概述-20260811]]：回查模式描述与两张入口截图。
- [[纷享销客]]：回查品牌产品导航。
