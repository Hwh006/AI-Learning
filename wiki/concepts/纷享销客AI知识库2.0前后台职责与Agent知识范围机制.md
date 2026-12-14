---
type: concept
title: 纷享销客AI知识库2.0前后台职责与Agent知识范围机制
concept_type: 机制
sources: [sources/纷享销客配置产品使用条件（2026-09-20帮助页）.md, sources/纷享销客发布知识（2026-09-20帮助页）.md, sources/纷享销客更新知识（2026-09-20帮助页）.md, sources/纷享销客知识生命周期概述（2026-09-20帮助页）.md, sources/纷享销客下架与删除知识（2026-09-20帮助页）.md, sources/纷享销客管理文件夹与知识分类（2026-09-20帮助页）.md, sources/纷享销客初始化知识库（2026-09-20帮助页）.md, sources/纷享销客设置知识库资源权限（2026-09-20帮助页）.md, sources/纷享销客空间与目录概述（2026-09-20帮助页）.md, sources/纷享销客AI知识库后台能力概述（2026-09-20帮助页）.md, sources/纷享销客管理企业知识空间（2026-09-20帮助页）.md, sources/纷享销客传统知识库后台设置（2026-09-20帮助页）.md, sources/纷享销客管理AI知识条目（2026-09-20帮助页）.md, sources/纷享销客校验重复知识（2026-09-20帮助页）.md, sources/纷享销客维护标准问答对（2026-09-20帮助页）.md, sources/纷享销客新建与维护知识文章（2026-09-20帮助页）.md, sources/纷享销客配置Agent知识管理与AI问答（2026-09-20帮助页）.md, sources/纷享销客知识库2.0概述（2026-09-20帮助页）.md, sources/纷享销客传统知识库升级说明（2026-09-20帮助页）.md, sources/纷享销客配置后台岗位角色（2026-09-20帮助页）.md, sources/纷享销客管理默认知识空间（2026-09-20帮助页）.md, sources/纷享销客创建知识空间（2026-09-20帮助页）.md, sources/纷享销客开展知识运营（2026-09-20帮助页）.md, sources/纷享销客配置系统设置（2026-09-20帮助页）.md, sources/纷享销客通过OpenAPI接入外部知识（2026-09-20帮助页）.md, sources/纷享销客新建网页知识（2026-09-20帮助页）.md, sources/纷享销客创建知识概述（2026-09-20帮助页）.md]
status: draft
tags: [纷享销客, AI知识库, 知识库2.0, 前后台职责, 知识空间, 资源权限, Agent知识范围, 标准问答匹配, 重复知识校验, AI检索]
---
# 纷享销客AI知识库2.0前后台职责与Agent知识范围机制

> 按2026-09-20帮助页，知识库2.0把知识维护和资源可见权限放在前台；Agent可绑定知识范围，但回答时仍受提问用户可访问资源限制。该页描述的是产品口径，不代表具体租户的版本、配置或运行状态。

## 是什么

这份帮助页把AI知识库描述为汇聚多系统内容、组织不同知识空间并供Agent使用的能力。它将1.0后台配置与标准2.0前台职责分开，并说明Agent配置范围不能扩大提问用户本身的资源访问权。以下机制均限定于页面标注日期2026-09-20的帮助页；其他日期的后台入库材料应按各自日期和定制条件并列核验，不能据此推断迁移时间或当前租户版本。[AI知识库后台能力概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:4>)

## 有什么用

为阅读纷享销客AI知识库帮助页提供一个适用性边界：先区分标准知识库2.0前台职责与已有1.0定制后台，再把知识空间/文件夹权限与Agent配置知识范围分开判断。它可避免把旧后台权限当成2.0用户授权，也避免把Agent绑定范围误读成用户访问授权。

## 怎么运作

### 产品与AI资源前提、三种使用模式（2026-09-20帮助页）

本帮助页要求使用知识库2.0当前界面，但同时说明知识库基础管理、AI处理和Agent求解可能涉及不同产品与资源条件，实际可用能力取决于企业购买版本、管理员配置和当前商务规则。它列出AI知识库、Agent开发平台和满足知识处理/问答使用量的AI算粒；下单前两项后，页面称系统按当前产品规则自动预设“知识库 Agent”。这些是帮助页标注日期下的产品说明，不代表具体租户已购买、预设或可用。[配置产品使用条件原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:11>) [配置产品使用条件原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:17>) [配置产品使用条件原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:18>) [配置产品使用条件原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:19>) [配置产品使用条件原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:25>) [配置产品使用条件原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:27>)

| 使用模式 | 帮助页描述的任务 | 资源特点 | 证据边界 |
|---|---|---|---|
| 关键词搜索 | 快速定位原文 | 不生成AI答案，不消耗AI资源 | 不据此推断所有搜索入口或数据权限；本表仅转述该页模式说明。[配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) |
| 知识问答 | 基于知识直接回答 | 路径较短，按当前规则消耗AI资源 | 原文未提供扣额比例、数量或价格。[配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) |
| Agent模式 | 多步骤、CRM数据和工具联动 | 求解深度更高，按当前规则消耗AI资源 | 原文未给不同Agent任务的消耗量或阈值。[配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) |

该帮助页还将知识解析、切片、AI学习、AI文档转问答对和AI问答列为会消耗相应AI资源的处理。原文没有提供各操作的资源额度、计费公式或资源不足时的具体错误；详细计费需查看独立计费资料，不能由“消耗资源”推出统一数值。[配置产品使用条件原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:27>)

### 知识条目状态与正式版本切换（2026-09-20帮助页；原文未标知识库版本）

这份帮助页描述了草稿、发布中、已发布、发布失败和手动下架等状态，并称只有已发布知识可供普通查看、搜索和AI使用。编辑已发布内容时，原正式版本继续提供服务；更新发布成功后，新版本替换正式版本。首次发布失败则没有可服务的正式版本；下架会使知识退出普通查看、搜索和AI使用。原文没有标明该生命周期对应知识库1.0还是2.0，故这里只作为该日期帮助页的知识条目状态说明，不归因到2.0机制。发布失败原因、重试/回滚方式和索引更新时延也未说明。 [知识生命周期概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:11>) [知识生命周期概述原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:17>) [知识生命周期概述原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:20>) [知识生命周期概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:25>) [知识生命周期概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:27>) [知识生命周期概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:28>)

### 1. 前后台职责按知识库版本区分

帮助页称标准知识库2.0的知识创建、导入、发布、日常维护及权限管理统一在前台；后台角色中仅知识库管理员仍生效，知识库运营人员和知识录入员不再生效，后台AI知识条目和企业知识空间权限不再生效。原文把后台步骤限定为已有知识库1.0定制配置的企业核对参考，并明确标准2.0不建议使用。不能把帮助页后文详细描述的旧后台配置步骤改写成标准2.0操作指南，也不能仅凭这篇说明判断某一租户采用1.0还是2.0。[AI知识库后台能力概述原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:12>) [AI知识库后台能力概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:22>) [AI知识库后台能力概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:24>) [AI知识库后台能力概述原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:48>)

另一个2026-09-20帮助页把管理员保留后台的条件细化为系统级开通/应用入口、已有1.0定制配置，以及仍需后台完成的集成、发布渠道或历史配置；若没有1.0定制化配置，页面不建议继续在后台维护知识。它同时把前台权限设置对象明确为成员、部门、角色或用户组，并建议用测试账号检查列表、搜索、知识问答和Agent使用范围。这些是该帮助页日期限定的角色及核验描述，不证明租户已采用对应版本或执行过测试。[配置后台岗位角色原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:34>) [配置后台岗位角色原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:36>) [配置后台岗位角色原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:38>) [配置后台岗位角色原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:40>) [配置后台岗位角色原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:46>) [配置后台岗位角色原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:47>)

同日另一篇“传统知识库后台设置”帮助页把旧版内容展开为分类、知识记录、多知识库入口、业务对象知识推荐和首页组件设置。原文将其限定为已基于1.0建设定制化后台的企业核对材料；其中分类可见范围、历史后台权限和入口配置不能替代标准2.0的前台资源权限。[传统知识库后台设置原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:10>) [传统知识库后台设置原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:33>) [传统知识库后台设置原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:119>)

旧版知识记录需在确认后发布；帮助页称只有状态为“已发布”的记录会在相应知识库中供业务人员查看。多知识库场景按入口绑定知识分类；面向外部用户的知识库可以配置链接开放范围或互联角色查看范围，但原文未说明外链身份校验、撤权和失效机制。[传统知识库后台设置原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:55>) [传统知识库后台设置原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:61>) [传统知识库后台设置原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:89>) [传统知识库后台设置原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:91>)

文字类型知识还可使用CRM对象标准导入能力批量导入；若需检查这一路径的知识文章对象同步字段和发布核验，可查看[[纷享销客AI知识文章对象规则配置与发布状态核验方法]]。两者都以2026-09-20帮助页所述的1.0定制化后台为边界，不替代标准知识库2.0前台维护。[传统知识库后台设置原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:43>)

![传统知识库分类可见范围设置示例](../assets/fxiaoke-help/ee88-d8f8-68e8-4cc8/image-05.png)

图05显示旧后台知识分类的编辑面板与可见范围设置，用于说明该帮助页所述的1.0历史权限入口；截图里的分类和范围值不代表当前租户设置。

旧后台还提供业务对象知识推荐：可用标签匹配，或按知识记录字段与业务对象字段配置精确条件；帮助页举例将客户的一级行业与知识分类条件匹配。它没有说明推荐排序或无匹配时的处理，示例条件也不是实际租户规则。[传统知识库后台设置原文，第 143 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:143>) [传统知识库后台设置原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:157>) [传统知识库后台设置原文，第 181 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:181>)

![知识推荐精准匹配条件示例](../assets/fxiaoke-help/ee88-d8f8-68e8-4cc8/image-22.png)

图22实际显示知识推荐条件编辑弹窗，示例条件为“知识分类 属于 客户.1级行业”；这张图只说明旧后台配置界面，不构成2.0权限或推荐规则的现状证据。

### 全局体验设置与前台资源权限分工（2026-09-20帮助页）

该帮助页把预览水印、最新最热推荐、附件操作记录和高级编辑体验列为后台基本设置；知识空间、文件夹、知识、入库及权限管理仍在前台完成。知识分类权限被标为1.0历史配置，不再作为2.0权限判断依据。首页知识卡片可在Web或移动应用视图配置；推荐组件需要选择知识分类。该帮助页要求管理员账号配置后用普通成员账号核验；推荐内容还需已发布、未过期且对目标成员可见。水印不替代权限/下载限制，附件操作记录不改变附件权限。这些是2026-09-20帮助页的产品描述，不代表租户启用状态、实际选项值、推荐算法、日志留存或设置生效时延。配置步骤及核验方法见[[纷享销客AI知识库全局设置与首页组件配置核验方法]]。[配置系统设置原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:11>) [配置系统设置原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:25>) [配置系统设置原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:26>) [配置系统设置原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:27>) [配置系统设置原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:29>) [配置系统设置原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:40>) [配置系统设置原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:44>) [配置系统设置原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:45>) [配置系统设置原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:46>)

### 2. 1.0历史目录同步与AI知识条目对象（2026-09-20帮助页）

另一篇同日帮助页继续说明1.0历史后台的分类和聚合对象：根分类按入库来源组织，子分类可依来源原目录层级同步；公司网盘目录变更也会反映到知识分类。培训助手按课程分类层级同步，工作圈按话题生成目录，CRM按对象名称生成目录。这些描述补充了知识来源的目录组织方式，不代表标准2.0的后台操作步骤。[管理AI知识条目原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:24>) [管理AI知识条目原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:26>) [管理AI知识条目原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:30>) [管理AI知识条目原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:36>) [管理AI知识条目原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:38>)

帮助页称1.0后台的ServiceKnowledgeObj聚合不同来源内容，记录由入库规则同步并跟随源知识增删改；对象记录不能直接编辑，内容变更应回到来源知识。该页还称“已发布”条目才能供员工查询和预览，并列出源分类、标题、摘要/大纲、图文、附件、发布状态、作者和集成来源标识等字段。[管理AI知识条目原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:51>) [管理AI知识条目原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:55>) [管理AI知识条目原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:57>) [管理AI知识条目原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:59>) [管理AI知识条目原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:63>) [管理AI知识条目原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:73>)

这些对象与字段说明仅适用于帮助页所述1.0定制后台。既有[[纷享销客AI知识文章对象规则配置与发布状态核验方法]]处理“知识文章”这一来源的配置核验和测试路径；本篇帮助页描述的是跨来源聚合对象，两者不应合并为单一来源规则。页面没有解释同步失败/重试、目录更新延迟、字段冲突或发布后索引刷新时间。来源字段名`ntegration_source`按原文拼写保留，不能据此确定实际字段名称。[管理AI知识条目原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:42>) [管理AI知识条目原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:47>)

![公司网盘目录选择与同步范围示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-3e6a-管理AI知识条目/image-01.png)

图01显示从公司网盘目录树选择“知识库文件夹”内目录，红框标注将同步到知识库的范围；这是帮助页示例，不是完成同步的租户回执。

![知识分类树与条目列表示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-3e6a-管理AI知识条目/image-02.png)

图02左侧展示不同来源分类及网盘子目录，右侧展示所选目录下的知识条目列表；它说明目录与条目列表的对应画面，不证明当前租户目录结构。

![知识分类下的条目列表示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-3e6a-管理AI知识条目/image-03.png)

图03显示当前“产品帮助手册”分类中的知识标题、摘要、作者/部门、发布时间和附件等字段；红字将列表描述为当前分类下的知识。这些值和计数均为演示内容。

![AI知识条目详情与来源示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-3e6a-管理AI知识条目/image-04.png)

图04显示一条工单受理知识的摘要、大纲、附件、互动区及网盘来源信息，用于识别旧对象详情页的字段区域。作者、部门、日期、阅读数和附件名都是画面示例，不是租户记录。

### 知识库1.0历史重复知识校验与检索排除（2026-09-20帮助页）

另一篇同日帮助页将重复知识校验明确限定为企业已有的1.0定制后台配置，并说明标准知识库2.0不建议使用这些后台步骤。重复校验对象用于保存触发相似知识的记录；若入口未显示，原文要求核对知识库应用的Web菜单配置，以及该对象的基础功能权限和数据权限。[校验重复知识原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:7>) [校验重复知识原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:12>) [校验重复知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:25>) [校验重复知识原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:29>)

帮助页称1.0后台录入相同或相似知识时，系统可能生成待处理校验记录；页面给出的支持范围仅包括“知识文章”和“网盘”同步到AI知识条目的知识。管理员在“知识库 > 管理 > 重复知识校验”中选择记录，标记为重复或无需处理；帮助页称被标记为重复的条目不会被AI检索到。该页一处概述为系统自动识别并拦截召回，具体流程又要求管理员显式选择处理结果，因此不能扩写成所有相似知识都会自动屏蔽，也不能推断判重阈值或算法。[校验重复知识原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:37>) [校验重复知识原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:39>) [校验重复知识原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:41>) [校验重复知识原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:43>) [校验重复知识原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:47>)

![知识库重复知识校验列表](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-01.png)

图01显示待处理重复知识列表的知识1/知识2、来源、重复率、校验时间以及“无需处理/标记重复”操作，用来定位管理员处理入口；行值与比例只是示例。

![知识库应用管理后台模板设置](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-02.png)

图02显示知识库应用Web视图中的菜单模板和已选范围，可见预置的“重复知识校验”对象；模板名称、适用范围、启用状态与创建时间不是租户配置证据。

![知识库应用菜单项配置](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-03.png)

图03放大显示“所有菜单项”和“已选菜单项”，用于定位将重复知识校验加入应用菜单的控件；截图中的已选状态不证明当前企业已配置。

![待处理重复知识的重复率列](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-04.png)

图04突出“待处理重复知识”视图及重复率列，示例出现80%与100%；帮助页没有给出阈值，不能把截图数值当判定规则。

![标记重复知识弹窗](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-05.png)

图05显示管理员在弹窗中查看知识、来源、作者并确认重复标记的状态；示例中的已标记结果不代表当前租户处理记录。

原文还说明，未生成校验记录时应先检查是否启用了相应1.0定制能力；它没有提供相似度阈值、自动判重算法、生成时延、撤销或误判恢复步骤。具体管理员核对路径见[[纷享销客AI知识库1.0重复知识校验记录核查方法]]。本帮助页和既有的知识文章入库note分别说明“重复记录如何处置”和“单一知识文章来源如何同步核验”，职责不同，不合并成同一操作流。[校验重复知识原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:54>) [校验重复知识原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:58>)

### 2. 知识空间组织内容，前台资源权限决定成员可见范围

该页列举网盘或本地文件、CRM对象知识、培训助手课程、工作圈分享等来源，概述集成插件、文档向量化、课程音视频识别、知识摘要/大纲生成及LLM+RAG处理。它没有展开单个来源的字段映射、同步时序或失败处理，这些需由各自的入库材料支持。[AI知识库后台能力概述原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:41>) [AI知识库后台能力概述原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:46>)

帮助页还称知识分类和内容可重复选择，每个知识空间彼此独立；旧称“子知识库”自动升级为知识空间。标准2.0下员工的实际可见范围由前台知识空间与文件夹资源权限决定，因此1.0后台知识空间权限不能替代2.0的前台权限判定。[AI知识库后台能力概述原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:64>) [AI知识库后台能力概述原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:66>) [AI知识库后台能力概述原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:70>) [AI知识库后台能力概述原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:72>)

### 外部知识OpenAPI接入（2026-09-20帮助页）

该帮助页将OpenAPI列为四类默认知识来源之外的接入路径，并要求使用知识库2.0当前界面；接入前需有知识入库管理权限、按当前OpenAPI文档鉴权，并准备外部知识对象、稳定唯一标识和知识字段。帮助页强调外部知识可见范围不得超过来源系统授权，导入成功也不等于已正式可用，仍受发布状态、有效期及权限约束。[通过OpenAPI接入外部知识原文，第 13 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:13>) [通过OpenAPI接入外部知识原文，第 20 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:20>) [通过OpenAPI接入外部知识原文，第 21 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:21>) [通过OpenAPI接入外部知识原文，第 22 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:22>) [通过OpenAPI接入外部知识原文，第 37 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:37>) [通过OpenAPI接入外部知识原文，第 39 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:39>)

这是帮助页日期限定的接入与权限说明，不提供API端点、请求字段、鉴权参数、幂等或重试语义；具体调用与传输规则仍须按当前OpenAPI文档核对。可操作的准备、试运行和验收步骤见[[纷享销客AI知识库OpenAPI外部知识接入与验收方法]]。

### 2.1 1.0定制空间的独立性与2.0成员可见边界（2026-09-20帮助页）

另一篇同日帮助页把后台企业知识空间标为1.0历史配置：管理员可按不同用户类型建立知识空间；知识分类和内容可重复选入，每个空间彼此独立。后台表单虽展示企业内/外可见选项，但页面明确这类后台可见权限在知识库2.0不再生效；员工在2.0前台实际能看的范围仍由知识空间和文件夹资源权限决定。[管理企业知识空间原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:29>) [管理企业知识空间原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:30>) [管理企业知识空间原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:42>) [管理企业知识空间原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:65>)

![1.0历史企业知识空间设置项示例](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-c5e5-管理企业知识空间/image-03.png)

图03显示知识空间基础信息和企业内/外可见字段；该字段用于识别1.0历史配置界面，不能作为2.0权限配置依据，画面值也不是租户状态。

在1.0历史配置里，知识空间可勾选知识分类；帮助页称，知识源对应目录新增内容后会自动同步到具备该分类的空间，并可预览。它没有说明同步延迟、失败回执或去重行为；这段是旧版定制帮助页口径，不应泛化为标准2.0同步保证。[管理企业知识空间原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:47>) [管理企业知识空间原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:48>)

![1.0历史空间选择知识分类示例](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-c5e5-管理企业知识空间/image-05.png)

图05可见可选分类与已选分类两列及移入操作，帮助定位旧版空间内容范围设置；所勾选分类是示例，不证明租户的空间构成或同步完成。

![面向不同用户配置知识空间的帮助页示意](../assets/fxiaoke-help/ee88-d8f8-68e8-176e/image-05.png)

图中上方把终端用户、渠道伙伴、客服人员、销售人员和全体员工分别连到客户门户、渠道门户、客服工作台、销售售前助手和知识库智能助手；中间示例知识空间包括自助门户、伙伴、客服、销售和产品知识空间，下方示例知识分类包括MA营销管理、SFA销售管理、ITR服务管理、PRM渠道管理和PaaS平台。它说明帮助页如何示意“角色/访问路径—知识空间—知识分类”的组织关系；这些名称和箭头是示意，不代表当前租户的空间配置或权限生效结果。[AI知识库后台能力概述原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:68>)

### 知识库自动初始化、应用入口与成员资源权限（2026-09-20帮助页）

该帮助页称知识库作为独立应用，在客户完成购买后自动初始化，系统管理员默认成为应用管理员，App和Web入口默认面向系统管理员。操作前提包括企业管理员或超级管理员账号、知识库2.0当前界面以及已购买并自动初始化。上述均是页面标注日期为2026-09-20的产品说明，不代表当前租户已购买或完成初始化。[初始化知识库原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:11>) [初始化知识库原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:17>) [初始化知识库原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:18>) [初始化知识库原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:19>)

初始化后的检查分为应用入口和知识资源两层：管理员在系统设置应用列表确认知识库启用，并检查Web/移动端应用视图中的菜单入口与权限；进入应用后再查看首页、新建、问AI、搜索、任务中心及企业/个人空间入口。帮助页另建议按需核对Agent开发平台、AI算粒和知识库Agent预设，但没有给出额度或开通标准。[初始化知识库原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:23>) [初始化知识库原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:25>) [初始化知识库原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:27>) [初始化知识库原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:31>)

Web和移动端菜单可在系统设置的应用视图中配置；帮助页同时要求在前台配置需要使用知识库的成员、空间和文件夹资源权限。账号能够进入知识库不代表可看全部知识，企业空间、文件夹、搜索结果和AI可用范围仍按资源权限控制。后台只保留知识库管理员角色的描述与此前台入口/内容权限分层一致。[初始化知识库原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:29>) [初始化知识库原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:35>) [初始化知识库原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:39>)

![系统设置应用列表中的知识库状态](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb-8c7b-初始化知识库/image-01.png)

图01显示系统设置应用列表中的知识库行、“已启用”状态字段和编辑操作，说明管理员检查应用启用位置；状态字样是帮助页示例。

![知识库应用视图与App和Web入口](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb-8c7b-初始化知识库/image-02.png)

图02展示知识库基础信息及App/Web应用入口块，并分别显示用途、可见范围和修改控件；可见范围值是示例，不能作为租户配置回执。

![知识库前台首页功能和空间导航](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb-8c7b-初始化知识库/image-03.png)

图03可见前台左侧的新建、导入、知识问答、知识发现、知识任务及企业/个人知识空间，输入区域提供关键词搜索、知识问答和Agent入口；公司、空间和记录均为演示数据。

![知识空间文件夹权限设置入口](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb-8c7b-初始化知识库/image-04.png)

图04展示默认知识空间、文件夹目录和知识列表，文件夹菜单的“权限设置”被框出，用于定位资源权限入口，不证明示例权限已生效。

### 文件夹权限创建与父级变更边界（2026-09-20帮助页）

该帮助页说明，空间承载知识和文件夹，文件夹按业务维度归类，知识必须落在文件夹层级。新建文件夹时复制父级当前权限作为初始值，之后可以单独调整；父级权限后续变化不会自动修改已有子文件夹。因此，不能把创建时的权限复制解释成持续级联继承，也不能仅检查父级就假设现有子文件夹权限已同步。[空间与目录概述原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:18>) [空间与目录概述原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:19>) [空间与目录概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:23>) [空间与目录概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:24>) [空间与目录概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:25>)

![知识空间与文件夹树及知识列表示例](../assets/fxiaoke-help/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/image-01.png)

图01左侧显示知识空间/文件夹层级，右侧显示知识列表及标题、状态、有效期、摘要和操作列；它帮助识别内容归类层级，没有展示权限面板或租户授权结果。名称、状态和记录均为帮助页示例。


### 知识库2.0资源权限档位、可见性与文件夹独立授权（2026-09-20帮助页）

该帮助页把资源权限限定在知识空间和文件夹，知识条目按所在文件夹当前权限生效，并称知识库2.0以此前台资源权限为有效口径，旧后台AI知识条目及企业知识空间权限不再生效。账号需对目标空间或文件夹有可管理权限，进入目标资源后按授权对象设置档位和企业外范围。[设置资源权限原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:11>) [设置资源权限原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:13>) [设置资源权限原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:19>) [设置资源权限原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:21>)

权限档位按查看正文、下载附件、新建/编辑知识、管理资源与权限四项能力区分：可管理四项均可；可编辑不能管理资源/权限；可下载允许查看和下载；可查看只能看正文；无权限均不可。该矩阵是帮助页列出的权限结果，不说明权限缓存、生效时延或实现方式。[设置资源权限原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:38>) [设置资源权限原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:40>) [设置资源权限原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:41>) [设置资源权限原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:42>) [设置资源权限原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:43>) [设置资源权限原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:44>)

文件夹取权限时要区分“创建时复制”与“持续继承”：新建一级文件夹复制空间当前权限，新建子文件夹复制父文件夹当前权限；创建后形成独立权限记录，父级后续扩大、缩小或撤权不自动调整已有子文件夹。可编辑用户能建文件夹但不能改资源权限，可管理用户才可调整。[设置资源权限原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:48>) [设置资源权限原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:49>) [设置资源权限原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:50>) [设置资源权限原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:51>) [设置资源权限原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:53>)

![知识库资源权限设置弹窗示例](../assets/fxiaoke-help/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/image-01.png)

图01显示企业内部授权对象与档位下拉项、企业外范围设置区域及保存/取消控件，可用来辨认设置入口和不同范围配置位置；画面中组织、人员、档位与勾选状态都是帮助页示例，不是租户授权回执。

权限可见性不是只看左侧导航：无权空间或父文件夹可不显示，但对子文件夹有权时，内容仍可能由搜索、直链或AI入口访问；搜索只返回可查看知识，问答不纳入无权限候选，Agent读取CRM数据还需同时校验知识、CRM对象和记录权限。内部分享接收者仍按自身权限打开链接，附件预览/下载按权限档位决定。[设置资源权限原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:60>) [设置资源权限原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:61>) [设置资源权限原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:62>) [设置资源权限原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:63>) [设置资源权限原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:65>) [设置资源权限原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:66>)

企业外开放通常只提供查看能力；若面向所有人、下游用户、互联角色或渠道，还需配置相应外部知识库或渠道入口。该帮助页未给外部组织权限的完整配置过程，也未说明上述入口的实际生效状态。[设置资源权限原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:70>)

### 文件夹维护与分类范围的分工（2026-09-20帮助页）

该帮助页把文件夹与知识分类列为两种组织对象：文件夹决定知识实际存储位置并承载资源权限，分类支持跨空间或跨目录的业务归类且有自己的可见范围。可编辑用户可以创建文件夹；可管理用户还可以在创建时调整默认权限、重命名或删除。一级文件夹创建时复制知识空间当时的权限，子文件夹复制父文件夹当时的权限；创建成功后权限独立记录，父级后续变化不自动更新已有子文件夹。[管理文件夹与知识分类原文，第 11 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:11>) [管理文件夹与知识分类原文，第 17 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:17>) [管理文件夹与知识分类原文，第 30 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:30>) [管理文件夹与知识分类原文，第 34 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:34>)

原文还说明，删除前应确认文件夹内知识和子文件夹的处理结果，文件夹最多10层；分类可维护多层级体系、配置分类可见范围，并在创建或编辑知识时选择。它没有说明删除处置选项、权限变化生效延迟或分类删除规则，不据此补全这些行为。[管理文件夹与知识分类原文，第 40 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:40>) [管理文件夹与知识分类原文，第 41 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:41>) [管理文件夹与知识分类原文，第 46 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:46>) [管理文件夹与知识分类原文，第 47 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:47>) [管理文件夹与知识分类原文，第 48 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:48>)

![知识库文件列表的新建文件夹入口](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/8cf4-管理文件夹与知识分类/image-01.png)

图01圈出文件列表“新建”菜单里的“新建文件夹”，用于定位操作入口；空间名称和列表为空均是帮助页示例。

![新建文件夹的名称和路径字段](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/8cf4-管理文件夹与知识分类/image-02.png)

图02显示新建文件夹表单中的名称、文件路径及确定/取消控件；字段示例值不是实际创建回执。

![文件夹权限档位说明卡片](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/8cf4-管理文件夹与知识分类/image-03.png)

图03展示企业内可管理、可编辑、可下载、仅查看与企业外不可见的说明卡片，帮助识别帮助页中的权限术语；组织和档位分配不代表当前租户授权。

![文件夹上下文菜单](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/8cf4-管理文件夹与知识分类/image-04.png)

图04展示新建子文件夹、编辑、快捷方式、权限和删除菜单项；未展示删除确认或保存后的权限变化结果。

### 默认知识空间的系统来源与可见边界（2026-09-20帮助页）

帮助页将默认知识空间描述为系统预置的特殊空间，用于承载网盘、培训助手、分享、知识文章对象和CRM对象等系统来源数据；它不作为普通自建空间使用。实际来源文件夹以当前企业页面为准，且展示同时受产品版本、企业配置和当前用户权限影响。管理前要确认知识库2.0当前界面、默认空间及当前版本来源文件夹已初始化，并对目标来源文件夹具有可编辑及以上权限。[管理默认知识空间原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:11>) [管理默认知识空间原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:18>) [管理默认知识空间原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:19>) [管理默认知识空间原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:37>) [管理默认知识空间原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:39>)

默认空间不能改名或隐藏，但可调整左侧导航排序；具备相应权限时，可从“导入”或来源文件夹“入库设置”管理来源数据。图示用于辨认排序、系统来源目录和来源管理入口，不代表租户已初始化、授权或同步成功。[管理默认知识空间原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:35>) [管理默认知识空间原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:39>)

![默认知识空间导航及排序入口示例](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/a30e-管理默认知识空间/image-01.png)

图01显示左侧默认知识空间入口和置顶排序控件，说明默认空间可调整导航顺序；名称和当前状态是示例。

![默认知识空间系统来源文件夹与入库状态示例](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/a30e-管理默认知识空间/image-02.png)

图02显示默认知识空间中的来源文件夹列表、知识条目和状态，用于辨认实际核验区域；目录及状态值不能证明当前企业启用或入库结果。

![来源文件夹管理菜单示例](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/a30e-管理默认知识空间/image-03.png)

图03显示培训助手来源文件夹的管理菜单和条目区域，可见同步设置、添加快捷方式与权限入口；这些菜单状态仅为帮助页示例。

核验默认空间中实际显示的文件夹及其入库状态，应重新打开当前账号页面逐项确认。看不到目标入口时检查产品条件和账号权限；结果未更新时刷新并查看任务状态或知识状态。帮助页未给出初始化失败、同步延迟或恢复处理机制，不能由截图推断租户状态。[管理默认知识空间原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:44>) [管理默认知识空间原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:45>) [管理默认知识空间原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:51>) [管理默认知识空间原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:52>)

### 企业、个人与系统默认空间的创建边界（2026-09-20帮助页）

本帮助页把知识空间分为企业、个人与系统默认三类。企业空间用于团队正式知识，只有超级管理员可以创建；个人空间用于个人积累、收藏和私有知识，也可作为问AI的知识范围，但需先启用，个人空间共享边界以当前线上能力为准。默认空间由系统预置，承载网盘、CRM、分享笔记和课程，用户不能新建、改名或隐藏。这些是页面标注日期为2026-09-20的产品说明，不表示任何租户当前空间或权限状态。[创建知识空间原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:11>) [创建知识空间原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:17>) [创建知识空间原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:18>) [创建知识空间原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:24>) [创建知识空间原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:25>) [创建知识空间原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:27>) [创建知识空间原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:28>) [创建知识空间原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:53>) [创建知识空间原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:54>)

企业空间从知识库侧栏企业空间分组的加号进入。创建表单包括名称、图标、描述、企业内权限和企业外可见性；名称长度为1至50个字符，同一范围不可重名，不能只含空格或使用保留路径字符，描述最多200个字符。若未配置其他企业内对象，页面称仅创建人和超级管理员可见。创建人会自动获得不可移除的可管理权限。个人空间从其分组旁的新建入口进入，名称、描述和图标字段同企业空间。前台空间可见边界仍需结合成员资源权限与具体空间配置判断，不能把创建表单中示例权限理解为全局默认规则。[创建知识空间原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:32>) [创建知识空间原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:34>) [创建知识空间原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:35>) [创建知识空间原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:36>) [创建知识空间原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:37>) [创建知识空间原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:43>) [创建知识空间原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:47>) [创建知识空间原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:49>)

![知识库侧栏中的企业空间新建入口](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/c366-创建知识空间/image-01.png)

图01显示企业空间分组右侧的加号入口；企业名称、消息数量和其他空间条目均为帮助页画面示例。

![新建企业知识空间表单示例](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/c366-创建知识空间/image-02.png)

图02显示新建表单中的空间名称、图标、描述、企业内部权限组和提交控件；表单中的“售后知识”和全公司范围是演示值，不是租户状态。

![企业与个人空间列表示例](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/c366-创建知识空间/image-03.png)

图03显示创建后空间在企业空间分组中的列表示例，并用红框标出“售后知识”；它只说明条目出现位置，不证明实际空间已经创建。

![个人空间分组新建入口](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/c366-创建知识空间/image-04.png)

图04显示个人空间分组旁的新建加号，用于定位个人空间入口；下方列表状态为截图示例。

![空间更多操作菜单示例](../assets/fxiaoke-help/ee88-d8f8-dfb9-08eb/c366-创建知识空间/image-05.png)

图05显示更多菜单中的置顶、编辑、权限设置和删除；菜单项的实际可用性仍由空间类型和当前权限决定。

创建后应重新打开页面，确认空间出现在对应分组并可继续创建文件夹。帮助页称更多操作受类型和权限影响，删除企业空间前要二次确认，删除后不可恢复；入口不可见时先核查产品条件和账号权限，结果未更新时刷新并检查任务或知识状态。页面未说明个人空间删除的恢复规则、权限生效时延或创建失败码。[创建知识空间原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:58>) [创建知识空间原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:60>) [创建知识空间原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:61>) [创建知识空间原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:65>) [创建知识空间原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:66>) [创建知识空间原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:72>) [创建知识空间原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:73>)

### 4. 知识库1.0历史后台的多来源入库路径（2026-09-20帮助页）

同日另一篇帮助页以“1.0历史配置”描述五类后台路径：CRM知识文章对象、公司网盘文件、CRM自定义对象、工作圈分享和培训助手课程。各来源分别依赖文章发布状态、网盘目录与权限、CRM对象权限及字段、分享话题映射、课程频道与课程字段；在各自规则运行且来源符合触发条件时，帮助页描述会同步生成AI知识条目。它们是来源各异的历史配置实例，不能当作知识库2.0前台的统一入库操作，也没有材料说明来源间互斥或迁移安排。[新建与维护知识文章原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:12>) [新建与维护知识文章原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:23>) [新建与维护知识文章原文，第 83 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:83>) [新建与维护知识文章原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:120>) [新建与维护知识文章原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:150>) [新建与维护知识文章原文，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:196>)

![知识文章同步规则与字段映射示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-dba5-新建与维护知识文章/image-01.png)

图01显示知识文章入库规则运行状态、发布状态条件和知识字段映射；用于说明“来源规则—AI知识条目字段”的配置关系。开关和映射是帮助页示例，不是当前租户规则。[新建与维护知识文章原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:33>) [新建与维护知识文章原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:57>)

![网盘知识库文件夹与目标AI知识字段映射示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-dba5-新建与维护知识文章/image-10.png)

图10显示网盘来源规则及文件目录、标题、摘要、大纲、附件、发布状态的映射字段；帮助页以此说明网盘文件路径，不代表现有目录或租户同步状态。[新建与维护知识文章原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:85>) [新建与维护知识文章原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:100>)

![工作圈话题及字段映射示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-dba5-新建与维护知识文章/image-21.png)

图21显示工作圈同步话题与分享内容映射到AI知识条目的配置界面，用来解释话题触发及图文内容映射；画面值是示例。[新建与维护知识文章原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:158>) [新建与维护知识文章原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:160>)

![培训助手课程字段映射示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-dba5-新建与维护知识文章/image-29.png)

图29显示课程分类、课程名称、简介、资源与讲师等字段映射，并可见AI增强选项；用于说明课程来源路径的字段结构，截图开关和值不代表租户设置。[新建与维护知识文章原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:204>) [新建与维护知识文章原文，第 206 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:206>)

这篇帮助页另重复说明：知识库1.0后台配置的条目分类和知识空间权限不适用于2.0，2.0应在前台知识空间或文件夹设置资源权限。按来源识别历史操作路径的核验步骤见[[纷享销客AI知识库多来源入库路径识别与结果核验方法]]；知识文章、网盘、CRM对象、工作圈分享及课程的具体操作分别由相应核验页承担。[新建与维护知识文章原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:69>) [新建与维护知识文章原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/dba5-新建与维护知识文章/article.md:108>)

### 3. Agent知识范围与用户资源权限共同约束可用内容

Agent可以绑定知识范围，但帮助页明确用户实际可用知识仍以其前台知识空间和文件夹资源权限为准，不读取后台AI知识分类或企业知识空间权限。可据此区分“Agent配置了什么知识范围”和“当前提问用户有权访问什么资源”，前者不能视为对后者的授权。[AI知识库后台能力概述原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:84>)

同日《管理企业知识空间》帮助页补充了Agent侧的配置入口：进入Agents后台，编辑目标Agent，在“知识库管理”中添加企业知识空间；员工最终可用内容仍由前台空间和文件夹资源权限约束。该帮助页还描述个人助理可选择企业或个人知识空间，但没有说明个人空间权限如何判定，不能把两类空间授权规则视作相同。[管理企业知识空间原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:73>) [管理企业知识空间原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:75>) [管理企业知识空间原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:90>)

![Agent编辑界面绑定企业知识空间示例](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-c5e5-管理企业知识空间/image-12.png)

图12显示Agent知识管理区域已选空间卡片及删除操作，帮助定位绑定范围的配置入口；当前选项和空间名称是示例，不能证明租户Agent已绑定。

### 首页AI搜索与Agent查询操作的范围关系（2026-09-20帮助页）

本帮助页把两个入口分开说明。知识库首页咨询时，用户可用内容按前台知识空间和文件夹资源权限过滤；知识库助手Agent的“知识查询”操作则可单独绑定知识空间，但帮助页明确首页搜索不受这项操作范围限制。因此，Agent绑定范围与首页搜索不是同一个限制项；二者都不能取代用户自身的前台资源授权。[配置Agent知识管理与AI问答原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:33>) [配置Agent知识管理与AI问答原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:59>) [配置Agent知识管理与AI问答原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:67>)

![知识库首页AI搜索入口示例](../assets/fxiaoke-help/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/image-02.png)

图02显示知识库首页中的搜索/咨询入口，用来辨认首页查询路径；图中内容是帮助页演示，不表示租户实际搜索或授权状态。

AI助理路径是在Agent开发平台的AI助理中选择“知识库助手”，再到该Agent的“场景 > 知识查询”操作中设置知识空间范围。[配置Agent知识管理与AI问答原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:47>) [配置Agent知识管理与AI问答原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:59>)

![知识库检索操作中的范围设置示例](../assets/fxiaoke-help/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/image-09.png)

图09可见知识库检索操作的范围选择控件，说明范围配置所在层级；展示的选项值不证明当前Agent绑定情况。

企业级Agent通过“场景 > 知识库查询 > 知识库检索”给操作添加企业知识空间；个人助理则在创建时从“添加知识”选择企业或个人知识空间。页面没有说明个人知识空间的授权、共享或继承规则，应将该路径作为独立待核项。[配置Agent知识管理与AI问答原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:85>) [配置Agent知识管理与AI问答原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:109>)

![个人助理知识空间选择示例](../assets/fxiaoke-help/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/image-18.png)

图18显示个人助理知识配置中的空间选择/预览区域，供识别该配置步骤；画面中的选择项不构成授权规则或实际权限回执。

![个人或企业知识空间选择项示例](../assets/fxiaoke-help/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/image-19.png)

图19呈现企业知识空间和个人知识空间选项；帮助页没有进一步定义两种空间的权限关系。

### 4. 帮助页描述的标准问答与AI生成分支

页面描述先以关键词精确匹配和语义模糊匹配查找标准问答对；达到未披露的相似度阈值时直接输出标准答案，匹配失败则进一步解析语义并从AI知识条目生成回答。另一篇同日帮助页进一步说明，标准问答对由标准问题、相似问题和答案组成；手动维护与AI生成是两条状态不同的准备路径：手动数据默认“已发布”，AI生成数据默认“未发布”，后者需流入工单校对并发布。它们只补充帮助页描述的知识准备机制，不构成匹配算法或当前运行证明。[AI知识库后台能力概述原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:58>) [AI知识库后台能力概述原文，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:86>) [维护标准问答对原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:27>) [维护标准问答对原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:43>) [维护标准问答对原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:62>) [维护标准问答对原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:63>)

本篇具体维护步骤只适用于企业已有的1.0定制化标准问答对后台；帮助页同时要求标准知识库2.0在前台维护问答对。该边界与本页概念层的2.0前后台职责一致，不能把1.0后台菜单、对象权限或AI生成状态套成标准2.0操作。[维护标准问答对原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:7>) [维护标准问答对原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:12>) [维护标准问答对原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:16>)

在1.0帮助页描述的Agent路径中，知识空间按标准问答分类配置范围，空间下相应目录新增的问答会自动同步并可预览；Agent还需绑定包含该问答分类的知识空间。最终用户可用范围仍受前台知识空间和文件夹资源权限约束。帮助页没有给出同步延迟或成功回执，因此“自动同步”是页面能力描述，不能当作已完成状态。[维护标准问答对原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:75>) [维护标准问答对原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:78>) [维护标准问答对原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:79>) [维护标准问答对原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:89>)

#### 1.0帮助页展示的问答数据准备与空间接入（2026-09-20）

帮助页将标准问答对定义为1.0定制化后台既有对象，手动记录包含标准问题、相似问题和答案；手动维护默认发布，只有已发布数据可检索。AI生成则从AI知识条目选择知识，可调整提示词模板和目标分类，结果默认未发布，需流入工单校对并发布。这些路径补充了问答知识的维护阶段，不改变2.0前台维护职责。[维护标准问答对原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:27>) [维护标准问答对原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:43>) [维护标准问答对原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:48>) [维护标准问答对原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:50>) [维护标准问答对原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:52>) [维护标准问答对原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:58>) [维护标准问答对原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:62>) [维护标准问答对原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:63>)

![标准问答对编辑字段示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-702e-维护标准问答对/image-03.png)

图03可见分类、标准问题、相似问题、答案、发布状态与生成方式控件；它帮助识别问答对象字段，画面中已发布和手动生成的当前值只是截图示例。

![AI生成问答规则与发布提示示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-702e-维护标准问答对/image-05.png)

图05显示正文/附件学习字段、提示词模板、目标分类和“未发布”提示；用于说明帮助页中AI生成后仍需校对发布的流程，不证明租户设置或生成结果。

![知识空间问答分类选择示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-702e-维护标准问答对/image-08.png)

图08显示全部与已选分类的双栏选择窗口，用于说明知识空间通过分类决定包含范围；勾选项不是当前空间配置或同步回执。

![Agent选择知识空间示例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-702e-维护标准问答对/image-09.png)

图09显示Agent知识库管理中的知识空间卡片选择入口；卡片名称和推荐用途均为帮助页示例，不能据此认定当前Agent已绑定。

![知识库助手标准问答案例](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-702e-维护标准问答对/image-10.png)

图10并列标准问答对列表与助手回答，用来示意问答可能进入回答流程；不是当前租户的命中日志或效果证明。


### 知识库2.0空间、内容类型与权限角色总览（2026-09-20帮助页）

同日概述页把企业空间区分为承载网盘、CRM、分享笔记和培训助手课程等来源的默认知识空间，以及按部门、领域或主题组织团队正式知识的自建空间；另列个人空间用于个人知识、收藏与私有资料，并可作为问AI范围。该页按在线文档、问答对、网页知识列举内容形态，并把查看、下载、编辑、管理拆为不同能力；下载建立在查看基础上。知识库管理员负责必要系统及历史定制配置，日常知识维护与资源权限依前台空间/文件夹权限处理。以上是帮助页日期口径，不代表租户当前版本、角色授权或空间配置；个人空间授权细节未说明。[知识库2.0概述原文，第 390 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:390>) [知识库2.0概述原文，第 394 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:394>) [知识库2.0概述原文，第 409 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:409>) [知识库2.0概述原文，第 413 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:413>) [知识库2.0概述原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:417>) [知识库2.0概述原文，第 432 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:432>) [知识库2.0概述原文，第 436 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:436>) [知识库2.0概述原文，第 448 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:448>) [知识库2.0概述原文，第 454 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:454>)

### 知识创建与系统数据导入的2.0入口分工（2026-09-20帮助页）

该帮助页标注为知识库2.0，将创建在线文档、问答对、网页知识及上传本地文件，与把网盘、CRM、分享笔记和培训助手等系统数据导入分为“新建”和“导入”两类入口；系统数据路径由具备相应权限的管理员配置入库范围、字段映射、同步和重新入库规则。这里仅记录产品帮助页对入口和职责的概述，不扩写各来源的字段、同步及失败机制；系统来源操作按[[纷享销客AI知识库前台系统数据导入与结果核验方法]]逐源核对。[创建知识概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:11>) [创建知识概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:13>) [创建知识概述原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:14>) [创建知识概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:16>)

### 传统知识库升级、存量迁移与检查（2026-09-20帮助页）

该帮助页把知识库2.0的前后台职责落到升级说明：日常知识管理及权限管理移至前台，后台保留管理员所需系统配置和历史定制配置；运营人员与录入员映射到前台权限逻辑，旧后台AI知识条目和企业知识空间权限不再生效。此处是该页标注日期的产品口径，不证明租户已升级或具体配置。[传统知识库升级说明原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:11>) [传统知识库升级说明原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:32>) [传统知识库升级说明原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:33>) [传统知识库升级说明原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:34>)

帮助页对存量处理区分迁移时状态和后续编辑行为：历史一级文件夹自动迁移为前台空间；外部来源映射到默认知识空间来源文件夹；存量权限在迁移时保持不变，再次编辑时按当前资源的独立权限模型保存；已有数据源同步开关状态保持不变。原文没有给出逐项权限映射清单、同步失败处理或回滚流程，不应补成确定的升级实施步骤。[传统知识库升级说明原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:39>) [传统知识库升级说明原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:40>) [传统知识库升级说明原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:41>) [传统知识库升级说明原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:42>)

帮助页还建议升级后核对空间/来源文件夹完整性、抽查知识可见范围、验证已发布知识仍参与搜索和AI调用，并检查来源同步状态与日志。这些项目可作升级后的验证清单，但需要用目标租户的实际账号、页面和同步日志留证；不能把帮助页中的迁移说明或下图的示例界面视为执行回执。[传统知识库升级说明原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:46>) [传统知识库升级说明原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:47>) [传统知识库升级说明原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:48>) [传统知识库升级说明原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:49>)

![知识库2.0首页与知识问答入口示例](../assets/fxiaoke-help/ee88-d8f8-7617-983e-传统知识库升级说明/image-01.png)

图01可见首页知识库侧栏的新建、导入、知识问答、知识发现、知识任务入口及企业空间目录；主区域有关键词搜索/知识问答/Agent模式、空间选择、添加和发送控件。该图用于说明帮助页所述前台统一入口和问答区域，不证明图中企业、空间、数量或界面状态属于实际租户。

### 知识库2.0已发布知识的更新与有效期（2026-09-20帮助页）

此帮助页明确以知识库2.0当前界面为前提：目标知识先已发布且更新者有编辑权限。在线文档或问答对编辑后先形成未发布草稿，普通成员和AI在新版本发布前继续使用正式版本；发布成功后新版本替换旧版本，失败时旧版本继续服务且新修改仍是草稿。网页来源变化时，可从已发布或已下架网页知识详情触发重新解析任务，任务完成后检查结果，再按产品流程更新正式内容。只有在有效期内的已发布知识对普通成员和AI生效；过期按下架效果处理，重新上架后恢复为已发布并按权限参与使用。具体任务失败、重试/回滚、索引时延及重上架后的网页重新解析行为未说明。这条明确标注2.0的来源与上文未标版本的2026-09-20《知识生命周期概述》并列记录，不将后者外推为2.0规则。 [更新知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:11>) [更新知识原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:18>) [更新知识原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:19>) [更新知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:25>) [更新知识原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:26>) [更新知识原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:28>) [更新知识原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:34>) [更新知识原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:39>) [更新知识原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:40>) [更新知识原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:42>)

### 首次发布状态与知识条目审核边界（2026-09-20帮助页）

同日另一篇明确要求使用知识库2.0当前界面的《发布知识》帮助页补充首次发布路径：知识保存后点击发布，状态先进入“发布中”，进行解析、切片和AI入库处理；成功后成为按权限可见、可搜索和可供AI调用的正式知识，失败则停留在“发布失败”，并可查看原因、修正后继续编辑或重新发布。草稿、发布中、失败和已下架状态都不进入普通查看、搜索和AI。该页还说明当前版本不支持对知识条目启用内容审核，知识库1.0 CRM对象的既有定制审核可由管理员维护，标准2.0不使用运营人员或录入员后台角色处理审核。[发布知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:11>) [发布知识原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:18>) [发布知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:25>) [发布知识原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:26>) [发布知识原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:27>) [发布知识原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:31>) [发布知识原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:35>) [发布知识原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:36>) [发布知识原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:37>) [发布知识原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:41>)

审核口径需保留原文内部边界：开始前章节同时要求在企业启用审核时遵守当前流程，内容审核章节又说当前版本不支持知识条目审核，并将1.0 CRM对象定制流程单独列出；材料未说明前置条件中的审核对应何对象或流程，也未给出标准2.0的可配置审核路径。不能把这两句合并为标准2.0存在知识条目审核，也不能把旧后台运营/录入员角色作为2.0发布前置。[发布知识原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:19>) [发布知识原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:41>)

### 耗时知识任务的用户侧查看与状态（2026-09-20帮助页）

《任务中心》帮助页明确以知识库2.0当前界面为前提，并要求先已发起上传、AI文档转问答对、重新入库或网页解析任务。任务中心集中展示本地文件、文件夹批量上传、AI文档转问答对、重新入库、网页批量解析及网页自动入库；列表以当前账号发起的任务为主。该入口补充了前台知识使用/治理中的异步处理可见性，但不能推断其他账号或全组织任务都可见，也不证明当前租户使用2.0。[任务中心原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:13>) [任务中心原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:19>) [任务中心原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:20>)

帮助页给出等待中、进行中、已完成、失败、已取消五种状态；等待中或进行中任务可经用户确认后取消，未完成部分停止处理。失败时可查看任务说明或网页异常结果。原文没有说明重试、重新执行、取消后恢复或已完成部分保留规则，不应把这些操作补成产品能力。[任务中心原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:30>) [任务中心原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:32>) [任务中心原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:39>) [任务中心原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/83d9-任务中心/article.md:43>)

![知识库左侧导航和任务中心列表](../assets/fxiaoke-help/ee88-d8f8-dfb9-83d9-任务中心/image-01.png)

图01可见左侧知识库导航中的“知识任务”入口，右侧有两条任务列表示例，均显示已完成状态及创建时间。图中仅用于说明入口和列表行布局，不是当前租户记录。

![网页解析任务进度和取消控件](../assets/fxiaoke-help/ee88-d8f8-dfb9-83d9-任务中心/image-02.png)

图02可见网页解析示例的处理中状态、进度条及取消控件，说明帮助页展示进度并提供取消入口；截图不证明取消已成功或任务属于当前租户。

### 网页知识首次抓取与后续重解析的边界（2026-09-20帮助页）

新建网页知识帮助页也明确以知识库2.0当前界面为前提：目标文件夹需可编辑，来源网页需可访问，且不需要登录或受限抓取。提交单网页或网页集后创建异步解析任务；维护者在任务中心查看进度，任务完成后选择入库页面或查看自动入库结果，再检查内容并发布。网页原文不能在知识库中人工修改；来源失效、需登录或受限抓取时可能无法完成解析。此处记录的是首次抓取和发布路径；已发布或已下架网页知识因来源变化而重新解析的状态切换仍按前文《更新知识》日期限定分支理解。失败重试、自动入库的审核规则和索引时延未说明，不把截图中的处理状态当作租户结果。[新建网页知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:11>) [新建网页知识原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:17>) [新建网页知识原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:18>) [新建网页知识原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:19>) [新建网页知识原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:27>) [新建网页知识原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:29>) [新建网页知识原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:31>) [新建网页知识原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:33>) [新建网页知识原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:38>) [新建网页知识原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:39>) [新建网页知识原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:40>)

![单网页/网页集选择与抓取前提](../assets/fxiaoke-help/ee88-d8f8-dfb9-9e5a-new-web-knowledge/image-03.png)

图03显示单网页/网页集选项、网址输入和来源条件说明，帮助定位提交前检查项；画面不证明具体网页可以成功抓取。

![网页处理任务提交提示](../assets/fxiaoke-help/ee88-d8f8-dfb9-9e5a-new-web-knowledge/image-04.png)

图04显示任务提交提示及任务中心入口；截图中的示例数量/进度不属于租户处理回执。

该首次创建分支的步骤和逐项检查见[[纷享销客知识维护者创建与发布在线知识方法]]。

### 知识质量运营的权限前提与反馈闭环（2026-09-20帮助页）

《开展知识运营》帮助页要求使用知识库2.0当前界面，账号先具备目标空间或文件夹的可编辑/可管理权限，并已有审核任务、用户反馈、问答记录或指标可供检查。页面将前台知识创建、修订、发布和权限管理作为适用背景；这些帮助页说法不证明当前租户启用了相关功能或拥有实际运营数据。[开展知识运营原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:11>) [开展知识运营原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:17>) [开展知识运营原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:18>) [开展知识运营原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:19>)

该页建议从看板发现高频搜索、无结果或低评价问题，回看问答记录、引用和反馈，判断问题属于缺知识、过期、重复冲突、权限或召回质量，再分派给有对应资源权限的成员；修订发布后观察指标变化。这是日期限定的运营建议，不是系统自动处理合同，亦未定义指标公式、基准或改善阈值。具体行动整理见[[纷享销客AI知识库质量运营与反馈闭环方法]]。[开展知识运营原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:45>) [开展知识运营原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:47>) [开展知识运营原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:48>) [开展知识运营原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:49>)

## 怎么用

阅读配置说明或核查访问问题时，可按以下次序使用本页：

1. 先核对帮助材料标注日期及目标环境是否已有1.0定制配置；没有当前环境证据时，不直接照搬该文档中的后台步骤。
2. 对标准2.0访问问题，检查前台知识空间和文件夹资源权限；不能以Agent绑定的知识范围替代提问用户权限核对。
3. 核对问答返回路径时，将标准问答匹配与AI知识条目生成视为帮助页描述的分支；具体阈值和排序应从当前产品说明或可验证运行记录另行确认。

以上是基于帮助页边界整理的阅读与核验建议（INFERRED），不是产品正式配置流程；需要实际租户权限时，可继续看[纷享销客知识库开通与成员访问核验方法](../notes/纷享销客知识库开通与成员访问核验方法.md)。

## 适用场景

用于理解该帮助页所述知识库2.0的后台/前台边界、知识空间资源权限，以及Agent知识范围与用户权限的关系。客服、现场服务、营销、销售、渠道等均是原文列出的应用场景；它们不构成部署清单或客户案例。[AI知识库后台能力概述原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:111>) [AI知识库后台能力概述原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:117>) [AI知识库后台能力概述原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:123>)

## 容易混的点

- 后台“知识库管理员”仍生效，不等于1.0后台中的运营人员、录入员、AI知识条目或空间可见权限也继续生效。
- Agent绑定知识范围与提问用户可访问资源是两个约束；绑定配置不能给用户增加本来没有的前台资源权限。
- 标准问答阈值分支是帮助页的定性描述，不是可直接配置或复现的阈值规则；原文没有数值和验证方法。

## 失效边界

- 页面标注日期为2026-09-20。后台知识入库、角色有效性和权限口径需按此帮助页日期理解；单篇帮助页不能证明当前产品能力或特定租户开通状态。[AI知识库后台能力概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:4>)
- 原文未说明不同知识来源的配置、同步周期、数据更新和失败重试，也未说明知识空间权限变更的生效延迟。
- 原文只写相似度阈值，不提供数值、计算方式和路由验证记录；图中界面和场景不构成租户运行证据。
- 不把旧1.0后台空间配置或本页的产品性概述外推为标准2.0具体操作步骤。

## 来源与证据

| 来源 | 支持的说法 | 边界 |
|---|---|---|
| [[纷享销客通过OpenAPI接入外部知识（2026-09-20帮助页）]] | 页面标注日期为2026-09-20；对四类默认来源之外的数据说明当前开放能力/OpenAPI接入、知识库2.0当前界面及入库管理权限、字段映射、来源权限和发布/有效期边界。 | 不提供具体接口契约、字段schema或重试/删除语义；不代表租户已开通或完成同步。 | [通过OpenAPI接入外部知识原文，第 13 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:13>) [通过OpenAPI接入外部知识原文，第 20 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:20>) [通过OpenAPI接入外部知识原文，第 37 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:37>) [通过OpenAPI接入外部知识原文，第 39 行](<</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/b75a-通过OpenAPI接入外部知识/article.md:39>) |
| [[纷享销客配置产品使用条件（2026-09-20帮助页）]] | 页面日期为2026-09-20；按知识库2.0当前界面描述AI知识库、Agent开发平台与AI算粒产品条件，产品下单预设知识库Agent，列出知识处理资源消耗及关键词搜索/知识问答/Agent模式差异。 | 不代表租户购买、预设或当前能力；算粒数量、额度、价格、扣额规则和资源不足错误未说明。 | [配置产品使用条件原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:11>) [配置产品使用条件原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:17>) [配置产品使用条件原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:19>) [配置产品使用条件原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:25>) [配置产品使用条件原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:27>) [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) |
| [[纷享销客配置系统设置（2026-09-20帮助页）]] | 页面标注日期为2026-09-20；后台基本设置包括全局预览/推荐/附件记录/高级编辑，前台负责空间、文件夹、知识、入库与权限；1.0分类权限不作为2.0权限依据，并说明首页推荐需选分类及水印/附件记录的边界。 | [配置系统设置原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:11>) [配置系统设置原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:25>) [配置系统设置原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:29>) [配置系统设置原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:40>) [配置系统设置原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:44>) [配置系统设置原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8d96-配置系统设置/article.md:46>) | 租户开关、算法、日志留存和生效时延未说明；不代表租户状态。 |
| [[纷享销客开展知识运营（2026-09-20帮助页）]] | 页面标注日期为2026-09-20；要求使用知识库2.0当前界面并已有可检查数据，说明内容审核/疑似重复治理/知识与答案反馈，以及按看板发现问题、查看记录与引用、按资源权限分派、修订后观察的建议闭环。指标公式、阈值、租户现状和审核制度均未说明。 | [开展知识运营原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:18>) [开展知识运营原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:30>) [开展知识运营原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:45>) [开展知识运营原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/691c-开展知识运营/article.md:49>) |
| [[纷享销客发布知识（2026-09-20帮助页）]] [发布知识原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:18>) [发布知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:25>) [发布知识原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:26>) [发布知识原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:31>) [发布知识原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:35>) [发布知识原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:36>) [发布知识原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:37>) [发布知识原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/d5c3-发布知识/article.md:41>) | 首次发布的文件夹权限与2.0界面前提、发布中/成功/失败状态、按权限可用范围及1.0定制审核边界。 | 页面日期为2026-09-20；前置条件中的企业审核与内容审核章节的版本限制未解释；不代表租户状态或结果。 |
| [[纷享销客更新知识（2026-09-20帮助页）]] [更新知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:11>) [更新知识原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:18>) [更新知识原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:19>) [更新知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:25>) [更新知识原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:26>) [更新知识原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:28>) [更新知识原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:34>) [更新知识原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:39>) [更新知识原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:40>) [更新知识原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/6304-更新知识/article.md:42>) | 明确标注2.0界面下在线文档/问答对/网页知识更新、正式版本切换、有效期及上下架状态边界。 | 日期限定为2026-09-20；任务失败/重试/回滚和索引时延未知，不代表租户状态。 |
| [[纷享销客知识生命周期概述（2026-09-20帮助页）]] [知识生命周期概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:11>) [知识生命周期概述原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:17>) [知识生命周期概述原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:20>) [知识生命周期概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:25>) [知识生命周期概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:27>) [知识生命周期概述原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/50bc-知识生命周期概述/article.md:28>) | 状态、首次发布失败与已发布版本更新/下架的服务影响。 | 原文未标知识库版本；失败原因、重试/回滚和索引更新时延未知，不推断当前租户状态。 |
| [[纷享销客下架与删除知识（2026-09-20帮助页）]] [下架与删除知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:11>) [下架与删除知识原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:26>) [下架与删除知识原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:31>) [下架与删除知识原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:38>) | 下架/重新上架对普通成员、搜索和AI召回的影响；知识、文件夹、空间与快捷方式的删除前检查及企业空间不可恢复边界。 | 日期限于2026-09-20帮助页；普通知识删除恢复、分享撤销及索引更新时延未说明；图片状态和菜单是示例。 |
| [[纷享销客创建知识空间（2026-09-20帮助页）]] [创建知识空间原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:11>) [创建知识空间原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:17>) [创建知识空间原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:20>) [创建知识空间原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:34>) [创建知识空间原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:37>) [创建知识空间原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:43>) [创建知识空间原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:53>) [创建知识空间原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:58>) [创建知识空间原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:61>) [创建知识空间原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/c366-创建知识空间/article.md:66>) | 企业、个人与默认空间的类型用途、创建角色/字段、可见性前提、创建人权限及删除/验证边界。 | 页面标注2026-09-20；名称/权限/空间截图均为帮助页示例，不代表租户当前状态；个人空间授权与共享规则未完整说明。 |
| [[纷享销客初始化知识库（2026-09-20帮助页）]] [初始化知识库原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:11>) [初始化知识库原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:25>) [初始化知识库原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:29>) [初始化知识库原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:35>) [初始化知识库原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8c7b-初始化知识库/article.md:39>) | 知识库购买后的自动初始化、管理员默认入口，以及启用/应用视图/前台资源权限检查的帮助页口径。 | 页面标注日期为2026-09-20；不证明租户已购买、初始化、启用或授权；截图中的状态与范围是示例。 |
| [[纷享销客设置知识库资源权限（2026-09-20帮助页）]] [设置资源权限原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:11>) [设置资源权限原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:13>) [设置资源权限原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:38>) [设置资源权限原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:50>) [设置资源权限原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:51>) [设置资源权限原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:61>) [设置资源权限原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:64>) [设置资源权限原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/5a7f-设置资源权限/article.md:70>) | 页面标注日期为2026-09-20；说明知识库2.0空间/文件夹权限范围、五档操作能力、创建时权限复制与后续独立记录、导航/搜索/问答/Agent可见性及企业外入口前提。权限变更延迟、外部完整配置、租户当前版本与实际授权未说明；截图值是示例。 |
| [[纷享销客空间与目录概述（2026-09-20帮助页）]] [空间与目录概述原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:18>) [空间与目录概述原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:19>) [空间与目录概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:23>) [空间与目录概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:24>) [空间与目录概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/402a-空间与目录概述/article.md:25>) | 空间承载知识与文件夹、知识落在文件夹层级；新文件夹取得父级当时权限作为初始值，父级后续变化不自动修改已有子文件夹。 | 页面标注2026-09-20；空间类型差异、更多层级覆盖和权限变更生效时间未说明；截图仅示意目录与列表。 |
| [[纷享销客AI知识库后台能力概述（2026-09-20帮助页）]] [AI知识库后台能力概述原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:12>) [AI知识库后台能力概述原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:64>) [AI知识库后台能力概述原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:72>) | 知识库2.0前后台职责、1.0定制步骤边界及知识空间/文件夹资源权限口径。 | 页面标注2026-09-20；不据此断言租户版本或迁移顺序。 |
| [[纷享销客AI知识库后台能力概述（2026-09-20帮助页）]] [AI知识库后台能力概述原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:84>) [AI知识库后台能力概述原文，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/176e-AI知识库后台能力概述/article.md:86>) | Agent绑定知识范围受提问用户前台权限约束；标准问答匹配及AI生成分支的帮助页描述。 | 阈值、排序和路由验证均未给出。 |
| [[纷享销客管理企业知识空间（2026-09-20帮助页）]] [管理企业知识空间原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:29>) [管理企业知识空间原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:30>) [管理企业知识空间原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:42>) [管理企业知识空间原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:48>) [管理企业知识空间原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:65>) [管理企业知识空间原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:73>) [管理企业知识空间原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/c5e5-管理企业知识空间/article.md:75>) | 1.0定制后台空间按用户类型区分、内容分类范围及自动同步描述；2.0员工按前台空间/文件夹资源权限访问；Agent可添加企业空间但不扩大提问用户权限。 | 页面标注2026-09-20；后台内外可见和自动同步属1.0历史说明；不推断租户状态、同步回执或个人空间授权。 |
| [[纷享销客配置后台岗位角色（2026-09-20帮助页）]] [配置后台岗位角色原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:17>) [配置后台岗位角色原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:27>) [配置后台岗位角色原文，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:34>) [配置后台岗位角色原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:38>) [配置后台岗位角色原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:40>) [配置后台岗位角色原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:46>) [配置后台岗位角色原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/39ed-配置后台岗位角色/article.md:47>) | 管理员后台使用范围、前台资源权限的授权对象与测试账号检查项。 | 页面标注日期为2026-09-20；不证明租户版本、1.0定制状态或实际核验结果。 |
| [[纷享销客传统知识库后台设置（2026-09-20帮助页）]] [传统知识库后台设置原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:10>) [传统知识库后台设置原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:55>) [传统知识库后台设置原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/68e8/4cc8-传统知识库后台设置/article.md:119>) | 1.0定制后台的范围、分类/知识记录发布、多库入口以及旧权限与2.0前台权限的版本边界。 | 页面标注2026-09-20；不推断租户版本、当前配置或旧权限迁移状态。 |
| [[纷享销客管理AI知识条目（2026-09-20帮助页）]] [管理AI知识条目原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:24>) [管理AI知识条目原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:42>) [管理AI知识条目原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:55>) [管理AI知识条目原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/3e6a-管理AI知识条目/article.md:59>) | 1.0历史目录同步、AI知识条目聚合对象、发布状态及字段表。 | 页面标注2026-09-20；限已有1.0定制配置核对，不推断租户或标准2.0行为。 |

| [[纷享销客校验重复知识（2026-09-20帮助页）]] [校验重复知识原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:12>) [校验重复知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:25>) [校验重复知识原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:39>) [校验重复知识原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:43>) [校验重复知识原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:47>) | 1.0定制后台的重复知识校验对象、支持来源、管理员处置动作和被标记条目的AI检索边界。 | 页面标注2026-09-20；标准2.0不建议照搬后台步骤；阈值、算法和租户状态未知。 |
| [[纷享销客维护标准问答对（2026-09-20帮助页）]] [维护标准问答对原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:12>) [维护标准问答对原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:43>) [维护标准问答对原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:63>) [维护标准问答对原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:78>) [维护标准问答对原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:89>) | 1.0定制化问答对的手动/AI生成状态、知识空间分类范围与Agent用户权限边界。 | 页面标注2026-09-20；阈值、匹配算法和同步回执未提供；截图为示例。 |

| [配置Agent知识管理与AI问答（2026-09-20帮助页）](../sources/纷享销客配置Agent知识管理与AI问答（2026-09-20帮助页）.md) [配置Agent知识管理与AI问答原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:33>) [配置Agent知识管理与AI问答原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:59>) [配置Agent知识管理与AI问答原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:67>) [配置Agent知识管理与AI问答原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/d431-配置Agent知识管理与AI问答/article.md:109>) | 区分知识库首页搜索权限、Agent操作绑定范围和用户前台授权，并记录企业/个人助理知识选择路径。 | 页面标注日期为2026-09-20；不推当前租户配置，个人空间授权和匹配阈值未说明。 |

| [[纷享销客创建知识概述（2026-09-20帮助页）]] | 页面标注日期为2026-09-20；帮助页把知识库2.0的在线文档/问答对/网页知识/本地上传，与网盘、CRM、分享笔记、培训助手等系统数据导入分成不同入口，并概述管理员配置范围、映射、同步和重新入库规则。 | 只作入口和职责概述，不代替各来源配置细节，不证明当前租户版本、权限或导入结果。 | [创建知识概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:11>) [创建知识概述原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:14>) [创建知识概述原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/e029-创建知识概述/article.md:16>) |
| [[纷享销客知识库2.0概述（2026-09-20帮助页）]] [知识库2.0概述原文，第 367 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:367>) [知识库2.0概述原文，第 390 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:390>) [知识库2.0概述原文，第 394 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:394>) [知识库2.0概述原文，第 454 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/8c63-知识库2.0概述/source.html:454>) | 知识库2.0概述工作链、Markdown转换缺失而由HTML恢复的两类空间表格、三类知识条目及角色权限说明。 | 页面标注日期为2026-09-20；空间授权细节和租户当前配置未说明。 |

| [传统知识库升级说明（2026-09-20帮助页）](../sources/纷享销客传统知识库升级说明（2026-09-20帮助页）.md) [传统知识库升级说明原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:39>) [传统知识库升级说明原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:41>) [传统知识库升级说明原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/7617/983e-传统知识库升级说明/article.md:48>) | 2.0前后台边界、一级文件夹及外部来源迁移、存量权限与同步开关状态、升级后建议核验项 | 仅限2026-09-20帮助页；不证明租户升级、权限或同步现状 |

| [[纷享销客管理文件夹与知识分类（2026-09-20帮助页）]] [管理文件夹与知识分类原文，第 11 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:11>) [管理文件夹与知识分类原文，第 17 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:17>) [管理文件夹与知识分类原文，第 30 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:30>) [管理文件夹与知识分类原文，第 34 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:34>) [管理文件夹与知识分类原文，第 40 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:40>) [管理文件夹与知识分类原文，第 41 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:41>) [管理文件夹与知识分类原文，第 46 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:46>) [管理文件夹与知识分类原文，第 47 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:47>) [管理文件夹与知识分类原文，第 48 行](<//Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/8cf4-管理文件夹与知识分类/article.md:48>) | 区分文件夹的存储/资源权限职责与分类的跨目录归类/独立可见范围；记录按角色创建、权限初始复制且创建后独立、删除前检查、10层上限和知识创建/编辑时选分类。 | 页面标注日期为2026-09-20；不证明租户目录或授权状态；删除处置选项、生效时延及分类删除规则未说明；图示仅为操作示例。 |

| [[纷享销客管理默认知识空间（2026-09-20帮助页）]] [管理默认知识空间原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:11>) [管理默认知识空间原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:35>) [管理默认知识空间原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:37>) [管理默认知识空间原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/08eb/a30e-管理默认知识空间/article.md:39>) | 默认知识空间作为系统预置目录，承载五类帮助页列出的系统来源；实际展示受版本、企业配置与账号权限影响，来源管理需满足权限前提。 | 页面标注日期为2026-09-20；不表示当前租户已初始化、启用或完成入库；截图是界面示例。 |

| [[纷享销客新建网页知识（2026-09-20帮助页）]] | 页面标注日期为2026-09-20，并明确以知识库2.0界面为前提；记录目标文件夹编辑权限、公开网页抓取条件、首次解析异步任务及检查后发布的流程。 | 来源需可访问且不要求登录/受限抓取；没有网页集数量、失败重试、自动入库审核或索引时延规则。截图状态不代表当前租户结果。 | [新建网页知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:11>) [新建网页知识原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:17>) [新建网页知识原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:19>) [新建网页知识原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:31>) [新建网页知识原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9e5a/df15-新建网页知识/article.md:33>) |
### 内容下架、删除与服务范围变化（2026-09-20帮助页）

2026-09-20帮助页区分知识内容的暂时下架与永久移除：仍可能恢复的内容优先下架；帮助页称可编辑或可管理用户可下架知识。下架后内容状态变为“已下架”，普通成员不可见，也不进入搜索和AI召回；需要恢复时通过“重新上架”。这描述的是帮助页中的知识库2.0当前界面操作，不代表租户具体状态或执行回执。[下架与删除知识原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:11>) [下架与删除知识原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:17>) [下架与删除知识原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:26>) [下架与删除知识原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:27>)

知识条目删除前，帮助页要求确认内容不再需要并检查外部分享和其他下游使用；执行删除需二次确认。文件夹删除前检查知识、子文件夹、权限和快捷方式；删除空间要求超级管理员或相应管理权限及二次确认。企业知识空间删除后不可恢复，因此帮助页建议先迁移或归档。删除快捷方式只移除导航，不删除原知识或权限。[下架与删除知识原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:31>) [下架与删除知识原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:32>) [下架与删除知识原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:36>) [下架与删除知识原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:37>) [下架与删除知识原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:38>) [下架与删除知识原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:39>)

图01显示知识空间内容列表中一个“已下架”样例及展开的动作菜单，包含“下架”和“删除”等入口；它能帮助识别操作位置，但不能证明状态、菜单可用性或动作完成属于某个租户。

执行后可用当前账号重新打开页面，检查目标内容是否停止普通查看、搜索和AI使用；入口缺失先核对产品条件与账号权限，结果未更新时刷新并检查任务或知识状态。帮助页未说明条目删除后的恢复方式、空间删除时的内容处理、分享撤销、索引更新时延或失败码，因此不能把这些补成既定行为。[下架与删除知识原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:43>) [下架与删除知识原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:44>) [下架与删除知识原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:50>) [下架与删除知识原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/74a2/35c3-下架与删除知识/article.md:51>)

![知识空间列表中的下架状态与内容操作菜单](../assets/fxiaoke-help/ee88-d8f8-dfb9-74a2-35c3-下架与删除知识/image-01.png)

图01用于说明列表中的下架状态字段和内容动作菜单位置；截图中的内容、状态和菜单均为帮助页示例，不是当前租户记录。

## 相关
- [[纷享销客创建知识概述（2026-09-20帮助页）]]：回查2.0下“新建”与“导入”两类入口及系统导入的管理员配置概览。
- [[纷享销客新建网页知识（2026-09-20帮助页）]]：回查网页首次抓取、任务提交和解析前提。
- [[纷享销客AI知识库OpenAPI外部知识接入与验收方法]]：按当前OpenAPI文档核对外部知识接入准备、来源权限和结果验收；不提供API接口契约。
- [[纷享销客配置产品使用条件（2026-09-20帮助页）]]：回查产品/资源条件、三种使用模式及日期限定。
- [[纷享销客知识库关键词搜索、知识问答与Agent模式的资源使用边界]]：比较三类模式的任务与资源特点。
- [[纷享销客AI PaaS模型、RAG与内置AI操作的算粒计费机制]]：查看独立计费来源；本帮助页没有给出消耗数量或价格。
- [[纷享销客开展知识运营（2026-09-20帮助页）]]：回查知识运营权限、反馈、看板和建议闭环的日期限定来源。
- [[纷享销客AI知识库质量运营与反馈闭环方法]]：按问题来源诊断、分派治理动作并复查发布后指标。
- [[纷享销客任务中心（2026-09-20帮助页）]]：回查知识库2.0当前界面中的任务范围、状态与取消边界。
- [[纷享销客AI知识库耗时任务查看与取消核验方法]]：按任务状态、结果和账号范围执行查看及取消核验。
- [[纷享销客发布知识（2026-09-20帮助页）]]：回查知识库2.0首次发布状态、服务范围及1.0定制审核边界。
- [[纷享销客更新知识（2026-09-20帮助页）]]：回查知识库2.0中已发布知识更新、网页重新解析和有效期/上下架的帮助页步骤。
- [[纷享销客知识维护者创建与发布在线知识方法]]：查看维护者更新不同知识类型并核验状态的行动方法。
- [[纷享销客知识生命周期概述（2026-09-20帮助页）]]：回查知识条目状态、正式版本切换和下架影响；该帮助页未标知识库版本。
- [[纷享销客知识维护者创建与发布在线知识方法]]：按维护者流程核对首次发布与已发布知识更新状态。
- [[纷享销客下架与删除知识（2026-09-20帮助页）]]：回查下架、删除、空间不可恢复和操作后核验的日期限定证据。
- [[纷享销客知识内容下架与删除前后核验方法]]：按对象层级检查影响、执行动作并验证状态。

- [[纷享销客创建知识空间（2026-09-20帮助页）]]：回查空间类型、创建条件、可见范围和删除边界。
- [[纷享销客知识库开通与成员访问核验方法]]：按目标账号验证创建后空间入口和访问范围。
- [[纷享销客管理默认知识空间（2026-09-20帮助页）]]：查看默认空间的系统来源目录、展示条件及入库状态核验入口。
- [[纷享销客知识库前台系统数据导入与字段覆盖机制]]：查看前台系统来源导入、字段映射及AI覆盖机制；其帮助页未直接标注知识库版本。

- [[纷享销客管理文件夹与知识分类（2026-09-20帮助页）]]：查看文件夹和分类的职责区分、角色操作边界及层级/权限约束。
- [[纷享销客初始化知识库（2026-09-20帮助页）]]：查看购买后初始化、默认管理员入口及入口/资源权限分层的日期限定说明。
- [[纷享销客设置知识库资源权限（2026-09-20帮助页）]]：查看五档权限、文件夹独立授权、跨入口可见性及企业外入口的帮助页证据。
- [[纷享销客知识库开通与成员访问核验方法]]：按不同权限档位测试成员的导航、内容、附件和AI访问结果。
- [[纷享销客空间与目录概述（2026-09-20帮助页）]]：回查空间、文件夹层级及文件夹权限创建时复制/父级变更不级联的帮助页证据。

- [纷享销客传统知识库升级说明（2026-09-20帮助页）](../sources/纷享销客传统知识库升级说明（2026-09-20帮助页）.md)：回查升级时角色和权限边界、存量文件夹/来源迁移及升级后检查建议。
- [[纷享销客配置后台岗位角色（2026-09-20帮助页）]]：查看管理员后台使用条件、前台权限设置对象及测试账号检查清单。

- [纷享销客知识库2.0概述（2026-09-20帮助页）](../sources/纷享销客知识库2.0概述（2026-09-20帮助页）.md)：回查知识库2.0工作链、两类空间、三类知识条目及角色权限总览；其中空间表格以同目录HTML恢复。
- [配置Agent知识管理与AI问答（2026-09-20帮助页）](../sources/纷享销客配置Agent知识管理与AI问答（2026-09-20帮助页）.md): 回查首页AI搜索、Agent查询操作范围及企业/个人助理配置入口的日期限定原文。

- [[纷享销客AI知识库后台能力概述（2026-09-20帮助页）]]：逐字原文、全部15张帮助页截图及证据边界。
- [[纷享销客管理AI知识条目（2026-09-20帮助页）]]：1.0来源分类同步与跨来源AI知识条目对象字段；不替代知识文章来源的具体规则核验。
- [[纷享销客传统知识库后台设置（2026-09-20帮助页）]]：1.0定制后台配置步骤、界面示例和版本适用边界。
- [[纷享销客AI知识文章对象规则配置与发布状态核验方法]]：检查旧版CRM知识文章对象导入与发布状态；不替代2.0前台维护。
- [[纷享销客管理企业知识空间（2026-09-20帮助页）]]：1.0空间结构、分类同步说明和Agent绑定企业空间的来源证据。
- [纷享销客AI PaaS](../entities/纷享销客AI PaaS.md)：产品实体和帮助页日期限定的产品角色/权限记录。
- [纷享销客知识库开通与成员访问核验方法](../notes/纷享销客知识库开通与成员访问核验方法.md)：管理员开通、成员入口和资源访问的操作核验路径；该note不代替本页所述Agent查询逻辑。
- [[纷享销客AI知识问答记录检索与权限机制]]：历史问答记录的管理员检索权限主题，与本页的用户知识访问边界分开阅读。
- [[纷享销客校验重复知识（2026-09-20帮助页）]]：回查1.0定制化重复校验的来源范围和管理员标记流程。
- [[纷享销客AI知识库1.0重复知识校验记录核查方法]]：核对重复记录入口、处置选择及结果。
- [[纷享销客维护标准问答对（2026-09-20帮助页）]]：回查1.0定制配置下问答数据对象、发布状态和Agent接入的原始证据。
- [[纷享销客AI知识库1.0标准问答对配置与检索核验方法]]：核对手工/AI生成状态、空间分类范围与测试问题命中。
- [[纷享销客新建与维护知识文章（2026-09-20帮助页）]]：查看五类知识入库来源在1.0历史后台下的规则、触发和截图证据。
- [[纷享销客AI知识库多来源入库路径识别与结果核验方法]]：按来源对象核验历史路径和生成结果，不作为2.0后台配置说明。
- [[纷享销客AI知识库全局设置与首页组件配置核验方法]]：核对管理员设置、首页组件及普通成员实际访问效果。
- [[纷享销客AI PaaS]]：查看AI知识库产品身份及相关帮助页来源。
