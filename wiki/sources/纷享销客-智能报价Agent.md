---
type: source
title: 纷享销客-智能报价Agent
source_path: raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md
sha256: 2001fd7b7e567e300f23eee24b1006109262917528fd80c83467dfd919e02f41
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: draft
tags: [纷享销客, 智能报价Agent, ShareAgent, 询价, 价格匹配, 报价单]
---
# 纷享销客-智能报价Agent

## 核心观点

这份帮助材料把智能报价Agent定位为销售询价阶段的AI助手，支持从文本、语音及附件中读取询价信息，按客户、区域、产品等上下文匹配价格规则，并在用户查看建议后继续生成报价单。复杂的企业价格口径可通过技能中心扩展。材料还明确划分：需要进入正式采购资料与订单、合同生成时使用智能下单Agent。页面标注日期与当前租户实际开通状态需分别看待；价格和客户界面均是示意。

## 证据摘录

- 「智能报价 Agent 是一款面向销售团队、销售运营和报价管理场景的 AI 助手。」[智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>)
  可用于支持：目标用户与产品定位。
- 「它的核心作用，是把聊天、邮件、附件中的询价信息转换成结构化报价判断，并联动价格规则生成后续单据。」[智能报价Agent原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:18>)
  可用于支持：非结构化询价信息到报价判断和后续单据的产品目标。
- 「当问题已经从“问价格”进入“生成正式单据”，建议转入智能下单 Agent。」[智能报价Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:57>)
  可用于支持：智能报价Agent与智能下单Agent的业务阶段边界。
- 「系统会根据现有信息尝试匹配价目表、可售范围和营销政策。」[智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>)
  可用于支持：价格建议使用的规则输入。
- 「如果条件不足，系统会提示补充客户、区域或其他关键条件。」[智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>)
  可用于支持：缺失上下文触发信息补充。
- 「当价格建议满足预期后，用户可以通过对话继续生成报价单。」[智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>)
  可用于支持：报价建议后的单据生成入口。
- 「系统会带出对应的报价信息，并允许用户进入编辑页做最后确认。」[智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>)
  可用于支持：报价信息需进入编辑页最终确认，不能推断自动提交。
- 「管理员应准备好：」[智能报价Agent原文，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:202>)
  可用于支持：管理员配置准备章节引入，具体准备项见下方主题事实。
- 「企业可以通过导入技能或 AI 创建技能的方式，扩展本企业的具体业务场景。」[智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>)
  可用于支持：企业通过导入或AI创建技能扩展业务规则。
- 「建议使用一组真实但低风险的测试询价进行验证。」[智能报价Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:226>)
  可用于支持：配置完成后的建议验证方式。
- 「因为价格结果会受到区域、客户条件、产品策略和企业 Know-How 的共同影响。」[智能报价Agent原文，第 248 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:248>)
  可用于支持：客户与价格策略差异的影响因素。
- 「当询价阶段已经结束，客户开始提供正式采购资料，希望直接生成订单或合同，就应优先进入智能下单 Agent。」[智能报价Agent原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:253>)
  可用于支持：从询价判断切换至正式交易单据处理的边界。

## 主题事实

### 产品定位与范围

帮助页称其面向销售团队、销售运营和报价管理，处理聊天、邮件、附件中的询价信息并形成报价判断；典型场景包括在线询价响应、海量产品查价、区域或客户差异报价、附件询价和报价单生成。纯统计不需要价格判断，或已进入正式订单/合同处理时不优先使用报价Agent。帮助页提出减少人工摘抄与查价、降低手工套用折扣和区域政策错误等价值主张，但未提供量化评测数据。[[智能报价Agent原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:14>)] [[智能报价Agent原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:15>)] [[智能报价Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:43>)] [[智能报价Agent原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:53>)] [[智能报价Agent原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:61>)] [[智能报价Agent原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:66>)]

### 入口与询价信息

用户可从ShareAgent智能体入口选择智能报价Agent，也可输入报价相关指令，由系统自动路由。操作输入包括产品名称、数量、客户类型和区域；常见材料支持文字、语音、图片、截图、Word、PDF、邮件及其他询价素材。条件不足时系统提示补充客户、区域等信息；补充客户后可进一步匹配更适合的价目表价格。[[智能报价Agent原文，第 120 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:120>)] [[智能报价Agent原文，第 121 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:121>)] [[智能报价Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:137>)] [[智能报价Agent原文，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:139>)] [[智能报价Agent原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:147>)] [[智能报价Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:149>)] [[智能报价Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:239>)]

### 价格规则与企业配置

价格建议根据现有信息尝试匹配价目表、可售范围和营销政策。管理员要准备价目表、可售范围、区域价格口径及促销/营销政策。区域价、客户价或特殊促销策略较复杂时，帮助页建议先完成规则治理；复杂行业组合报价、特殊客户折扣或产品例外可通过技能中心扩展。配置后用真实但低风险的测试询价检查关键信息识别、价目表和策略匹配、特殊规则及报价单字段完整性。[[智能报价Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:146>)] [[智能报价Agent原文，第 193 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:193>)] [[智能报价Agent原文，第 196 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:196>)] [[智能报价Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:204>)] [[智能报价Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:207>)] [[智能报价Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:211>)] [[智能报价Agent原文，第 214 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:214>)] [[智能报价Agent原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:219>)] [[智能报价Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:226>)] [[智能报价Agent原文，第 230 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:230>)] [[智能报价Agent原文，第 233 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:233>)]

### 报价单生成与状态边界

用户认为价格建议满足预期后，可在对话中继续生成报价单；系统带出报价信息并允许进入编辑页做最后确认。图中报价对象卡显示报价负责人、客户、业务类型、报价明细和“待用户确认”，但材料没有说明确认后的提交状态或保存结果。帮助页提及批量询价与产品验真，但未说明其完整算法和异常处理。[[智能报价Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:155>)] [[智能报价Agent原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:156>)] [[智能报价Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/2784/73a8-智能报价-Agent/article.md:159>)]

### 图片观察

以下截图均实际查看，描述的是图中可见控件和作用；图中客户、产品、价格、数量和权限状态是示例，不代表真实租户数据或已测量的效果。

| 原图 | 可见界面与作用 |
|---|---|
| ![ShareAgent首页界面](../assets/fxiaoke-help/智能报价Agent/image-01.png) | ShareAgent欢迎页显示左侧Agent/会话导航与中间输入框，可从会话入口发起询价。 |
| ![智能体选择菜单](../assets/fxiaoke-help/智能报价Agent/image-02.png) | 智能体选择菜单展开并高亮智能报价Agent，说明用户可显式切换处理Agent。 |
| ![产品价格询问输入](../assets/fxiaoke-help/智能报价Agent/image-03.png) | 对话框输入机器人传感器和机械臂产品价格问题，展示自然语言询价入口。 |
| ![多产品价格建议表](../assets/fxiaoke-help/智能报价Agent/image-04.png) | 回复中列产品、价目表、价格及折扣并附最低价格概览，底部提示AI生成内容需核验重要信息。 |
| ![客户价目表查询结果](../assets/fxiaoke-help/智能报价Agent/image-05.png) | 查询结果指出测试客户没有客户专属价目表，同时显示价格表和AI生成提醒；金额是演示数据。 |
| ![报价单对象预览卡](../assets/fxiaoke-help/智能报价Agent/image-06.png) | 卡片列负责人、客户、业务类型、明细价格并提供编辑/取消按钮，状态为待用户确认；不证明后续已提交。 |
| ![询价字段追问界面](../assets/fxiaoke-help/智能报价Agent/image-07.png) | 对话询问客户所需产品和数量，展示语音/文字输入区域，说明信息不全时可继续补问。 |
| ![多轮询价与价格答复](../assets/fxiaoke-help/智能报价Agent/image-08.png) | 对话中先提出产品价格询问，随后显示价格表与产品范围说明；图中价格仅为示例。 |
| ![批量询价文件及结果](../assets/fxiaoke-help/智能报价Agent/image-09.png) | Excel批量询价结果显示37个产品、47条价格记录，可用于批量查价结果查看。 |
| ![批量结果匹配提示](../assets/fxiaoke-help/智能报价Agent/image-10.png) | 表格结果区域出现未匹配或多重匹配提示，要求通过产品ID等方式核验，不应将结果视为全部自动匹配成功。 |
| ![技能中心与创建入口](../assets/fxiaoke-help/智能报价Agent/image-11.png) | 技能中心列出现有技能，并显示创建技能菜单，可选AI创建或导入zip。 |
| ![AI技能规则输入示例](../assets/fxiaoke-help/智能报价Agent/image-12.png) | 创建技能的输入框展示“年销售额超过1000万”“所有产品85折”等配置示例；它是规则输入演示，不是客户经营事实。 |

## 素材的可用边界

本页根据帮助中心原文和对应界面示意，支持复述产品定位、可见操作、价格规则准备与入口边界。宣传性价值描述没有指标口径；示例价格、客户与技能规则不能当作真实业务数据；页面没有给出后台算法、识别准确率、价格审批机制、报价单最终提交/保存状态、接口契约或当前租户开通情况。图片内容是页面实际可见元素，不由此推断底层系统架构。

## 素材中的定位

- [[纷享销客智能报价Agent]]：产品身份、面向用户及询价阶段范围。
- [[纷享销客ShareAgent]]：智能体选择和指令路由入口。
- [[纷享销客智能报价Agent的多源询价解析与信息补全机制]]：输入渠道及条件补充机制。
- [[纷享销客智能报价Agent的价格匹配与企业规则机制]]：价格匹配和企业Know-How配置规则。
- [[纷享销客智能报价Agent询价到报价单生成参考方案]]：销售与管理员的产品操作流程。
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]：询价报价与交易单据生成的选择边界。

## 相关

- [[纷享销客智能报价Agent]]
- [[纷享销客ShareAgent]]
- [[纷享销客智能报价Agent的多源询价解析与信息补全机制]]
- [[纷享销客智能报价Agent的价格匹配与企业规则机制]]
- [[纷享销客智能报价Agent询价到报价单生成参考方案]]
- [[纷享销客智能下单Agent与智能报价Agent的适用边界]]
