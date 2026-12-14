---
type: concept
title: 纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-商机赢单教练Agent.md]
tags: [纷享销客, 商机赢单教练, 行业Know-How, 企业所属行业, 业务场景, 规则匹配, 通用标准]
---
# 纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制

> 商机评分和诊断会先按租户行业及Know-How规则确定判断口径；缺少行业专属标准时回退通用标准并在结果中说明。

## 是什么

这是商机赢单教练Agent为不同企业行业选择评分和诊断标准的规则匹配机制。帮助页称标准由远端Know-How库动态加载；执行前读取租户所属行业，再获取对应行业规则。[商机赢单教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:125>)

## 有什么用

行业规则影响商机质量评估、风险识别和建议的组织方式。不同企业可按自身行业业务特征维护专属规则，避免把一套固定模板用于所有行业；当前资料只说明规则会影响标准和结果，没有提供匹配准确率或实际经营效果数据。[商机赢单教练Agent原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:123>) [商机赢单教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:125>)

## 怎么运作

1. Agent读取租户所属行业，并在Know-How库中加载对应评分模型和诊断规则。[商机赢单教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:125>)
2. 原文称规则匹配通常依赖企业所属行业、业务场景和Know-How核心主题；匹配到的规则作为评分和诊断依据。[商机赢单教练Agent原文，第 672 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:672>) [商机赢单教练Agent原文，第 674 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:674>) [商机赢单教练Agent原文，第 675 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:675>)
3. 如果行业尚未配置专属标准，系统降级使用通用标准并在结果中标注；帮助页说明这种结果的针对性会下降。[商机赢单教练Agent原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:127>) [商机赢单教练Agent原文，第 234 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:234>)

图示把卖方企业Know-How、行业Know-How和通用Know-How画成分层回退路径；图中体现层级兜底，不足以证明同层多条规则之间的优先级算法。![行业Know-How分层与通用兜底](../assets/fxiaoke-help/商机赢单教练Agent/image-01.png)

## 怎么用

管理员先在业务洞察Agent设置中维护公司服务形态；如行业信息缺失或不正确，帮助页提示结果可能退回通用标准。维护企业专属Know-How时，行业名称要与公司服务形态中的行业名称一致；完成后从ShareAgent发起评分或诊断，核对结果是否命中预期行业规则。[商机赢单教练Agent原文，第 232 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:232>) [商机赢单教练Agent原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:264>) [商机赢单教练Agent原文，第 294 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:294>)

## 适用场景

适用于商机评分、综合诊断和竞争、决策链、需求专项分析需要采用行业或企业判断口径的情形。产品能力与不适用任务见[[纷享销客商机赢单教练Agent]]；具体评分参考样例与默认边界见[[纷享销客商机赢单教练的商机评分与推进建议机制]]。

## 容易混的点

- 行业设置决定系统查找哪类规则；企业专属Know-How是管理员维护的规则内容。帮助页要求行业目录名称与公司服务形态名称一致，但没有说明更细的冲突优先级。[商机赢单教练Agent原文，第 236 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:236>) [商机赢单教练Agent原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:264>)
- 通用标准是缺少当前行业专属标准时的兜底，并非表示所有租户均使用同一已核验模型。[商机赢单教练Agent原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:127>)

## 失效边界

行业未正确设置或Know-How中没有与行业、业务场景及核心主题相符的规则时，结果可能使用通用标准，针对性下降。原文未给出同层规则冲突的优先顺序、规则版本/生效时间、配置校验错误提示或回滚方式；这些不能由分层图推断。[商机赢单教练Agent原文，第 234 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:234>) [商机赢单教练Agent原文，第 675 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:675>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-商机赢单教练Agent]]：行业规则加载与回退见[商机赢单教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:125>)、[商机赢单教练Agent原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:127>)；业务场景与核心主题匹配见[商机赢单教练Agent原文，第 672 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:672>)、[商机赢单教练Agent原文，第 675 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:675>)。 | 本页标注日期2026-08-11的帮助文档描述；未验证当前租户配置或状态。 |

## 相关

- [[纷享销客商机赢单教练Agent]]
- [[纷享销客商机赢单教练企业Know-How条目组织机制]]
- [[纷享销客商机赢单教练的商机评分与推进建议机制]]
- [[纷享销客商机赢单教练商机诊断参考方案]]
