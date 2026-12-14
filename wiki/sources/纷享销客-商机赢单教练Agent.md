---
type: source
title: 纷享销客-商机赢单教练Agent
source_path: raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md
sha256: a44ccb72b66f0d8769b6f8f6ab347c2c8e94161033c030b30ebbf1a9ebeb9e4f
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: draft
tags: [纷享销客, 商机赢单教练Agent, 商机评分, 商机诊断, 决策链, 竞争分析, 行业Know-How, 外部文章]
---
# 纷享销客-商机赢单教练Agent

## 核心观点

帮助中心文章标注日期为2026-08-11，介绍面向商机的评分、整体诊断和竞争/决策链/需求专项分析。典型处理链从识别问题属于何种商机任务开始，查询商机及关联数据，按租户行业匹配Know-How，先评分再整体诊断，按需专项分析，输出Markdown或HTML，并同步到商机详情的AI诊断页签。ShareAgent支持即时提问和自动化任务；商机详情页显示该商机最新诊断结果，跨人员共享且由后一次结果覆盖。管理员可配置租户行业、详情页组件与企业Know-How目录/文档。文中八维评分模型、权重、等级阈值及报告章节均位于Know-How编写参考部分，应保留为示例，不推断为所有租户默认模型。

## 证据摘录

- 「商机赢单教练 Agent 说明使用方式、配置前提与 Know-How 编写规范。」[商机赢单教练Agent原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:7>)
  可用于支持：这份帮助页的范围是使用、配置与Know-How编写，不说明当前租户启用状态。
- 「它围绕 CRM 商机对象，提供从“对象识别 → 量化评分 → 综合诊断 → 专项深挖”的完整分析链路。」[商机赢单教练Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:17>)
  可用于支持：该Agent以商机为中心，能力具有评分到专项分析的层次。
- 「它会把评分结果继续拆成卡点、风险、核心打法策略和行动建议。」[商机赢单教练Agent原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:31>)
  可用于支持：综合诊断承接评分结果，不支持把评分直接等同实际赢单结论。
- 「系统会先读取企业所属行业，再从 `Know-How` 库中拉取该行业专属的评分模型和诊断规则」[商机赢单教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:125>)
  可用于支持：规则读取与租户行业设置关联。
- 「如果当前行业尚未配置专属标准，系统会降级使用通用标准，并在结果中标注说明。」[商机赢单教练Agent原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:127>)
  可用于支持：行业专属标准缺失时的回退与标注。
- 「详情页展示的是该商机最新一份诊断结果，不按触发人员区分。」[商机赢单教练Agent原文，第 206 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:206>)
  可用于支持：详情组件是商机级最新结果共享视图。
- 「如果企业所属行业不存在，请先创建，并保证名称与 **公司服务形态** 中维护的行业名称一致。」[商机赢单教练Agent原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:264>)
  可用于支持：企业目录按公司服务形态中的行业名称维护。
- 「**场景**：固定使用“业务洞察”。」[商机赢单教练Agent原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:276>)
  可用于支持：帮助页对Know-How表单场景字段的配置说明。
- 「总分：100 分。八维每项先按 0-10 分给出维度原始分，再按权重加权换算」[商机赢单教练Agent原文，第 314 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:314>)
  可用于支持：评分示例给出100分、八维和加权公式背景；它是编写参考中的示例。
- 「如果数据缺失较多，系统仍可输出结果，但会保守判断，并提示待确认项。」[商机赢单教练Agent原文，第 765 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:765>)
  可用于支持：数据缺失时仍生成结果但采取保守判断，原文未给量化完整度阈值。

## 主题事实

### 产品定位与范围

本文称产品面向销售、销售管理者、售前等角色，围绕CRM商机提供对象识别、评分、综合诊断及竞争、决策链、需求专项分析。适用任务包括判断商机质量、推进卡点、竞争和决策链情况、客户真实需求；不建议用于客户或线索诊断、纯数据统计、新建编辑或批量维护商机、直接推进商机阶段变更。线索识别或客户经营阶段应改用对应Agent。[商机赢单教练Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:17>) [商机赢单教练Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:51>) [商机赢单教练Agent原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:58>) [商机赢单教练Agent原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:69>) [商机赢单教练Agent原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:73>)

### 处理链、数据与规则

产品说明将处理链描述为：识别问题类型，查商机主数据和相关上下文，读取行业并匹配Know-How，生成评分，按评分生成诊断，按需调用竞争分析/决策链诊断/需求分析，输出Markdown并可选HTML，结果同步到商机详情AI诊断页签。涉及商机、关联客户、联系人、报价单、竞争对手及销售记录。其分析结果取决于行业配置和Know-How；缺少专属行业标准时使用通用标准并在结果标注，针对性下降。[商机赢单教练Agent原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:90>) [商机赢单教练Agent原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:95>) [商机赢单教练Agent原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:110>) [商机赢单教练Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:125>) [商机赢单教练Agent原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:127>)

### 报告形式、触发方式与共享状态

对话输出支持Markdown和可选HTML；HTML可在页面展示，也可用新窗口查看。即时提问与ShareAgent自动化任务均能产生诊断报告，详情页AI诊断组件呈现商机最新结果，不按触发人员区分；再次触发后展示最近一次结果。自动化适合周期性分析重点商机、跟踪关键项目或复检长期停滞商机，帮助页展示任务周期、执行时间和失效日期等配置字段，未说明失败通知或重试机制。[商机赢单教练Agent原文，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:135>) [商机赢单教练Agent原文，第 179 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:179>) [商机赢单教练Agent原文，第 189 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:189>) [商机赢单教练Agent原文，第 206 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:206>) [商机赢单教练Agent原文，第 193 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:193>)

### 管理员配置与知识条目

管理员配置租户所属行业、商机对象布局中的AI诊断组件，并可在Know-How库维护企业评分标准、诊断标准和输出模板。帮助页要求行业目录名称与公司服务形态保持一致；Know-How文档字段包括名称、目录、固定场景“业务洞察”、核心主题及Markdown正文。配置后建议在ShareAgent发起评分/诊断、检查行业规则命中、查看详情页最新报告、确认可选HTML可打开，并对照企业模板核验字段结构。权限仅明确为需要业务规则管理、对象管理或相应后台配置权限，没有列出更细角色授权表。[商机赢单教练Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:229>) [商机赢单教练Agent原文，第 244 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:244>) [商机赢单教练Agent原文，第 254 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:254>) [商机赢单教练Agent原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:264>) [商机赢单教练Agent原文，第 274 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:274>) [商机赢单教练Agent原文，第 294 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:294>)

### Know-How规则样例边界

后续评分与诊断标准、流程和输出模板被明确定位为管理员编写参考。样例包括100分总分、8维度、权重合计90、A/B/C/D阈值及诊断建议；例如Coach三项总分低于12时该维度判低、无竞品时竞争维度中性给5分，都是样例规则。引用时必须限定为该手册样例，不能当作已配置的租户标准或系统内置固定算法。[商机赢单教练Agent原文，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:305>) [商机赢单教练Agent原文，第 314 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:314>) [商机赢单教练Agent原文，第 335 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:335>) [商机赢单教练Agent原文，第 439 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:439>) [商机赢单教练Agent原文，第 441 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:441>)

### 数据依赖与判断限制

帮助页列出商机、客户、联系人、竞争对手、销售跟进、需求、下一步动作、预算、时间节点和决策链线索等输入。数据缺失较多时系统仍可输出，但会保守判断并提示待确认项；未给出输入完整度算法或阈值。报告界面和规则示例中的商机名称、金额、分数、评级、行动项均是示例或配置参考，不能作为真实业务结果或已测量效果。[商机赢单教练Agent原文，第 756 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:756>) [商机赢单教练Agent原文，第 765 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:765>)

## 页面图片与界面说明

以下均为采集原图的字节一致副本。画面是帮助文章中的产品示例，不能证明当前租户配置、实际商机结果或实测效果。

| 图片 | 可见内容与功能作用 |
|---|---|
| ![行业Know-How分层](../assets/fxiaoke-help/商机赢单教练Agent/image-01.png) | 示意卖方企业Know-How、行业Know-How与通用Know-How按优先级回退；帮助读者理解规则缺项时不会无规则返回。 |
| ![商机诊断工作流](../assets/fxiaoke-help/商机赢单教练Agent/image-02.png) | 图中串联用户提问、数据/背景读取、规则匹配、评分诊断、专项分析及报告输出，显示Agent分析任务的主要环节。 |
| ![ShareAgent输入商机问题](../assets/fxiaoke-help/商机赢单教练Agent/image-03.png) | ShareAgent会话输入框显示一条关于“百度MEG事业部采购CRM项目”的样例提问，体现用户以自然语言提交商机诊断需求。 |
| ![商机诊断示例报告上部](../assets/fxiaoke-help/商机赢单教练Agent/image-04.png) | 报告画面展示示例商机的诊断摘要、评级/风险和跟进策略表，表中内容为示例，不是已核实经营数据。 |
| ![商机诊断示例行动项](../assets/fxiaoke-help/商机赢单教练Agent/image-05.png) | 继续展示优先行动、责任/日期等示例字段及后续询问，体现诊断结论可细化为跟进动作。 |
| ![HTML报告生成结果](../assets/fxiaoke-help/商机赢单教练Agent/image-06.png) | 对话区出现HTML分析报告附件卡片及生成完成提示，展示用户获取报告文件的入口。 |
| ![HTML报告页面预览](../assets/fxiaoke-help/商机赢单教练Agent/image-07.png) | 右侧页面以报告标题和内容区呈现结构化分析，表明HTML报告可页面化阅读。 |
| ![HTML报告全页](../assets/fxiaoke-help/商机赢单教练Agent/image-08.png) | 报告全页显示目录、诊断及行动章节，可通过新窗口扩大阅读区域。 |
| ![自动化任务设置](../assets/fxiaoke-help/商机赢单教练Agent/image-09.png) | 自动化对话框包含任务名、说明、Agent、周期/单次、执行时间、失效开关，以及保存并启用/仅保存操作。 |
| ![商机详情AI诊断页签](../assets/fxiaoke-help/商机赢单教练Agent/image-10.png) | CRM商机详情页中选中AI诊断页签并呈现报告，说明诊断结果有商机详情内的查看位置。 |
| ![行业配置界面](../assets/fxiaoke-help/商机赢单教练Agent/image-11.png) | 业务洞察Agent设置页面中可见启用、多语言、对象选择及行业/服务形态等配置项，用于选择规则匹配上下文。 |
| ![商机布局AI诊断组件](../assets/fxiaoke-help/商机赢单教练Agent/image-12.png) | 商机对象布局设计器显示AI诊断组件与布局预览，管理员可将组件拖入页面以展示报告。 |
| ![Know-How目录库](../assets/fxiaoke-help/商机赢单教练Agent/image-13.png) | Knowhow库左侧目录区展示卖方/买方及商机诊断、评分、竞争、决策链等目录；表格列出名称、目录、场景、核心主题、路径和正文。 |
| ![新建Know-How表单](../assets/fxiaoke-help/商机赢单教练Agent/image-14.png) | 表单含必填名称、所属目录、场景、核心主题和文档正文，并提供提交/保存草稿/取消，用于维护企业规则内容。 |

## 素材的可用边界

本页支持描述帮助文章标注日期2026-08-11所记录的商机赢单教练能力、报告流转、设置界面、Know-How配置和示例规则。不能据此推断当下租户是否已开通、实际用户权限、底层模型、算法、规则优先冲突策略、自动化失败重试、客户结果或量化提升。图中商机名称、金额、得分、评级和行动项属于产品示例；引用评分公式、八维阈值或具体分值时须保留“Know-How编写示例”的属性。队列中其他尚未核读材料不据此写成“未提及”。

## 素材中的定位

- [[纷享销客商机赢单教练Agent]]：产品身份、使用范围和时点信息。
- [[纷享销客ShareAgent]]：用户提问和自动化入口。
- [[纷享销客商机赢单教练的商机评分与推进建议机制]]：评分、综合诊断和示例模型边界。
- [[纷享销客商机决策链诊断机制]]：决策链维度及示例分档。
- [[纷享销客商机竞争分析与攻防建议机制]]：竞争分析维度和无竞品样例规则。
- [[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]：行业规则匹配及通用标准回退。
- [[纷享销客商机赢单教练企业Know-How条目组织机制]]：企业目录与知识条目字段。
- [[纷享销客商机诊断最新报告的自动化生成与共享机制]]：自动化触发、多格式报告与最新结果覆盖。
- [[纷享销客商机赢单教练商机诊断参考方案]]：面向用户与管理员的产品操作流程。

## 相关主题

本文的related主题均由正文或图片支撑；未基于同属纷享销客而泛化到销售对象链。
