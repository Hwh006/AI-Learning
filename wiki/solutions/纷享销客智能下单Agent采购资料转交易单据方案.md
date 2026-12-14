---
type: solution
title: 纷享销客智能下单Agent采购资料转交易单据方案
case_origin: 外部
sources: [sources/纷享销客-智能下单Agent.md]
status: draft
tags: [纷享销客, 智能下单Agent, 采购资料录单, 销售订单, 销售合同, 人工确认]
---
# 纷享销客智能下单Agent采购资料转交易单据方案

> 这份产品操作实例说明使用者如何把客户发来的采购资料转成订单、合同等CRM交易单据，并由管理员预备企业字段和扩展规则。

## 一、这是什么方案

### 业务场景与痛点

客户已经提供合同、PO、截图、Excel订单或聊天资料，需要将其中的采购信息转成订单、合同等结构化交易对象。帮助页列出的痛点是资料来源分散、手工摘抄成本高、订单/合同字段多而容易漏录，以及不同客户资料格式不统一。[外·智能下单Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:43>) [智能下单Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:63>) [智能下单Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:64>) [智能下单Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:65>)

本页整理的是官方帮助材料中的产品操作实例，不是某个已实施客户的效果记录；页面未给出客户、上线过程或实测成效。

### 核心角色与职责

| 角色 | 职责 | 依据 |
|---|---|---|
| 销售、销售运营或订单处理场景中的使用者 | 提供采购资料，查看抽取结果，回答歧义问题，选择目标单据，在单据页二次确认/编辑并提交 | [智能下单Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:14>) [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>) |
| 管理员 | 具备对象管理、字段维护和业务规则扩展权限；提前检查需沉淀字段并配置必要扩展规则 | [智能下单Agent原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:199>) [智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) |

## 二、方案怎么运转

### 业务流程与状态

1. 前置准备：使用者已开通智能下单Agent并准备合同、截图、Excel订单、PO或其他采购资料；管理员确认关键字段和必要扩展规则。[智能下单Agent原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:99>) [智能下单Agent原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:100>) [智能下单Agent原文，第 101 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:101>)
2. 发起会话：使用者在ShareAgent新建会话并选择智能下单Agent，或直接上传资料和输入生成单据指令。[智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>) [智能下单Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:120>)
3. 提供资料：使用者上传一个或多个采购附件；可在线预览内容和页数以检查资料完整性。[智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:137>) [智能下单Agent原文，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:139>)
4. 识别和确认：系统识别产品、数量、客户信息和交付要求；相似或不确定信息触发多轮用户确认。用户还可先要求系统检查附件内容是否识别正确。[智能下单Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:146>) [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:149>)
5. 选择对象并提交：使用者指定订单、销售合同等目标对象；系统将抽取信息带入新建/编辑页供用户二次确认或编辑。由用户提交后，系统返回创建结果。[智能下单Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:159>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>)
6. 创建后续流转：帮助页给出复制、催办、审批以及商机→报价单→合同/订单、合同→订单等例子；材料没有说明这些路径对所有企业均启用。[智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>) [智能下单Agent原文，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:165>) [智能下单Agent原文，第 167 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:167>) [智能下单Agent原文，第 170 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:170>)

![使用者在ShareAgent选择智能下单Agent](../assets/fxiaoke-help/smart-order-agent-image-02.png)
界面展示ShareAgent中的Agent选择入口。

![多种采购资料上传](../assets/fxiaoke-help/smart-order-agent-image-03.png)
文件选择器展示合同、表格、PDF和图片等资料，可一并提交。

![用户确认相似商品](../assets/fxiaoke-help/smart-order-agent-image-07.png)
当两个商品名称相近时，界面要求用户选择，呈现人工澄清节点。

![单据详情二次编辑](../assets/fxiaoke-help/smart-order-agent-image-09.png)
订单表单包含客户、付款方式、折扣、金额和日期等字段，并展示识别草稿。

![系统返回创建成功结果](../assets/fxiaoke-help/smart-order-agent-image-10.png)
成功结果显示订单号、日期和产品行；界面还提示订单金额按系统价目表计算，价格差异需用户留意。

### 关键动作与功能点

| 业务动作 | 系统功能 | 依据 |
|---|---|---|
| 管理员确认订单/合同/订单产品对象上的必需字段，缺失时新增 | 按企业对象模型将识别结果映射到订单、合同及明细字段 | [智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>) [智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:209>) |
| 使用者上传一个或多个资料并核对预览内容 | 支持合同、截图、Excel、PDF等附件上传与在线预览 | [智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:139>) |
| 使用者回答相似商品或不确定字段的确认问题 | 系统通过多轮交互请求确认 | [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) |
| 使用者选择目标单据并二次确认/编辑，最终主动提交 | 系统将识别结果带入单据新建/编辑页面并返回创建结果 | [智能下单Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:159>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>) |

### 数据对象与字段

| 对象 | 已知字段/用途 | 关系和边界 |
|---|---|---|
| 采购资料 | 合同、截图、Excel、PDF、聊天内容等，作为非结构化输入 | 多个附件可一起提交；文章未限定单一模板。[智能下单Agent原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:136>) [智能下单Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:137>) |
| 销售订单、销售合同、报价单 | 识别结果映射至订单、合同和明细对象字段 | 帮助页举出商机→报价单、报价单→合同/订单、合同→订单等常见关系；并不表明所有交易必须走报价或合同。[智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>) [智能下单Agent原文，第 167 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:167>) [智能下单Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:168>) [智能下单Agent原文，第 169 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:169>) [智能下单Agent原文，第 170 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:170>) |
| 订单产品/明细字段 | 原文以开票名称作为需要保存时应补齐的字段例子 | 页面截图可见字段类型、API名称和权限配置；未给出完整字段清单。[智能下单Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:211>) |


## 三、边界与保障

### 异常与逆向流程

原文描述了相似或不确定信息触发多轮确认，这是当前可见的人机兜底路径；它没有说明识别失败、用户无法确认、重复提交或创建失败的重试、撤回与恢复路径。[智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:255>)

创建成功截图显示合同价与CRM价目表存在差异时，系统提示订单金额按系统价目表计算，并提醒价格调整要告知用户。这是截图呈现的交互提示，材料未说明该差价提示适用所有租户或订单配置。[智能下单Agent原文，第 173 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:173>)

### 系统协作与边界

本篇可见协作路径是：使用者通过ShareAgent会话选择智能下单Agent，Agent读取采购资料并返回识别结果，CRM新建/编辑页面承接字段确认，用户提交后系统返回交易记录结果。材料称企业既有页面定制和字段逻辑可继续承接最终确认动作；没有提供接口契约或底层服务调用关系。[智能下单Agent原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:119>) [智能下单Agent原文，第 250 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:250>) [智能下单Agent原文，第 251 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:251>)

![订单字段配置示例](../assets/fxiaoke-help/smart-order-agent-image-12.png)
后台界面显示订单对象字段列表和字段属性配置，说明管理员需预备字段；图片没有展示与Agent的底层连接。

![技能中心扩展入口](../assets/fxiaoke-help/smart-order-agent-image-13.png)
界面显示技能中心及创建技能入口，可选择导入或AI创建。

### AI 能力与评估

- 模型承担：帮助页将该AI助手描述为识别采购意图和业务字段、依据企业对象模型映射字段，并对相似或不确定信息进行多轮询问；材料没有披露内部OCR或模型架构。[智能下单Agent原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:24>) [智能下单Agent原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:28>) [智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>)
- 数据与知识准备：管理员确认关键对象字段；特殊产品/客户规则或单据后续动作可经技能中心扩展。[智能下单Agent原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:208>) [智能下单Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:217>) [智能下单Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:226>)
- 指标与评测：文章未提供识别准确率、错误率、节省时长或评测样本阈值；不能把价值表述当成实测效果。
- 人机兜底：存在相似项、歧义或缺失信息时用户回答多轮确认问题；之后在单据页二次编辑，最终由用户提交。[智能下单Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:147>) [智能下单Agent原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:160>) [智能下单Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:163>)


### 指标与验证

帮助页建议选几份典型且低风险的真实资料测试，并检查关键字段识别、订单/合同对象承接、特殊规则触发和创建后的流转。材料没有规定样本数、验收阈值或实测绩效，因此验证结果需在实际业务环境记录，不能引用未给出的量化收益。[智能下单Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:233>) [智能下单Agent原文，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:237>) [智能下单Agent原文，第 238 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:238>) [智能下单Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:239>) [智能下单Agent原文，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/19e4-智能下单-Agent/article.md:240>)

## 四、怎么落地、还缺什么

提炼：以下问题是针对帮助页未说明的租户配置、歧义处理、授权与后续流转形成的核验项，不是原文给出的既有系统规则。

### 待确认清单

- 目标租户实际使用哪些订单、合同和产品明细对象，字段映射由谁确认，哪些字段缺失时需要补建？
- 对相似、歧义或缺失信息，实际配置下允许用户补充、跳过或终止的条件是什么，无法确认时如何处理？
- 识别结果提交后，哪些单据类型和后续审批/催办/转单动作已在当前租户开通？如何验证创建结果？
- 技能中心中的企业扩展由谁维护和发布？是否存在审核、版本和回退要求？帮助页没有给出这些规则。

### 相关

- [[纷享销客-智能下单Agent]]
- [[纷享销客智能下单Agent采购资料解析与交易单据生成机制]]
- [[纷享销客智能下单Agent企业字段与Know-How配置机制]]
- [[纷享销客智能下单Agent]]
- [[纷享销客ShareAgent]]
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]
- [[纷享销客销售对象与交易链]]
- [[纷享销客AI语音与文本下单的意图匹配机制]]
