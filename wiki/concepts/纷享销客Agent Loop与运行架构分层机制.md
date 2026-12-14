---
type: concept
title: 纷享销客Agent Loop与运行架构分层机制
concept_type: 架构
sources: [sources/纷享销客-Agent-Studio概述-20260810.md, sources/纷享销客-ShareAgent概述-20260811.md]
status: draft
tags: [纷享销客, Agent Loop, 云端Sandbox, Plan Run Judge, CRM自然语言操作, 运行架构分层]
---
# 纷享销客Agent Loop与运行架构分层机制

> 帮助页以规划、执行、判断Loop说明纷享Agent的任务运行方式，并用分层图呈现入口、运行支撑、能力和数据范围。

## 是什么

页面标注日期为2026-08-10的帮助页称，纷享Agent基于“规划—执行—判断”的Agent Loop，在云端安全沙箱中自主运行任务，帮助销售、管理和运营人员通过自然语言完成复杂CRM业务操作。这是页面对产品能力的描述，不是实际运行环境的独立验证。[Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>)

图示把用户入口、运行时、支撑服务、能力层、企业数据层和底层LLM分层表达；其中Loop由Plan、Run、Judge组成，未完成时回到Plan继续迭代。该图可帮助理解帮助页展示的组件归属，不提供接口、数据契约或具体部署证明。[Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

## 有什么用

这组描述把“自然语言提出CRM任务”与后台自主执行关联起来，也将入口、任务循环、运行支撑、可用能力和数据层在一张图中区分。它适合用来定位帮助页所表达的产品组成，不能据图断定每个组件均已启用或有特定运维保证。[Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) [Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

## 怎么运作

帮助页正文只明确称其采用规划、执行、判断的Loop；图中将计划、工具执行、结果判断画成串行阶段，未完成时沿回环箭头返回计划阶段。该循环能帮助解释为何执行结果可能驱动下一轮计划，但后一层的具体判断条件、停止规则、重试和错误处理没有给出。[Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) [Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

分层图另列出ShareAgent与业务AI入口；Sandbox、记忆/上下文、定时任务、权限/审计/监控等运行支撑；Built-in平台工具、sharecrm CLI、SubAgent与不同来源Skill；企业数据与模型。这里按图中标签记录，未把图示箭头解释为已核实的组件调用顺序或安全控制。[Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

![纷享Agent运行架构分层示意](../assets/fxiaoke-help/c5eb/image-01.png)

图中用户层列一线销售、销售管理者、SDR/运营及管理员/业务配置；入口层并列ShareAgent全局对话入口和各业务AI独立入口。中部黑色区域展示Plan、Run、Judge、Loop回到Plan，并在下方列出意图理解、工具选择、参数填充、结果观察、循环判断、输出渲染、AskUser和Todo跟踪。图示把运行支撑服务、能力层与企业数据层分开展示；不据此推断未标出的系统接口或服务实现。[Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

## 怎么用

阅读或复核该帮助页时，先把正文中“规划—执行—判断”和云端Sandbox作为页面直接陈述，再将具体层名、入口和组件归属标作图示内容。需要确认某项能力是否为租户实装、权限如何生效、任务何时终止或失败如何恢复时，需查对应操作说明或运行证据；本页不代替这些核验。

## 适用场景

用于解释纷享销客帮助材料中的Agent Loop概念和架构图分层，尤其是区分用户入口、Agent循环、运行支持能力、技能/工具和数据范围。更一般的Agent Loop原理见[[Agent任务规划与 ReAct 循环]]；面向企业Agent运行环境的通用责任分层见[[企业级Agent运行时分层架构]]，两者不应反向证明本帮助页图中的产品实现。

## 容易混的点

- 图中出现Sandbox、权限/审计、记忆或定时任务，只能说明这些名称在架构图中可见，不是其隔离等级、保存周期或访问控制已验证。
- Plan—Run—Judge—Loop是该图对运行循环的表达；[[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]讲的是ShareAgent如何发现/调用企业内Agent，属于入口/能力发现关系，不等于Loop的阶段定义。
- 该帮助页称“云端安全沙箱”，但未提供安全测试、隔离边界或合规认证；不能把形容性描述升级为经过验证的安全保证。

## 失效边界

该帮助页没有给出Loop阶段接口、任务终止条件、失败重试策略、Sandbox规格、任务成功率、延迟、容量或可用性阈值。遇到需要判断这些运行质量或安全指标的问题时，不能仅依据架构图作结论；需取得对应版本的技术说明或实测证据。[Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) [Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>)

## 来源与证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-Agent-Studio概述-20260810]]；[Agent Studio概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:9>) | 帮助页称纷享Agent采用规划—执行—判断Loop，在云端安全沙箱自主运行，并面向复杂CRM业务操作。 | EXTRACTED；限页面标注日期为2026-08-10的帮助页。 |
| [[纷享销客-Agent-Studio概述-20260810]]；[Agent Studio概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:11>) | 架构图将入口、Loop、支撑服务、能力层和数据层分层呈现，画出Plan、Run、Judge与回环；组件顺序/实现不作推断。 | EXTRACTED（图示内容）；不代表部署或运行验证。 |

### ShareAgent概述帮助页补充（页面标注日期2026-08-11）

该帮助页称ShareAgent基于Agent Loop，收到用户指令后自动规划、执行并判断结果，支持多轮对话和复杂任务拆解。该表述补充ShareAgent入口语境；Loop的机制边界仍按本页已核读来源限定，不据此扩写内部接口或停止规则。[ShareAgent概述原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:33>)

![ShareAgent工作机制五步图](../assets/fxiaoke-help/a7f9-shareagent-overview/image-04.png)

图中表格按识别意图、拆解任务、调用能力、返回结果、沉淀复用五步展示ShareAgent侧的任务说明，并在右栏列出用户检查点，如对象/目标、是否需要手动指定Skill、结果和字段是否正确，以及是否下载、转发或同步CRM。该图是帮助页对工作过程的说明，不验证内部调用架构或实际运行情况。[ShareAgent概述原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:35>)

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:33>) | 帮助页对ShareAgent基于Agent Loop、多轮对话与复杂任务拆解的说明。 | EXTRACTED；页面日期限定 |
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:35>) | 图示的任务步骤和用户检查点。 | OBSERVED；仅限该图 |

## 相关

- [[纷享销客-Agent-Studio概述-20260810]]：查看本篇帮助页证据与原始图像。
- [[纷享销客-ShareAgent概述-20260811]]：回查ShareAgent作为统一对话工作台时对Loop的帮助页说明。
- [[纷享销客Agent Studio]]：查看管理这类企业Agent的后台产品身份。
- [[纷享销客]]：回查品牌帮助资料和产品能力来源。
- [[纷享销客AI PaaS]]：查看纷享销客AI能力平台实体。
- [[纷享销客ShareAgent]]：查看图中全局对话入口对应的对象说明。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：区分入口发现机制与Loop阶段。
- [[Agent任务规划与 ReAct 循环]]：对照一般Agent任务规划循环概念，不把通用描述倒推为产品实现。
- [[企业级Agent运行时分层架构]]：了解通用运行职责分层的讨论边界。
