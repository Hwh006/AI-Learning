---
type: concept
concept_type: 机制
title: 纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制
aliases: []
tags: [纷享销客, ShareAgent, Agent发现, SubAgent, 描述字段, main Agent]
sources: [sources/纷享销客-Agent-Studio用户操作指南-20260811.md, sources/纷享销客-Agent-Studio管理员配置指南-20260811.md, sources/纷享销客-Agent-Studio概述-20260810.md, sources/纷享销客-ShareAgent概述-20260811.md, sources/纷享销客-AI-PaaS快速入门-20260810.md]
status: draft
---
# 纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制

> 2026-08-11帮助页把企业内Agent作为ShareAgent可发现和调用的SubAgent，并将Agent描述字段列为main Agent判断是否调用的依据。

## 是什么

该帮助页所述机制是：企业内部Agent都可作为SubAgent被ShareAgent发现并调用；main Agent以每个Agent的“描述”字段作为是否调用的判断依据，页面建议描述清晰准确。这是帮助页给出的产品行为，不说明它是唯一输入或具体匹配算法。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

## 有什么用

该说明提示Agent配置者，描述字段会影响main Agent对是否调用SubAgent的判断；因此描述应让能力和适用范围易于理解。原文没有给出字段模板、评分规则或调用成功判据，不能把“清晰准确”进一步量化为固定格式。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

## 怎么运作

1. 企业内部Agent可作为SubAgent进入ShareAgent的发现/调用范围。
2. main Agent以SubAgent的“描述”字段作为是否调用的判断依据。
3. 帮助页建议描述清晰准确；本页不推断描述是唯一决定因素、字段自动解析方式、候选排序或实际执行结果。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

## 怎么用

配置或检查一个面向ShareAgent的企业内Agent时，可先确认它希望被发现/调用，再检查“描述”字段是否清楚表达其能力；若需按本产品的具体发现机制核对，应以该帮助页描述为边界。可沿[[纷享销客Agent Studio新Agent配置与首次发布方法]]查看首次配置时的字段和前置条件，具体描述字段的发现用途见本页。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

## 适用场景

用于解释Agent Studio中的企业内Agent为何可能作为ShareAgent的SubAgent，以及描述字段在main Agent调用判断中的作用。ShareAgent的一般入口和已核实场景另见[[纷享销客ShareAgent]]；CRM对象查询/新建/编辑经Skill和ShareCRM CLI执行是另一个层次，不能与SubAgent发现混成一种调用链。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

### 快速入门中的用户侧调用描述（页面标注日期2026-08-10）

另一份帮助页把调用步骤写为：有权限的人员从Web主导航进入ShareAgent、新建会话并输入需求；随后由ShareAgent识别意图并发现可用SubAgent。它补充的是用户入口和处理概述，不解释发现算法、候选范围、匹配优先级或失败回退；示例请求不证明任务结果已成功生成。[AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>)

## 容易混的点

- “所有企业内部Agent都可作为SubAgent”是帮助页对能力范围的说法，不证明每个租户均已开启或每个Agent当前可被发现。
- 描述字段是main Agent判断是否调用的依据，不代表它是唯一条件，也不说明必然调用。
- 描述字段参与SubAgent发现/调用判断，而[[纷享销客Agent Loop与运行架构分层机制]]记录任务规划、执行、判断与迭代的帮助页图示；二者说明不同层次，不应把发现判断当作执行循环阶段。
- 该发现/调用描述不等同于ShareAgent执行CRM对象操作的Skill→ShareCRM CLI链路；后者见[[纷享销客ShareAgent的意图驱动CRM对象操作机制]]。

## 失效边界

帮助页未说明发现索引、刷新时机、候选匹配/排序算法、多个SubAgent冲突时的选择、身份/权限校验、调用参数、失败重试或最终业务结果。不得从一张Agent Card截图推断所有企业Agent的字段结构或当前可用状态。[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

### 管理员配置指南的发现页面观察（2026-08-11）

该指南再次说明企业内部Agent可作为SubAgent被ShareAgent发现和调用，并将描述字段列为main Agent判断是否调用的依据；指南没有说明描述字段是唯一因素，也没有给出候选排序或匹配算法。[Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>)

![企业内Agent发现卡片与Skill卡片](../assets/fxiaoke-help/af31/image-22.png)

截图显示发现页面中的Agent Card名称、版本、描述及Skill卡片；具体文案与卡片能力是界面样例，不推断为所有Agent的固定卡片字段或当前租户状态。[Agent Studio管理员配置指南原文，第 299 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:299>)


## 来源与证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-Agent-Studio用户操作指南-20260811]]；[Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>) | 企业内部Agent可作为SubAgent被ShareAgent发现/调用；描述字段是main Agent判断是否调用的依据，页面建议描述清晰准确。 | EXTRACTED；限页面标注日期为2026-08-11的帮助页。 |
| [[纷享销客-Agent-Studio管理员配置指南-20260811]]；[Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) | 管理员指南再次描述企业内Agent可作为SubAgent被ShareAgent发现/调用，描述字段是main Agent判断依据。 | EXTRACTED；限页面标注日期为2026-08-11的帮助页。 |
| [[纷享销客-Agent-Studio概述-20260810]]；[Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>)；[Agent Studio概述原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:30>) | 2026-08-10帮助页对企业内SubAgent范围和描述字段作用的同主题补充；截图可见Agent Card、描述字段、Skills卡片与调试预览。 | EXTRACTED；限页面标注日期的帮助页；截图观察不代表固定字段或租户状态。 |
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>)；[ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>) | 用户端可切换指定智能体模式，并以明确调用某类SubAgent为适用场景；截图为入口示例。 | EXTRACTED；限页面标注日期的帮助页，示例列表非完整目录。 |
| [[纷享销客-AI-PaaS快速入门-20260810]]；[AI PaaS快速入门原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:4>)；[AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>) | 页面标注日期为2026-08-10；该快速入门描述有权限用户从Web主导航进入ShareAgent、新建会话，并称其识别意图和发现可用SubAgent；不提供发现算法或失败回退。 | EXTRACTED；限该帮助页表述。 |

![Agent发现中的Agent Card与描述字段](../assets/fxiaoke-help/953e-image-03.png)

截图可见“发现”导航、Agent Card、名称/版本/描述字段和Skills卡片，右侧另有调试预览；描述文本框以红框强调。它支持字段位置和示例界面说明，不证明截图中的具体Agent能力或所有Agent采用同样卡片内容。[Agent Studio用户操作指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:35>)

## 管理员指南来源证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-Agent-Studio管理员配置指南-20260811]]；[Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>)、[Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) | 管理员指南再次描述企业内Agent被发现调用及描述字段作用，并提供发现卡片截图观察。 | EXTRACTED；限页面标注日期为2026-08-11的帮助页。 |


### Agent Studio概述帮助页的补充证据（页面标注日期2026-08-10）

另一份帮助页同样称所有纷享企业内部Agent都可作为SubAgent被ShareAgent（main Agent）发现并调用，并把描述字段定位为main Agent第一眼判断是否寻找它的依据。该页没有给出唯一发现条件、候选排序或调用算法；本条作为不同raw的独立来源保留。[Agent Studio概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:28>)

![Agent Studio发现页中的Agent Card、描述字段与Skills卡片](../assets/fxiaoke-help/c5eb/image-02.png)

截图可见左侧“发现”导航，中间Agent Card含名称、版本、描述文本框和Skills卡片，右侧是调试预览；红框强调描述区域，支持定位描述字段的界面位置。示例名称、描述内容和Skills不代表所有Agent的固定配置或当前租户状态。[Agent Studio概述原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/c5eb-Agent-Studio-概述/article.md:30>)

### 用户端指定智能体入口补充（页面标注日期2026-08-11）

用户在输入框中可切换指定智能体模式；该帮助页把它限定为“明确调用某类SubAgent”的入口，并举销售、会议、BI和知识库助手为例。该操作模式解释用户如何指向某类Agent，不改变本页对后台发现依据和未公开发现算法的边界。[ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) [ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>)

![ShareAgent指定智能体选择器](../assets/fxiaoke-help/a7f9-shareagent-overview/image-03.png)

截图显示输入框下方“智能体”选择器展开后列出的助手列表；红框强调选择器位置。列表名称只是画面样例，不表示完整名单或当前租户可用状态。[ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>)

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:27>) | 指定智能体模式适合明确调用某类SubAgent，及帮助页列出的例子。 | EXTRACTED；页面日期限定 |
| [[纷享销客-ShareAgent概述-20260811]]；[ShareAgent概述原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/a7f9-ShareAgent-概述/article.md:29>) | 输入区中的智能体模式选择器和帮助页截图列表。 | OBSERVED；列表非完整目录 |

## 相关
- [[纷享销客Agent Loop与运行架构分层机制]]：区分SubAgent发现与任务运行Loop。
- [[纷享销客Agent Studio与ShareAgent的职责边界]]：查看后台配置发布和用户侧调用的职责划分。

- [[纷享销客ShareAgent]]：查看ShareAgent对象及已核实的调用入口。
- [[纷享销客AI PaaS]]：回查该机制所在的AI产品范围。
- [[纷享销客Agent Studio]]：查看管理后台实体。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：查看描述字段在首次配置方法中的位置和用途。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：区分SubAgent发现与CRM对象读写执行。
- [[纷享销客ShareAgent指定Skill与指定智能体调用边界]]：区分用户显式选择SubAgent与后台描述字段参与发现判断。
