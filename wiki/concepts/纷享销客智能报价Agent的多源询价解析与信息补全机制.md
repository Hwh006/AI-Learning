---
type: concept
concept_type: 机制
title: 纷享销客智能报价Agent的多源询价解析与信息补全机制
tags: [纷享销客, 智能报价Agent, 多模态询价, 附件解析, 条件补充]
sources: [sources/纷享销客-智能报价Agent.md]
status: draft
version: 1
searchable: true
---
# 纷享销客智能报价Agent的多源询价解析与信息补全机制

> 智能报价Agent接收文字、语音和附件询价；当客户、区域等关键信息不足时，提示用户补齐后再给出价格建议。

## 是什么

这是一种把销售收到的多种询价素材转成可用于报价判断的输入，并通过补问完善客户、区域等条件的交互机制。材料支持文字、语音、图片、截图、Word、PDF和邮件等入口；并未描述底层OCR或解析架构。[[纷享销客-智能报价Agent]]

## 有什么用

销售可以直接输入产品和数量，也可以上传聊天截图、采购附件或邮件，减少人工转录询价内容的步骤。若现有信息不足以判断适用价格条件，系统提示补充客户、区域或其他关键条件；补充客户后可继续匹配更适合的价目表价格。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>) [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>)

## 怎么运作

1. 从ShareAgent智能体入口选择智能报价Agent，或输入报价相关指令由系统自动路由。[智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>) [智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>)
2. 用户提供产品名称、数量、客户类型和区域信息，也可上传聊天截图、采购附件或邮件。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>)
3. Agent根据已提供信息尝试匹配价格；缺少关键条件时提出补充要求。[智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>) [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>)
4. 用户补充客户信息后，系统可进一步匹配更适合的价目表价格，再由用户查看建议。[智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>)

![文字询价输入示例](../assets/fxiaoke-help/智能报价Agent/image-03.png)
实际查看图3：对话框中用户输入两种机器人产品的查价问题，作用是展示自然语言询价入口。

![询价信息补充与价格建议](../assets/fxiaoke-help/智能报价Agent/image-04.png)
实际查看图4：回复区展示结构化价格建议并提示核验AI生成信息；说明系统给出建议结果，不代表价格已审批或成交。

## 怎么用

组织询价时可优先提供产品名称、数量、客户类型与区域；若来源是聊天、邮件或采购附件，可上传原始材料。收到补问后补全客户、区域或产品信息，再重新查看价格建议。此处是帮助页描述的用户操作，不表示每类素材均可无误解析。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>) [智能报价Agent原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:176>)

## 适用场景

适用于销售从聊天、邮件、语音或附件收到询价，需要先完成产品/数量理解，并通过客户、区域等上下文进一步明确价格判断条件的场景。智能报价Agent用于询价阶段，正式采购资料转订单或合同的任务边界见[[纷享销客智能下单Agent与智能报价Agent的适用边界]]。

## 容易混的点

- 多种输入格式是帮助页列出的支持范围，不等于所有字段可自动识别或无需人工核验。[智能报价Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:239>)
- 输入解析和价格匹配是前后衔接但不同的问题；规则依据见[[纷享销客智能报价Agent的价格匹配与企业规则机制]]。
- 截图中出现的客户与金额属于界面示例，不能当作真实客户报价。

## 失效边界

帮助页没有说明格式识别准确率、必填字段的完整清单、无法识别后的错误处理、跨轮上下文保留规则或底层解析技术；也没有证明用户补充客户信息后必然存在专属价目表。遇到价目表或区域策略适用疑问，应按企业价格规则单独核验。[智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>)

## 来源与证据

| 来源与位置 | 支持的断言 | 置信度 |
|---|---|---|
| [智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>)、[智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>)、[智能报价Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:239>) | 输入条件、聊天/附件材料及支持格式 | EXTRACTED |
| [智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>)、[智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>)、[智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>) | 规则匹配、信息不足补充与客户条件补全 | EXTRACTED |
| [智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>)、[智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>) | ShareAgent选择入口与指令路由 | EXTRACTED |

## 相关

- [[纷享销客智能报价Agent]]
- [[纷享销客-智能报价Agent]]
- [[纷享销客智能报价Agent的价格匹配与企业规则机制]]
- [[纷享销客智能报价Agent询价到报价单生成参考方案]]
- [[纷享销客ShareAgent]]
