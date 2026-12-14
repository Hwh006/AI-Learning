---
type: concept
title: 纷享销客智能下单Agent企业字段与Know-How配置机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-智能下单Agent.md]
tags: [纷享销客, 智能下单Agent, 对象字段, 订单产品字段, 企业Know-How, 技能中心, 配置验证]
---
# 纷享销客智能下单Agent企业字段与Know-How配置机制

> 先准备业务对象承接字段，再用企业规则补充特殊提取和后续动作，并以低风险资料验证结果。

## 是什么

本文的配置机制由两部分构成：对象字段准备，以及面向企业差异的Know-How扩展。智能下单Agent按企业对象模型映射识别结果；如果关键字段没有在订单、合同或订单产品对象上配置，管理员需先新增字段。特殊产品/客户规则或单据生成后动作可经技能中心扩展。[智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>) [智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>)

## 有什么用

字段准备让被识别的企业信息有可落入的业务对象字段；企业专属提取规则则用于描述标准模板难以覆盖的客户、产品或单据后续动作。它不是要求每家企业都必须新建字段或技能：若直接使用标准字段和标准对象，可较快投入使用。[智能下单Agent原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:201>) [智能下单Agent原文，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:202>)

## 怎么运作

1. 管理员根据资料中的关键信息确认应写入哪个订单、合同或订单产品对象，并检查对象是否已有对应字段；缺失时新增字段。原文以“开票名称”作为字段示例。[智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>) [智能下单Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:211>)
2. 若存在特殊产品提取、客户规则或后续处理动作，可在智能体的技能中心创建扩展。帮助页支持导入技能或AI创建技能两种入口，但不说明其协议、提示词格式、版本治理或执行架构。[智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>) [智能下单Agent原文，第 225 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:225>) [智能下单Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:226>)
3. 配置完成后选几份典型且低风险的真实资料测试，检查关键字段识别、订单/合同对象承接、特殊规则触发和后续流转。[智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>) [智能下单Agent原文，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:237>) [智能下单Agent原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:238>) [智能下单Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:239>)

![订单对象的字段配置](../assets/fxiaoke-help/smart-order-agent-image-12.png)
界面展示CRM销售订单字段列表，可见开票名称、字段类型和API名称，并提供“设置权限”等操作入口。

![技能中心创建扩展技能](../assets/fxiaoke-help/smart-order-agent-image-13.png)
界面列出技能中心已有技能和“创建技能”的导入/AI创建入口。

![技能助手处理特殊产品别名](../assets/fxiaoke-help/smart-order-agent-image-14.png)
界面示例建议将企业自定义产品说法转换为标准产品，并可继续交易流程；只说明画面表达，不据此推断后台执行方式。

## 怎么用

先列出需要从合同、PO或订单附件中识别并保存的字段，再逐项确认字段对应对象与字段是否存在；对特殊产品/客户规则和单据后处理需求，通过技能中心补充企业规则。配置后以典型低风险资料验证字段、对象、规则和后续动作，失败时回到字段或规则定义排查。[智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>) [智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>)

## 适用场景

当企业资料中的关键信息需要落到订单、合同或订单产品对象，或存在特殊产品、客户及后续动作规则时，需要先准备字段或扩展Know-How。使用标准对象/字段且没有特殊规则的企业可按标准配置较快开始使用。[智能下单Agent原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:201>) [智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>)

## 容易混的点

- 企业字段准备决定识别结果可以沉淀到哪个对象字段，不代表系统会自行新增对象字段；字段缺失需要管理员补齐。[智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>)
- 技能中心的“导入技能/AI创建技能”是帮助页中可见的产品配置入口，不能据此认定其遵循某个外部Agent Skills标准或具有特定底层架构。[智能下单Agent原文，第 225 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:225>) [智能下单Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:226>)
- Know-How是企业字段、客户/产品规则和后续处理逻辑的扩展边界，不是要求人工先筛选并通过审批后Agent才工作。[智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>) [智能下单Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:226>)

## 失效边界

如果目标字段未在相应业务对象中准备，本文只支持由管理员补齐字段，不支持“识别后自动创建字段”的说法。[智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>)

原文未提供字段配置失败后的回滚方式、Know-How版本冲突策略、技能发布审核流程或任何识别准确率口径；这些需要在具体租户环境中验证。配置测试建议仅说明使用低风险资料，并未给出样本数量或通过阈值。[智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>) [智能下单Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:211>) | 订单、合同或订单产品对象上的字段确认/补齐规则。 | EXTRACTED |
| [智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>) [智能下单Agent原文，第 225 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:225>) [智能下单Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:226>) | 特殊业务规则进入技能中心扩展的条件和入口。 | EXTRACTED |
| [智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>) [智能下单Agent原文，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:237>) | 低风险资料测试及检查重点。 | EXTRACTED |

## 相关

- [[纷享销客-智能下单Agent]]
- [[纷享销客智能下单Agent]]
- [[纷享销客智能下单Agent采购资料解析与交易单据生成机制]]
- [[纷享销客智能下单Agent采购资料转交易单据方案]]
- [[纷享销客ShareAgent]]
- [[纷享销客销售对象与交易链]]
