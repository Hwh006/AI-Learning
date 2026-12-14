---
type: entity
title: 纷享销客ShareAgent
aliases: [ShareAgent]
entity_type: 产品
sources:
  - sources/纷享销客-ShareAgent快速上手-20260810.md
  - sources/纷享销客-ShareAgent用户操作指南-20260811.md
  - sources/纷享销客-ShareAgent管理员配置指南-20260810.md
  - sources/纷享销客-商机赢单教练Agent.md
  - sources/纷享销客-线索获取Agent.md
  - sources/纷享销客-分析Agent.md
  - sources/纷享销客-智能下单Agent.md
  - sources/纷享销客-【26年07月】AI产品更新说明.md
  - sources/纷享销客-【25年11月】AI产品更新说明.md
  - sources/纷享销客-智能报价Agent.md
  - sources/纷享销客-使用ShareAgent对客户和联系人进行业务操作.md
  - sources/纷享销客-线索转化教练Agent帮助页-20260810.md
  - sources/纷享销客-AI PaaS核心术语-20260810.md
  - sources/纷享销客-AI PaaS概述-20260810.md
  - sources/纷享销客-语义管理-20260804.md
  - sources/纷享销客-Agent-Studio常见问题-20260810.md
  - sources/纷享销客-Agent-Studio用户操作指南-20260811.md
  - sources/纷享销客-Agent-Studio管理员配置指南-20260811.md
  - sources/纷享销客-Agent-Studio概述-20260810.md
  - sources/纷享销客-ShareAgent下员工创建的技能支持上架到企业-20260910.md
  - sources/纷享销客-ShareAgent概述-20260811.md
  - sources/纷享销客-AI-PaaS快速入门-20260810.md
status: draft
lifecycle: unknown
corroboration: 多源
tags: [纷享销客, ShareAgent, Agent会话, 智能体选择, 角色授权]
---
# 纷享销客ShareAgent

> 纷享销客中的Agent会话与选择入口，也用于部分Agent的角色授权。

## 是什么

页面标注日期为2026-08-10的Agent Studio概述称，所有纷享企业内部Agent都可以作为SubAgent被ShareAgent（main Agent）发现并调用，Agent描述字段是main Agent第一眼判断是否寻找它的依据；这仅是该帮助页的能力说明，不代表当前租户状态，也没有说明发现算法。[Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>)

三份已核读帮助页将ShareAgent分别用于线索获取Agent的角色授权/应用入口、分析Agent的会话切换入口，以及智能下单Agent的新建会话与Agent选择入口。材料支持把它描述为纷享销客中的Agent使用入口和角色身份相关对象。2026年7月公告进一步称其为企业与个人AI CRM助手，并列出CRM操作、销售赋能和文档等能力范围；这些公告列举不构成当前可用或统一架构证明。没有说明其统一调度架构或全局许可规则。[线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [分析Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:63>) [分析Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:72>) [智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>)

## 关键事实
| 2026-08-10快速上手 | 帮助页要求使用者先由管理员在业务功能权限中获得ShareAgent角色，并在Web主导航看到入口；之后可新建会话、查看返回卡片/分析/文件，涉及CRM写入前检查字段并选择新建、保存或取消。此为页面标注日期的操作说明，不代表当前租户授权或成功写入。 | [[纷享销客-ShareAgent快速上手-20260810]] [ShareAgent快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:9>) [ShareAgent快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:10>) [ShareAgent快速上手原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/dc4f-ShareAgent-快速上手/article.md:18>) |
| 租户语义管理 | 2026-08-04帮助页称购买ShareAgent后提供语义层通用版；企业专属语义需手动初始化并消耗租户算粒。仅限帮助页能力说明，不推当前租户购买/启用状态。 | [[纷享销客-语义管理-20260804]] [语义管理原文，第 223 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:223>) [语义管理原文，第 225 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:225>) |
| CRM对象操作入口 | 2026-07-13标注的帮助页称，客户和联系人基础操作可在Agent中编排；Agent按用户意图调用对应Skill，Skill经ShareCRM CLI执行并返回结果。此为该页的功能表述，不推断所有Agent统一调用链或当前租户可用状态。 | [使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>) |
| 管理员角色与Skill入口 | 2026-08-10帮助页称管理员可在业务功能权限中添加ShareAgent角色人员，并可在后台绑定ShareAgent Skill；用户输入“/”可看到已绑定Skill列表。页面没有给出许可矩阵、绑定路径或执行协议。 | [ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>) [ShareAgent管理员配置指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:33>) [ShareAgent管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:35>) |
| 用量查看与消耗建议 | 2026-08-10常见问题页称可在ShareAgent设置页面查看剩余额度和消耗，并建议简单任务选低价模型、定期重置会话、合并小任务、精简工具挂载。页面没有给出单位、价目、阈值或节省结果，不代表当前租户用量。 | [ShareAgent常见问题原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:17>) [ShareAgent常见问题原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:21>) [ShareAgent常见问题原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:22>) [ShareAgent常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:23>) [ShareAgent常见问题原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:24>) |
| 终端个性化、知识空间与记忆管理 | 2026-08-11帮助页称用户可设置名称与工作偏好，使回答、追问和生成内容更贴近工作习惯；个人知识空间标为已规划、即将上线；记忆分身份、系统和UserAgent三类，用户可查看、编辑或删除部分记忆。仅限该帮助页口径，不推当前租户状态或未公开的记忆读写机制。 | [ShareAgent用户操作指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:11>) [ShareAgent用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:27>) [ShareAgent用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>) [ShareAgent用户操作指南原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:41>) [ShareAgent用户操作指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:42>) [ShareAgent用户操作指南原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:43>) |
| SubAgent发现与调用 | 2026-08-11帮助页称，企业内部Agent都可作为SubAgent被ShareAgent发现并调用；main Agent以“描述”字段作为是否调用的判断依据，页面建议描述清晰准确。限该帮助页能力说明，不推发现算法、权限校验、自动调用结果或当前租户状态。 | [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) |

| 属性 | 已核实内容 | 来源 |
|---|---|---|
| 线索获取Agent入口/角色 | 页面称企业管理员设置使用人员权限，有ShareAgent角色并购买许可账号的用户可以使用；开通角色后员工从应用菜单Agent入口进入 | [线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [线索获取Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:17>) |
| 分析Agent入口 | 帮助页称用户进入ShareAgent，再在会话框左下角的智能体区域切换到分析Agent | [分析Agent原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:70>) [分析Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:72>) |
| 下单Agent入口 | 用户可新建会话、选择智能下单Agent，也可以上传资料并输入指令以自动匹配 | [智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>) [智能下单Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:120>) |
| 授权边界 | 角色和License要求来自不同Agent帮助页的具体使用前提，不据此断言所有Agent统一采用相同授权规则 | [线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [分析Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:64>) |
| AI助理历史会话 | 2025-11-23公告称AI助理自动保存历史对话，用户可查看、切换并继续；截图界面标为Share AI | [纷享销客11月AI产品更新说明原文，第 181 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/ce33-【25年11月】AI产品更新说明/article.md:181>)、[纷享销客11月AI产品更新说明原文，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/ce33-【25年11月】AI产品更新说明/article.md:192>) |
| 2026-08-11管理员指南中的main Agent与工具 | 帮助页称企业内Agent可作为SubAgent被ShareAgent发现/调用，且把描述字段列为main Agent判断依据；工具通过Agent流程选择并调用。限页面说明，不推统一调度架构或匹配算法。 | [Agent Studio管理员配置指南原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:176>) [Agent Studio管理员配置指南原文，第 178 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:178>) [Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) |

| 员工个人Skill上架与企业审核 | 页面标注日期为2026-09-10的帮助页称，ShareAgent为个人Skill生成展示物料，提交后进行自动评测，再由具有审核权限的用户查看技能文件、物料和报告并通过或驳回；通过后进入本企业可用，其他员工可启用。该帮助页演示时点说明不代表当前租户状态或审核角色矩阵。 | [[纷享销客-ShareAgent下员工创建的技能支持上架到企业-20260910]] [原文，第 71 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:71>) [原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:104>) [原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:198>) [原文，第 298 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:298>) |

| 2026-08-11概述帮助页 | 页面称ShareAgent是纷享AI PaaS统一对话工作台/main Agent，支持自然语言调用SubAgent；用户端有Skill列表与指定智能体模式。个人知识空间在该页标为已规划、即将上线；用量截图数字是样例。仅限页面日期口径，不推当前租户状态。 | [ShareAgent概述原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:7>) [ShareAgent概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:23>) [ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) [ShareAgent概述原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:72>) [ShareAgent概述原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:70>) |

## 素材中的定位

- 2026-08-10帮助页在能力地图中把ShareAgent定位为对话入口与个人智能助手，并称它是可发现和调用企业内SubAgent的统一对话工作台；架构段进一步称其为负责发现与调用的前台入口。该帮助页未说明发现协议、权限或会话状态流转。[AI PaaS概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:4>) [AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>)

- 线索获取Agent帮助页以ShareAgent角色说明使用者条件，并显示应用菜单中的Agent入口；其账户许可和第三方数据查询是该Agent的使用条件，不能泛化为所有Agent规则。[线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [线索获取Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:17>)
- 分析Agent帮助页说明进入ShareAgent后可从会话框左下角切换Agent，并对分析Agent列出自身License要求。[分析Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:63>) [分析Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:64>) [分析Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:72>)
- 智能下单Agent帮助页展示新建会话并选择下单Agent的操作，也允许通过上传资料和指令自动匹配Agent。[智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>) [智能下单Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:120>)
- 2026-07-13帮助页称ShareAgent是企业与个人AI CRM助手，列举CRM查询/记录更新、销售流程、行业研究、审批、知识问答与文档生成范围；截图显示左侧会话与菜单、中间任务过程、右侧成果物。截图样例只展示单个任务的网络检索、知识检索和网页抓取，不证明所有能力都通过该工具链执行。 [AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:242>) [AI产品更新说明原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:297>) [AI产品更新说明原文，第 301 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:301>)

- 2025-11-23更新说明展示AI助理左侧历史会话列表，用户可查看、切换并继续之前对话；截图顶栏标“Share AI”，当前对话标“销售助理”。公告正文称“AI助理”，页面没有定义Share AI与ShareAgent的命名关系，故仅记录界面观察，不推断完整产品同一性。[纷享销客11月AI产品更新说明原文，第 181 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/ce33-【25年11月】AI产品更新说明/article.md:181>) ![Share AI历史会话界面](../assets/fxiaoke-help/ce33-image-14.png)

- 2026-07-13帮助页将ShareAgent用于客户和联系人对象操作入口：Agent按用户意图调用Skill，Skill经ShareCRM CLI执行并返回结果；该描述限于此帮助页范围。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)

| [[纷享销客-Agent-Studio常见问题-20260810]] | 页面标注日期为2026-08-10，称ShareAgent通过Agent的“描述”字段判断是否调用，并建议描述简明说明功能和适用场景；只登记该帮助页的判断线索，不推断完整发现算法或当前租户状态。 | [Agent Studio常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:4>) [Agent Studio常见问题原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:19>) |
- 2026-08-11用户操作指南再次说明，企业内部Agent可作为SubAgent被ShareAgent发现和调用，并将描述字段列为main Agent判断是否调用的依据；这是该帮助页的功能说明，不证明完整发现算法或租户状态。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

## 出现记录

| [[纷享销客-ShareAgent用户操作指南-20260811]] | 页面标注日期为2026-08-11；帮助页面向终端用户说明个性化设定、用量查看、规划中的个人知识空间及三类记忆和部分记忆控制。截图观察仅限该页所示设置、用量和记忆界面。 | [ShareAgent用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:4>) [ShareAgent用户操作指南原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:7>) [ShareAgent用户操作指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:11>) [ShareAgent用户操作指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:19>) [ShareAgent用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:23>) [ShareAgent用户操作指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:25>) [ShareAgent用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:37>) [ShareAgent用户操作指南原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8629-ShareAgent-用户操作指南/article.md:45>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-语义管理-20260804]] | 2026-08-04帮助页区分ShareAgent购买后的语义层通用版与手动开启的企业专属语义建模；记录页面能力，不表示当前租户已购买或启用。 | [语义管理原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:4>) [语义管理原文，第 223 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:223>) [语义管理原文，第 225 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:225>) |

| 素材 | 记录内容 | 位置 |
| [[纷享销客-AI PaaS核心术语-20260810]] | 2026-08-10标注的帮助页将ShareAgent定义为统一对话工作台（main Agent），可发现并调用企业内SubAgent；此为术语定义，不据此推断所有产品流程的统一调度架构。 | [AI PaaS核心术语原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/1e87-AI-PaaS-核心术语/article.md:11>) |
|---|---|---|
| [[纷享销客-智能报价Agent]] | 2026-08-10帮助页显示用户可在ShareAgent智能体入口选择智能报价Agent，也可直接输入报价指令由系统自动路由；仅记录该页展示的入口行为。 | [智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>) [智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-线索获取Agent]] | 记录ShareAgent角色、员工侧Agent入口和许可账号使用条件。 | [线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [线索获取Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:17>) |
| [[纷享销客-分析Agent]] | 记录进入ShareAgent并从会话框切换分析Agent的入口及分析Agent特有许可前提。 | [分析Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:64>) [分析Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:72>) |
| [[纷享销客-智能下单Agent]] | 记录新建会话、选择智能下单Agent及上传指令自动匹配的入口。 | [智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>) [智能下单Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:120>) |
| [[纷享销客-【26年07月】AI产品更新说明]] | 页面使用“企业&个人AI CRM助手”定位ShareAgent，罗列产品能力范围并展示会话、任务过程与成果物区域。 | [AI产品更新说明原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:238>) [AI产品更新说明原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:297>) [AI产品更新说明原文，第 301 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:301>) |

| AI助理历史会话 | 2025-11-23公告称AI助理自动保存历史对话，用户可查看、切换并继续；截图界面标为Share AI | [纷享销客11月AI产品更新说明原文，第 181 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/ce33-【25年11月】AI产品更新说明/article.md:181>)、[纷享销客11月AI产品更新说明原文，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/ce33-【25年11月】AI产品更新说明/article.md:192>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-商机赢单教练Agent]] | 2026-08-11帮助页展示用户在ShareAgent输入商机问题，并可创建商机诊断自动化任务；只记录本篇入口，不推为统一任务调度架构。 | [商机赢单教练Agent原文，第 145 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:145>) [商机赢单教练Agent原文，第 193 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:193>) |
| [[纷享销客-线索转化教练Agent帮助页-20260810]] | 销售可在ShareAgent中提出线索评分或诊断请求，合适任务自动路由；帮助页另列ShareAgent自动化定时生成诊断报告。 | [线索转化教练Agent原文，第 128 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:128>) [线索转化教练Agent原文，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:139>) [线索转化教练Agent原文，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:165>) |

| [[纷享销客-AI PaaS概述-20260810]] | 2026-08-10帮助页将ShareAgent称为统一对话工作台、SubAgent发现/调用入口，并划分为后台编排之外的前台入口职责；只记录该页的总体定义，不据此扩展为全产品统一调度架构。 | [AI PaaS概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:4>) [AI PaaS概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:16>) [AI PaaS概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/2917/90bf-AI-PaaS-概述/article.md:23>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-Agent-Studio用户操作指南-20260811]] | 页面标注日期2026-08-11；记录所有企业内Agent作为SubAgent供ShareAgent发现/调用的帮助页说法，以及main Agent参考描述字段判断是否调用的依据。 | [Agent Studio用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:4>) [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-Agent-Studio管理员配置指南-20260811]] | 页面标注日期2026-08-11；管理员指南描述ShareAgent通过工具与外部世界交互，并称企业内Agent可作为SubAgent供其发现和调用；描述字段是页面列出的判断依据，不代表唯一条件或调用算法。 | [Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) |

| [[纷享销客-Agent-Studio概述-20260810]] | 页面标注日期2026-08-10；帮助页称企业内Agent可作为SubAgent被ShareAgent发现和调用，描述字段是main Agent第一眼判断是否寻找它的依据；不推为当前租户状态或完整发现算法。 | [Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>) |
| [[纷享销客-ShareAgent常见问题-20260810]] | 页面标注日期2026-08-10；记录Web端入口不可见时联系管理员分配角色、斜杠列表的两类Skill来源，以及用量查看和四项消耗建议；不推当前租户角色或用量状态。 | [ShareAgent常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:9>) [ShareAgent常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:13>) [ShareAgent常见问题原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:17>) [ShareAgent常见问题原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:21>) [ShareAgent常见问题原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:22>) [ShareAgent常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:23>) [ShareAgent常见问题原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:24>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-ShareAgent管理员配置指南-20260810]] | 页面标注日期2026-08-10；记录业务功能权限中的ShareAgent角色人员配置、Web主导航“更多”中的Agent入口、App主导航截图及管理员Skill绑定/用户列表入口。截图只说明配置界面，不代表租户当前配置。 | [ShareAgent管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:4>) [ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>) [ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>) [ShareAgent管理员配置指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:33>) [ShareAgent管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:35>) |

| [[纷享销客-ShareAgent下员工创建的技能支持上架到企业-20260910]] | 2026-09-10帮助页以2026-09-09的“待办消息”演示说明个人Skill的物料生成、自动评测、人工审批、驳回重提及企业员工启用。75分、30分钟和截图状态限定于页面演示；帮助页没有给出当前租户开通状态、统一评测门槛或审核人角色名称。 | [原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:7>) [原文，第 154 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:154>) [原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:238>) [原文，第 330 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8573-Shareagent下员工创建的技能支持上架到企业/article.md:330>) |

## 生命周期

当前状态：未知。已核读的帮助页与公告分别标注2026-09-14、2026-10-30、2026-08-11、2026-07-13和2025-11-23，描述入口与使用条件，没有明确说明ShareAgent整体的当前发布状态、产品生命周期或架构版本；其他队列材料尚待核验。[线索获取Agent原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:4>) [分析Agent原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:4>) [智能下单Agent原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:4>) [AI产品更新说明原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/47ae-【26年07月】AI产品更新说明/article.md:4>)


2026-08-11概述帮助页将个人知识空间标注为“已规划、即将上线”，其后续开启、选库和上传步骤不能据此视为当时已上线。该来源还描述终端会话、个性化、用量查看和记忆管理，但没有证明当前租户状态。[ShareAgent概述原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:72>) [ShareAgent概述原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:78>)
| [[纷享销客-AI-PaaS快速入门-20260810]] | 页面标注日期为2026-08-10；帮助页称有权限人员可从Web主导航进入ShareAgent、新建会话并输入需求，由其识别意图并发现可用SubAgent；不说明发现算法、失败回退或当前租户权限状态。 | [AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>) |

## 相关
- [[纷享销客-ShareAgent快速上手-20260810]]：回查该帮助页对角色前提、基础会话和请求表达示例的说明。
- [[纷享销客-ShareAgent下员工创建的技能支持上架到企业-20260910]]：回查个人Skill企业上架帮助页及日期限定演示截图。
- [[纷享销客ShareAgent个人Skill企业上架的评测与审核机制]]：查看个人Skill自动评测、企业审批及驳回重提机制。
- [[纷享销客ShareAgent Skill上架物料生成与人工完善机制]]：查看上架展示物料字段及图片人工准备边界。
- [[纷享销客ShareAgent员工技能企业上架操作方法]]：按员工、管理员和使用者路径复现上架步骤。
- [[纷享销客-Agent-Studio概述-20260810]]：回查该帮助页对ShareAgent/SubAgent发现关系的说明。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段与发现调用机制。
- [[纷享销客Agent Loop与运行架构分层机制]]：查看帮助页中的运行架构图示边界。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看SubAgent发现和描述字段判断边界。
- [[纷享销客-Agent-Studio用户操作指南-20260811]]：回查帮助页对发现/调用的表述。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：查看从首次配置到用户生效的操作方法。
- [[纷享销客新版Agent Builder配置与调试机制]]：回查Agent Studio的Agent配置和调试界面。
- [[纷享销客-Agent-Studio快速上手-20260811]]：回查该帮助页指向的ShareAgent调用快速上手入口；不据截图标题推断产品命名关系。
- [[纷享销客-ShareAgent管理员配置指南-20260810]]：回查角色授权、Web/App主导航截图与Skill列表入口。
- [[纷享销客ShareAgent角色授权与主导航入口机制]]：查看角色与主导航入口机制。
- [[纷享销客ShareAgent访问入口与Skill绑定配置方法]]：核对角色、导航和Skill列表入口。
- [[纷享销客ShareAgent用量查看与消耗控制方法]]：查看用量入口及页面标注日期为2026-08-10的消耗建议。
- [[纷享销客-ShareAgent用户操作指南-20260811]]：回查终端个性化设置、用量界面与记忆管理页面。
- [[纷享销客ShareAgent个人设定与输出风格配置机制]]：查看名称、设定字段和帮助页所述输出影响。
- [[纷享销客ShareAgent记忆分类与用户控制机制]]：查看三类记忆及部分记忆的用户控制范围。
- [[纷享销客-ShareAgent常见问题-20260810]]：回查帮助页问答和页面日期。
- [[纷享销客-语义管理-20260804]]
- [[纷享销客语义管理中的AI可见性与字段相关度机制]]
- [[纷享销客企业专属语义建模与算粒更新生命周期机制]]
- [[纷享销客租户语义治理与真实问题验收方法]]
- [[纷享销客-AI PaaS核心术语-20260810]]
- [[纷享销客-AI PaaS概述-20260810]]
- [[纷享销客-Agent-Studio常见问题-20260810]]
- [[纷享销客AI PaaS]]
- [[纷享销客Agent Studio与ShareAgent的职责边界]]
- [[纷享销客Agent Studio]]
- [[纷享销客线索转化教练Agent]]
- [[纷享销客客户与线索的公海及线索池操作边界机制]]
- [[纷享销客ShareCRM CLI]]
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]
- [[纷享销客-使用ShareAgent对客户和联系人进行业务操作]]
- [[纷享销客商机赢单教练Agent]]

- [[纷享销客]]
- [[纷享销客-线索获取Agent]]
- [[纷享销客-分析Agent]]
- [[纷享销客-智能下单Agent]]
- [[纷享销客线索获取Agent]]
- [[纷享销客分析Agent]]
- [[纷享销客智能下单Agent]]
- [[纷享销客智能下单Agent采购资料转交易单据方案]]
- [[纷享销客智能报价Agent]]
- [[纷享销客-智能报价Agent]]
- [[纷享销客智能报价Agent的多源询价解析与信息补全机制]]
- [[纷享销客智能报价Agent询价到报价单生成参考方案]]
- [[纷享销客-【26年07月】AI产品更新说明]]
- [[纷享销客-【25年11月】AI产品更新说明]]
- [[纷享销客AI助理历史会话查看与续聊机制]]

- [[纷享销客线索转化教练配置与验证方法]]
- [[纷享销客线索诊断报告的共享与覆盖机制]]

- [[纷享销客线索转化教练的线索评分与跟进建议机制]]

- [[纷享销客线索转化教练线索诊断与配置参考方案]]
- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：回查该帮助页对工具调用和SubAgent发现的描述。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：查看Agent操作库配置的CLI条目如何供Agent使用。
- [[纷享销客Agent运行事件日志的开启与查看机制]]：核对运行历史、Query记录和工具调用详情的查看条件。
- [[纷享销客-ShareAgent概述-20260811]]：回查统一对话工作台、用户端选择模式、个人知识空间规划状态及截图。
- [[纷享销客ShareAgent指定Skill与指定智能体调用边界]]：比较用户端Skill与SubAgent显式选择入口。
- [[纷享销客ShareAgent会话任务表达与结果确认方法]]：查看首次会话和CRM写入确认步骤。
- [[纷享销客-AI-PaaS快速入门-20260810]]：回查Web主导航、新建会话和SubAgent发现的快速入门表述。
