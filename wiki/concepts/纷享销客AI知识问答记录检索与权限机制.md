---
type: concept
title: 纷享销客AI知识问答记录检索与权限机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【25年10月】AI产品更新说明.md, sources/纷享销客查看AI知识问答记录（2026-09-20帮助页）.md]
tags: [纷享销客, 知识库, AI问答记录, 知识匹配, 知识库管理员, 菜单权限, 数据权限]
---
# 纷享销客AI知识问答记录检索与权限机制
> 知识库AI问答记录帮助运营者回看用户咨询、AI回复和引用知识；入口需要知识库管理员权限和应用菜单/对象权限配置。

## 是什么

AI知识问答记录是知识库管理页面中的历史咨询查询功能，展示用户问题、AI回复及匹配知识，用于检查答复准确度和辅助调优。[25年10月AI产品更新说明原文，第 401 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:401>) [25年10月AI产品更新说明原文，第 409 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:409>)

## 有什么用

运营人员可回查一条回答关联了哪些知识材料，以便发现回答质量问题和调整知识内容。原文只说协助调优，没有给出准确度评分方法或自动调优动作。[25年10月AI产品更新说明原文，第 401 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:401>) [25年10月AI产品更新说明原文，第 405 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:405>)

## 怎么运作

进入知识库-管理-AI知识问答记录后，筛选/查询历史记录；列表包含记录编号、问题描述、AI回复、答案类型、引用知识数量及集成对象数据；打开记录详情可查看咨询时间、提问者与引用知识。[25年10月AI产品更新说明原文，第 409 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:409>)

## 怎么用

由有知识库管理员权限的运营者筛查问答记录，再结合问题、回答和引用知识判断是否需要调整知识配置。若菜单未显示，前往管理后台知识库应用的WEB应用视图配置菜单入口，并检查该对象的基础功能权限和数据权限。[25年10月AI产品更新说明原文，第 409 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:409>) [25年10月AI产品更新说明原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:417>)

## 适用场景

适用于知识库运营排查用户问答内容、回看匹配知识并为后续知识库调优提供线索。[25年10月AI产品更新说明原文，第 401 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:401>)

## 容易混的点

“记录查询”提供历史对话和匹配知识的可见性，不等于系统会自动修正回答，也不代表记录可见范围对所有员工开放；原文要求知识库管理员权限。[25年10月AI产品更新说明原文，第 409 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:409>)

## 失效边界

本篇未说明记录保留期限、数据权限角色配置细节、导出后的数据处理或删除策略；如菜单缺失，需区分菜单入口与对象基础功能/数据权限两类设置。[25年10月AI产品更新说明原文，第 417 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:417>)

## 2026-09-20帮助页补充：知识库1.0后台入口与权限边界

另一份标注日期为2026-09-20的帮助页把“AI知识问答记录”称为系统预设对象，用于保存触发AI问答场景的信息，并将查看角色标为知识库管理员。找不到入口时，页面指向管理后台的知识库应用Web端视图菜单配置，并要求核对该对象的基础功能权限和数据权限。该操作说明明确限定于已有知识库1.0定制后台；页面同时提醒标准知识库2.0不建议套用这些后台步骤。它没有给出2.0中该记录对象的等价查看路径，也不能证明任何租户当前的菜单、授权或记录状态。[查看AI知识问答记录原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:12>) [查看AI知识问答记录原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:22>) [查看AI知识问答记录原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:23>) [查看AI知识问答记录原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:24>) [查看AI知识问答记录原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:25>) [查看AI知识问答记录原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:29>) [查看AI知识问答记录原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/a67a/6282-查看AI知识问答记录/article.md:35>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客查看AI知识问答记录（2026-09-20帮助页）]] | 页面标注日期为2026-09-20；系统预设问答记录对象保存触发AI问答场景的信息，帮助页标注知识库管理员查看，并给出Web端视图菜单及对象功能/数据权限检查路径；这些步骤限定于知识库1.0已有定制后台，标准2.0不建议照用。 | EXTRACTED；不表示当前租户版本、菜单、授权、记录或2.0等价入口。 |
| [[纷享销客-【25年10月】AI产品更新说明]]：本页机制所用的操作条件、能力范围及边界见对应帮助原文行链接；所有界面图均为该页面标注日期2025-10-27的截图。 | 历史问答和匹配知识查询、管理员权限以及菜单/对象权限排查。 | EXTRACTED；仅记录页面标注日期为2025-10-27的帮助页说明，未独立验证后续版本或租户状态。 |

## 图片与界面说明

![AI知识问答记录列表](../assets/fxiaoke-help/dbd2-image-34.jpg)

筛选和搜索控件、问题/回复列、答案类型、引用知识数量及导出按钮可见；用于回查多条问答。

![单条AI问答记录详情](../assets/fxiaoke-help/dbd2-image-35.jpg)

详情显示咨询问题、AI回答、答案类型、引用知识数、Agent名、咨询人员/时间和引用知识链接；可供运营者核对回答与知识来源。

![管理后台知识库WEB应用视图](../assets/fxiaoke-help/dbd2-image-36.png)

知识库应用列表显示WEB应用视图和模板启用状态；用于定位菜单入口设置。

![WEB视图菜单配置](../assets/fxiaoke-help/dbd2-image-37.png)

左侧可选菜单、右侧已选菜单、搜索、排序、分组和显示图标控件可见；用于说明缺失菜单的配置检查入口。


### 2026-09-20帮助页界面

![2026-09-20帮助页的AI知识问答记录列表](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-6282-查看AI知识问答记录/image-01.png)

列表画面显示记录编号检索、问题描述筛选、导出入口，以及AI回复、答案类型、引用知识数量和集成对象数据等列；截图中的8条记录是示例，用于说明列表字段和筛查入口。

![2026-09-20帮助页的单条问答记录详情](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-6282-查看AI知识问答记录/image-02.png)

详情面板展示问题与AI回复，并列出答案类型、引用知识数、Agent/API名称、用户反馈、咨询人员和时间；示例值不代表真实租户问答或质量结论。

![2026-09-20帮助页的知识库Web视图列表](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-6282-查看AI知识问答记录/image-03.png)

管理后台的知识库应用Web应用视图列表可见视图名称、适用范围、模板优先级、状态及编辑操作；帮助页用此画面指示菜单设置入口，示例状态不是当前配置证据。

![2026-09-20帮助页的Web视图菜单配置](../assets/fxiaoke-help/ee88-d8f8-66f4-a67a-6282-查看AI知识问答记录/image-04.png)

编辑视图画面左侧是全部菜单树，右侧是已选菜单，示例包含“AI知识问答记录”；它说明可配置菜单项，不证明菜单已发布或特定用户已获访问权限。

## 相关
- [[纷享销客AI PaaS]]：回查帮助页所属产品实体及日期限定的后台能力说明。
- [[纷享销客查看AI知识问答记录（2026-09-20帮助页）]]：回查2026-09-20帮助页标注的1.0后台查看角色、菜单入口和对象权限检查。
- [[纷享销客AI知识问答记录入口与权限核验方法]]：按该帮助页限定的1.0路径做入口与权限核验。

- [[纷享销客]]
- [[企业知识库与 RAG 建设]]
- [[纷享销客-【25年10月】AI产品更新说明]]
