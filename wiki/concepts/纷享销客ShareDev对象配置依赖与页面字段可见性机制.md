---
type: concept
title: 纷享销客ShareDev对象配置依赖与页面字段可见性机制
concept_type: 机制
sources: [wiki/sources/纷享销客-AI智能配置开发套件.md]
status: draft
tags: [纷享销客, ShareDev, CRM对象, 字段配置, 页面布局, Layout Rule, 字段可见性, 元数据依赖]
---
# 纷享销客ShareDev对象配置依赖与页面字段可见性机制

> 在ShareDev配置链中，对象、字段、布局和布局规则分别管理数据对象、字段定义、页面承载与动态行为；创建字段本身不会让字段显示在页面。

## 是什么

ShareDev帮助页把对象、字段、页面布局和布局规则作为不同的租户配置资源处理。对象定义提供对象和默认资源；字段定义保存字段属性；布局决定页面是否承载该字段；布局规则再按条件控制显示、隐藏、必填或只读。[纷享销客AI智能配置开发套件原文，第 609 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:609>) [纷享销客AI智能配置开发套件原文，第 716 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:716>)

## 有什么用

区分字段定义和布局，能解释“新增字段但页面看不到”；区分布局与布局规则，能定位字段是否被加入页面以及是否被条件控制。仅检查字段元数据不足以确认它在详情、编辑或列表页可见。[纷享销客AI智能配置开发套件原文，第 1049 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1049>)

## 怎么运作

### 先确认对象和租户元数据

配置前应读取对象字典，并确认对象、字段API Name及选项值，不能猜测名称。自定义字段需按平台命名规范配置；帮助页指出自定义字段以`__c`结尾。[纷享销客AI智能配置开发套件原文，第 1017 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1017>) [纷享销客AI智能配置开发套件原文，第 1018 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1018>) [纷享销客AI智能配置开发套件原文，第 1057 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1057>)

### 按资源依赖创建并配置页面

新建自定义对象时，同步产出`name`/`owner`默认字段、详情布局和移动端摘要布局。新增字段后，再用布局技能把字段加入详情页、编辑页或列表页；因此页面可见性至少要核对字段定义和布局配置。[纷享销客AI智能配置开发套件原文，第 660 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:660>) [纷享销客AI智能配置开发套件原文，第 1049 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1049>)

布局规则可基于主字段和条件控制显示、隐藏、必填或只读行为；文档列出每布局最多10条规则、条件字段和叶子字段不能相同、主字段不能重复等限制。[纷享销客AI智能配置开发套件原文，第 722 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:722>) [纷享销客AI智能配置开发套件原文，第 1069 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1069>)

### 依序验证资源

对象配置模板按Object、Option Set、Field、Layout、Scene、Layout Rule、Validation Rule、Mapping Rule、Global Variable的顺序组织；整体发布链随后继续Button、APL和PWC。每一步成功后才处理下一步，具体发布顺序和验证方法见[[纷享销客ShareDev阶段确认与部署质量门禁机制]]。[纷享销客AI智能配置开发套件原文，第 474 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:474>) [纷享销客AI智能配置开发套件原文，第 568 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:568>)

## 怎么用

1. 先读取现有对象字典和租户配置，确认对象API Name、字段API Name及相关选项值。
2. 创建或修改字段定义后，进入对应详情页、编辑页或列表页布局，把字段加入需要呈现的位置。
3. 需要根据字段值动态控制行为时，再配置布局规则，并检查条件字段、叶子字段和主字段限制。
4. 按对象配置依赖顺序逐项推送；每一步成功后检查远端资源，再继续后续资源。

此操作顺序依据帮助页的配置和部署规则整理，不提供具体租户字段、业务必填条件或页面设计决策。[纷享销客AI智能配置开发套件原文，第 1017 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1017>) [纷享销客AI智能配置开发套件原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:570>)

## 适用场景

- 新建自定义对象并同步默认字段与布局。
- 新增字段但页面上没有显示，需要检查布局承载。
- 字段需随页面状态或主字段值变化而显隐、必填或只读。
- 需要按依赖顺序部署对象配置资源。

## 容易混的点

- 字段定义与页面布局是两个配置；字段存在于对象元数据中不意味着已出现在页面。[纷享销客AI智能配置开发套件原文，第 1049 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1049>)
- 布局控制字段的页面位置，布局规则控制字段动态行为；两者解决的问题不同。
- Layout Rule的10条限制针对每个布局规则数量，不是字段数或布局数量上限。[纷享销客AI智能配置开发套件原文，第 1069 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1069>)
- Mapping Rule与Convert Rule是不同配置能力；直接字段回填与完整推拉单流程的边界见[[纷享销客ShareDev映射规则与转换规则职责边界]]。

## 失效边界

每个布局最多10条规则；条件字段和叶子字段不能相同，同一布局内不同规则的主字段不可重复，同一字段也不能同时配置为`hide_field`和`readonly_field`。规则超过限制或字段条件冲突时可能失效，需回到具体布局和字段配置核对。[纷享销客AI智能配置开发套件原文，第 1069 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1069>)

文档没有提供各租户对象字典、API Name可用性、字段权限或所有布局类型的具体页面行为；配置前必须按实际元数据确认，不把帮助页演示属性推广为租户现状。[纷享销客AI智能配置开发套件原文，第 1017 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1017>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-AI智能配置开发套件]]；[原文第 658 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:658>) | 新建对象产生默认字段和布局 | EXTRACTED |
| [原文第 1049 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1049>) | 字段定义与页面布局分开管理 | EXTRACTED |
| [原文第 705 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:705>) [原文第 1069 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1069>) | 布局规则的动态动作和限制 | EXTRACTED |
| [原文第 474 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:474>) | 对象配置资源的执行次序 | EXTRACTED |

## 相关

- [[纷享销客AI智能配置开发套件]]
- [[纷享销客ShareDev需求分类与技能链编排机制]]
- [[纷享销客ShareDev阶段确认与部署质量门禁机制]]
- [[纷享销客ShareDev映射规则与转换规则职责边界]]
- [[纷享销客]]
- [[纷享销客-AI智能配置开发套件]]
