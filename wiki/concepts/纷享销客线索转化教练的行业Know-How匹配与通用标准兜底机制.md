---
type: concept
title: 纷享销客线索转化教练的行业Know-How匹配与通用标准兜底机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-线索转化教练Agent帮助页-20260810.md]
tags: [纷享销客, 线索转化教练, 行业Know-How, 企业服务形态, 规则匹配, 通用标准兜底]
---
# 纷享销客线索转化教练的行业Know-How匹配与通用标准兜底机制
> 线索转化教练按租户行业读取专属评分与诊断规则；行业专属标准缺失时回退通用标准并说明。

## 是什么

这是线索转化教练为评分和诊断确定判断口径的规则选择机制。系统先读取企业所属行业，再从远端Know-How库读取该行业的评分模型和诊断规则；帮助页还将企业所属行业、业务场景和Know-How核心主题列为匹配依赖。没有正确配置行业或尚无专属标准时，结果可能使用通用标准并标注。[线索转化教练Agent原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:108>) [线索转化教练Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:112>) [线索转化教练Agent原文，第 755 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:755>)

## 有什么用

行业规则决定线索评分依据和诊断输出口径。企业可将自己的评分模型、行业术语、业务方法和报告格式放进适用Know-How，避免所有行业按一套固定规则判断；若未设置行业专属标准则以通用标准兜底，但针对性降低。[线索转化教练Agent原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:106>) [线索转化教练Agent原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:242>) [线索转化教练Agent原文，第 215 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:215>)

## 怎么运作

1. 在业务洞察Agent设置中读取租户公司服务形态/所属行业。
2. 按企业行业、业务场景与Know-How核心主题查找适用规则。
3. 匹配到行业专属规则时，以该规则进行评分与诊断。
4. 当前行业没有专属标准时使用通用标准，并在结果里说明；帮助页称结果针对性下降。[线索转化教练Agent原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:108>) [线索转化教练Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:112>) [线索转化教练Agent原文，第 757 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:757>)

原文列明的是匹配所依赖的三个维度，没有说明多条同层规则如何排序、规则版本如何生效或冲突时采用什么算法。不要把帮助页的“动态加载”扩大解释为未公开的检索实现。

## 怎么用

配置Know-How时，把行业规则放在租户行业下的业务场景目录，并保持目录行业名称与“公司服务形态”配置一致。条目用核心主题说明用途和读取场景，正文填写评分流程、诊断规则和输出要求。配置后发起线索评分/诊断请求，确认结果命中预期行业规则；若不符，先核对行业名、目录路径、核心主题和场景。[线索转化教练Agent原文，第 254 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:254>) [线索转化教练Agent原文，第 261 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:261>) [线索转化教练Agent原文，第 274 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:274>) [线索转化教练Agent原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:282>) [[纷享销客线索转化教练配置与验证方法]]

## 适用场景

当预设Know-How不符合企业销售方法、行业术语或报告口径，或需要确认结果是否按租户行业规则生成时，适用本机制。若行业或规则目录命名未对齐，系统可能使用通用标准；具体验证操作见[[纷享销客线索转化教练配置与验证方法]]。

## 容易混的点

- 租户行业/公司服务形态是匹配上下文；企业Know-How是规则内容，两者有关联但不是同一个配置项。
- 通用标准是专属标准缺失时的回退，不代表所有租户已配置同一套规则。
- 客户经营教练的领域/行业/客户私有规则和商机赢单教练的商机标准有不同业务对象；只复用“按上下文匹配、缺失时回退”的共通解释，不把其对象规则写成线索教练配置内容。[[纷享销客客户经营教练的Know-How分层匹配机制]] [[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]

## 失效边界

行业名称未维护，或Know-How目录行业名与公司服务形态不一致时，可能无法匹配企业规则并退回通用标准，结果针对性下降。帮助页没有说明目录冲突处理、同层规则优先级、版本生效、发布审批或回滚方式；不得由图示替这些机制补全。[线索转化教练Agent原文，第 215 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:215>) [线索转化教练Agent原文，第 254 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:254>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-线索转化教练Agent帮助页-20260810]]：行业规则动态加载与通用标准回退见[线索转化教练Agent原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:108>)、[线索转化教练Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:112>)；场景与核心主题匹配说明见[线索转化教练Agent原文，第 755 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/ff2b/5d13-线索转化教练-Agent/article.md:755>)。 | 仅描述帮助页能力与配置要求，不说明当前租户状态或未公开匹配算法。 |

## 相关

- [[纷享销客-线索转化教练Agent帮助页-20260810]]
- [[纷享销客线索转化教练Agent]]
- [[纷享销客线索转化教练的线索评分与跟进建议机制]]
- [[纷享销客线索诊断的证据分层与跟进策略机制]]
- [[纷享销客线索转化教练配置与验证方法]]
- [[纷享销客线索转化教练线索诊断与配置参考方案]]
