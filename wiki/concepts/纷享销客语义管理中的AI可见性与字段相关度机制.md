---
type: concept
title: 纷享销客语义管理中的AI可见性与字段相关度机制
concept_type: 机制
sources: [sources/纷享销客-语义管理-20260804.md]
status: draft
tags: [纷享销客, 语义管理, AI可见性, 字段相关度, 对象语义, 字段权限边界]
---
# 纷享销客语义管理中的AI可见性与字段相关度机制

> 通过对象/字段可见性和业务相关度，限定AI主动理解范围并突出重要字段；这两项语义配置不替代原有数据权限。

## 是什么

对象或字段的“对 AI 可见”开关控制AI是否应在相关问题中主动考虑该内容；业务相关度则表达某字段对理解对象的重要程度。帮助页给出高、中、低三个相关度级别，并推荐高/中字段可见、低字段不可见；这是一组语义管理建议，不是权限级别或强制规则。[语义管理原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:51>) [语义管理原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:91>) [语义管理原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:121>) [语义管理原文，第 122 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:122>) [语义管理原文，第 124 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:124>)

## 有什么用

把正式且与业务有关的对象、关键字段纳入AI主动理解范围，同时减少测试对象、技术字段、历史副本和含义不清字段造成的干扰。给核心字段设较高相关度，可提示AI哪些字段更能说明对象身份、状态和业务结果。[语义管理原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:59>) [语义管理原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:66>) [语义管理原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:67>) [语义管理原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:98>) [语义管理原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:109>)

## 怎么运作

![对象和字段的语义配置面板](../assets/fxiaoke-help/3302-语义管理/image-01.png)
图中左侧对象列提供对象级可见开关，右侧字段列表展示描述、API名称、备注、相关度和字段级可见开关；这体现对象与字段可分层配置。图中开关状态仅为界面观察，不是当前租户配置。[语义管理原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:53>)

- 输入：要治理的业务场景、对象/字段列表及真实问法。先确定对象和字段是否会出现在业务问题中，去掉废弃或技术性内容；帮助页建议按一个业务场景逐步开始。[语义管理原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:23>) [语义管理原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:27>) [语义管理原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:28>)
- 范围判断：用户会不会主动问到该对象/字段？没有它会不会影响当前业务理解？若开启后易与相似对象混淆，先补描述或备注，再决定是否开启。[语义管理原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:73>) [语义管理原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:74>) [语义管理原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:75>) [语义管理原文，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:77>)
- 重要度标注：按字段是否决定对象身份、状态、关键金额/日期/关系、是否容易造成对象混淆和业务负责人是否认为必需，选择高、中、低。高相关应少而精。[语义管理原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:98>) [语义管理原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:102>) [语义管理原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:109>)
- 组合与输出：帮助页建议高/中相关字段可见、低相关字段不可见。特殊业务可调整，但要记录原因并专项验证。完成后得到面向AI主动理解范围的对象/字段语义配置。[语义管理原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:121>) [语义管理原文，第 126 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:126>)

## 怎么用

以一个真实业务场景为单位，列出涉及的对象、常用问题和有效口径；逐个决定对象/字段可见性，再按其对对象含义的重要程度设置相关度。遇到同名、金额、日期、状态或枚举易混时先补对象描述或字段备注，不要用提高相关度代替写清含义。配置后执行租户语义更新，并用真实问法、同义问法和反例测试结果。[语义管理原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:23>) [语义管理原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:28>) [语义管理原文，第 130 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:130>) [语义管理原文，第 141 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:141>) [语义管理原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:158>) [语义管理原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:271>) [语义管理原文，第 279 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:279>)

AI可见性不是隐私控制：关闭它不会删除数据或更改用户权限；显式指定对象/字段的业务功能也可能仍然使用不可见内容。敏感数据继续依赖已有角色权限、数据权限和其他安全措施。[语义管理原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:84>) [语义管理原文，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:87>) [语义管理原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:285>)

## 适用场景

适用于AI需理解CRM对象及字段、但对象规模较大、包含技术/测试字段或相似字段容易混淆的语义管理场景。若问题是如何在整个租户准备资料、分工并做验收，参见 [[纷享销客租户语义治理与真实问题验收方法]]；若问题是个性化语义何时更新及算粒如何消耗，参见 [[纷享销客企业专属语义建模与算粒更新生命周期机制]]。[语义管理原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:23>) [语义管理原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:51>)

## 容易混的点

- AI可见性不等于角色访问权限。可见性管理AI主动理解范围；用户能否查看数据仍由既有权限控制，不能靠关闭可见开关保护敏感信息。[语义管理原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:84>) [语义管理原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:285>)
- 业务相关度不是必填、敏感、使用频率或权限等级，而是字段对理解对象的重要性。三个等级也不是数值权重或模型置信度。[语义管理原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:91>)
- 可见性和相关度都不等于语义说明。相关度表示“重要”，对象描述、字段备注说明“是什么”；字段调高后仍答错，应检查含义、单位、枚举和更新状态。[语义管理原文，第 130 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:130>) [语义管理原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:297>)
- 对象/字段AI可见性用于管理主动理解范围；分析Agent对BI资源的可见开关及其既有权限校验属于另一类资源访问边界，见 [[纷享销客分析Agent资源AI可见与既有权限校验机制]]。两者不能混为一项权限控制。

## 失效边界

帮助页只给出高、中、低三个等级和推荐组合，没有给出可见性判定的统一数值阈值、相关度权重或质量指标。把“低频”当作关闭的充分条件会漏掉低频但不可替代的主数据、合规对象和关键关系字段；只看可见开关也无法保证AI一定使用内容。配置若把敏感性当相关度或把可见性当权限，会产生安全误判；调整后若未执行语义更新和真实问题验收，也不能确认问答已按新配置生效。[语义管理原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:61>) [语义管理原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:85>) [语义管理原文，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:87>) [语义管理原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:91>) [语义管理原文，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:305>)

## 来源与证据

| 来源与位置 | 内容 | 置信度 |
|---|---|---|
| [语义管理原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:51>)、[语义管理原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:84>)、[语义管理原文，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:87>)、[语义管理原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:285>) | 对象字段可见性的作用，以及它不改变数据权限的边界。 | EXTRACTED |
| [语义管理原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:91>)、[语义管理原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:98>)、[语义管理原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:109>)、[语义管理原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:121>)、[语义管理原文，第 126 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:126>) | 相关度定义、三等级、推荐组合及例外验证要求。 | EXTRACTED |
| [语义管理原文，第 130 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:130>)、[语义管理原文，第 141 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:141>)、[语义管理原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:158>)、[语义管理原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3302-语义管理/article.md:297>) | 描述和备注作用、字段解释模版，以及相关度不能补充含义。 | EXTRACTED |

## 相关

- [[纷享销客-语义管理-20260804]]：回查本机制的帮助页与截图。
- [[纷享销客租户语义治理与真实问题验收方法]]：查看如何组织范围、角色、配置与问答验收。
- [[纷享销客企业专属语义建模与算粒更新生命周期机制]]：查看配置怎样触发个性化语义更新。
- [[纷享销客AI PaaS]]：回查平台语义管理能力的产品范围。
- [[纷享销客ShareAgent]]：回查帮助页说明的通用语义产品入口。
- [[纷享销客]]：回查品牌帮助资料。
