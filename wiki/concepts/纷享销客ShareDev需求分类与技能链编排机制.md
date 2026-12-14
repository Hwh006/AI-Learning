---
type: concept
title: 纷享销客ShareDev需求分类与技能链编排机制
concept_type: 机制
sources: [wiki/sources/纷享销客-AI智能配置开发套件.md]
status: draft
tags: [纷享销客, ShareDev, sharedev-auto, 需求分类, 产品线识别, 复杂度判定, 技能链模板, 多代理并行]
---
# 纷享销客ShareDev需求分类与技能链编排机制

> `sharedev-auto`先识别需求输入和开发产品线，再按复杂度推荐对应的技能链模板；编排结果仍需用户确认后进入专项技能。

## 是什么

`sharedev-auto`是ShareDev技能体系中的智能编排器。帮助页描述的输入包括自然语言、`.docx`/`.doc`/`.txt`文件路径，以及粘贴的Word内容；随后进行需求分析、产品线分类、技能链推荐和部署编排。[纷享销客AI智能配置开发套件原文，第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:404>) [纷享销客AI智能配置开发套件原文，第 410 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:410>)

## 有什么用

读者可以用产品线和任务复杂度判断下一步应走配置、APL、PWC、Flow或组合链。编排器先产出需求摘要、复杂度和技能链，并等待用户确认，不直接跳过分析进入实现。[纷享销客AI智能配置开发套件原文，第 416 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:416>) [纷享销客AI智能配置开发套件原文，第 1045 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1045>)

## 怎么运作

### 识别输入并处理不可读内容

纯文本需求直接进入分析；提供文件路径时尝试读取`.docx`、`.doc`或`.txt`内容，不可读则提示用户；粘贴的Word内容按结构化需求解析。帮助页建议Word识别使用本地WorkBuddy、Codex或Trae SOLO Desktop，但这属于文档的工具建议，具体环境仍需核验。[纷享销客AI智能配置开发套件原文，第 410 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:410>) [纷享销客AI智能配置开发套件原文，第 411 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:411>) [纷享销客AI智能配置开发套件原文，第 412 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:412>)

### 识别产品线和复杂度

分类表把对象、字段、布局、验证规则、场景、按钮、选项集和映射规则归入Object Config；后端函数、定时任务、触发器等归APL；插件、组件、图表、表单校验等归PWC；审批流、BPM、阶段推进器和OneFlow归Flow Definition。对象配置、APL和PWC同时出现时，按全栈链处理；APL+PWC及涉及Flow的混合需求使用相应组合模板。[纷享销客AI智能配置开发套件原文，第 416 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:416>) [纷享销客AI智能配置开发套件原文，第 423 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:423>) [纷享销客AI智能配置开发套件原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:424>)

文档称L1为单文件/简单调整、L2为多文件/复杂逻辑，L2+需要PRD、Arch和Plan；另有L1–L5复杂度表，按单一配置、多环节配置、纯代码、混合和全栈区分。原文还规定仅自然语言描述判L1、来自文件/文档至少L2。此处保留帮助页本身的分类口径，不据此推断其准确性或当前实现版本。[纷享销客AI智能配置开发套件原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:429>)

### 按依赖关系选择模板

- Template A：PWC链按PRD、Arch、Plan、实施、审查和收尾组织。
- Template B：APL链包含需求文档、实现、代码审查和发布确认；与APL Lite所述轻量路径不同，细节见[[纷享销客ShareDev阶段确认与部署质量门禁机制]]。
- Template C：对象配置按对象、选项集、字段、布局、场景、布局规则、验证规则、映射规则和全局变量等顺序执行；内部顺序不可并行。
- Template D：PWC与APL混合时，可在计划后并行处理相互独立的APL和PWC任务，再审查和部署。
- Template E：对象配置、APL与PWC组合的全栈链，只有独立任务才适合并行。
- Template F：Flow Definition使用自己的部署关口和用户确认流程。[纷享销客AI智能配置开发套件原文，第 445 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:445>) [纷享销客AI智能配置开发套件原文，第 474 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:474>) [纷享销客AI智能配置开发套件原文，第 478 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:478>) [纷享销客AI智能配置开发套件原文，第 488 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:488>)

### 串行与并行条件

对象配置链中的同一对象子资源有依赖时不能并行，例如field→layout→scene；不同对象、不同代码目录或同一目录内不同文件可并行。原文将最多8个子代理同时执行作为并行上限。该上限是帮助页给出的产品规则，不代表并行任务越多越好。[纷享销客AI智能配置开发套件原文，第 543 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:543>) [纷享销客AI智能配置开发套件原文，第 545 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:545>) [纷享销客AI智能配置开发套件原文，第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>)

## 怎么用

1. 先整理需求输入，确认文本、文件或粘贴内容可读取。
2. 按对象配置、APL、PWC、Flow及其组合识别涉及的产品线。
3. 根据单一配置、多环节配置、代码或混合范围确定复杂度，检查是否需要PRD、Arch和Plan。
4. 在进入专项技能前核对需求摘要、分类、复杂度和技能链，并由用户确认。
5. 对多任务计划标记对象和文件依赖；仅让互不依赖的工作并行。

这些步骤是对帮助页机制的使用整理，不表示工具在每个环境均具备相同输入解析效果。[纷享销客AI智能配置开发套件原文，第 1045 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1045>)

## 适用场景

- 有多类配置、后端代码或前端组件需求，需要先明确技能依赖和任务顺序。
- 需求来自Word文档或多段粘贴内容，需要先解析再决定实现链。
- 多任务并行前，需要区分互不依赖工作与同一对象的前后依赖资源。

单独判断对象配置执行顺序可参见[[纷享销客ShareDev对象配置依赖与页面字段可见性机制]]；阶段确认、审查和发布授权见[[纷享销客ShareDev阶段确认与部署质量门禁机制]]。

## 容易混的点

- 需求分类和实现不是同一步：`sharedev-auto`先输出摘要、复杂度和技能链，等待用户确认后才进入专项技能。[纷享销客AI智能配置开发套件原文，第 1045 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1045>)
- A-F是按产品线组合的技能链模板，不代表所有任务都必须走全套步骤；对象配置L1/L2+和APL、PWC路径有不同的文档要求。
- 允许并行的是互不依赖的任务；同一对象的field→layout→scene依赖不能因使用子代理而变成可并行。[纷享销客AI智能配置开发套件原文，第 545 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:545>)

## 失效边界

原文把“仅自然语言描述判L1”和“来自文件/文档至少L2”作为分类条件，但没有给出复杂度误判后的回退方式或不同产品线冲突时的裁决规则；实际需求无法明确归类时，应先澄清而不是据标签直接执行。文件不可读时，帮助页建议提示用户提供可读取正文；这不是已验证的自动解析成功率。[纷享销客AI智能配置开发套件原文，第 411 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:411>) [纷享销客AI智能配置开发套件原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:429>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-AI智能配置开发套件]]；[原文第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:404>) | 编排器输入来源检测和后续阶段 | EXTRACTED |
| [原文第 416 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:416>) [原文第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:429>) | 产品线和复杂度分类条件 | EXTRACTED |
| [原文第 445 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:445>) [原文第 474 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:474>) | 技能链模板示例及对象配置顺序 | EXTRACTED |
| [原文第 543 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:543>) [原文第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>) | 并行依赖规则和数量上限 | EXTRACTED |

## 相关

- [[纷享销客AI智能配置开发套件]]
- [[纷享销客ShareDev阶段确认与部署质量门禁机制]]
- [[纷享销客ShareDev对象配置依赖与页面字段可见性机制]]
- [[纷享销客ShareDev工程初始化与CLI安装方法]]
- [[纷享销客]]
- [[纷享销客-AI智能配置开发套件]]
