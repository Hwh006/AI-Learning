---
type: concept
title: 纷享销客ShareDev阶段确认与部署质量门禁机制
concept_type: 机制
sources: [wiki/sources/纷享销客-AI智能配置开发套件.md]
status: draft
tags: [纷享销客, ShareDev, Phase Gate, 用户确认, 部署授权, 编译分析, 人工测试, 逐项验证]
---
# 纷享销客ShareDev阶段确认与部署质量门禁机制

> ShareDev帮助页把需求确认、复杂度确认和最终部署确认设置为硬停止点，并要求审查、人工测试和逐项部署验证。

## 是什么

这是帮助页为AI辅助配置与开发规定的阶段控制机制。它通过用户确认、技能执行、审查和逐项部署验证，阻止需求未澄清或未经授权的远端发布。该机制是文档说明，不能据此证明某租户实际启用这些控制。[纷享销客AI智能配置开发套件原文，第 551 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:551>)

## 有什么用

需求复杂度影响文档产出和执行路径，远端发布影响租户配置或代码；阶段门禁让使用者在分类、估算和部署前分别核对，并将代码审查、编译分析及人工测试纳入交付条件。[纷享销客AI智能配置开发套件原文，第 555 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:555>) [纷享销客AI智能配置开发套件原文，第 1019 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1019>) [纷享销客AI智能配置开发套件原文，第 1061 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1061>)

## 怎么运作

### 三个硬停止点

- 需求确认：产品线分类和技能链形成后停下，等待用户确认。
- 复杂度确认：复杂度自检后停下，确认L1/L2等判断。
- 部署确认：最终推送前展示推送清单和命令预览，要求用户明确授权；原文称这是最高优先级关口，L1也不能跳过。[纷享销客AI智能配置开发套件原文，第 555 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:555>) [纷享销客AI智能配置开发套件原文，第 557 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:557>) [纷享销客AI智能配置开发套件原文，第 563 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:563>)

### 审查与验证

审查结果统一写入`REVIEW.md`，模板A/B/D/E会记录范围、APL/PWC审查、需求追溯矩阵及结论。APL发布前需先通过compile和analyze；PWC发布前需要代码审查、配置说明和人工测试确认，自动检查不能完全覆盖真实页面行为。[纷享销客AI智能配置开发套件原文，第 523 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:523>) [纷享销客AI智能配置开发套件原文，第 1019 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1019>) [纷享销客AI智能配置开发套件原文，第 1020 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1020>) [纷享销客AI智能配置开发套件原文，第 1061 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1061>)


### APL完整与轻量路径

帮助页的APL完整开发路径包括需求确认、PRD/ARCH/TASKS、代码实现、编译分析、代码审查和发布确认；APL Lite则面向简单函数，允许从需求确认跳过PRD/ARCH/TASKS直接实现，但仍要求compile/analyze、代码审查和发布授权。文档另一处又写“即使最简单的APL函数，也必须产出PRD和Plan”。这是同一帮助页内不同路径的规则表述，不能据此推断版本先后；执行前应核对当前适用的技能说明并保留疑点。[纷享销客AI智能配置开发套件原文，第 503 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:503>) [纷享销客AI智能配置开发套件原文，第 830 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:830>) [纷享销客AI智能配置开发套件原文，第 842 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:842>) [纷享销客AI智能配置开发套件原文，第 846 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:846>)

### 并行受依赖约束

存在至少2个互不依赖任务时可启动多子代理并行，最多8个；同一对象的字段、布局、场景等前后依赖不能并行。并行上限只规定数量边界，不替代任务依赖判断。[纷享销客AI智能配置开发套件原文，第 537 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:537>) [纷享销客AI智能配置开发套件原文，第 545 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:545>) [纷享销客AI智能配置开发套件原文，第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>)

### 按顺序部署并逐项校验

配置资源部署顺序固定为Object、Option Set、Field、Layout、Scene、Layout Rule、Validation Rule、Mapping Rule、Global Variable、Button、APL、PWC；每一步成功后才进入下一步。部署后还要用pull、list、版本号及文件数量等检查确认服务端结果，不能把推送成功直接当作验证完成。[纷享销客AI智能配置开发套件原文，第 568 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:568>) [纷享销客AI智能配置开发套件原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:570>) [纷享销客AI智能配置开发套件原文，第 591 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:591>)

## 怎么用

1. 需求分类和复杂度判断完成后，分别停下等待用户确认。
2. 实施前按技能路径产生对应文档或代码审查产物；APL先编译、分析，PWC完成代码审查、配置说明和人工测试。
3. 远端`push`、`deploy`或配置推送前展示变更清单与命令，取得明确授权；“继续”不能替代发布授权。
4. 按对象配置依赖顺序逐项部署；每步成功后继续，并依据帮助页列出的pull/list/版本/文件数量检查结果。[纷享销客AI智能配置开发套件原文，第 1021 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1021>) [纷享销客AI智能配置开发套件原文，第 568 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:568>)

阶段确认和部署顺序分别衔接需求编排与对象配置，详见[[纷享销客ShareDev需求分类与技能链编排机制]]和[[纷享销客ShareDev对象配置依赖与页面字段可见性机制]]。

## 适用场景

- AI辅助生成或修改CRM对象配置、APL代码、PWC组件/插件时。
- 需求涉及远端`push`、`deploy`或配置发布，需要明确授权和命令预览时。
- 多任务并行或按依赖部署资源，需要避免顺序颠倒时。

## 容易混的点

- 用户在中间阶段确认需求或复杂度，不代表已授权最终部署；部署确认是独立的硬停止点。[纷享销客AI智能配置开发套件原文，第 557 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:557>)
- CLI命令成功、代码审查通过或自动检查通过都不等于人工测试已通过；PWC仍要求用户确认人工测试结果。[纷享销客AI智能配置开发套件原文，第 1061 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1061>)
- 8个是原文给出的子代理最大并行数；能否并行仍取决于对象、文件和阶段依赖。[纷享销客AI智能配置开发套件原文，第 545 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:545>) [纷享销客AI智能配置开发套件原文，第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>)

## 失效边界

不能因用户说“继续”执行远端变更；发布必须得到明确授权。APL在compile/analyze前不能进入发布，PWC自动检查也不能替代人工测试。[纷享销客AI智能配置开发套件原文，第 1019 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1019>) [纷享销客AI智能配置开发套件原文，第 1021 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1021>) [纷享销客AI智能配置开发套件原文，第 1061 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1061>)

原文并行上限为8个子代理；任务依赖尚未判断清楚时不能用上限代替依赖判断。原文规定配置资源必须按12类资源次序逐项部署，这些次序来自该帮助页，其他部署方式和当前平台差异尚未核验。[纷享销客AI智能配置开发套件原文，第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>) [纷享销客AI智能配置开发套件原文，第 568 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:568>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-AI智能配置开发套件]]；[原文第 551 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:551>) | 三个阶段硬停止点及确认要求 | EXTRACTED |
| [原文第 537 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:537>) [原文第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>) | 并行前提和上限 | EXTRACTED |
| [原文第 568 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:568>) [原文第 591 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:591>) | 部署顺序及逐项验证 | EXTRACTED |
| [原文第 1019 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1019>) [原文第 1061 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1061>) | APL审查前置和PWC人工测试边界 | EXTRACTED |

## 相关

- [[纷享销客AI智能配置开发套件]]
- [[纷享销客ShareDev需求分类与技能链编排机制]]
- [[纷享销客ShareDev对象配置依赖与页面字段可见性机制]]
- [[纷享销客ShareDev工程初始化与CLI安装方法]]
- [[纷享销客-AI智能配置开发套件]]
- [[纷享销客]]
- [[纷享销客-AI智能配置开发套件]]
