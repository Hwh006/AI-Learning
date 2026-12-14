---
type: concept
title: ChatBI 分层查询生成
concept_type: 架构
sources: [sources/2026-09-25-第六天线下课ChatBI知识总结.md, sources/AI产品经理知识星球第十四章-14.3ChatBI与HeadlessBI实践.md, sources/AI产品经理知识星球第十四章-补充腾讯Supersonic.md, sources/AI产品经理知识星球第十四章-补充ChatBI产品项目案例.md]
status: draft
tags: ["ChatBI", "DSL", "逻辑SQL", "物理SQL", "查询规划"]
---

# ChatBI 分层查询生成

> 将自然语言先转受约束的中间表示和逻辑查询，再用工程规则适配数据库，逐层检查语义与执行结果。

## 是什么

材料提出 NL → DSL → 逻辑 SQL → 物理 SQL 链路：DSL 表达指标、度量与筛选，逻辑 SQL 表达数据库无关的查询意图，物理 SQL 适配 MySQL、StarRocks 等执行环境〔第六天线下课ChatBI知识总结 §二.3〕。这是一种方案描述，不证明某个系统已经上线。

## 有什么用

直接从用户话语生成物理 SQL 容易跳过指标口径、字段约束和数据库方言检查。中间层让意图、模型选择、语义查询和执行适配各有可检查的输出。

## 怎么运作

Supersonic图03的Mapper→Parser→Corrector→Translator由语义查询转物理SQL，Parser/Corrector后标S2SQL；正文JSON列metrics/dimensions/time_range/filters/analysis_type，未给正式Schema/语言同构。例JSON region=北京而SQL city_name=北京，地区/城市映射未证明；近7天SQL只有下界，GMV退款未定。规则校正/冲突/默认/成本详 [[语义查询生成后的规则校正与放行核对方法]]，不是模型格式正确即放行，不能据此宣布SQL和结果正确。〔[[AI产品经理知识星球第十四章-补充腾讯Supersonic]]；EXTRACTED（课程说法，新增检查若有则另标INFERRED）〕

学员MVP来源的四阶段只明确上下文融合/意图分流→语义与模型知识检索组指令包→独立澄清不清回问→生成SQL/图表；不自动同构为其他来源的DSL/逻辑SQL/S2SQL链。生成前交互详 [[问数生成前的上下文融合与意图澄清方法]]，具体实例 [[ChatBI智能数据问答MVP方案]]。原“生成SQL”未给执行器/鉴权/SQL校验与归因证据，不能由意图清晰推出执行成功。〔[[AI产品经理知识星球第十四章-补充ChatBI产品项目案例]]；EXTRACTED（课程说法，新增检查若有则另标INFERRED）〕

第14.3初版把歌曲库语义全给LLM，歌曲/艺人/专辑库字段变多便出现上下文不足/幻觉。SchemaMapper先把维度/指标存向量库+词典库，以向量空间距离/编辑距离召回当前所需Schema Elements，再组给Semantic Parser→S2SQL→Semantic Layer→物理SQL；没有融合权重/阈值/候选数，“大幅提升”无数据。复杂需求前置Planner召回专用Agent/工具、各自计划与可执行判断、执行后收集/总结；工具注册称Agent不等其自治/并行/容灾已实现。此链不必经过另一来源的DSL→逻辑SQL，S2SQL也未给通用DSL同构定义。对象准备回 [[ChatBI指标语义层]]，实例见 [[ChatBI与HeadlessBI融合查询方案]]。〔[[AI产品经理知识星球第十四章-14.3ChatBI与HeadlessBI实践]]；EXTRACTED（课程说法，新增检查若有则另标INFERRED）〕

输入为已识别的用户条件、语义模型和字段元数据。Planner 对复杂问题拆成单表查询、基于中间结果的关联、横向计算或纵向合并步骤；Executor 按当前步骤、表元数据和日期示例生成 DSL，再结合相似语法树样例生成逻辑 SQL；工程代码按目标数据库规则转换为物理 SQL；执行后返回数据集和错误状态〔第六天线下课ChatBI知识总结 §三.2 步骤三–四〕。原文还举了补聚合函数与日期格式规范的后处理例子，这类修正规则必须以指标定义为准。

在课程所述 Headless BI 链路中，模型先产出较简单的 S2SQL，Semantic Layer 再负责权限控制、缓存、解析/优化及物理 SQL 转换。Supersonic 补充方案增加 Semantic Corrector，对指标/维度支持、层级冲突、互斥条件、默认时间和高成本查询进行校正或拦截〔[14.3 来源](../sources/AI产品经理知识星球第十四章-14.3ChatBI与HeadlessBI实践.md) §5；[Supersonic 来源](../sources/AI产品经理知识星球第十四章-补充腾讯Supersonic.md) §3〕。

## 怎么用

先定义 DSL schema 与字段/指标白名单；分别保存 NL、命中的指标模型、DSL、逻辑 SQL、物理 SQL 与执行结果。对简单聚合、多表联结、同比环比、条件追加各准备金标样例；每层检查结构、字段权限、逻辑口径和最终结果。这里的白名单、日志与金标检查是针对原文失败模式作出的实施推导，非材料中已验证的实现。

## 适用场景

自然语言问数且需要多数据库适配、受控指标口径或复杂查询拆解时。简单、确定的固定指标查询可直接由受控查询模板执行。

## 容易混的点

DSL 合法不等于指标口径正确；逻辑 SQL 能解析不等于物理 SQL 能执行；物理 SQL 执行成功也不等于结果与分析师金标一致。Planner 是任务拆解层，不代替权限和字段校验。

## 失效边界

跨表关系缺失、业务别名错配、日期规则过时和聚合函数误加都会让查询得到错误结果。整理稿给 Few-shot 样例检索 >0.85 的相似度示例，但未说明模型、样本或误差分布；“三段式”只指 NL→DSL、DSL→逻辑 SQL、逻辑→物理 SQL 三次转换，不是准确率保证〔第六天线下课ChatBI知识总结 §二.3、§三.2 步骤四〕。

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[AI产品经理知识星球第十四章-补充腾讯Supersonic]] | Supersonic课程用业务语义索引→映射/解析→合法性、冲突、默认与成本校正→SQL转换；保原JSON/SQL，地区与城市过滤、退款口径、7天边界仍需核，生成成功不代表正确授权。 | EXTRACTED（课程） |
| [[AI产品经理知识星球第十四章-补充ChatBI产品项目案例]] | 学员MVP把上下文/意图分流、双知识检索、独立澄清门、SQL图表生成分四段；不清晰回问，闲聊引导。方案未给数据库执行/鉴权或因果验证，CoT不是归因结论证据。 | EXTRACTED（课程） |
| [[AI产品经理知识星球第十四章-14.3ChatBI与HeadlessBI实践]] | 语义治理统一指标与权限，ChatBI降低问数门槛；SchemaMapper按问句召回语义对象，Planner按复杂需求选工具。歌曲例和十图展示设计，不证明安全、准确率或秒级性能。 | EXTRACTED（课程） |
| [[2026-09-25-第六天线下课ChatBI知识总结]] 〔第六天线下课ChatBI知识总结 §二.3「NL → DSL」；§三.2「生成逻辑 SQL」〕 | 整理稿描述中间表示、逻辑到物理转换、Planner 类型和 SQL 后处理；没有生产测试结果。 | EXTRACTED（Manus AI 整理稿） |
| [[AI产品经理知识星球第十四章-14.3ChatBI与HeadlessBI实践]] 〔§4.2 融合 ChatBI + Headless BI；§5 具体实践〕 | S2SQL 交给语义层控制权限、缓存和 SQL 转换；SchemaMapper 召回语义对象，Planner Agent 处理复杂多工具需求。 | EXTRACTED（课程案例，未提供通用准确率） |
| [[AI产品经理知识星球第十四章-补充腾讯Supersonic]] 〔§3 / Semantic Corrector〕 | 增加合法性校验、冲突修正、默认值补全和高成本风险拦截。 | EXTRACTED（课程对 Supersonic 的描述） |
| [[AI产品经理知识星球第十四章-补充ChatBI产品项目案例]] 〔§智能数据问答 / 阶段1–4〕 | MVP 方案将追问、知识检索、意图澄清与 SQL/图表输出分阶段。 | EXTRACTED（学员方案，不代表已上线实现） |

## 相关

- [[ChatBI 与自然语言数据分析]]
- [[ChatBI指标语义层]]
- [[敏捷BI与ChatBI的选型]]
- [[AI产品评测与 Badcase 闭环]]

- [[ChatBI与HeadlessBI融合查询方案]]：与该同源页共享来源证据，并补足相邻链路。

- [[Supersonic]]：与该同源页共享来源证据，并补足相邻链路。

- [[AI产品经理知识星球第十四章-14.3ChatBI与HeadlessBI实践]]：与同源页共享已登记证据，并补足相邻方法、方案或实体上下文。

- [[AI产品经理知识星球第十四章-补充腾讯Supersonic]]：与同源页共享已登记证据，并补足相邻方法、方案或实体上下文。
