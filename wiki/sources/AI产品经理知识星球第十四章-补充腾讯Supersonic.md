---
type: source
title: AI产品经理知识星球第十四章：Supersonic语义查询与校正
source_path: raw/articles/AI产品经理知识星球/第14章_应用案例/补充_腾讯开源Chatbi-supersonic.md
sha256: 9e55d726d48c9a11ac93d9c4be0e92acf3ba7b93939ce4548713964998bf3c86
material_type: 课程总结
reliability: 结构化原文
ingested_at: 2026-10-24T00:00:00+08:00
status: ingested
tags: ["Supersonic", "ChatBI", "语义查询", "语义修正", "查询校验", "课程资料"]
---

# AI产品经理知识星球第十四章：Supersonic语义查询与校正

> Supersonic课程用业务语义索引→映射/解析→合法性、冲突、默认与成本校正→SQL转换；保原JSON/SQL，地区与城市过滤、退款口径、7天边界仍需核，生成成功不代表正确授权。

## 核心观点

原“只做Text2SQL一定翻车”是作者对语义/复杂查询/幻觉风险的强调，不能视所有产品必败。三缺口：GMV是否退款/多别名，join/窗口/公式复杂，表字段幻觉及可运行却语义错误。对象 [[Supersonic]]；融合让模型问句语义接治理数据模型，不直接承担全部物理SQL。素材外仅核[官方仓库身份与About定位](https://github.com/tencentmusic/supersonic)，不导入当前功能、版本/参数或克隆部署。raw“git一下”是原文建议，非本次执行指令。

图03主线ChatBI Interface→Schema Mapper→Semantic Parser→Semantic Corrector→Semantic Translator→Physical Data Model，Parser与Corrector后标S2SQL；KB连接语义模型，HeadlessBI由分析工程师维护metrics/dimensions/tags、物理表列由数据工程师侧接入。另见Chat Memory、Chat Plugin、Visualization Chats，但正文未展开其记忆/插件合同，不补自治工具/上下文实现。图01仅趋势问数界面不证明准确率/生产状态，图02是两范式融合。

KB从语义模型自动抽指标名/别名、字段含义、可选维度、表关系。Mapper将“最近一周北京销售情况”映时间/地区/指标≈销售额而非订单数；近似是示例，不证明销售情况唯一等销售额。治理机制 [[ChatBI指标语义层]]；复杂别名/歧义需保用户需求，不凭库存在就认业务口径确定。

Parser示例问“最近7天，北京每个城市的销售额和订单数趋势”，结构为metrics/dimensions/time_range/filters/analysis_type五类，原JSON完整保：

```json
{
  "metrics": [
    {"name": "销售额", "semantic_id": "gmv"},
    {"name": "订单数", "semantic_id": "order_cnt"}
  ],
  "dimensions": [
    {"name": "城市", "semantic_id": "city"},
    {"name": "时间", "semantic_id": "date"}
  ],
  "time_range": {
    "type": "relative",
    "value": "last_7_days",
    "granularity": "day"
  },
  "filters": [
    {"dimension": "region", "operator": "=", "value": "北京"}
  ],
  "analysis_type": "trend"
}
```

这里region=北京与city维度同时出现，地区/城市层级不明，示例gmv也未给是否扣退款/订单状态口径。不能替作者默改字段或认JSON就是生产Schema。

Corrector四类工程动作：检查指标/维度/组合是否合法；修层级/互斥/重复冲突；缺时间默认最近7天/缺维度总体；行数过大和高成本拦截。它们不是模型一句“看起来正确”的同义词，缺阈值/冲突裁决/用户确认与成本估计协议。方法 [[语义查询生成后的规则校正与放行核对方法]] 结合当前例保待核，不拿7天默认当所有问数要求。

Translator原SQL完整保存：

```sql
SELECT
    dim_city.city_name AS city,
    fact_order.order_date AS date,
    SUM(fact_order.order_amount) AS gmv,
    COUNT(DISTINCT fact_order.order_id) AS order_cnt
FROM fact_order
JOIN dim_city
    ON fact_order.city_id = dim_city.id
WHERE
    dim_city.city_name = '北京'
    AND fact_order.order_date >= CURRENT_DATE - INTERVAL '7' DAY
GROUP BY
    dim_city.city_name,
    fact_order.order_date
ORDER BY
    fact_order.order_date;
```

SQL用city_name=北京，而JSON是region=北京，语义层级映射未证明等价；“北京每个城市”本身待澄清。SUM(order_amount)不说明退款处理，CURRENT_DATE减7天只给下界，无时区/上界/是否含当天合同。COUNT DISTINCT订单ID/按城市日期分组是源代码，不等现场数据算对或SQL已执行。查询生成机制 [[ChatBI分层查询生成]]；具体融合方案 [[ChatBI与HeadlessBI融合查询方案]] 保不同来源段落。

意图清晰只解决要查什么，后续仍需语义合法/权限/SQL结果分别核。交互可参独立学员方法 [[问数生成前的上下文融合与意图澄清方法]]，但该四阶段不属于本Supersonic实现。源无评测/SQL执行日志/拒绝或回退合同，不能据图和默认补全称防幻觉、无越权、归因准确已证。总入口 [[ChatBI 与自然语言数据分析]]。

本篇知识入口：[[语义查询生成后的规则校正与放行核对方法]]、[[ChatBI指标语义层]]、[[ChatBI分层查询生成]]、[[ChatBI与HeadlessBI融合查询方案]]、[[Supersonic]]。

## 证据摘录

- 「https://github.com/tencentmusic/supersonic/tree/master（建议你可以git一下到本地）」〔第 9 段「https://gi…」〕
  可用于支持：来源链接非克隆指令。

- 「只做 Text2SQL 一定会翻车。大多数 ChatBI 产品的逻辑是：用户一句话 → LLM → SQL → 数据库，会存在3种大问题：」〔第 13 段「只做 Text2SQ…」〕
  可用于支持：作者绝对说法不普遍化。

- 「1. 业务语义缺失：指标口径不清，例如 GMV/成交额是否包含退款；业务别名很多，例如销售额、收入、营业额。」〔第 14 段「1. 业务语义缺失：…」〕
  可用于支持：GMV退款/别名。

- 「2. 复杂 SQL 对 LLM 不友好：多表 join、窗口函数和业务计算公式等会增加生成难度。」〔第 15 段「2. 复杂 SQL …」〕
  可用于支持：join/窗口/公式。

- 「3. 幻觉不可控：表不存在也可能生成，字段写错但 SQL 仍可能继续运行。」〔第 16 段「3. 幻觉不可控：表…」〕
  可用于支持：字段错误仍可能执行。

- 「理解用户在问什么，将问题映射到已有业务语义，生成语义查询而非直接生成 SQL。」〔第 18 段「理解用户在问什么，将…」〕
  可用于支持：映已有语义后转SQL。

- 「## 3、整体流程」〔第 21 段「## 3、整体流程…」〕
  可用于支持：图3提供组件框架，正文分展开。

- 「模型知识库从语义模型自动抽取业务词典和结构索引，包括：」〔第 25 段「模型知识库从语义模型…」〕
  可用于支持：自动词典/索引。

- 「1. 指标名及别名。」〔第 26 段「1. 指标名及别名。…」〕
  可用于支持：指标别名。

- 「2. 字段含义。」〔第 27 段「2. 字段含义。…」〕
  可用于支持：字段含义。

- 「3. 可选维度。」〔第 28 段「3. 可选维度。…」〕
  可用于支持：允许维度。

- 「4. 表之间的关系。」〔第 29 段「4. 表之间的关系。…」〕
  可用于支持：表关系。

- 「将用户表达映射到 AI 系统认识的业务概念。示例：用户 query：“最近一周北京的销售情况怎么样？”Schema Mapper 会识别出：时间=最近一周、地区=北京、指标≈销售额（不是订单数）。」〔第 31 段「将用户表达映射到 A…」〕
  可用于支持：销售情况映销售额是近似示例。

- 「把人话翻译成系统能理解的业务语义结构。示例：用户 query：“最近7天，北京每个城市的销售额和订单数趋势怎么样？”该用户 query 实际包含5类语义信息：」〔第 33 段「把人话翻译成系统能理…」〕
  可用于支持：五类结构输出。

- 「1. 语义合法性校验：指标是否存在、维度是否支持、组合是否合法。」〔第 57 段「1. 语义合法性校验…」〕
  可用于支持：指标/维度/组合。

- 「2. 语义冲突修正：处理层级冲突（区域/城市）、互斥条件、重复条件。」〔第 58 段「2. 语义冲突修正：…」〕
  可用于支持：层级/互斥/重复。

- 「3. 默认值补全：未写时间时自动补最近 7 天；未写维度时默认总体。」〔第 59 段「3. 默认值补全：未…」〕
  可用于支持：缺时间7天/缺维度总体示例。

- 「4. 风险拦截：处理查询行数过大、高成本查询。」〔第 60 段「4. 风险拦截：处理…」〕
  可用于支持：高行数/高成本。

- 「最终生成的 SQL 示例：」〔第 62 段「最终生成的 SQL …」〕
  可用于支持：完整SQL保存不执行。


## 原文配图

以下沿用原文配图与顺序；源图遮挡、截断及截图属性以raw记录为准，图片存在不代表图中结论已验证。

![Supersonic 产品界面](../../raw/assets/AI产品经理知识星球_应用案例/补充腾讯Supersonic-01_产品界面.jpg)

![ChatBI 与 Headless BI 融合示意](../../raw/assets/AI产品经理知识星球_应用案例/补充腾讯Supersonic-02_融合架构.jpg)

![Supersonic 整体流程](../../raw/assets/AI产品经理知识星球_应用案例/补充腾讯Supersonic-03_整体流程.jpg)

## 素材的可用边界

- 三图已视读/核SHA；JSON/SQL按当前raw完整保留，原字段/疑似不一致不修正文；不克隆/部署项目或执行SQL。

- JSON region=北京与SQL city_name=北京缺映射合同，“北京每个城市”层级本身含糊；GMV退款/状态及7天时区/上下界未知，代码可解析不证明口径和结果正确。

- 默认最近7天/总体是源例非统一规则，高成本/行数无阈值；四Corrector动作不等鉴权或效果已证。仓库外核仅身份/About，不把新README功能、实现或当前维护移入课程。
