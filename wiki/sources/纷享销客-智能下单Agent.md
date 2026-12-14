---
type: source
title: 纷享销客-智能下单Agent
source_path: raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md
sha256: 50d3e029aa811d8a774a08aff4e3efacbd2f00b29240659b946094a94910a0b8
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-10
status: draft
tags: [纷享销客, 智能下单Agent, 采购资料, 交易单据, 人工确认, 企业Know-How, 外部文章]
---
# 纷享销客-智能下单Agent

## 核心观点

帮助中心页标注日期为2026-08-11，介绍智能下单Agent将采购合同、PO、截图、Excel、聊天内容等转为CRM交易单据的定位。流程涉及资料上传与预览、抽取字段、对歧义信息进行多轮确认、选择目标单据、在新建/编辑页面二次确认并由用户提交；提交后返回创建结果并可继续复制、催办、审批或转单。企业需准备对象字段及必要的专属规则。原文称只判断报价时应使用智能报价Agent，但没有展开该Agent的能力。

## 证据摘录

- 「智能下单 Agent 用于把非结构化采购资料转成结构化业务单据。」[智能下单Agent原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:7>)
  可用于支持：产品定位为采购资料转交易单据。
- 「它适合放在交易确认之后的执行环节」[智能下单Agent原文，第 8 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:8>)
  可用于支持：下单Agent处理的是交易确认后的执行任务。
- 「当业务重点是“价格怎么报”，应先使用智能报价 Agent。」[智能下单Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:57>)
  可用于支持：询价报价与交易资料录单的任务边界，不支持智能报价Agent的其他能力。
- 「若存在相似信息或不确定内容，系统会通过多轮交互请求确认。」[智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>)
  可用于支持：相似或不确定信息触发多轮人工确认。
- 「系统会将识别结果带入单据页面，供用户二次确认或编辑。」[智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>)
  可用于支持：识别后进入单据页二次编辑，不是自动提交。
- 「用户提交后，系统会返回创建结果，并支持继续复制、催办、审批或后续流转。」[智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>)
  可用于支持：用户提交后返回结果和后续操作范围。
- 「若没有，则需要在对象中新增字段。」[智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>)
  可用于支持：Agent写入前的对象字段准备条件。
- 「管理员可以通过导入技能或 AI 创建技能的方式，补充特殊提取逻辑和后续业务动作。」[智能下单Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:226>)
  可用于支持：管理员使用技能中心扩展提取或后续处理规则；不支持底层协议推断。
- 「建议选择几份典型但低风险的真实资料进行测试。」[智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>)
  可用于支持：配置后用低风险样本进行验证。

## 主题事实

### 产品定位与范围

智能下单Agent定位于交易确认后的执行，把非结构化采购资料转成结构化交易单据。帮助页列出合同、PO、截图、Excel、聊天记录等来源，并将订单、合同、报价单等作为目标对象示例；不适用场景包括只判断价格的询价、简单统计和与交易单据无关的客户经营问题。[智能下单Agent原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:7>) [智能下单Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:14>) [智能下单Agent原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:53>) [智能下单Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:57>)

### 资料到单据的步骤

使用者可在ShareAgent新建会话并选择智能下单Agent，也可上传资料、输入指令让系统匹配Agent。资料支持多个附件，上传后可预览内容和页数。识别产品、数量、客户信息和交付要求后，遇到相似或不确定内容会通过多轮交互请求确认；识别确认后再选择目标单据，进入编辑页面二次确认或修改，最后由用户提交。系统随后返回创建结果并支持复制、催办、审批或流转。[智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>) [智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 145 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:145>) [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:159>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>)

### 对象、字段与企业扩展

识别字段按企业对象模型映射到订单、合同和明细对象。管理员要确认需要保存的字段存在；缺失时先加字段，文章以订单或订单产品对象上的“开票名称”为例。特殊产品或客户规则、单据生成后的后续动作建议通过技能中心扩展；原文只说可导入技能或AI创建技能，没有提供技能格式协议或实现细节。配置后用几份典型低风险资料检查字段、对象承接、规则触发及后续流转。[智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>) [智能下单Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:211>) [智能下单Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:229>) [智能下单Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:229>) [智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>) [智能下单Agent原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:238>)

### 页面图片与界面证据

以下图片均为采集到的原图副本。界面信息反映文章所示操作，不证明真实租户数据、识别成功率、后台架构或订单提交以外的状态。

| 图片 | 可见界面与功能作用 |
|---|---|
| ![智能下单Agent界面01](../assets/fxiaoke-help/smart-order-agent-image-01.png) | 新建会话窗口，展示用户发起新对话的入口。 |
| ![智能下单Agent界面02](../assets/fxiaoke-help/smart-order-agent-image-02.png) | ShareAgent的Agent选择列表中可选择智能下单Agent，说明会话入口可指定处理Agent。 |
| ![智能下单Agent界面03](../assets/fxiaoke-help/smart-order-agent-image-03.png) | 系统文件选择窗口列出合同、Excel、PDF和图片等文件，显示可选择多个不同格式采购资料。 |
| ![智能下单Agent界面04](../assets/fxiaoke-help/smart-order-agent-image-04.png) | 合同在线预览页，显示文档内容和页数，帮助上传者检查附件是否完整。 |
| ![智能下单Agent界面05](../assets/fxiaoke-help/smart-order-agent-image-05.png) | 会话中先请求查看附件，系统以识别概要卡片返回合同关键信息。 |
| ![智能下单Agent界面06](../assets/fxiaoke-help/smart-order-agent-image-06.png) | 抽取信息详情表与对话操作入口并列，用户可指示目标为销售订单。 |
| ![智能下单Agent界面07](../assets/fxiaoke-help/smart-order-agent-image-07.png) | 对话围绕两个相近商品名称追问用户选择，展示相似项需要澄清；画面包含继续/跳过类交互。 |
| ![智能下单Agent界面08](../assets/fxiaoke-help/smart-order-agent-image-08.png) | 新建销售订单预览卡显示识别字段，状态提示等待用户确认。 |
| ![智能下单Agent界面09](../assets/fxiaoke-help/smart-order-agent-image-09.png) | 销售订单编辑表单包含客户、付款方式、折扣、金额和日期等字段，并与识别草稿并列供核对。 |
| ![智能下单Agent界面10](../assets/fxiaoke-help/smart-order-agent-image-10.png) | 创建成功结果显示单号、日期、金额和产品行；界面提示合同价与CRM价目表不同，订单金额按系统价目表计算并提醒调价需告知用户。 |
| ![智能下单Agent界面11](../assets/fxiaoke-help/smart-order-agent-image-11.png) | 已创建订单的结果卡片保留同一单据信息，并显示分享图标，支持从结果页继续分享/复制。 |
| ![智能下单Agent界面12](../assets/fxiaoke-help/smart-order-agent-image-12.png) | CRM销售订单对象字段管理界面，列出“开票名称”等字段以及字段类型、API名称和“设置权限”等操作入口。 |
| ![智能下单Agent界面13](../assets/fxiaoke-help/smart-order-agent-image-13.png) | ShareAgent技能中心列出已有多模态订单预处理技能，并展示创建技能入口可选AI创建或导入。 |
| ![智能下单Agent界面14](../assets/fxiaoke-help/smart-order-agent-image-14.png) | 技能助手对自定义产品别名给出转为标准产品的建议，并提示后续继续交易流程；画面是技能配置交互，不证明后台实现协议。 |

## 素材的可用边界

本页对应帮助中心文章标注日期2026-08-11，支持说明该日期材料中可见的产品定位、使用流程、配置入口与界面。不能据此断言当前版本状态、实际客户采用率、识别准确率、节省时间、自动审批能力或底层OCR/Agent Skills架构。图中的客户、合同、产品、金额和订单号是界面样例，不代表真实租户业务数据。页面虽描述用户提交后系统返回创建结果，但不提供失败重试、接口契约或库存/结算后续事实。本文仅提及智能报价Agent适用于“价格怎么报”，队列中其他材料尚未核读，不据此判断其余能力。

## 素材中的定位

- [[纷享销客智能下单Agent]]：本文中的具名Agent定位与交易资料录单范围。
- [[纷享销客智能报价Agent]]：本文仅说明询价阶段的价格报价入口。
- [[纷享销客ShareAgent]]：会话创建及Agent选择界面入口。
- [[纷享销客智能下单Agent采购资料解析与交易单据生成机制]]：资料解析、字段映射、多轮确认、二次编辑、用户提交和结果边界。
- [[纷享销客智能下单Agent企业字段与Know-How配置机制]]：企业对象字段、技能中心扩展和配置验证。
- [[纷享销客智能下单Agent采购资料转交易单据方案]]：本篇可指认的产品使用与配置实例。
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]：按任务阶段选择报价与录单入口。

## 相关

- [[纷享销客]]
- [[纷享销客销售对象与交易链]]
- [[纷享销客AI语音与文本下单的意图匹配机制]]
