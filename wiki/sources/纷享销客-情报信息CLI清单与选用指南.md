---
type: source
title: 纷享销客-情报信息CLI清单与选用指南
source_path: raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md
sha256: d5bfe6268abacee87e887645a8d1491168279881efc1b3df5bdd65ddef7b1594
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: draft
tags: [纷享销客, 客户情报Agent, 情报CLI, Agent操作库, 中国大陆企业情报, Global, Skill设计]
---
# 纷享销客-情报信息CLI清单与选用指南

## 核心观点

本帮助页说明两类情报目录：中国大陆企业情报按company、market、risk、listed、ip和s-organization分类，Global面向非中国大陆企业及相关人员。后台Agent操作库展示情报操作名称、API Name、指令、分类、Method和CLI；用户需根据业务场景、类别及命令核对适用能力。部分预设CLI接入客户情报Agent，但具体可见操作依当前租户权限、开通能力与产品版本。设计Skill时若不清楚CLI，可向客户情报Agent描述场景和信息需求，咨询适用CLI、可获得数据及各自用途。

## 证据摘录

- 「页面标注日期：2026-11-05」[情报信息 CLI 清单与选用指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:4>)
  可用于支持：材料日期与版本范围：本页按该帮助页标注日期记录，不代表产品功能在当前租户的状态。
- 「本手册按中国大陆企业情报信息和 Global 海外 B2B 数据两部分，介绍可查询的数据内容、适用业务场景及对应 CLI」[情报信息 CLI 清单与选用指南原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:9>)
  可用于支持：手册按中国大陆和Global两类情报目录组织数据范围及CLI。
- 「部分预设 CLI 已接入客户情报 Agent，用户可直接通过 Agent 发起查询。」[情报信息 CLI 清单与选用指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:11>)
  可用于支持：帮助页说明部分预设CLI接入客户情报Agent；不表示本文所有命令均已接入。
- 「具有相应后台访问权限的用户，可在」[情报信息 CLI 清单与选用指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:15>)
  可用于支持：操作库有后台访问权限前提；具体权限角色未给出。
- 「在列表中查看操作的」[情报信息 CLI 清单与选用指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:22>)
  可用于支持：操作目录列出名称/API Name/指令/分类/Method/CLI，可打开详情。

- 「实际可见的操作及分类以当前租户的权限、已开通能力和产品版本为准。」[情报信息 CLI 清单与选用指南原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:44>)
  可用于支持：本手册列表不代表每个租户当前可见或已开通。
- 「| 企业信息 | 工商基础、股东、投资、分支机构、人员及融资等。 | `company` |」[情报信息 CLI 清单与选用指南原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:30>)
  可用于支持：后台分类映射显示企业信息对应company CLI类别。
- 「| 海外 B2B 数据 | Global 企业、人员、新闻及招聘等信息。 | `global` |」[情报信息 CLI 清单与选用指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:36>)
  可用于支持：海外B2B目录映射到global CLI类别。
- 「中国大陆企业情报信息覆盖企业基础资料、经营与市场动态、司法经营风险、上市公司披露、知识产权及特殊组织信息。」[情报信息 CLI 清单与选用指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:50>)
  可用于支持：大陆信息覆盖范围包括企业、市场、风险、上市公司、IP和特殊组织。
- 「具体数据内容以各 CLI 及实际返回为准。」[情报信息 CLI 清单与选用指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:61>)
  可用于支持：帮助页提醒实际字段范围以各CLI及返回为准。
- 「通过 `actionTypes` 一次传入多个数据类型标识，并行查询并分别返回所选类型的结果」[情报信息 CLI 清单与选用指南原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:73>)
  可用于支持：company/risk/ip组合命令可通过actionTypes传多个类型并分别返回。
- 「通过单个 `actionType` 查询指定的一类企业信息，一次调用返回该类型的结果」[情报信息 CLI 清单与选用指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:74>)
  可用于支持：company单类型命令使用actionType限定一个信息类型。
- 「如需同时核查多类风险，应使用企业风险多类型组合查询。」[情报信息 CLI 清单与选用指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:108>)
  可用于支持：risk查询用多类组合或指定单类，选择取决于需要的风险类型数。
- 「Global 海外 B2B 数据面向非中国大陆企业及相关人员，含港澳台及其他辖区」[情报信息 CLI 清单与选用指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:146>)
  可用于支持：Global适用对象包括非中国大陆企业及相关人员，明确含港澳台。
- 「具体返回内容以匹配结果和数据覆盖为准。」[情报信息 CLI 清单与选用指南原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:155>)
  可用于支持：Global返回受匹配与数据覆盖限制。
- 「当前 Global 命令未提供独立的产业链或合作历史查询接口」[情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>)
  可用于支持：当前Global没有独立的产业链/合作历史CLI。
- 「通过 `records` 对象数组提交企业域名或名称，单次最多 10 条」[情报信息 CLI 清单与选用指南原文，第 166 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:166>)
  可用于支持：Global企业批量补全每次最多10条，并通过records提交。
- 「邮箱和电话开关作用于整批。」[情报信息 CLI 清单与选用指南原文，第 170 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:170>)
  可用于支持：人员批量补全的联系方式开关作用于整批。
- 「根据 `personId` 读取姓名、职位、职级、职能、任职企业、公开主页和地点等字段；默认不请求邮箱和电话。」[情报信息 CLI 清单与选用指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:168>)
  可用于支持：Global人员详细查询默认不请求邮箱和电话。
- 「设计 Skill 需要使用企业、人员、风险或新闻等情报，但不清楚有哪些可用 CLI 时，可以向客户情报 Agent 描述企业的业务场景和希望获取的信息。」[情报信息 CLI 清单与选用指南原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:176>)
  可用于支持：设计者不清楚CLI时可先向Agent说明业务场景及希望获得的信息。
- 「说明您正在设计的 Skill 场景，以及希望获取的情报信息，即可咨询适用的 CLI，无需预先知道命令名称。」[情报信息 CLI 清单与选用指南原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:180>)
  可用于支持：提问不要求用户预先知道命令名。
- 「我正在设计一个客户合作前背景核查 Skill，希望了解纷享销客的外部风险信息。请根据这个场景，介绍适用的情报 CLI、分别能查询哪些风险信息，以及应该如何选择。」[情报信息 CLI 清单与选用指南原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:190>)
  可用于支持：风险查询段为Skill设计时的示例提问，不是已执行的企业查询。
- 「下图是客户情报 Agent 中咨询风险情报 CLI 的问答案例，展示了业务诉求如何对应到数据类型和查询能力。」[情报信息 CLI 清单与选用指南原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:198>)
  可用于支持：图中Agent回答属于CLI选择咨询示例；图示不是风险查询结果或执行证明。

## CRM后台目录和命令核对

管理后台路径为AI平台管理 → Agent Studio → Agent操作库；在左侧展开情报信息后，可选子分类、用搜索框定位操作或按来源筛选。列表字段中，API Name是操作标识，Method是方法名，CLI是命令；名称和指令用于理解用途，具体命令需结合分类、Method和手册核对。列表可横向滚动或进入详情。当前租户可见范围受权限、已开通能力与产品版本影响，帮助页没有给出具体后台角色权限名称。

![CRM管理后台的Agent操作库界面](../assets/fxiaoke-help/情报信息CLI清单与选用指南/image-01.png)
截图中左侧分类树的“情报信息”已展开，显示企业信息、市场信息、风险信息、上市公司信息、企业知识产权、特殊组织信息和海外B2B数据；右侧表格可见名称、API Name、指令、操作类型、来源、一级/二级分类、Method、CLI与详情入口。底部显示“共57条”。这是帮助页截图中该目录当时的列表计数，不应当成所有版本或租户的恒定CLI总量。[情报信息 CLI 清单与选用指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:24>)

### 后台分类映射

| 后台分类 | 手册类别 | CLI分类 |
|---|---|---|
| 企业信息 | 工商基础、股东、投资、分支机构、人员及融资等 | `company` |
| 市场信息 | 招投标、海关进出口、新闻及舆情 | `market` |
| 风险信息 | 经营异常、司法、处罚、破产等 | `risk` |
| 上市公司信息 | 简介、高管、公告和财务信息 | `listed` |
| 企业知识产权 | 专利、商标、著作权等 | `ip` |
| 特殊组织信息 | 事业单位、机关、律所及建筑市场等 | `s-organization` |
| 海外B2B数据 | Global企业、人员、新闻和招聘 | `global` |

### 中国大陆企业情报CLI目录

以下保留手册列出的操作名称、业务场景、指令摘要和CLI；手册中的命令/参数仍需按目标环境核实。

#### 企业信息 `company`

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|----|----|----|----|
| 企业名称检索 | 仅掌握企业简称、品牌名或产品名，需要确认完整企业名称。 | 返回可能匹配的完整企业名称列表，供后续企业信息查询使用。 | `sharecrm intelligence company search` |
| 企业工商基础信息 | 客户建档、主体核验、企业基础资料查询。 | 查询登记机关、注册地址、统一社会信用代码、经营范围、注册资本、行业分类等工商信息。 | `sharecrm intelligence company get-basic-info` |
| 企业主要人员信息 | 关键人识别、决策链分析、管理团队研究。 | 查询企业主要人员或高管的姓名、职位、人员类型和任职时间等信息。 | `sharecrm intelligence company get-main-personnel` |
| 企业分支机构信息 | 区域经营布局、分支客户拓展、组织关系核查。 | 查询分支机构名称、统一社会信用代码、登记状态、登记机关和成立日期等信息。 | `sharecrm intelligence company get-branch` |
| 企业信息 （多类型组合查询） | 企业全景调研、客户主体资料补全；需要一次查看同一企业的工商、股东、投资、融资、税务、资质、竞品等多类信息。 | 通过 `actionTypes` 一次传入多个数据类型标识，并行查询并分别返回所选类型的结果；可覆盖工商登记、年报、股东、投资、人员、融资、招聘、税务、资质、业务及竞品等信息。 | `sharecrm intelligence company conc` |
| 企业信息 （单类型查询） | 客户建档、主体核验；已明确仅需查询某一类企业信息，例如工商、股东、投资、融资、税务或资质信息。 | 通过单个 `actionType` 查询指定的一类企业信息，一次调用返回该类型的结果；如需同时获取多类企业信息，应使用企业信息多类型组合查询。 | `sharecrm intelligence company enterprise-basic-information` |
| 企业股东信息 | 股权结构分析、客户准入尽调、实际控制关系研判。 | 根据企业名称查询股东名称、持股比例、认缴及实缴出资额等信息。 | `sharecrm intelligence company action-enterprise-shareholder-info` |
| 企业对外投资信息 | 股权穿透、集团关系摸排、投资版图核查。 | 根据企业名称查询其对外投资企业、持股比例、认缴及实缴出资额等信息。 | `sharecrm intelligence company action-enterprise-outward-investment-info` |
| 企业融资信息 | 企业成长性研判、融资动态跟踪、客户价值判断。 | 查询融资轮次、融资金额、投资人、估值和报道日期等信息。 | `sharecrm intelligence company get-funding` |
| 企业纳税信用评价 | 客户信用评估、合作准入、风险研判。 | 查询纳税信用等级、评价单位、年份、来源及纳税人识别信息。 | `sharecrm intelligence company obtain-tax-credit-evaluation` |
| 企业纳税人资质 | 税务主体核验、客户建档补全。 | 查询纳税人名称、纳税人识别号、统一社会信用代码、资格类型、税务机关和状态等信息。 | `sharecrm intelligence company obtain-tax-payer` |
| 企业荣誉资质 | 客户能力评估、资质核验、合作准入辅助。 | 查询企业荣誉或资质的名称、级别、类型和发布单位等信息。 | `sharecrm intelligence company get-honor-qualification` |
| 企业知识产权出质信息 | 资产权利风险核查、授信尽调。 | 查询知识产权出质的质权人、出质人、类型、登记证号、状态和公示日期等信息。 | `sharecrm intelligence company get-intellectual-property-pledge` |
| 企业股权出质信息 | 股权权利状态和合作风险核查。 | 根据企业名称查询出质人、质权人、出质股权数额、登记日期、状态和登记编号；可按公示年份筛选。 | `sharecrm intelligence company get-equity-pledge` |

#### 市场信息 `market`

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|----|----|----|----|
| 企业招投标信息 | 发现招投标机会、追踪项目、分析公告相关方。 | 通过 `actionType` 查询招投标公告，或查询招投标公告相关方信息。 | `sharecrm intelligence market bidding-pinganzhengxin` |
| 企业海关进出口信息 | 判断进出口资质、外贸能力、海关信用和处罚风险。 | 通过 `actionType` 查询进出口备案、信用等级、行政处罚、下级单位或备案编码信息。 | `sharecrm intelligence market customs-import-and-export` |
| 企业新闻资讯 | 跟踪企业近期公开新闻和传播动态。 | 根据企业名称查询新闻标题、来源、原文链接和发布时间等资讯信息。 | `sharecrm intelligence market get-news` |
| 关键词舆情检索 | 查询企业、品牌、产品、人物或事件的舆情、口碑和传播内容。 | 按关键词检索新闻、微信公众号、微博、论坛、视频等原始舆情内容；支持时间、来源、情感、账号、域名、地域和排序过滤。 | `sharecrm intelligence market search-mentions` |

#### 企业风险 `risk`

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|----|----|----|----|
| 企业法院公告 | 司法风险核查、诉讼动态跟踪。 | 查询法院公告编号、状态、类型、案号、公告内容、法院、日期、案由和原文链接等信息。 | `sharecrm intelligence risk action-judicial-risk-court-announcement` |
| 企业失信被执行人 | 信用尽调、授信和合作风险评估。 | 查询失信被执行人的执行法院、履行情况、失信行为、立案时间等信息。 | `sharecrm intelligence risk action-judicial-risk-dishonest-executor` |
| 企业被执行人 | 执行风险和偿债风险核查。 | 查询被执行人名称、执行法院、案号和执行标的等信息。 | `sharecrm intelligence risk action-judicial-risk-executed-person` |
| 企业限制出境信息 | 高管或主体执行风险核查。 | 查询限制出境对象、执行标的金额及相关被执行人信息。 | `sharecrm intelligence risk action-judicial-risk-exit-restriction-info` |
| 企业终本案件 | 长期未履行执行风险核查。 | 查询终本案件案号、终本日期、执行法院和未履行标的金额等信息。 | `sharecrm intelligence risk action-judicial-risk-finalized-case` |
| 企业开庭公告 | 诉讼进展跟踪、合作风险预警。 | 查询开庭公告编号、状态、案号、公告内容、法院、日期、案由和原文链接等信息。 | `sharecrm intelligence risk action-judicial-risk-hearing-announcement` |
| 企业裁判文书 | 诉讼事实分析、司法风险判断。 | 查询裁判文书标题、全文、案号、法院、审理程序、原被告和原文链接等信息。 | `sharecrm intelligence risk action-judicial-risk-judgment-documents` |
| 企业法律案件 | 查询企业立案、审理和结案等案件信息。 | 查询案由、案号、审理程序、案件状态、立案/结案/开庭日期、法院和当事人信息。 | `sharecrm intelligence risk action-judicial-risk-legal-case` |
| 企业限制高消费 | 高管或主体消费限制风险核查。 | 查询限制高消费对象、立案时间和限制令文件链接等信息。 | `sharecrm intelligence risk action-judicial-risk-restricting-high-consumption` |
| 企业严重违法信息 | 合规尽调、合作准入和经营风险评估。 | 查询违法类别、列入原因和时间、列入机关、移除原因和状态等信息。 | `sharecrm intelligence risk action-serious-illegal-info-of-enterprise` |
| 企业风险 （多类型组合查询） | 企业风险全景核查；需要一次排查同一企业的经营异常、司法执行、行政处罚、破产、环保、税务等多维风险。 | 通过 `actionTypes` 一次传入多个风险类型标识，并行查询并分别返回所选类型的结果；可覆盖经营异常、抵押质押、抽查、行政处罚、法院公告、裁判文书、被执行人、破产、环保处罚及重大税收违法等信息。 | `sharecrm intelligence risk conc` |
| 企业风险 （单类型查询） | 合规尽调、专项风险核查；已明确仅需查询某一种风险，例如行政处罚、经营异常、被执行人或破产信息。 | 通过单个 `actionType` 查询指定的一类企业风险信息，一次调用返回该类型的结果；如需同时核查多类风险，应使用企业风险多类型组合查询。 | `sharecrm intelligence risk enterprise-risk` |
| 企业破产信息 | 破产风险核查、合作及授信评估。 | 查询破产案号、经办法院、申请人、被申请人和相关链接等信息。 | `sharecrm intelligence risk get-bankruptcy` |
| 企业环保处罚 | ESG、环保合规和经营风险评估。 | 查询环保处罚对象、违法类型、处罚事由、依据、结果、日期、机关和整改情况等信息。 | `sharecrm intelligence risk get-environmental-punishment` |
| 企业重大税收违法 | 税务合规和信用风险评估。 | 查询重大税收违法的案件性质、违法事实、法律依据和处理处罚情况等信息。 | `sharecrm intelligence risk get-major-tax-violation` |
| 企业经营异常 | 客户经营状态及异常名录核查。 | 查询经营异常列入原因、时间、机关、移除原因、时间和状态等信息。 | `sharecrm intelligence risk obtain-abnormal-operation` |
| 企业行政处罚 | 合规尽调、处罚事件跟踪。 | 查询违法行为、处罚内容、决定机关、日期、依据、事实、罚款和没收金额等信息。 | `sharecrm intelligence risk obtain-administrative-penalty` |
| 企业风险报告 | 汇总目标企业的多类风险信息。 | 根据经营异常、司法、行政处罚、股权与知识产权出质、税务、环保及破产等信息生成企业风险报告；具体输入以目标环境的 Action 定义为准。 | `sharecrm intelligence risk action-enterprise-risk-report` |

#### 上市公司 `listed`

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|----|----|----|----|
| 上市公司现金流量表 | 上市公司财务健康、经营和投资现金流分析。 | 根据企业名称和年度查询现金流量、经营/投资活动现金流及净额等指标。 | `sharecrm intelligence listed action-cash-flow-statement` |
| 上市公司资产负债表 | 偿债能力、资产结构和营运资本分析。 | 查询上市公司指定年度的应收、流动资产、非流动资产等资产负债表指标。 | `sharecrm intelligence listed action-company-balance-sheet` |
| 上市公司利润表 | 盈利能力、收入成本和经营利润分析。 | 查询上市公司指定年度的营业收入、营业成本、经营收益和营业利润等指标。 | `sharecrm intelligence listed action-company-profit-statement` |
| 上市公司公告 | 投资者关系、重大事件和公开披露跟踪。 | 查询股票代码、公告类型、公告标题、公告时间和原文链接等信息。 | `sharecrm intelligence listed action-listed-company-announcement` |
| 上市公司高管信息 | 管理层研究、关键人识别和治理情况分析。 | 查询高管姓名、性别、年龄、学历、职位、履历、薪酬和持股数量等信息。 | `sharecrm intelligence listed action-listed-company-executive-info` |
| 上市公司简介 | 上市主体识别、证券基本资料和企业概览。 | 查询股票代码、股票名称、交易所、公司简介、员工数量、董事长和董秘等信息。 | `sharecrm intelligence listed action-listed-company-introduction` |
| 上市公司财务分析指标 | 上市公司财务表现、估值和经营质量初判。 | 查询营收、现金流、净利润、毛利率、每股收益和每股净资产等财务分析指标。 | `sharecrm intelligence listed action-stock-company-financial-analysis` |
| 上市公司 （单类型查询） | 已明确需要查询的证券、股东、分红、财报或财务指标类型。 | 通过 `actionType` 查询股票财报、公司简介、十大股东、参控股、高管、分红、发行、股本、配股及三大财务报表等信息。 | `sharecrm intelligence listed listed_company` |

#### 知识产权 `ip`

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|----|----|----|----|
| 企业知识产权 （多类型组合查询） | 知识产权全景盘点、技术实力评估；需要一次了解同一企业的软件著作权、专利、商标、网站备案和标准等多类信息。 | 通过 `actionTypes` 一次传入多个知识产权类型标识，并行查询并分别返回所选类型的结果；可覆盖软件/作品著作权、专利、商标、网站备案、国家及行业标准、专利说明书等信息。 | `sharecrm intelligence ip conc` |
| 企业知识产权 （单类型查询） | 知识产权专项核查；已明确仅需查询某一类信息，例如专利、商标、软件著作权或网站备案。 | 通过单个 `actionType` 查询指定的一类知识产权信息，一次调用返回该类型的结果；如需同时获取多类知识产权信息，应使用企业知识产权多类型组合查询。 | `sharecrm intelligence ip intellectual-property` |

#### 特殊组织 `s-organization`

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|----|----|----|----|
| 特殊组织及建筑市场信息查询 | 查询事业单位、机关、律所、社会组织、工会，或建筑市场项目、人员和不良行为信息。 | 通过 `actionType` 查询指定特殊主体或建筑市场信息，并可按企业名称、变更记录或变更日期筛选。 | `sharecrm intelligence s-organization special-organization` |

## Global海外B2B数据与CLI目录

Global面向非中国大陆企业及相关人员（含港澳台和其他辖区），覆盖企业发现/补全/详情、人员搜索/详情/按需补全、新闻和招聘。人员详情默认不请求邮箱与电话；需要联系方式时使用补全能力。企业和人员批量补全每次最多10条；人员批量中的邮箱/电话开关作用于整批。结果依匹配情况及字段覆盖，不应推断为全量。

| 名称 | 适用业务场景 | 指令内容概要 | CLI |
|:---|:---|:---|:---|
| 海外企业信息搜索 | 按目标市场条件筛选海外企业，或通过名称、域名查找企业候选。 | 按企业名称、域名、业务关键词、总部地区、行业、员工规模、营收等条件搜索，返回匹配的企业候选、外部组织 ID 及可用企业资料。 | `sharecrm intelligence global organization-search` |
| 海外企业信息补全 | 已知单家海外企业的名称或域名，需要匹配并补充客户资料。 | 使用企业域名或名称识别企业，返回匹配状态、外部组织 ID、行业、业务简介、规模、融资、地点等可用字段；优先同时提供域名和名称。 | `sharecrm intelligence global organization-enrich` |
| 海外企业详细信息 | 已有外部组织 ID，需要进一步了解该企业。 | 根据 `organizationId` 读取企业资料，可包含官网、公开主页、行业、简介、成立年份、估算员工数、营收融资、地点和上市相关字段。 | `sharecrm intelligence global organization-get` |
| 海外企业批量补全 | 处理一组明确的海外客户，批量匹配或补充企业资料。 | 通过 `records` 对象数组提交企业域名或名称，单次最多 10 条；按各条记录返回匹配结果，可用 `clientRef` 对应原始输入。 | `sharecrm intelligence global organization-bulk-enrich` |
| 海外企业人员搜索 | 查找目标企业员工、负责人或指定职位、职能、地区的人员候选。 | 按组织 ID、企业域名、姓名、职位、职级、关键词或地区等条件搜索，返回人员候选、外部人员 ID、职位及可用任职信息；需要联系方式时再使用人员补全。 | `sharecrm intelligence global people-search` |
| 海外企业人员详细信息 | 已有外部人员 ID，需要查看人员的职位、任职企业等资料。 | 根据 `personId` 读取姓名、职位、职级、职能、任职企业、公开主页和地点等字段；默认不请求邮箱和电话。 | `sharecrm intelligence global people-get` |
| 海外企业人员信息补全 | 已知具体人员，需要匹配其身份、补充任职资料或按需查询联系方式。 | 使用人员 ID、已知邮箱、个人主页、完整姓名或名字与姓氏组合识别人，企业名称和域名辅助匹配；明确需要时才开启邮箱或电话查询。 | `sharecrm intelligence global people-enrich` |
| 海外企业人员批量补全 | 已有一组明确人员，需要批量匹配或补充资料。 | 通过 `records` 提交人员识别条件，单次最多 10 条；可用 `clientRef` 对应原始输入，邮箱和电话开关作用于整批。 | `sharecrm intelligence global people-bulk-enrich` |
| 海外企业在招职位查询 | 了解目标企业当前招聘岗位、岗位地区和招聘方向。 | 根据 `organizationId` 和页码查询职位名称、岗位链接、地区、发布时间及最近可见时间；当前岗位快照不代表新增岗位数量。 | `sharecrm intelligence global organization-job-postings` |
| 海外企业新闻搜索 | 跟踪目标企业新闻，为客户研究和经营动态分析提供事实。 | 根据 `organizationIds` 查询，可限定发布日期、新闻类别和分页；返回标题、原文链接、来源域名、摘要和时间等信息，不等同于全网新闻检索。 | `sharecrm intelligence global organization-news-search` |

Global命令没有独立的产业链或合作历史查询接口；遇到此类问题，手册建议用Web Search补充官网、公告及合作案例。职位查询返回当前岗位快照，不代表新增岗位数量；新闻搜索不等同全网新闻检索。[情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>)

## 为Skill设计咨询情报CLI

当设计Skill需要企业、人员、风险或新闻信息，但不清楚有哪些命令时，可向客户情报Agent说明业务场景与目标信息，询问适用CLI、能查询什么数据及各自用途；无需先知道命令名。手册示例包括客户拜访准备、合作前外部风险核查、客户背景、新闻舆情、招投标、海外客户拜访和人员资料补全。风险核查和其他提示均为咨询写法示例，不表示对文中示例企业已实际执行查询。

![客户情报Agent咨询风险情报CLI的对话示例](../assets/fxiaoke-help/情报信息CLI清单与选用指南/image-02.png)
截图中用户提出合作前背景核查需求，Agent展示risk类别的组合CLI及ActionType映射表，并将风险主题与可选信息类型对应。画面是命令发现/解释的问答案例，没有执行具体企业查询，也不构成返回数据或租户可用性的证明。[情报信息 CLI 清单与选用指南原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:198>)

## 素材的可用边界

- 页面标注日期为2026-11-05；能力是该帮助页的描述，不能证明当前租户已开通、具备权限或每条CLI都已接入Agent。
- 手册说明部分预设CLI可由客户情报Agent发起，不将其扩大为全部清单命令都可在Agent中直接调用。
- 大陆类别目录和Global类别目录是不同服务对象范围；Global明确含港澳台。实际返回依赖企业/人员匹配与数据覆盖。
- company、risk与ip列出单类型与多类型命令；不能将该模式外推到全部类别。listed章节提供单类型命令条目，不代表其他查询模式不存在。
- “单次最多10条”限定在Global的企业/人员批量补全条目；不外推至所有CLI。
- 图片中的命令和字段为Agent回答示例，不是执行结果或客户数据。具体命令需依据目标环境的Method、CLI定义和当前版本核对。
- Global没有独立产业链/合作历史CLI，手册建议补充Web Search；不是说相关内容无法通过任何其他途径获得。

## 关键概念与关联

- 后台目录字段和命令分类机制：[[纷享销客客户情报Agent后台情报CLI目录与字段映射机制]]。
- 中国大陆企业情报与Global数据范围边界：[[纷享销客客户情报Agent中国大陆与Global情报CLI适用边界]]。
- 单类型和多类型组合查询的命令选择：[[纷享销客客户情报Agent单类型与多类型组合查询边界]]。
- 为Skill场景发现适用CLI的方法：[[纷享销客客户情报Agent在Skill设计中的CLI发现方法]]。
- 客户情报Agent身份和日期限定入口：[[纷享销客客户情报Agent]]。

## 来源与索引信息

- 原文URL：[https://help.fxiaoke.com/ee88/9e9f/6e07/1760](https://help.fxiaoke.com/ee88/9e9f/6e07/1760)
- 页面标注日期：2026-11-05
- 原文SHA-256：`d5bfe6268abacee87e887645a8d1491168279881efc1b3df5bdd65ddef7b1594`
- 原图SHA-256：image-01 `75741619913e2a68909d16cc48b3aa087ff0c2a54675b96cb2ee82712ef4961d`；image-02 `f681685dce6b1114e72bbd3495489c845026070013115d4eb85b76c767702701`
