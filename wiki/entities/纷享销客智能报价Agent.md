---
type: entity
title: 纷享销客智能报价Agent
aliases: [智能报价 Agent]
entity_type: 产品
sources: [sources/纷享销客-智能下单Agent.md, sources/纷享销客-智能报价Agent.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [纷享销客, 智能报价Agent, 询价, 价格匹配, 报价单]
---
# 纷享销客智能报价Agent

> 帮助材料将其定位为面向销售团队的询价与价格建议助手，可在用户确认建议后继续生成报价单。

## 是什么

2026-08-10帮助页称智能报价Agent负责把分散询价信息转成报价动作，面向销售团队、销售运营和报价管理场景，覆盖询价信息解析、价格匹配及报价单生成；流程入口经ShareAgent智能体选择或相关指令路由。另一份2026-08-11智能下单Agent帮助页仅把它作为“价格怎么报”的询价阶段入口来区分交易资料录单。两份日期相邻的帮助材料描述范围不同，不据此推断版本变化或当前租户状态。[智能报价Agent原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:4>) [智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>) [智能报价Agent原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:15>) [智能下单Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:57>)

## 关键事实

| 属性 | 已核实内容 | 来源 |
|---|---|---|
| 目标用户与范围 | 面向销售团队、销售运营和报价管理，处理聊天、邮件、附件询价，并联动价格规则生成后续单据。 | [智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>) [智能报价Agent原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:18>) |
| 输入与匹配 | 帮助页列出文字、语音、图片、截图、Word、PDF、邮件等素材；价格建议尝试匹配价目表、可售范围和营销政策，条件不足时会提示补充。 | [智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>) [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:239>) |
| 用户确认边界 | 满意的价格建议可继续生成报价单，并进入编辑页最后确认；截图中的报价卡片仍显示待用户确认。 | [智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) [智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>) |
| 询价与录单边界 | 智能下单Agent帮助页建议“价格怎么报”时使用智能报价Agent；本帮助页补充正式采购资料转订单或合同的阶段边界。 | [智能下单Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:57>) [智能报价Agent原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:253>) |

## 素材中的定位

- [[纷享销客-智能报价Agent]]：2026-08-10帮助页给出的产品定位与完整操作范围。[智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>)
- [[纷享销客-智能下单Agent]]：2026-08-11帮助页提及的询价阶段入口边界。[智能下单Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:57>)
- [[纷享销客ShareAgent]]：智能体选择及指令路由入口。[智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>)
- [[纷享销客智能报价Agent的多源询价解析与信息补全机制]]：支持输入及缺失信息补充。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>)
- [[纷享销客智能报价Agent的价格匹配与企业规则机制]]：价格条件、企业规则和技能扩展。[智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>)
- [[纷享销客智能报价Agent询价到报价单生成参考方案]]：销售询价到报价单编辑确认的流程。[智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>)

## 出现记录

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-智能下单Agent]] | 仅在其交易资料转单据的能力边界中，将智能报价Agent列为价格报价阶段入口；当时未展开报价流程。 | [智能下单Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:57>) |
| [[纷享销客-智能报价Agent]] | 帮助页标注日期为2026-08-10，描述报价Agent的询价输入、价格建议、企业规则和报价单生成入口；未证明当前租户开通状态。 | [智能报价Agent原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:4>) [智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>) [智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) |

## 生命周期

当前租户状态：未知。已核读的两份帮助页分别标注2026-08-10和2026-08-11；它们能描述对应页面中的功能范围，但不说明当前租户是否已开通、是否仍在售或后续是否变更。队列中其他尚未核读材料尚待核验，不据此判断其是否提及该产品。

## 相关

- [[纷享销客-智能报价Agent]]
- [[纷享销客-智能下单Agent]]
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]
- [[纷享销客ShareAgent]]
- [[纷享销客智能报价Agent的多源询价解析与信息补全机制]]
- [[纷享销客智能报价Agent的价格匹配与企业规则机制]]
- [[纷享销客智能报价Agent询价到报价单生成参考方案]]
