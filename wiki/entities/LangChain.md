---
type: entity
title: 应用开发框架（LangChain）
aliases: [LangChain]
entity_type: 工具
sources: [sources/AI产品经理知识星球第十三章-AI评测体系.md, sources/AI产品经理知识星球第十四章-14.1金融风控.md, sources/AI产品经理知识星球第4章-4.2.2-递归分割.md, sources/AI产品经理知识星球第4章-4.2.3.4-父子索引与监控.md, sources/AI产品经理知识星球第4章-4.10.10.3-多查询与混合检索示例.md, sources/AI产品经理知识星球第4章-4.10.10.4-术语声明校验与释义呈现.md, sources/AI产品经理知识星球第4章-4.10.10.5-术语裁判与结构契约.md, sources/AI产品经理知识星球第5章-5.0.5-记忆分层摘要与检索范围.md, sources/AI产品经理知识星球第5章-5.0.7-六类框架与课程产品图示.md, sources/AI产品经理知识星球第5章-5.3.3.2-组件预加载与四段迭代执行.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [LangChain, AI评测, YouTube]
---

# 应用开发框架（LangChain）

> 课程用于智能体 chain 定义和递归文档切分的框架。

## 是什么

第十三章关联视频标题中，“LangChain”作为标题署名出现；第十四章金融风控案例将其作为 chain 定义的示例。第4章另给递归文档切分示例；当前版本与完整能力未核验。

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 名称 | LangChain | [[AI产品经理知识星球第十三章-AI评测体系]] |
| 出现形式 | YouTube 视频标题署名 | 同上 |
| 金融风控材料中的用法 | 将业务决策知识固定在智能体 chain 定义中 | [[AI产品经理知识星球第十四章-14.1金融风控]]〔§2.1〕 |
| 当前状态 | 未知 | 本素材未说明 |

## 素材中的定位

EXTRACTED：第5.3.3.2作者批评封装过重、异步并发/版本兼容/可控性与初始化耗时，进而介绍Go自研Agent；未给LangChain版本、Python运行配置/负载或端到端阶段数据，不能据此普遍断言企业高并发不适用。源码无实现、50%以上指标不明，案例预加载机制见 [[智能体组件预加载与请求状态隔离]]，四阶段职责补充在 [[智能体运行时的组装执行与记录]] 中，不能当LangChain自身实现。〔[[AI产品经理知识星球第5章-5.3.3.2-组件预加载与四段迭代执行]] 开篇批评与初始化〕

第5.0.7把LangChain与 [[LangGraph]] 合写为模块化工具链，称有Memory/Tools/Planning标准化接口并可集成RAG/图谱、适合中小型项目。课程没有拆分两产品API和版本，适用规模/降低门槛也无实测，不把该合写与现版本接口等同。〔[[AI产品经理知识星球第5章-5.0.7-六类框架与课程产品图示]] 第4条；EXTRACTED（课程说法）〕

- EXTRACTED：课程以ConversationKGMemory、ConversationEntityMemory、ConversationSummaryMemory及ConversationBufferWindowMemory说明记忆候选，最近窗口示例k=1。代码含拼写、粘连、引号和语法缺陷，未执行，不代表当前API可用。〔AI产品经理知识星球第5章-5.0.5-记忆分层摘要与检索范围：记忆方法与场景推荐〕

- EXTRACTED：术语评审用ChatPromptTemplate | gpt-4o | JsonOutputParser，效果字段与 [[Pydantic]] 声明不符，核对见 [[术语一致性裁判的量表与结构校对]]；当前版本的解析严格度未复现。〔AI产品经理知识星球第4章-4.10.10.5-术语裁判与结构契约〕

- EXTRACTED：本节ChatPromptTemplate接gpt-4o，with_structured_output绑定 [[Pydantic]] TerminologyInAnswer；未显式method，也未核当前默认模式，示例invoke不是本轮执行。核对见 [[术语输出的自报字段与实际用词核对]]。〔AI产品经理知识星球第4章-4.10.10.4-术语声明校验与释义呈现〕

- EXTRACTED：本篇用MultiQueryRetriever.from_llm调用多问法，MergerRetriever合并 [[BM25]] 和 [[FAISS]]；未展示真实改写日志、明确去重或重排。核对见 [[多查询与混合检索的最小实验核对]]，导入路径未核现版本。〔AI产品经理知识星球第4章-4.10.10.3-多查询与混合检索示例〕

- EXTRACTED：ParentDocumentRetriever组合父1024/子256的RecursiveCharacterTextSplitter、[[Chroma]]及InMemoryStore，k1；示例缺path和embeddings_model，未核SDK。机制见 [[父子分块的定位与上下文回溯]]。〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §Python代码实现〕

- EXTRACTED：本篇调用RecursiveCharacterTextSplitter生成文档；代码参数100/20与说明30/20冲突，机制见 [[递归分块的分隔符回退]]。〔AI产品经理知识星球第4章-4.2.2-递归分割 §（3）递归分割（基于LangChain）〕

- 第十三章将其作为视频标题署名；第十四章金融风控材料将业务决策知识描述为固定在智能体 chain 定义中，并举 LangChain chain 为例。〔第十四章 §2.1 智能体系统〕

## 出现记录

原有两份素材仅含名称或局部用法；新增递归分块示例来自同一课程，未核验当前SDK。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第5章-5.3.3.2-组件预加载与四段迭代执行]] | 历史案例批评封装/并发/兼容/初始化，未给版本/测量，不当通用结论 | 开篇与初始化段 |
| [[AI产品经理知识星球第5章-5.0.7-六类框架与课程产品图示]] | 与LangGraph合写模块化工具链，接口归属未细分 | 第4条 |
| [[AI产品经理知识星球第5章-5.0.5-记忆分层摘要与检索范围]] | 课程以ConversationKGMemory、ConversationEntityMemory、ConversationSummaryMemory及ConversationBufferWindowMemory说明记忆候选，最近窗口示例k=1。代码含拼写、粘连、引号和语法缺陷，未执行，不代表当前API可用。 | 本节记忆方法、性能平衡与场景表 |
| [[AI产品经理知识星球第4章-4.10.10.5-术语裁判与结构契约]] | LCEL术语评审、格式说明与输出契约差异 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.10.10.4-术语声明校验与释义呈现]] | 术语结构化链与默认模式注释的证据边界 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.10.10.3-多查询与混合检索示例]] | MultiQueryRetriever与MergerRetriever两个例子 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.2.3.4-父子索引与监控]] | ParentDocumentRetriever父子回溯代码 | 〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §Python代码实现〕 |
| [[AI产品经理知识星球第4章-4.2.2-递归分割]] | 递归拆分器和默认分隔符示例 | 〔AI产品经理知识星球第4章-4.2.2-递归分割 §（3）递归分割（基于LangChain）〕 |
| [[AI产品经理知识星球第十三章-AI评测体系]] | 关联视频标题署名 | 〔§关联视频〕 |
| [[AI产品经理知识星球第十四章-14.1金融风控]] | chain 定义示例 | 〔§2.1 智能体系统〕 |

## 生命周期

当前状态：未知（unknown）。依据：课程只在 chain 定义处举例，没有提供当前产品版本或维护状态。最近变动：素材未说明。

## 相关

- [[AI产品经理知识星球第十三章-AI评测体系]]：原文依据。
- [[YouTube]]：视频所处平台。

- [[金融风控智能体与模型优化方案]]：与该同源页共享来源证据，并补足相邻链路。

- [[AI产品经理知识星球第十四章-14.1金融风控]]：与同源页共享已登记证据，并补足相邻方法、方案或实体上下文。
