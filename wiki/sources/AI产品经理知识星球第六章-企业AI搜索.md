---
type: source
title: AI产品经理知识星球第6章：6.3-企业搜索理解路由与多场景案例
source_path: raw/articles/AI产品经理知识星球/第06章_实操案例/6.3_AI搜索_从知识获取迈向知识调用.md
sha256: 98952ba72a217fc5fb098ea49834b87720bfac61802819569621514581d8a700
material_type: 课程总结
reliability: 结构化原文
ingested_at: 2026-10-24T00:00:00+08:00
status: ingested
tags: ["AI产品", "RAG", "知识库", "意图识别", "Query路由", "课程资料"]
---

# AI产品经理知识星球第6章：6.3-企业搜索理解路由与多场景案例

> 企业搜索以业务路径组织意图，分规则/模型/检索样例识别、QP与LLM协作、准入校验、查询变换与数据源路由；另含多轮状态、动态追问、机构/影视/元宝/SDR四类独立案例。

## 核心观点

1. 企业搜索获取→调用→生产，三类搜索/两列表对照是作者简化，不推传统搜索没理解或所有简单RAG只关键词。意图/改写拆问/路由/PlanReActReflection为候选，不宣称保证正确。

2. 银行8单标签/业务路径8类别提示；other与不相关不同。根据处理路径而非仅主题分意图，静态官网直返/实时理财例只是教学，不生成真实推荐。闭集Prompt模糊也强选一与后面CICC/澄清不同策略保留。

3. 3.1单轮规则/向量Top3/分类训练/LLMPrompt或微调，串并排序融合；多轮语义分段或槽位继承（北京/前天天气）有误继承风险；有/无history训练样本。复合意图实体关系独立。

4. 3.2高频稳定BERT→低置信/新增检索意图库+rerank→LLM澄清；意图库专家/真日志/LLM泛化，Embedding FAISS/Milvus→TopK样例动态prompt→intent+slots，可选rerank。generate_similar_queries默认10示例20，gpt4-turbo温度0.8要求裸列表却response_format json_object/queries键；后重复整段，LangChain Document初始化被重复生成代码插断、FAISS建库失败None回空、槽位JSON字符串、k3→gpt3.5温度0输出JSON。仅示例，缩进/重复/占位key不可当可运行实现。测试林俊杰/广州无结果日志。硬插summer_sale2024与KB不对应。买一送一例选赠品发货意图不必然合理，保错误/歧义不仿效。

5. other低频/规则负词/向量重分类/聚类人工回标回训；0.6仅例。短句字典与长句大模型/增训练/截断分句是作者建议非普遍优越。新老切换代码把变化True=未完结/False=完结混在一起，不推普遍状态定义；后文明确分完成/任务切换。

6. QP：离线日志点击+标题详情→候选/人工标注→训练→审核过滤→词典/模型/阈值/索引版本；在线NewQuery→Tagging→纠错同义改写→POI/LBS→多路召回→候选。Tagging北京自由行；同义含翻译/英文/包含/错字，包含未必等价；Word2Vec SkipGram Top20候选+编辑共现语义/LR或XGBoost三分类+人工审核；typo拼音/形码；改写三候选行为/Doc2Vec/QueryTitle双塔→LTR→规则→TopK；经典/LBS/向量/个性化4召回合并过滤排序。

7. 传统QP高置信快路径，低置信长尾多约束LLM→Schema+业务规则→召回；失败追问/降级。自然语言杭州西湖800/国庆/父母输出city/poi/check_in/travelers/max_price，接口schema却city_id/poi_id/checkin/out/room_count/maxprice；国庆非标准日期缺checkout/roomcount不符合，不臆补。反例上海city配杭州poi/checkout早于in/-2房间。3.2.2前置资格合法→权限状态→安全→可用性→QP/LLM→统一结构校验；七行用户/安全/频控/开关/服务/范围/实验。后置名单特殊避让只有“待梳理”不写新规则；理解≠执行权。

8. Term实体/权重/紧密度：1962、周杰非周杰伦、雪花牛肉整体，PMI/共现/距离与LLM短语；更高效准确为无数据主张。

9. 3.4四方案：1Prompt18意图/50CoT/13k字符，2分意图2k+槽位3k/两节点10+分支低实时，3单轮RAG泛化例94.8%，4多轮RAGhistory/query/thought/处理/intent/slot各5–10case，语料表右侧缺失，assemble_message仅user历史且可能重复本轮；高相似可直返不调LLM；任务完成清意图历史。97.6%/2.7s=.28+2.43与后表D98%/.5+2.3等异口径不能合并。ABC表87/87/92/98，时延A4s+ B2s+2s C.5+2+2 D.5+2.3，单轮/多轮、无样本基线。开发低低中高/修复慢慢中较快。源表错注A/B保。不能一律4.0最佳。

10. 分层一级BERT粗分/二级LLMRule细分/NER或LLM抽槽位并正则日期金额校验。一级>=.8,.5-.79,<.5，二级>=.7,.4-.69,<.4为例值不授权执行。NER10–20数字订单号是本例，昨天2025日期非当前。意图模板must+.4 optional+.1 pattern+.3 negative-.5，>=.8/.6-.8/<.6与边界/负词优先潜在冲突保留不直接配置。

11. 多意图关系原因、二选一、优先/备选（催发货否则退款）用户确认，否认重抽记录badcase，情绪N轮(例3)/反复否认人工。源v12多意图schema部分不可读不补。状态4类延续/补槽/改槽/切任务，槽位时间+主动改标；旧置信低/跨任务/超时重识别，改品牌源文既说复用又说重路由可按冲突判断而非消歧。

12. 3.5机构搜索name→向量+LLM筛，name+attr→SQL+LLM，attr→SQL直返，other；schema省字段拼provinace_name，ohter错拼/双花括号/尾逗号保源。增强XML候选筛keeped/removed code仅现有候选，不许创造机构。精准对象与语义检索分工，未给权限/SQL安全参数实现。

13. fastText身份官方github本轮web开，Archived2024-03-19(readonly)，用途文本表示分类，未查版本能力。源性能10分钟10亿/1分钟50万30万类未复现。规则→fastText置信→BERT/GPT图不代表BERT等同生成式LLM。招行400+课程案例，表规则/BERT/LLM，图代码RULE_THRESHOLD .85/MODEL .85，不当真实可复现企业部署/当前政策。〔素材外·身份核对2026-10-24：[官方fastText仓库](https://github.com/facebookresearch/fastText)，只核用途与存档状态，未训练/安装。〕

14. 3.8任务切换三策略丢弃/完整挂起/已确认摘要。三场景图有正常/切换丢状态/回归摘要恢复，源底部截断。shortmemory turns raw/rewritten/route/reply/timestamp + suspended.agent/confirmed/pending +ttl2025.3.24→31例非通用TTL；最高优先为当前业务语义非全局authority。长期关键风测购买开户即写高可信、月/季批跑推标签中可信；>90天无佐证降可信仅例，与CRM冲突运营审核，不能自动覆盖。必须区分本次系统写规则与本聊天执行授权。

15. CICC:本轮仅核arxiv2403.18973标题/摘要，确为Conformal Intent Classification and Clarification for Fast and Accurate Intent Recognition(2024-03-27)。可用于候选集不确定转澄清；课程1意图进/2–3澄清/多空改述人工/高风险加人工为产品扩展，非论文一律阈值/保障。图另有情绪/已问轮次/系统可用策略表（自动稳定0–1轮、澄清轻不满未超限、人工激烈投诉/达上限/核心异常），无数值上限。不能从Top1相对最高推绝对可靠。〔素材外·书目核对2026-10-24：[CICC原论文摘要](https://arxiv.org/abs/2403.18973)，未据摘要扩写保证条件。〕

16. 动态条件追问≠意图澄清：意图已知但条件不足，确认条件后在剩余业务路径挑最分辨未知条件。Score=条件熵×log(受影响剩余组合)仅启发式无分布/熵公式基底/归一或实验。ETC入口出口例非当前收费规则；LLM纯prompt低风险MVP/规则筛允许候选+LLM排序话术/代码算分+LLM话术三分工，禁问重复和无关，不把高分当权限。

17. 小米影视6细类+前域判断，小模型分类，节目/艺人/剧情/联网→大模型生成卡，SBS同query统一标准，出卡率展示成功/相关query；CTR点击用户/展示总数混UV事件口径，无实测。课例非官方当前功能。

18. Query重写五法同义/样本/StepBack/拆问/HyDE可组合；不熟术语不改，StepBack图理想气体P/4与TimeQA两例非普遍胜CoT。HyDE假文档不真实，GPT→Contriever→真实文档，源同时说问+答和只假答两种；铁塔钢结构等假设不能当事实。策略选择prompt只列Paraphrase/StepBack/StructuredExpansion三法，与前五不同。4.4源退货→退款示例语义不等价必须标风险，不能推广同义规则。改写前后关键词合并也不许抹业务边界。

19. Pipeline Cache结构query→预处理全半角大小写繁简/删符号截断→粗phrase词细term词/新词→纠错归一扩展联想→权重紧密→意图→敏感时效/人工；动态热插拔为设计无性能保障。LogicalRouter看能力/边界/方法，SemanticRouter嵌入query/prompt选physics vs math不同对象，不等知识文档检索。

20. 路由8场景4访问方式vector/textspan/web/db，RouterName/Description/ExampleQueries与访问合同，输入query/intent/rewrite，输出示例selected_router单个但任务可多个，缺低置信/权限实现。

21. NL2SQLproducts9字段product_id/name/brand/category/price/rating/sales30d/stockstatus/updated_at，抽手机小米price<=3000排序salesdesc，参数化示意:category/:brand/:price/:limit，stock/rating可选。空集建议改条件或作者自动放宽不能静默违背用户约束；类型非负/rating0–5/排序核。示例小米13¥2899/4.6/15230是占位非当前商品信息。

22. factmemory可检索存储/explicit，procedural风格/策略微调或prompt，非所有程序记忆必须微调。ReAct北京中文→英文真实错误反馈再试25/26度两个例非天气事实；RunAPIRequest JSON实际只定义一个函数，正文另提Fix/Finish未完整schema。reasoning_chain只教学显式文本，不推可访问隐藏思考。搜索查找完成例为纸面轨迹，不运行。PlanSolve财报5子目标，文字称4工具但示例无完整定义；2021–23财务与公司历史只例数不可当事实；局部Replanner 竞争对手先定行业/取数对比，requiredoutputs表+结论；ReflectionChecker小米错年/名次以给定4依据核错，不保证依据真。两5.6重复保留。8场景模式表仅作者建议非必须PlanSolve来答PDCA。

23. 元宝：课程700场景/95%+高考报告/百万表/插件召回100%/毫秒抢占均无实验官方核验。图30TaskPlan→Search/Read/ReflectionPlanning循环→report(HunyuanT1/TurboS/DeepSeekR1/V3标名非当前部署)。需求理解→QueryPlanning/排序BERT→LLM/检索RAG→Agentic/抽取→生成摘要。SFT→检索反馈RL规划。插件多向量召回k→rankTopN→FC外部日历槽→API→相关过滤；>1wToken目录成本源例。Ranking正文13→30→70teacher/GenFR四维sentence loss/70→.5b INT8投机P991.2s→220ms，图却Stage1continuedtasks DocTitle/QueryDoc;Stage2 SFT14b→32b+WeightSum，Stage3 student0.5–3b/KL，Stage4相关/权威/时效/满足多目标加权，图文差异保留，不伪第四阶段有正文或P99可复现。RL图planner排序奖励+检索finalanswerreward两loop；消息bus/抢占只文字主张无合同。

24. classicDM ASR/NLU意图槽/DST状态/策略DPO/DM调度/KBAPI/NLG/TTS;DPO在此DialoguePolicyOptimization非DPO训练算法。图走外部tool仍汇入“无需外部数据直接回复”框表意不严谨保文字职责不照搬为可执行。文字输入无ASR、文本输出无TTS。

25. SDR CRM匿名课例不是用户项目：Identify/AccountResearch/Outreach/Meetingsecured/ConductMeetings。Autopilot补全总结、Copilot草稿建议人审、AISupported策略判断；UI输入/邮件/任务→SDR总控Serving→5专业Enrichment/Intelligence/OutreachPlanning/FollowUp/AutoCaptureUpdate→CRM/第三方(LinkedIn/ZoomInfo/Demandbase)/触达/会议/营销Tool。历史互动与补全→ICP/IBP/买方群/AIreadiness/DAMO/highengagement信号→并行cadence Day1Day3/内容/草稿→触达会议。人工审任务/节奏/邮件编辑/电话/会议与CPBDM组织，图自动触达不取消humanreview。80%手工/3.5h每天无样本，仅主张，不发任何外部消息。

从本例提炼的业务路径主方法见 [[企业AI搜索意图理解与多路径路由方法]]；跨案例任务/知识/工具拆解入口见 [[AI产品实操案例中的Agent方案拆解方法]]。本篇各机构、影视、元宝、SDR是独立课堂实例，不代表一个系统同时部署。

本篇知识入口：[[传统查询处理的离线资产与在线召回]]、[[查询理解准入与结构业务双重校验]]、[[查询词项的实体权重与短语紧密度]]、[[意图样例检索与低置信分层识别]]、[[候选意图集合驱动的澄清]]、[[基于剩余业务路径的动态追问]]、[[生成式排序的多目标评分与蒸馏]]、[[fastText]]、[[机构名称与属性分流检索方案]]、[[影视节目意图分类与卡片检索方案]]、[[多阶段规划与反思的元宝搜索参考方案]]、[[线索补全触达建议与人工审核的SDR方案]]、[[业务意图分类体系]]、[[在线问答路由与多轮对话]]、[[对话状态管理与槽位生命周期]]、[[Agent记忆生命周期与用户控制]]、[[检索前查询的扩展抽象分解与假设答案]]、[[查询改写的保意完整性与检索效果评价]]、[[计划执行与任务结果驱动的重规划]]、[[意图识别与Query改写顺序]]、[[提示词分类与微调模型的意图识别取舍]]、[[企业AI搜索意图理解与多路径路由方法]]。

## 证据摘录

- 「在现代智能系统中，企业的知识管理正逐步从传统的信息整理过渡到智能化的知识调用。我们可以将知识生命周期划分为三个阶段：知识获取 → 知识调用 → 知识生产」〔第 6 段「在现代智能系统中，企…」〕
  可用于支持：搜索由获取转调用，前916行含意图体系、单多轮、以搜代分和重复未运行代码。

- 「大厂传统 QP 已经比较成熟，新 AI 并不是直接替代传统 QP，而是采用混合方式：高频、稳定的搜索意图走传统 QP，以保证速度、稳定性和成本；长尾、复杂需求交给 LLM，发挥泛化能力。飞猪是页面举出的例子。」〔第 902 段「大厂传统 QP 已经…」〕
  可用于支持：高频稳定QP、长尾LLM为课程架构，首图实际通用层图。

- 「传统 QP 在真正检索商品之前，把自然语言 Query 翻译成搜索系统可执行的结构。原图展示用户输入“北京自由行”后，经 QP 理解与改写，形成目的地、意图和多路召回表达，再搜索候选商品。」〔第 906 段「传统 QP 在真正检…」〕
  可用于支持：北京自由行拆目的地/意图/多路召回；完整链QP-SP-HA3-粗排加权-LTP。

- 「原页流程图可见的离线环节：Query 日志/点击与商品标题/详情 → 候选词、Query 改写 → 人工标注 → 训练 → 人工审核/规则过滤 → 词典、模型、阈值和索引版本。在线环节：New Query → Tagging → 纠错/同义词/改写 → POI/LBS 理解 → 多路召回请求 → 候选返回。」〔第 912 段「原页流程图可见的离线…」〕
  可用于支持：日志点击/商品→候选标注训练审核→词典模型阈值索引版本，在线Tagging纠错POI多路。

- 「示例 Query“北京自由行”：北京 → 目的地标签；自由行 → 产品意图标签。」〔第 916 段「示例 Query“北…」〕
  可用于支持：北京目的地、自由行产品意图。

- 「原图展示 Query 经连续搜索学习、Word2Vec Skip-gram、候选生成 Top 20、编辑距离/共现/语义相似度、多路排序和人工审核，最终发布同义词资产。」〔第 918 段「原图展示 Query…」〕
  可用于支持：词向量Top20候选及多信号/人工审，包含关系不必等价。

- 「避免一个错字影响搜索。同音字可用拼音码表构造候选集合；形近字可通过标准字体图像重合、点距离，以及仓颉码、郑码、四角号码等结构编码计算相似性。」〔第 928 段「避免一个错字影响搜索…」〕
  可用于支持：拼音和结构编码作候选相似，不保证正确。

- 「页面列出的方法包括：从连续搜索中学习 Query 改写；使用 Doc2Vec 查找相似 Query；基于 Query—商品标题点击训练双塔语义模型；汇总多路候选；用 Learning to Rank 选择 Top K；通过规则过滤避免语义漂移。原图展示三路候选进入候选改写池，再经 Learning to Rank、规则过滤，得到 Top K 召回 Query。」〔第 930 段「页面列出的方法包括：…」〕
  可用于支持：行为/Doc2Vec/点击双塔→LTR→规则→TopK。

- 「QP 理解完 Query 后不一定只生成一条检索请求。旅行搜索需要多路找候选，再由后面的模块合并和排序。图示分支包括：经典召回（同义词/纠错/相似改写/POI）、LBS 召回（地点与距离）、向量召回（语义相似）、个性化召回（用户行为与偏好），汇入候选合并与过滤后排序。」〔第 933 段「QP 理解完 Que…」〕
  可用于支持：经典/LBS/向量/个性化合并过滤排序。

- 「页面先对比传统 QP 与 LLM 的能力，再展示混合链路：用户 Query → 前置规则（权限/安全/实时事实）→ 传统 QP（高频理解）→ 低置信/长尾需求交给 LLM → Schema＋规则校验 → 召回与排序。」〔第 936 段「页面先对比传统 QP…」〕
  可用于支持：低置信长尾LLM后Schema/业务核，示例字段与接口不一致不可直用。

- 「基于 3.2.1：高频、标准需求可以由传统 QP 识别；复杂、长尾需求可以由 LLM 补充理解。两条链路最终都会输出结构化的意图、槽位、实体和置信度。但理解用户想要什么，并不代表系统可以立刻生成答案。」〔第 957 段「基于 3.2.1：高…」〕
  可用于支持：前置资格检查不等后置策略，后置正文待梳理。

- 「3.2.1 本轮已按原图查看器可见边界归档并嵌入 9 张 source preview capture；它们不是原始下载文件。3.2.2 前置规则图同为 source preview capture，原始下载仍超时；后置策略部分原文仅标注“待梳理……”，未提供进一步规则细节。」〔第 991 段「3.2.1 本轮已按…」〕
  可用于支持：9QP预览+前置图、原始下载超时与后置缺正文。

- 「“意图识别”是对用户“Query（查询语句）整体语义”的理解，但在智能问答、智能检索等应用中，仅理解用户大致想干什么还不够，还需进一步拆解 Query 内部的关键元素：意图识别是“你想要什么”；Term 分析是“你在说什么”。」〔第 993 段「“意图识别”是对用户…」〕
  可用于支持：意图整体vs实体/权重/短语紧密度，1962/周杰/雪花牛肉各边界。

- 「1、1.0 初级方案（适合于 0–1，快速上线）：提示词驱动」〔第 1024 段「1、1.0 初级方案…」〕
  可用于支持：Prompt合并/分离/单轮RAG/多轮RAG，指标条件不同，阈值模板不当保证。

- 「在真实业务场景中（比如电商客服等），用户的query很多时候包含多个意思，比如：“快递怎么还没到？我要退款！”；“赶紧给我发货，不然我就退单”；“东西没收到，我是该退款还是换货？”；如果只识别单个意图，容易：（1）误判主诉求（直接退款，错过挽回）；（2）误执行高风险动作（退单 / 关单）；（3）反复追问，激怒用户」〔第 1444 段「在真实业务场景中（比…」〕
  可用于支持：多意图关系确认、状态管理、机构/fastText/招行、挂起记忆、CICC动态追问和影视。

- 「| 相同语义重写 | 普通适配 |」〔第 1858 段「| 相同语义重写 |…」〕
  可用于支持：同义/样本/抽象/拆解/HyDE可组合。

- 「根据给定问题，问询生成多个具有相同含义的表述，表述中可以有一样的词语，但不能完全一致，不要重复输出。如果给定问题，问询中有您不熟悉的词汇，请不要尝试重新表述它们。」〔第 1868 段「根据给定问题，问询生…」〕
  可用于支持：5问不重复，不熟词不改，素材指令只分析。

- 「举例：重写后的“入职手续如何办理” 在关键词匹配度上更接近“入职手续”，那么对应的文本块就更容易被搜索出来」〔第 1872 段「举例：重写后的“入职…」〕
  可用于支持：入职手续示例不等测得命中提升。

- 「根据用户给定的问题，生成多个含义一致但表述不同的问法，用于提升 AI 搜索系统的理解能力。」〔第 1878 段「根据用户给定的问题，…」〕
  可用于支持：保语义生成异表达。

- 「- 每个新问句需保留原始问题的语义内核，但表达方式要不同；」〔第 1880 段「- 每个新问句需保留…」〕
  可用于支持：保语义核、专词不改、输出5版本。

- 「"question": "长城到底有多长啊?我去年去看的时候走得好累",」〔第 1890 段「"question"…」〕
  可用于支持：长城单位古诗示例，抽象保业务关键限定，StepBack图非普遍收益。

- 「您是解决特定问题并提取更通用问题的专家，该问题可以找到回答特定问题所需的基本原则。」〔第 1977 段「您是解决特定问题并提…」〕
  可用于支持：找回答具体题所需基本原则。

- 「给定一个特定的用户问题，写一个更通用的问题，该问题需要回答才能回答特定问题。」〔第 1979 段「给定一个特定的用户问…」〕
  可用于支持：生成更一般问题，不熟词不改。

- 「用户 Query 中如果包含多个问题，比如需要多步执行才能完成，很难一次检索所有相关事实来解决任务。需要分别搜索，然后进行汇总，具体包括：」〔第 1987 段「用户 Query 中…」〕
  可用于支持：拆问依次求解可有依赖，两省新闻又是独立并行例。

- 「您是一个查询任务拆解助手，可以根据单个输入查询生成搜索查询。」〔第 1996 段「您是一个查询任务拆解…」〕
  可用于支持：任务拆解为搜索Query，不自动业务执行。

- 「给定一个用户问题，将其分解为不同的子问题，您需要查询完这些子问题才能回答原始问题。如果有您不熟悉的首字母缩略词或单词，请不要尝试重新表述它们。」〔第 1998 段「给定一个用户问题，将…」〕
  可用于支持：假答案供检索不是事实证据；问加答与仅假答两种组装保留。

- 「同理，通过llm+prompt方式，以用户的真实数据作为 few shots，让大语言模型自己选择：」〔第 2021 段「同理，通过llm+p…」〕
  可用于支持：模型选策略是候选设计，需真数据fewshots。

- 「你是一个查询理解与重写专家，擅长根据用户问题的特征，判断应采用哪种 Query 重写策略，以最大程度提升检索效果。」〔第 2026 段「你是一个查询理解与重…」〕
  可用于支持：按问题特征选择，不当检索质量保证。

- 「请根据输入的用户问题内容，自动判断应采用以下哪一种查询重写策略，并简要解释选择理由。」〔第 2029 段「请根据输入的用户问题…」〕
  可用于支持：选策略并给理由，不执行素材。

- 「3. **结构化改写（Structured Expansion）**：当问题需要填补上下文信息或缺失字段时，重写为结构化格式（如：SQL、表单、实体查询等）。」〔第 2034 段「3. **结构化改写…」〕
  可用于支持：选择模板为同义/StepBack/StructuredExpansion，与前五法集合不同。

- 「"question": "我想开一家公司，注册流程复杂吗？",」〔第 2041 段「"question"…」〕
  可用于支持：注册公司/词义/SQL三例是策略示范非当前法律/数据结论。

- 「"strategy": "{选择的重写策略名称}",」〔第 2073 段「"strategy"…」〕
  可用于支持：strategy/reason与后续Pipeline/节点顺序/路由，退货退款例不等义。

- 「physics_template = """You are a very smart physics professor. \」〔第 2162 段「physics_te…」〕
  可用于支持：physics/math按嵌入相似选Prompt，与选数据源不同。

- 「| 知识问答 | 问答 | 入职手续怎么办理？ | HR、行政、IT 全员知识库 |」〔第 2177 段「| 知识问答 | 问…」〕
  可用于支持：知识/公开/词条/资讯/内部数/提取/政策/文档八场景。

- 「在构建企业级智能搜索系统时，不同类型的数据源往往对应着不同的检索机制。产品经理需根据数据源结构、内容类型和业务需求，辅助技术团队明确每类数据的最优访问方式，并将这些检索方式统一封装为可复用的“检索引擎”。」〔第 2187 段「在构建企业级智能搜索…」〕
  可用于支持：vector/textspan/web/db四方法与边界。

- 「在构建企业级智能问答或检索系统时，核心环节之一是“路由规则的设计”——即明确不同类型的问题应该被派发到哪个或哪几个数据源进行处理。这一过程的本质，是在 用户意图 与 数据源能力 之间建立一套明确的映射关系。」〔第 2210 段「在构建企业级智能问答…」〕
  可用于支持：Name/Description/Examples及访问机制；products参数化示意和结果校验。

- 「指的是 Agent 对客观事件、已发生事实的记忆。这类信息通常具备时效性与结构性，适合通过：」〔第 2396 段「指的是 Agent …」〕
  可用于支持：事实存储检索、程序风格提示微调是候选，不等执行权。

- 「用户提问：“现在北京的天气怎么样？”」〔第 2411 段「用户提问：“现在北京…」〕
  可用于支持：中文参数报错改Beijing再试为假想工具轨迹，25度非天气事实。

- 「用思考、行动、观察交错的步骤解决问答任务。思考可以推理当前情况，行动可以分为三种类型：」〔第 2426 段「用思考、行动、观察交…」〕
  可用于支持：Search/Lookup/Finish教学，不运行Wikipedia或生成隐藏思维。

- 「问题：科罗拉多造山运动东部延伸到的区域的海拔范围是多少？」〔第 2431 段「问题：科罗拉多造山运…」〕
  可用于支持：科罗拉多高平原轨迹只源样本非真实本轮工具反馈。

- 「你是一名智能 Agent，具备推理与调用工具（函数）执行任务的能力。请通过 ReAct 的方式逐步解决问题。每一步包括以下结构：」〔第 2452 段「你是一名智能 Age…」〕
  可用于支持：可见思考行动观察是教学格式，不证明访问隐藏推理。

- 「"name": "RunAPIRequest",」〔第 2466 段「"name": "R…」〕
  可用于支持：RunAPIRequest实际一个schema，Fix/Finish正文提及缺定义，26度另例。

- 「Plan-and-Solve 模式受 COT（让我们一步步来）启发，因为 COT 本身就是列出任务的每一步，约等于制定计划的过程。论文原著里给出的提示词如下：这里的提示词本质上就是把零样本提示“让我们一步步来”做了各种增强。」〔第 2528 段「Plan-and-S…」〕
  可用于支持：CoT触发词扩展与运行时计划不同。

- 「你是一名具备规划能力的智能 Agent，受雇于商业分析师或投资者，负责根据用户提供的公司名称，撰写该上市公司的财务情况调查报告。」〔第 2533 段「你是一名具备规划能力…」〕
  可用于支持：商业报告为样本角色，不作当前投资分析。

- 「用户将输入一个上市公司名称，Agent 需要自动完成以下步骤：」〔第 2536 段「用户将输入一个上市公…」〕
  可用于支持：公司名输入，5子任务规划。

- 「1. 获取该公司的基本信息（注册地、主营业务、成立年份、所属行业等）；」〔第 2539 段「1. 获取该公司的基…」〕
  可用于支持：基本信息三年指标趋势同行风险。

- 「你可以通过调用内部知识库、外部财经数据 API 或搜索引擎等方式获取信息，并逐项回答上面的每个子任务内容。每完成一项分析，输出小节。」〔第 2545 段「你可以通过调用内部知…」〕
  可用于支持：源/API/搜索是可用渠道，没有真实接口执行。

- 「"company_name": "贵州茅台"」〔第 2550 段「"company_n…」〕
  可用于支持：茅台/宁德时代财务示意未经核，同行步骤可拆竞争者子任务。

- 「你是一个 Replanner Agent，当主 Agent 在任务执行过程中识别出某一步需要更细化的执行路径时，会将该步骤交由你来完成局部再规划。你的目标是：」〔第 2613 段「你是一个 Repla…」〕
  可用于支持：复杂子步骤细分且明确交付，不等无界全任务重跑。

- 「"step_context": "请对三一重工的财务状况进行同行业对比分析，包括市场地位和竞争对手表现。",」〔第 2621 段「"step_cont…」〕
  可用于支持：Replan结构/Checker/8模式选择/元宝4阶段/经典DM/SDR独立证据范围。

- 「意图识别并不是一次性设定就能完成的模块，而是一个可持续优化、持续学习的系统能力。随着用户使用频次的增加，系统会不断积累用户真实搜索行为、提问方式与选择路径的数据。这些反馈数据将反哺意图分类模型，帮助我们：」〔第 243 段「意图识别并不是一次性…」〕
  可用于支持：真实反馈优化不保证随意图增加一定变准。

- 「1、高频类目不断扩张，意图体系动态演进：」〔第 348 段「1、高频类目不断扩张…」〕
  可用于支持：稳定高频BERT、长尾样例检索与LLM澄清。

- 「def generate_similar_queries(intent_name, intent_description, seed_queries, count=10):」〔第 408 段「def genera…」〕
  可用于支持：10默认20例，JSON列表指令与对象格式冲突，未运行。

- 「def recognize_intent_with_rag(user_query):」〔第 787 段「def recogn…」〕
  可用于支持：检索3样例→LLM JSON，重复插断代码非已运行实现。

- 「用户问：「我怎么买一送一的活动商品？」」〔第 826 段「用户问：「我怎么买一…」〕
  可用于支持：买一送一选赠品发货未必合理，不仿效。

- 「2、超多意图分类的问题」〔第 834 段「2、超多意图分类的问…」〕
  可用于支持：低频other规则向量聚类人工回标。

- 「3、短句问题与处理」〔第 864 段「3、短句问题与处理…」〕
  可用于支持：短句规则/长句拆分与增训练为候选，不普适保证。

- 「if 变化为真（变化=True，意图未完结），则结合历史对话和当前查询进行召回。即在多轮对话中，历史对话与当前查询的结合能帮助模型更好地识别用户的意图」〔第 894 段「if 变化为真（变化…」〕
  可用于支持：源把变化和完结混写，不直接作状态定义。

- 「（3）用户query输入后，将query在 意图知识库中进行语义检索，召回最相似的泛化 Query 及对应意图，作为fewshots提交给 LLM。LLM 基于召回示例，结合用户query实现意图识别，再路由至槽位抽取（可选用 qwen-turbo、qwen-plus 等模型，意图识别准确率提升至 94.8%；仅适用于单轮意图且存在大量特异表达（方言、口语化表述）的垂类场景，多轮对话场景下效果不佳，且需要额外构建RAG意图知识库）」〔第 1203 段「（3）用户query…」〕
  可用于支持：特异表达单轮垂类，缺评测分母。

- 「好处：多轮理解能力强（准确率为 97.6%）；延迟可控，总耗时约 2.7 秒（RAG 召回 0.28s + 模型处理 2.43s）；Bad Case 修复快，仅需更新 意图知识库」〔第 1253 段「好处：多轮理解能力强…」〕
  可用于支持：2.7秒和97.6仅课例，后表98及时延异口径。

- 「6、分级意图（Hierarchical Intent Classification）」〔第 1332 段「6、分级意图（Hie…」〕
  可用于支持：一级粗分二级动作三级槽位，各自校验。

- 「7、【拓展】意图模板（很多公司会用这个词说自己意图是如何实现的）」〔第 1414 段「7、【拓展】意图模板…」〕
  可用于支持：正负词与阈值仅示例非通用操作许可。

- 「9、多轮对话下，多次命中了同样的意图和槽位，是否需要重新走意图识别流程」〔第 1483 段「9、多轮对话下，多次…」〕
  可用于支持：延续/补充/修改/切换决定识别与路由，不每轮盲重跑。

- 「“复合意图-实体关联”是指用户在一个对话中同时表达多个意图，且这些意图需要结合具体实体（如时间、地点、对象等）才能被准确理解的技术概念。」〔第 346 段「“复合意图-实体关联…」〕
  可用于支持：不能只有标签列表，实体及关系需区分。

- 「3.2.1 本轮已按原图查看器可见边界归档并嵌入 9 张 source preview capture；它们不是原始下载文件。3.2.2 前置规则图同为 source preview capture，原始下载仍超时；后置策略部分原文仅标注“待梳理……”，未提供进一步规则细节。」〔第 991 段「3.2.1 本轮已按…」〕
  可用于支持：后置仅待梳理，不补名单细节。

- 「短期记忆结构：suspended（“挂起已确认条件”）——只存已确认的结论，用户回来时从suspended恢复。」〔第 1716 段「短期记忆结构：sus…」〕
  可用于支持：只保已确认结论与pending，完整快照恢复另策略。

- 「（1）标签非固定，要带时间：超期自动降低可信度，3年前做的风测结论不一定代表用户现在的偏好。如：标签超过90天没有新的对话佐证，可信度自动下降，下次对话时AI会重新找用户确认。」〔第 1751 段「（1）标签非固定，要…」〕
  可用于支持：90天例值非统一TTL；业务证据和推断来源分开。

- 「（3）如果从对话推断的标签和CRM中的用户标签不一致：需交给运营审核判断，系统不做自动覆盖/更新。」〔第 1753 段「（3）如果从对话推断…」〕
  可用于支持：CRM不一致运营核，不自动覆盖。

- 「可以参考CICC（Conformal Intent Classification and Clarification for Fast and Accurate Intent Recognition）论文：https://arxiv.org/abs/2403.18973」〔第 1764 段「可以参考CICC（C…」〕
  可用于支持：论文标题身份核对，课程1/2–3/多空与风险策略不冒充论文全部保证。

- 「Score = 条件熵 × log(该条件影响的剩余组合数) 既看这个条件能否把候选路径区分开，也看它能覆盖多少剩余场景」〔第 1812 段「Score = 条件…」〕
  可用于支持：评分启发式无概率/熵/组合定义，无实验。

- 「a）出卡率 =卡片成功展示 / 总相关query」〔第 1849 段「a）出卡率 =卡片成…」〕
  可用于支持：出卡分母相关query；CTR点击用户/展示总数单位不清。

- 「（2）Semantic Routing：将query和一组prompt向量化表示，并基于相似性选择合适的prompt」〔第 2156 段「（2）Semanti…」〕
  可用于支持：query和Prompt嵌入选模板，不等数据库执行。

- 「RouterName：即该数据源对应的路由引擎名称；」〔第 2220 段「RouterName…」〕
  可用于支持：引擎名能力边界/例题与访问方式，选路不赋权。

- 「措施：提示“当前条件无结果”，建议：放宽价格上限/改品牌/改品类；也可自动降级（去掉 brand 或提高 price_max）后给候选」〔第 2363 段「措施：提示“当前条件…」〕
  可用于支持：源可自动放宽，实施必须保用户约束并明确变更属推导。

- 「你是一名内容核查助手（Checker Agent）。」〔第 2673 段「你是一名内容核查助手…」〕
  可用于支持：依据给定小米参考发现错年名次，参考本身未独立核。

- 「基于混元 T1 模型，结合内部多生态检索增强与Agent架构，搭建的 AI 搜索已应用于腾讯元宝、QQ 浏览器等 700 多个内部产品场景，复杂需求下可启动多轮反思机制。」〔第 2765 段「基于混元 T1 模型…」〕
  可用于支持：700产品95%+百万表均课程未核。

- 「（1）模型底座：13B → 30B → 70B 的生成式 Teacher 在搜索日志、问答对、权威文档上进行持续预训练，获得领域先验。」〔第 2798 段「（1）模型底座：13…」〕
  可用于支持：正文13/30/70与图14/32和student0.5–3B不同。

- 「（3）推理落地：70B Teacher 蒸馏至 0.5B Student，结合 INT8 量化与投机解码，在不牺牲效果的前提下，P99 延迟从 1.2 s 降至 220 ms。」〔第 2800 段「（3）推理落地：70…」〕
  可用于支持：P991.2s→220ms源主张缺实验，图未载同参数。

- 「（3）多智能体协同：Planning Agent、Retrieval Agent、Reflection Agent 通过消息总线共享状态，任务卡片在 Agent 间流转，支持毫秒级抢占与回退，确保复杂任务的容错与收敛。」〔第 2809 段「（3）多智能体协同：…」〕
  可用于支持：消息总线毫秒抢占回退未给实现验证。

- 「1、ASR → NLU → DM → KB/API → NLG → TTS，其中对话管理（DM）扮演决策大脑，负责管理上下文状态、确定下一步动作、协调业务系统调用，并驱动整个多轮任务流程闭环：」〔第 2812 段「1、ASR → NL…」〕
  可用于支持：状态/策略/动作分工，DPO是DialoguePolicyOptimization。

- 「AI的目标不是完全替代 SDR，而是让 SDR 的重点变成：strategic decisioning + client-facing activities」〔第 2842 段「AI的目标不是完全替…」〕
  可用于支持：AI补全草稿建议，人审节奏邮件电话会议。

- 「SDR：80% 手工工作由 AI 处理，每天至少节省 3.5 小时，把工作从重复执行转向策略和客户互动」〔第 2882 段「SDR：80% 手工…」〕
  可用于支持：80%/每天3.5h无测量不可作ROI。

````text
- 「![大厂AI搜索分层架构（飞书页面原图）](../../assets/AI产品经理知识星球_实操案例/6.3-大厂AI搜索分层架构-source-original.png)」〔第 904 段「![大厂AI搜索分层…」〕
  可用于支持：通用AI产品用户/应用/模型/数据算力算法层图，非QP专门流程。
````

````text
- 「![QP任务流程（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP任务流程-source-preview-capture.jpg)」〔第 907 段「![QP任务流程（s…」〕
  可用于支持：北京自由行目的地/意图/多路召回。
````

````text
- 「![QP完整搜索链路（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP完整搜索链路-source-preview-capture.jpg)」〔第 909 段「![QP完整搜索链路…」〕
  可用于支持：QP→SP→HA3→粗排加权→LTP。
````

````text
- 「![QP离线工厂与在线流水线（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP离线工厂在线流水线-source-preview-capture.jpg)」〔第 913 段「![QP离线工厂与在…」〕
  可用于支持：离线标注训练审核资产→在线词典模型阈值索引。
````

````text
- 「![QP同义词挖掘流程（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP同义词挖掘流程-source-preview-capture.jpg)」〔第 919 段「![QP同义词挖掘流…」〕
  可用于支持：Top20词候选多信号LR/XGBoost+人工审核，不将包含等同。
````

````text
- 「![QP多路改写流程（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP多路改写流程-source-preview-capture.jpg)」〔第 931 段「![QP多路改写流程…」〕
  可用于支持：三候选改写池→LTR→规则→TopK。
````

````text
- 「![QP多路召回（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP多路召回-source-preview-capture.jpg)」〔第 934 段「![QP多路召回（s…」〕
  可用于支持：经典/LBS/向量/个性化多路过滤排序。
````

````text
- 「![传统QP与LLM能力对比及混合链路（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP与LLM能力对比及混合链路-source-preview-capture.jpg)」〔第 937 段「![传统QP与LLM…」〕
  可用于支持：传统QP低成本解释、LLM长尾多约束各有所长。
````

````text
- 「![QP与LLM混合架构流程（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-QP与LLM混合架构流程-source-preview-capture.jpg)」〔第 938 段「![QP与LLM混合…」〕
  可用于支持：QP高置信直召回，低置信LLM需Schema业务校验失败追问降级。
````

````text
- 「![结构化输出与Schema校验示例（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.1-结构化输出与Schema校验示例-source-preview-capture.jpg)」〔第 940 段「![结构化输出与Sc…」〕
  可用于支持：杭州西湖国庆800JSON不满足后续ID/标准日期/房间等schema。
````

````text
- 「![前置规则流程图（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.2.2-前置规则流程图-source-preview-capture.png)」〔第 962 段「![前置规则流程图（…」〕
  可用于支持：前置合法权限安全可用→理解→统一校验，后置细则未给。
````

````text
- 「![4.0 RAG 多轮意图识别与槽位抽取流程（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.4-4.0-RAG多轮意图识别与槽位抽取流程-source-preview-capture.jpg)」〔第 1206 段「![4.0 RAG …」〕
  可用于支持：多轮历史→意图RAG与改写RAG→LLM融合→业务分支。
````

````text
- 「![意图识别流程图（viewport 014 完整图像区域截图，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-3.4-意图识别流程图-viewport-crop-v014.jpg)」〔第 1481 段「![意图识别流程图（…」〕
  可用于支持：意图关系确认与情绪/重复人工分支，微字不猜。
````

````text
- 「![多轮意图识别时序图（viewport 014 完整图像区域截图，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-3.4-多轮意图识别时序图-viewport-crop-v014.jpg)」〔第 1482 段「![多轮意图识别时序…」〕
  可用于支持：多轮时序全图微字有限，不臆补每消息/参数。
````

````text
- 「![业务对象搜索意图识别流程（飞书页面原图）](../../assets/AI产品经理知识星球_实操案例/6.3-业务对象搜索意图识别流程-source-original.png)」〔第 1512 段「![业务对象搜索意图…」〕
  可用于支持：name向量增强/name+attr SQL增强/attr SQL直返。
````

````text
- 「![业务对象搜索结构化输出示例（source preview capture，来源视口018）](../../assets/AI产品经理知识星球_实操案例/3.5-业务对象搜索结构化输出示例-source-preview-capture.jpg)」〔第 1513 段「![业务对象搜索结构…」〕
  可用于支持：结构输出三栏微字有限不补机构ID。
````

````text
- 「![规则引擎、FastText 与 BERT/GPT 意图识别时序图（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-规则引擎FastText与大模型意图识别时序图-source-preview-capture.jpg)」〔第 1653 段「![规则引擎、Fas…」〕
  可用于支持：规则成功返，否则fastText高置信返/低置信BERTGPT。
````

````text
- 「![招行多层意图识别策略表与实现代码（source preview capture，非原始下载文件，来源视口024）](../../assets/AI产品经理知识星球_实操案例/6.3-招行多层意图识别策略表与实现代码-source-preview-capture.jpg)」〔第 1693 段「![招行多层意图识别…」〕
  可用于支持：招行规则/BERT/LLM例，代码两个0.85阈值非生产证据。
````

````text
- 「![意图切换与回归的三场景时序图（完整边界 source preview capture；来源图底部内容被截断，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-多轮对话流程示例-source-preview-capture.jpg)」〔第 1708 段「![意图切换与回归的…」〕
  可用于支持：正常/切换丢弃/回归摘要恢复3场景，源底截断。
````

````text
- 「![短期记忆记录流程（source preview capture，非原始下载文件，来源视口026）](../../assets/AI产品经理知识星球_实操案例/6.3-短期记忆记录流程-source-preview-capture.jpg)」〔第 1714 段「![短期记忆记录流程…」〕
  可用于支持：记原问/理解/历史→选路/挂起→结论→写短期。
````

````text
- 「![短期记忆对话样例（source preview capture，非原始下载文件，来源视口026）](../../assets/AI产品经理知识星球_实操案例/6.3-短期记忆对话样例-source-preview-capture.jpg)」〔第 1715 段「![短期记忆对话样例…」〕
  可用于支持：短期问答样例文字微小，以正文可辨范围为准。
````

````text
- 「![长期记忆与标签更新机制（source preview capture，非原始下载文件，来源视口028）](../../assets/AI产品经理知识星球_实操案例/6.3-长期记忆与标签更新机制-source-preview-capture.jpg)」〔第 1748 段「![长期记忆与标签更…」〕
  可用于支持：关键事件即时高可信/月季批跑推断中可信；CRM一致更新冲突运营。
````

````text
- 「![CICC意图澄清流程与产品策略（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/3.9-CICC意图澄清与产品策略-source-preview-capture.png)」〔第 1794 段「![CICC意图澄清…」〕
  可用于支持：候选数量与风险人工、情绪/已问轮次/系统状态结合，阈值为课程策略。
````

````text
- 「![影视综 Agent 意图识别流程图（source preview capture，非原始下载文件，来源视口034）](../../assets/AI产品经理知识星球_实操案例/6.3-影视综Agent意图识别流程图-source-preview-capture.jpg)」〔第 1843 段「![影视综 Agen…」〕
  可用于支持：领域+6小类→节目/艺人/联网召回→LLM卡片与两指标。
````

````text
- 「![Step-Back Prompting 示例图（完整边界 source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-Step-Back-Prompting示例-source-preview-capture.jpg)」〔第 1973 段「![Step-Bac…」〕
  可用于支持：气体P/4与TimeQA示意，不能证明所有StepBack胜CoT。
````

````text
- 「![HyDE 模型示意图（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-HyDE示意图-source-preview-capture.jpg)」〔第 2008 段「![HyDE 模型示…」〕
  可用于支持：GPT假文档→Contriever→真文档，假文不当证据。
````

````text
- 「![Query理解 Pipeline 流程图（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-Query理解Pipeline流程-source-preview-capture.jpg)」〔第 2078 段「![Query理解 …」〕
  可用于支持：Cache/预处理词改写Term意图敏感时效人工模块可配置，非必统一顺序。
````

````text
- 「![Semantic Routing 示意图（完整边界 source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-Semantic-Routing示意图-source-preview-capture.jpg)」〔第 2157 段「![Semantic…」〕
  可用于支持：query/prompt嵌入相似选择模板。
````

````text
- 「![结构化数据检索流程图（NL2SQL）（source preview capture，非原始下载文件，来源视口053）](../../assets/AI产品经理知识星球_实操案例/6.3-NL2SQL结构化数据检索流程-source-preview-capture.jpg)」〔第 2300 段「![结构化数据检索流…」〕
  可用于支持：NL2SQL字段槽→模板→查询→结果校验生成，微字不补。
````

````text
- 「![AI 高考通多 Agent 流程图（source preview capture，非原始下载文件，来源视口073）](../../assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-AI高考通流程-source-preview-capture.jpg)」〔第 2767 段「![AI 高考通多 …」〕
  可用于支持：TaskPlanning→Search/Reading/ReflectionPlanning循环→Report，源标模型非当前部署。
````

````text
- 「![检索增强与 Agentic RAG 全链路对比图（source preview capture，非原始下载文件，来源视口074）](../../assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-搜索算法全链路-source-preview-capture.jpg)」〔第 2771 段「![检索增强与 Ag…」〕
  可用于支持：需求/排序/检索/总结四能力变迁。
````

````text
- 「![腾讯元宝 Query Planning 强化学习流程图（source preview capture，非原始下载文件，来源视口075）](../../assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-Query-Planning-RL-source-preview-capture.jpg)」〔第 2783 段「![腾讯元宝 Que…」〕
  可用于支持：planner子问→websearch→LLM评分RL奖励，非业务实测。
````

````text
- 「![元宝搜索插件系统、回包速度优化与高质量样本流程（source preview capture，非原始下载文件，来源视口076）](../../assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-插件系统与高质量样本流程-source-preview-capture.jpg)」〔第 2794 段「![元宝搜索插件系统…」〕
  可用于支持：插件召排外知FC/API相关过滤及构建泛化样本图，微字不补。
````

````text
- 「![LLM Ranking 四阶段示意图（完整边界 source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-LLM-Ranking四阶段示意图-source-preview-capture.jpg)」〔第 2802 段「![LLM Rank…」〕
  可用于支持：四阶段继续预训练/SFT14–32B/蒸馏0.5–3B/四目标加权，与正文规模有差异。
````

````text
- 「![腾讯元宝 RAG Task Alignment with RL 流程图（source preview capture，非原始下载文件，来源视口077）](../../assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-RAG-Task-Alignment-RL-source-preview-capture.jpg)」〔第 2805 段「![腾讯元宝 RAG…」〕
  可用于支持：规划奖励与最终答案奖励回路，未给真实训练实验。
````

````text
- 「![经典对话系统流程图（飞书页面原图）](../../assets/AI产品经理知识星球_实操案例/6.3-经典对话系统流程-source-original.png)」〔第 2813 段「![经典对话系统流程…」〕
  可用于支持：ASR可选→NLU→DM/DST/DPO→KBAPI→NLG文本或TTS；DPO此处策略优化。
````

````text
- 「![SDR Process 销售开发流程（source preview capture，非原始下载文件，来源视口080）](../../assets/AI产品经理知识星球_实操案例/6.3-SDR-Process销售开发流程-source-preview-capture.jpg)」〔第 2840 段「![SDR Proc…」〕
  可用于支持：人工SDR识别研究触达约会开会链，非用户项目。
````

````text
- 「![To-Be 目标旅程：数字员工（source preview capture，非原始下载文件，来源视口081）](../../assets/AI产品经理知识星球_实操案例/6.3-SDR-To-Be目标旅程-source-preview-capture.jpg)」〔第 2866 段「![To-Be 目标…」〕
  可用于支持：AI补全推荐草稿/人工review与客户互动分工。
````

````text
- 「![AI SDR 如何工作流程图（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-AI-SDR如何工作流程图-source-preview-capture.jpg)」〔第 2878 段「![AI SDR 如…」〕
  可用于支持：多源补全→账号研究→并行cadence/内容/草稿→触达会议，非当前发送授权。
````

````text
- 「![SDR 利益相关方价值（source preview capture，非原始下载文件，来源视口083）](../../assets/AI产品经理知识星球_实操案例/6.3-SDR利益相关方价值-source-preview-capture.jpg)」〔第 2887 段「![SDR 利益相关…」〕
  可用于支持：SDR/BDMCP/区域管理/潜客四利益方，80%3.5h为主张。
````

````text
- 「![Agentic AI应用架构：AI SDR总控Agent与专业子Agent（source preview capture，非原始下载文件）](../../assets/AI产品经理知识星球_实操案例/6.3-SDR-Agentic-Workflow架构-source-preview-capture.jpg)」〔第 2903 段「![Agentic …」〕
  可用于支持：UI/Serving总控5子/Tool三层，连接CRM数据触达会议内容工具。
````


## 原文配图

以下沿用原文配图与顺序；源图遮挡、截断及截图属性以raw记录为准，图片存在不代表图中结论已验证。

![大厂AI搜索分层架构（飞书页面原图）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-大厂AI搜索分层架构-source-original.png)

![QP任务流程（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP任务流程-source-preview-capture.jpg)

![QP完整搜索链路（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP完整搜索链路-source-preview-capture.jpg)

![QP离线工厂与在线流水线（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP离线工厂在线流水线-source-preview-capture.jpg)

![QP同义词挖掘流程（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP同义词挖掘流程-source-preview-capture.jpg)

![QP多路改写流程（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP多路改写流程-source-preview-capture.jpg)

![QP多路召回（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP多路召回-source-preview-capture.jpg)

![传统QP与LLM能力对比及混合链路（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP与LLM能力对比及混合链路-source-preview-capture.jpg)

![QP与LLM混合架构流程（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-QP与LLM混合架构流程-source-preview-capture.jpg)

![结构化输出与Schema校验示例（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.1-结构化输出与Schema校验示例-source-preview-capture.jpg)

![前置规则流程图（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.2.2-前置规则流程图-source-preview-capture.png)

![4.0 RAG 多轮意图识别与槽位抽取流程（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.4-4.0-RAG多轮意图识别与槽位抽取流程-source-preview-capture.jpg)

![意图识别流程图（viewport 014 完整图像区域截图，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-3.4-意图识别流程图-viewport-crop-v014.jpg)

![多轮意图识别时序图（viewport 014 完整图像区域截图，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-3.4-多轮意图识别时序图-viewport-crop-v014.jpg)

![业务对象搜索意图识别流程（飞书页面原图）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-业务对象搜索意图识别流程-source-original.png)

![业务对象搜索结构化输出示例（source preview capture，来源视口018）](../../raw/assets/AI产品经理知识星球_实操案例/3.5-业务对象搜索结构化输出示例-source-preview-capture.jpg)

![规则引擎、FastText 与 BERT/GPT 意图识别时序图（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-规则引擎FastText与大模型意图识别时序图-source-preview-capture.jpg)

![招行多层意图识别策略表与实现代码（source preview capture，非原始下载文件，来源视口024）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-招行多层意图识别策略表与实现代码-source-preview-capture.jpg)

![意图切换与回归的三场景时序图（完整边界 source preview capture；来源图底部内容被截断，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-多轮对话流程示例-source-preview-capture.jpg)

![短期记忆记录流程（source preview capture，非原始下载文件，来源视口026）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-短期记忆记录流程-source-preview-capture.jpg)

![短期记忆对话样例（source preview capture，非原始下载文件，来源视口026）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-短期记忆对话样例-source-preview-capture.jpg)

![长期记忆与标签更新机制（source preview capture，非原始下载文件，来源视口028）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-长期记忆与标签更新机制-source-preview-capture.jpg)

![CICC意图澄清流程与产品策略（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/3.9-CICC意图澄清与产品策略-source-preview-capture.png)

![影视综 Agent 意图识别流程图（source preview capture，非原始下载文件，来源视口034）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-影视综Agent意图识别流程图-source-preview-capture.jpg)

![Step-Back Prompting 示例图（完整边界 source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Step-Back-Prompting示例-source-preview-capture.jpg)

![HyDE 模型示意图（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-HyDE示意图-source-preview-capture.jpg)

![Query理解 Pipeline 流程图（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Query理解Pipeline流程-source-preview-capture.jpg)

![Semantic Routing 示意图（完整边界 source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Semantic-Routing示意图-source-preview-capture.jpg)

![结构化数据检索流程图（NL2SQL）（source preview capture，非原始下载文件，来源视口053）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-NL2SQL结构化数据检索流程-source-preview-capture.jpg)

![AI 高考通多 Agent 流程图（source preview capture，非原始下载文件，来源视口073）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-AI高考通流程-source-preview-capture.jpg)

![检索增强与 Agentic RAG 全链路对比图（source preview capture，非原始下载文件，来源视口074）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-搜索算法全链路-source-preview-capture.jpg)

![腾讯元宝 Query Planning 强化学习流程图（source preview capture，非原始下载文件，来源视口075）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-Query-Planning-RL-source-preview-capture.jpg)

![元宝搜索插件系统、回包速度优化与高质量样本流程（source preview capture，非原始下载文件，来源视口076）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-插件系统与高质量样本流程-source-preview-capture.jpg)

![LLM Ranking 四阶段示意图（完整边界 source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-LLM-Ranking四阶段示意图-source-preview-capture.jpg)

![腾讯元宝 RAG Task Alignment with RL 流程图（source preview capture，非原始下载文件，来源视口077）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-Tencent-Yuanbao-RAG-Task-Alignment-RL-source-preview-capture.jpg)

![经典对话系统流程图（飞书页面原图）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-经典对话系统流程-source-original.png)

![SDR Process 销售开发流程（source preview capture，非原始下载文件，来源视口080）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-SDR-Process销售开发流程-source-preview-capture.jpg)

![To-Be 目标旅程：数字员工（source preview capture，非原始下载文件，来源视口081）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-SDR-To-Be目标旅程-source-preview-capture.jpg)

![AI SDR 如何工作流程图（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-AI-SDR如何工作流程图-source-preview-capture.jpg)

![SDR 利益相关方价值（source preview capture，非原始下载文件，来源视口083）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-SDR利益相关方价值-source-preview-capture.jpg)

![Agentic AI应用架构：AI SDR总控Agent与专业子Agent（source preview capture，非原始下载文件）](../../raw/assets/AI产品经理知识星球_实操案例/6.3-SDR-Agentic-Workflow架构-source-preview-capture.jpg)

## 素材的可用边界

- 本轮阅读全文3126行、41张图，raw SHA保持不变。复用raw记录的001–084视口OCR对照，085白屏、086界6.4、111误存首页；不冒充本轮重新截图或人工核验。3图标source-original，其余preview/crop，不将预览当原始媒体下载。

- 55机器取证单元部分由重复围栏/代码内标题形成，Two prompts等不是知识主标题；按精确原文物理行定位重复结构，所有单元仍逐个record。原代码缩进、重复/插断、缺字段/样例拼写/JSON数组与json_object冲突等不改raw且未运行。

- 图13/14/16/21/29等微字仍不可逐字读，按可辨与正文范围；3.8源时序图自身底部截断、3.4表右侧缺失、多意图图字段不清保缺口。QP分层图实际通用AI产品层级，不把文件名当流程证据。

- 后置名单/特殊避让只有待梳理，不补规则。查询理解/高置信不等写授权；Schema合法不等业务可行，示例国庆/城市名称到ID、checkout/roomcount仍缺，不猜参数。

- 意图识别/召回准确率94.8/97.6/87/87/92/98%、2.7秒与分解时间、分层阈值、90天、3轮、5–10case、模板加减分、400+意图、fastText速率均为课程例/主张，样本/分母/硬件/实验不足，不统一为基准、当前能力或可上线参数。

- 同义例退货变退款、买一送一归赠品发货、示例自动放宽检索条件存在语义风险；保原问、任务条件与用户确认。月日、股价/财务/商品价格库存/事故/天气/收费规则均为教学，不作当前业务事实或建议。

- 元宝700产品、95%+、百万表、100%插件召回、P99降时延/毫秒抢占仅课程说法未官方实测。Ranking正文与四阶段图规模/学生范围不同，保两口径；Planner/检索RL只是设计，无训练实验或生产恢复合同。

- SDR匿名课例与用户经历无关，80%/3.5小时无测量；自动触达图与人审草稿/节奏分工并列，未发送邮件/LinkedIn/营销消息、未调用CRM/数据库/模型或部署任何系统。

- 外部仅核CICC论文书目/摘要与fastText官方库身份存档，引用就近标素材外；课程性能未外证。置信集1/2–3/多空及风险/情绪/轮次是课程产品策略，不把有限摘要当普遍保障。
