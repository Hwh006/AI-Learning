---
type: concept
title: 纷享销客客户经营教练的Know-How分层匹配机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-客户经营教练Agent帮助页-20260811.md]
tags: [纷享销客, 客户经营教练, Know-How, 领域规则, 行业规则, 企业私有规则, 规则回退]
---
# 纷享销客客户经营教练的Know-How分层匹配机制

> 客户经营教练按领域、行业和客户私有三层组织评分与诊断规则，运行时优先采用更贴近企业的规则，缺失时回退并在结果中说明。

## 是什么

这是客户经营教练选择评分标准、诊断规则和输出要求的分层匹配机制。它包含领域通用底座、行业专属增强和客户私有化规则；帮助页称系统先识别租户行业，再从Know-How库拉取相应评分模型和诊断规则。[客户经营教练Agent原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:117>) [客户经营教练Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:119>)

## 有什么用

分层使默认规则与企业自有判断口径共同参与客户评分和经营诊断；企业可以把已有客户分层、准入标准和经营方法整理为私有Know-How。该规则选择机制与[[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]相似地使用行业信息和回退，但对象、场景和私有规则范围不同，不能把商机规则当作客户教练配置步骤。[客户经营教练Agent原文，第 245 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:245>) [客户经营教练Agent原文，第 298 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:298>)

## 怎么运作

- 领域层提供通用规则底座。
- 行业层针对行业提供评分和诊断增强。
- 客户私有化层承接企业自己的评分标准和经营方法。
- 运行时优先匹配更贴近企业的规则；缺失时按层级降级到通用标准，并在结果里说明。[客户经营教练Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:119>) [客户经营教练Agent原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:123>)

![图示划分领域、行业及客户私有化Know-How层次，显示按贴近企业程度匹配和缺失回退；不能从图推断同层冲突处理或检索算法。](../assets/fxiaoke-help/客户经营教练Agent/image-02.png) [客户经营教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:125>)

## 怎么用

管理员先维护租户所属行业；企业规则放入对应行业下的业务场景目录，并确保行业名与公司服务形态配置一致。填写Know-How的场景、核心主题和正文时，明确其使用场景和调用时机。配置后通过实际客户评分/诊断核对是否命中预期规则。具体步骤见[[纷享销客客户经营教练配置与验证方法]]。[客户经营教练Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:229>) [客户经营教练Agent原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:253>) [客户经营教练Agent原文，第 274 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:274>)

## 适用场景

适用于需统一客户价值、准入、经营健康、客户风险和诊断输出口径的场景。行业缺失或企业规则不足时可退回通用标准，但针对性下降；这不是无条件保证每个企业规则都能命中。[客户经营教练Agent原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:282>) [客户经营教练Agent原文，第 227 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:227>)

## 容易混的点

- 租户所属行业是匹配条件，企业私有Know-How是企业维护的规则内容，两者需保持行业名称一致但不是同一配置项。
- “更贴近企业优先”是帮助页给出的层级规则；没有说明同一层多条规则的冲突优先级、版本生效和并行调用逻辑。
- 商机赢单教练的行业Know-How页说明其自身商机分析口径，不能将其中细节自动套用于客户经营教练。两者都按业务对象和上下文选规则，具体配置页分别适用于商机和客户。[[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]

## 失效边界

行业名称未维护或与Know-How目录命名不一致时，可能无法命中目标规则，结果回退到通用标准且针对性下降。原文没有说明同层规则冲突、版本回滚、规则测试环境或发布审批机制；这些需另行核实。[客户经营教练Agent原文，第 227 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:227>) [客户经营教练Agent原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:253>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-客户经营教练Agent帮助页-20260811]]：层级和匹配回退见[原文第117行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:117>)；企业规则维护见[原文第245行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d8dd-客户经营教练-Agent/article.md:245>)。 | 日期为2026-08-11的单份帮助页；未验证租户规则库。 |

## 相关

- [[纷享销客-客户经营教练Agent帮助页-20260811]]
- [[纷享销客客户经营教练Agent]]
- [[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]
- [[纷享销客客户经营教练配置与验证方法]]
- [[纷享销客客户经营教练的客户诊断链路机制]]
- [[纷享销客客户经营诊断报告的共享与更新机制]]
- [[纷享销客客户经营教练的客户诊断实例流程]]
