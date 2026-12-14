---
type: concept
title: 纷享销客智能下单Agent采购资料解析与交易单据生成机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-智能下单Agent.md]
tags: [纷享销客, 智能下单Agent, 采购资料解析, 字段映射, 多轮确认, 二次编辑, 交易单据生成]
---
# 纷享销客智能下单Agent采购资料解析与交易单据生成机制

> 把非结构化采购资料转成交易对象草稿；出现歧义时由用户确认和编辑，最终由用户提交。

## 是什么

本文说明的智能下单Agent机制，从合同、采购订单、截图、表格、聊天记录等采购资料中识别业务字段，再按企业对象模型映射到订单、合同或明细对象。这个过程包含识别、歧义澄清、单据预览/二次编辑和用户提交几个不同阶段，并非识别成功后自动建单。[智能下单Agent原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:24>) [智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>)

## 有什么用

使用者可从客户已发送的合同、PO、订单附件或聊天资料中抽取采购意图、产品、数量、客户和交付信息，减少将原始资料手工抄入交易对象的步骤。原文列出的目标对象包括订单、合同、报价单等；实际选项按企业对象模型和业务目标确定。[智能下单Agent原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:32>) [智能下单Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:159>)

## 怎么运作

1. 使用者上传合同、截图、Excel、PDF等资料；多个附件可一起提交，并可在线预览附件内容和页数，以核对所给资料是否完整。[智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:139>)
2. 系统尝试识别产品、数量、客户信息和交付要求，并按企业对象模型映射订单、合同及明细字段。材料举例展示开票名称等企业字段，但没有说明底层识别架构。[智能下单Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:146>) [智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>)
3. 如果出现相似信息或不确定内容，系统通过多轮对话请用户选择或补充；截图展示相似产品名称的澄清选择。这是人工确认节点，不等同于审批。[智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>)
4. 信息确认后，使用者指定订单、合同等目标单据；系统把抽取结果带入单据新建/编辑页面，用户可二次确认或修改。截图中的销售订单状态提示待用户确认。[智能下单Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:159>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>)
5. 用户提交后系统返回创建结果，支持继续复制、催办、审批或转单。帮助页列出商机到报价、报价到合同/订单、合同到订单等流转例子；这些是可用路径示例，不是每笔业务必须经过的固定状态机。[智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>) [智能下单Agent原文，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:165>)

![上传采购资料并预览文件内容](../assets/fxiaoke-help/smart-order-agent-image-04.png)
截图中可见合同在线预览和页数，用于核对上传的资料。

![相似产品信息的多轮澄清](../assets/fxiaoke-help/smart-order-agent-image-07.png)
对话要求用户在相似商品名称之间选择，展示不确定信息由用户确认的交互。

![等待用户确认的订单卡片](../assets/fxiaoke-help/smart-order-agent-image-08.png)
新建销售订单预览卡显示待用户确认状态；不代表订单已提交。

![销售订单二次编辑界面](../assets/fxiaoke-help/smart-order-agent-image-09.png)
订单表单显示客户、付款方式、折扣、金额、日期等字段，并提供识别草稿用于核对。

![创建成功的订单结果卡](../assets/fxiaoke-help/smart-order-agent-image-10.png)
创建结果画面显示单号及订单明细，并提示订单金额按系统价目表计算；仅证明该帮助页展示的界面状态。

## 怎么用

在确认采购资料属于交易执行任务后，上传文件并先核对预览内容；让Agent抽取后检查商品、数量、客户和交付信息。若出现相近商品或信息缺失，先回答澄清问题；进入新建/编辑页后再检查字段和企业已有页面逻辑，最终由使用者决定是否提交。[智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>)

## 适用场景

适用于客户已经发来合同、PO、截图、Excel或其他采购资料，需要将信息整理并录入订单、合同等交易对象的场景。帮助页还列举多语种资料、多个聊天截图和格式不统一的客户附件。[智能下单Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:43>) [智能下单Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:44>) [智能下单Agent原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:45>)

## 容易混的点

- 资料识别结果与正式单据不是同一状态：先有抽取/概要卡，再进入编辑确认，提交后才由系统返回创建结果。[智能下单Agent原文，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:153>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>)
- 这里的用户澄清用于选择相似信息或补齐歧义，不是审批。审批仅作为单据提交后的后续流转选项出现。[智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>)
- 本机制与消费品访销中的语音/文本下单存在相似名称，但后者主要匹配业代口述/粘贴的商品信息并展示商品行；本页描述的是采购文档抽取、单据编辑、提交和创建结果。两篇材料不互相证明对方的状态与能力。[智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>) [消费品AI访销大脑原文，第 128 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/4feb/fdef-消费品AI访销大脑/article.md:128>) [[纷享销客AI语音与文本下单的意图匹配机制]]

## 失效边界

- 当资料存在相似商品、歧义或缺失字段时，未经人工澄清就继续生成会有错录风险；帮助页描述多轮确认机制，但未给识别准确率、错误率或失败重试条件。[智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:255>)
- 如果企业需要留存的字段不在订单、合同或订单产品对象中，应先完成对象字段设计；否则无法从本文推出该字段会自动落库。[智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>)
- 原文没有说明系统如何处理识别失败、重复提交、部分单据生成失败或接口中断；这些需在实际租户/版本中核验。

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [智能下单Agent原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:24>) [智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>) | 输入资料、识别目标和按企业对象映射字段。 | EXTRACTED |
| [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) | 歧义信息多轮澄清和单据页二次确认/编辑。 | EXTRACTED |
| [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>) | 用户提交后返回创建结果以及复制、催办、审批或流转。 | EXTRACTED |
| [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:255>) | 人工澄清条件与减少录单风险的原因。 | EXTRACTED |

## 相关

- [[纷享销客-智能下单Agent]]
- [[纷享销客智能下单Agent]]
- [[纷享销客智能下单Agent企业字段与Know-How配置机制]]
- [[纷享销客智能下单Agent采购资料转交易单据方案]]
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]
- [[纷享销客AI语音与文本下单的意图匹配机制]]
- [[纷享销客销售对象与交易链]]
