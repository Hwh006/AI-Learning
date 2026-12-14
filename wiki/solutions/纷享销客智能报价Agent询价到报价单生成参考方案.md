---
type: solution
title: 纷享销客智能报价Agent询价到报价单生成参考方案
case_origin: 外部
sources: [sources/纷享销客-智能报价Agent.md]
status: draft
tags: [纷享销客, 智能报价Agent, 销售询价, 客户报价, 报价单生成, 企业价格规则]
---
# 纷享销客智能报价Agent询价到报价单生成参考方案

> 销售收到客户询价后，可用智能报价Agent整理需求、匹配企业价格规则并查看建议；确认价格方向后继续生成报价单，由用户进入编辑页做最后确认。

提炼：本文把帮助页展示的产品流程整理为可核对的销售动作与管理员准备步骤；不代表特定客户已部署。

## 一、这是什么方案

### 业务场景与痛点

这是帮助中心展示的产品流程参考（外·[智能报价Agent原文](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md>)），适用于销售团队、销售运营或报价管理人员需要回应在线询价、查找大量产品价格、处理客户/区域差异或识别聊天与附件询价的场景。材料把减少人工摘抄和查价、降低手工算价与政策套用错误列为产品价值主张，没有给出量化验证数据。[智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>) [智能报价Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:43>) [智能报价Agent原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:61>) [智能报价Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:67>)

### 核心角色与职责

| 角色 | 职责 | 依据 |
|---|---|---|
| 销售/使用者 | 提供产品、数量、客户类型和区域；查看价格建议，补充缺失信息，继续生成报价单并在编辑页最后确认。 | [智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) [智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>) |
| 管理员 | 具备对应产品权限及价格规则维护能力；准备价目表、可售范围、区域价格口径和促销政策；必要时扩展企业规则并验证。 | [智能报价Agent原文，第 193 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:193>) [智能报价Agent原文，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:202>) [智能报价Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:204>) [智能报价Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:207>) [智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>) [智能报价Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:226>) |

## 二、方案怎么运转

### 业务流程与状态

1. 销售在ShareAgent智能体入口选择智能报价Agent，也可以输入报价相关指令，由系统自动路由。[智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>) [智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>)
2. 销售输入产品名称、数量、客户类型和区域，或上传聊天截图、采购附件、邮件等询价材料。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>)
3. 系统尝试匹配价目表、可售范围与营销政策；缺少客户、区域等关键条件时提示补充。[智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>) [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>)
4. 用户补充客户信息后可进一步匹配更适合的价目表价格；结果用于解释当前价格条件并供用户核对。[智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>) [智能报价Agent原文，第 169 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:169>) [智能报价Agent原文，第 173 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:173>)
5. 价格建议满足预期后，用户通过对话继续生成报价单，系统带出报价信息并允许进入编辑页做最后确认。[智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) [智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>)
6. 帮助截图中的报价单卡片显示“待用户确认”，并提供编辑和取消入口。原文没有给出用户确认之后的保存/提交状态，不能把该画面补写成已创建记录。[智能报价Agent source，第 74 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-智能报价Agent.md:74>)

![报价单待用户确认界面](../assets/fxiaoke-help/智能报价Agent/image-06.png)
实际查看图6：预览卡列出负责人、客户、业务类型与报价明细，提供编辑和取消按钮，卡片状态仍为待用户确认。此图用于核对报价单预览阶段，不证明已提交或审批通过。[智能报价Agent source，第 74 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-智能报价Agent.md:74>)[智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>)

### 关键动作与功能点

| 业务动作 | 系统功能 | 依据 |
|---|---|---|
| 销售提交自然语言询价或选择上传询价文件 | ShareAgent提供智能体选择、指令路由和文字/语音/附件入口 | [智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>) [智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>) [智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>) |
| 销售补充客户、区域或其他条件 | 系统提示缺失信息，并可在补充客户信息后匹配更适合的价目表价格 | [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>) |
| 管理员准备企业报价口径 | 系统使用价目表、可售范围和营销政策作为匹配依据；复杂规则可以技能方式扩展 | [智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>) [智能报价Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:204>) [智能报价Agent原文，第 205 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:205>) [智能报价Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:207>) [智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>) |
| 销售核对建议并决定继续生成报价单 | Agent带出报价信息并进入编辑页最后确认；样例卡片状态为待用户确认 | [智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) [智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>) |
| 管理员用样例请求检查配置 | 帮助页建议通过低风险真实询价核验识别、规则、特殊策略和报价单字段 | [智能报价Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:226>) [智能报价Agent原文，第 230 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:230>) [智能报价Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:233>) |

### 数据对象与字段

| 对象 | 已知字段/信息 | 关系与边界 | 依据 |
|---|---|---|---|
| 询价输入 | 产品名称、数量、客户类型、区域；可来自文字、语音、图片/截图、Word、PDF、邮件或其他常见素材 | 输入可能在对话中补充；材料未规定完整必填字段或对象基数。 | [智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:138>) [智能报价Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:239>) |
| 价格建议 | 对应价目表、可售范围、营销政策；结果可能受客户、区域、产品策略及Know-How影响 | 是供用户核对的建议，不等于审批结果或成交价格。 | [智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>) [智能报价Agent原文，第 248 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:248>) [智能报价Agent原文，第 249 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:249>) |
| 报价单 | 截图卡片可见负责人、客户、业务类型、报价明细和价格，并提供编辑/取消操作 | 画面显示待用户确认；确认后是否自动提交、记录状态或同步其他单据，材料未说明。 | [智能报价Agent source，第 74 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-智能报价Agent.md:74>) [智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) [智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>) |
| 企业价格规则 | 价目表、可售范围、区域价格口径、促销/营销政策；复杂业务可扩展Know-How技能 | 管理员维护的规则为价格判断前提；文档未给匹配优先级或冲突算法。 | [智能报价Agent原文，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:202>) [智能报价Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:204>) [智能报价Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:207>) [智能报价Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:211>) [智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>) |

## 三、边界与保障

### 异常与逆向流程

- 询价信息不足：系统提示补充客户、区域或其他关键条件；补充后再查看价格建议。[智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:176>)
- 批量询价出现未匹配或多重匹配：截图中有对应提醒并提示通过产品ID核验；材料未说明后续自动处理或重试路径。[智能报价Agent source，第 78 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-智能报价Agent.md:78>) [智能报价Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:159>)
- 企业价格策略复杂或尚未治理：帮助页建议先治理区域价、客户价和促销口径，再做试用验证。[智能报价Agent原文，第 195 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:195>) [智能报价Agent原文，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:196>)
- 报价卡片仍显示待用户确认：用户应进入编辑页核对；没有证据证明系统自动提交或自动完成审批。[智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>)

### 系统协作与边界

| 组件 | 方案中的职责 | 证据边界 |
|---|---|---|
| ShareAgent | 提供智能体选择入口及询价指令的路由位置。 | 帮助页展示入口行为，未说明调度架构或接口契约。[智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>) [智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>) |
| 智能报价Agent | 接收询价信息、提示补充条件、给出价格建议并发起报价单生成。 | 页面没有披露价格引擎实现或识别算法。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>) |
| 企业价目表与规则 | 提供价目表、可售范围、区域和促销口径，约束建议结果。 | 配置项由帮助页列出，具体匹配优先级需在租户核验。[智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>) [智能报价Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:204>) [智能报价Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:207>) |
| 报价单编辑界面 | 承接Agent带出的报价信息供用户最后确认。 | 图中可见报价对象卡和编辑入口；确认后的单据状态未说明。[智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>) |
| 技能中心 | 通过导入技能或AI创建方式扩展企业规则场景。 | 仅记录操作入口，不推断底层协议或自动审批。[智能报价Agent原文，第 218 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:218>) [智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>) |

### AI 能力与评估

- 模型承担什么：材料把自然语言、语音及附件询价转为结构化报价判断，并结合现有规则给出价格建议；不推断底层OCR、算法或自动决策架构。[智能报价Agent原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:15>) [智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>)
- 数据与知识准备：需提供产品、数量、客户和区域等输入，并由管理员准备价目表、可售范围、区域价格及促销政策；复杂规则可用技能中心扩展。[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>) [智能报价Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:204>) [智能报价Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:207>) [智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>)
- 效果指标与评测集：帮助页未给准确率、响应时长、节省工时或评测集指标；仅建议以低风险真实询价做配置检查。[智能报价Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:226>)
- 人机兜底：重要AI生成信息需核验；条件不足需由用户补充；价格建议满意后进入编辑页面做最后确认。图示的待用户确认状态不是提交成功。[智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>) [智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>)

### 指标与验证

本材料没有量化指标或实测成效。可执行的定性验证清单来自原文建议：能否识别关键询价信息、价目表与价格策略是否匹配、特殊规则是否生效、报价单字段是否完整；测试材料应为真实但低风险询价。[智能报价Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:226>) [智能报价Agent原文，第 228 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:228>) [智能报价Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:233>)

## 四、怎么落地、还缺什么

### 待确认清单

- 当前租户中，目标销售角色是否已开通智能报价Agent和ShareAgent入口？
- 目标客户、区域和产品场景分别应使用哪些价目表、可售范围与促销口径？
- 多重匹配或无法匹配时，产品ID之外还允许哪些人工核对方式？
- 报价卡片经过用户最后确认后，具体保存状态、后续审批或订单衔接是什么？
- 企业复杂规则是否由技能中心扩展？技能的维护责任、变更审批和回归测试机制是什么？

### 相关

- [[纷享销客智能报价Agent的多源询价解析与信息补全机制]]
- [[纷享销客智能报价Agent的价格匹配与企业规则机制]]
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]
- [[纷享销客智能报价Agent]]
- [[纷享销客ShareAgent]]
- [[纷享销客-智能报价Agent]]
