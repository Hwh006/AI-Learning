---
type: comparison
title: 纷享销客ShareDev映射规则与转换规则职责边界
comparison_type: partition
sources: [wiki/sources/纷享销客-AI智能配置开发套件.md]
status: draft
tags: [纷享销客, ShareDev, Mapping Rule, Convert Rule, 字段回填, 推拉单, 合单, 字段映射]
---
# 纷享销客ShareDev映射规则与转换规则职责边界

> Mapping Rule面向直接字段回填；Convert Rule面向包含场景、策略、合单或回写逻辑的完整推拉单流程。

## 对比表

| 维度 | Mapping Rule | Convert Rule | 判据 |
|---|---|---|---|
| 主要对象关系 | 源对象到目标对象的字段映射 | 源单到目标单的转换 | 配置目标是字段关系还是单据转换流程。[纷享销客AI智能配置开发套件原文，第 758 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:758>) [纷享销客AI智能配置开发套件原文，第 770 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:770>) |
| 直接字段回填 | 支持，帮助页示例为线索转客户字段映射 | 可作为复杂转换的映射组成 | 只需字段值配对和回填时优先Mapping Rule。[纷享销客AI智能配置开发套件原文，第 1079 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1079>) |
| 场景/策略 | 不支持 | 支持 | 需要按场景或策略改变单据转换逻辑时使用Convert Rule。[纷享销客AI智能配置开发套件原文，第 1075 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1075>) |
| 合单依据 | 不支持 | 支持 | 需要依据合单规则组合单据时使用Convert Rule。[纷享销客AI智能配置开发套件原文，第 1076 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1076>) |
| 回写逻辑 | 不支持 | 支持 | 需要在转换后回写源单等数据时使用Convert Rule。[纷享销客AI智能配置开发套件原文，第 1077 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1077>) |
| 复杂度与范围 | 简单直接的映射规则 | 较复杂的完整推拉单流程 | 具体场景按单据转换逻辑是否超出直接字段回填来判断。[纷享销客AI智能配置开发套件原文，第 1078 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1078>) |

## Mapping Rule的适用边界

配置源对象到目标对象的字段映射、选项对应或从对象映射时使用；帮助页的示例包括线索转客户的公司名称和电话字段回填。源、目标对象需要已存在，且部分引用、计算、统计或自增编号等字段类型不支持映射。[纷享销客AI智能配置开发套件原文，第 704 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:704>) [纷享销客AI智能配置开发套件原文，第 1079 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1079>)

## Convert Rule的适用边界

源单到目标单的转换需要场景/策略、合单、回写、关闭或超额检查等能力时，使用Convert Rule。帮助页将其定位为较复杂的推拉单流程；原文没有提供可量化复杂度阈值，因此不把“复杂”解释成单一字段数量门槛。[纷享销客AI智能配置开发套件原文，第 770 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:770>) [纷享销客AI智能配置开发套件原文，第 1075 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1075>) [纷享销客AI智能配置开发套件原文，第 1079 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1079>)

## 边界规则

先确认需求是否仅是已有源对象到目标对象的直接字段配对与回填；若是，Mapping Rule适用。若还要按业务场景或策略转换单据、合单、回写、关闭或检查超额，则属于Convert Rule职责。若所需规则不在文档列明的功能内，需进一步查当前CLI/产品文档，不应从这一区分外推出支持能力。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 主要对象关系 | [纷享销客AI智能配置开发套件原文，第 758 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:758>) [纷享销客AI智能配置开发套件原文，第 770 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:770>) | EXTRACTED |
| 直接字段回填 | [纷享销客AI智能配置开发套件原文，第 1079 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1079>) | EXTRACTED |
| 场景/策略 | [纷享销客AI智能配置开发套件原文，第 1075 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1075>) | EXTRACTED |
| 合单依据 | [纷享销客AI智能配置开发套件原文，第 1076 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1076>) | EXTRACTED |
| 回写逻辑 | [纷享销客AI智能配置开发套件原文，第 1077 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1077>) | EXTRACTED |
| 复杂度与范围 | [纷享销客AI智能配置开发套件原文，第 1078 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1078>) [纷享销客AI智能配置开发套件原文，第 1079 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1079>) | EXTRACTED |

## 相关

- [[纷享销客ShareDev对象配置依赖与页面字段可见性机制]]
- [[纷享销客ShareDev需求分类与技能链编排机制]]
- [[纷享销客AI智能配置开发套件]]
- [[纷享销客]]
- [[纷享销客-AI智能配置开发套件]]
