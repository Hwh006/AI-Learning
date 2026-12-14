---
type: entity
title: 检索应用数据框架（LlamaIndex）
aliases: [LlamaIndex]
entity_type: 工具
sources: [sources/AI产品经理知识星球第4章-4.2.2-固定大小分块.md, sources/AI产品经理知识星球第4章-4.2.2-句子边界分块.md, sources/AI产品经理知识星球第4章-4.2.2-语义分块与超长窗口回退.md, sources/AI产品经理知识星球第4章-4.2.2-结构语义与命题检索.md, sources/AI产品经理知识星球第4章-4.10.1.2.1-向量关键词与混合检索.md, sources/AI产品经理知识星球第4章-4.10.3-三元组抽取与图索引实践.md, sources/AI产品经理知识星球第4章-4.10.5-多轮精炼与生成约束.md, sources/AI产品经理知识星球第4章-4.14.3-双索引工具与ReAct问答.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [LlamaIndex, 节点解析]
---

# 检索应用数据框架（LlamaIndex）

> 课程切片示例使用的数据与节点处理框架。

## 是什么

课程示例使用其Document、Settings与TokenTextSplitter等组件载入示例文本并生成节点；文中教学文本描述加载器、节点解析器、索引和查询引擎。〔AI产品经理知识星球第4章-4.2.2-固定大小分块 §（1）固定大小分块〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 实际示例动作 | get_nodes_from_documents后打印节点 | 〔AI产品经理知识星球第4章-4.2.2-固定大小分块 §（1）固定大小分块〕 |
| 配置 | TokenTextSplitter块长30，overlap0或10 | 〔AI产品经理知识星球第4章-4.2.2-固定大小分块 §（1）固定大小分块〕 |
| 版本/效果 | 未给库版本，检索生成代码被注释 | 〔AI产品经理知识星球第4章-4.2.2-固定大小分块 §（1）固定大小分块〕 |

## 素材中的定位

- EXTRACTED：本节VectorStoreIndex/SummaryIndex各包装QueryEngineTool，ReActAgent调度；实际最多六工具、TopK3、tree_summarize，细节与缺口见 [[多文档双索引工具问答方案]]。兼容服务/模型参数和add_tool接口未核当前版本。〔AI产品经理知识星球第4章-4.14.3-双索引工具与ReAct问答〕

- EXTRACTED：第4.10.5只用PromptTemplate构造含context_str/emotion_str/query_str的QA模板，情绪刺激原理与限制见 [[情绪刺激提示与自报置信度]]。没有模板格式化、模型调用或评测，未核当前导入路径。〔AI产品经理知识星球第4章-4.10.5-多轮精炼与生成约束〕

- EXTRACTED：本节KnowledgeGraphIndex抽三元组、KGTableRetriever取query关键词，Neo4jGraphStore接 [[Neo4j]]；最多2三元组和include_embeddings均课程配置，默认模型说法未核版本，具体核对见 [[图索引构建与一跳查询核对]]。〔AI产品经理知识星球第4章-4.10.3-三元组抽取与图索引实践〕

- EXTRACTED：本例用FaissVectorStore接 [[FAISS]]、BM25Retriever接 [[BM25]]；Settings嵌入为 [[text-embedding-3-small]]，节点SentenceSplitter512。documents等外部依赖、分块不一致和平均score误比使示例不能当完整比较实验。〔AI产品经理知识星球第4章-4.10.1.2.1-向量关键词与混合检索 示例与说明〕

- EXTRACTED：SemanticSplitter示例阈值90，SentenceWindow用于核心句邻域；DenseXRetrievalPack只导入，自写函数仅抽命题。机制见 [[语义距离驱动的动态分块]] 与 [[命题抽取与原文证据回溯]]。〔AI产品经理知识星球第4章-4.2.2-结构语义与命题检索 §第2–3项〕

- EXTRACTED：SemanticSplitterNodeParser与SentenceSplitter经自定义HybridNodeParser组合，见 [[语义优先与超长块窗口回退]]；输出200>300矛盾未复现。〔AI产品经理知识星球第4章-4.2.2-语义分块与超长窗口回退 §（6）滑动窗口+关键词语义切片〕

- EXTRACTED：SentenceSplitter以512/50配置演示先句后块，详情见 [[句子边界分块与正则拆句]]；仅打印节点。〔AI产品经理知识星球第4章-4.2.2-句子边界分块 §技术实现方案〕

- EXTRACTED：用于比较固定Token切片的边界展示，不能据此称完成端到端RAG评测。具体机制见 [[固定长度分块与边界重叠]]。〔AI产品经理知识星球第4章-4.2.2-固定大小分块 §（1）固定大小分块〕

## 出现记录

本条登记同一课程的不同原文；多条记录不代表不同作品交叉验证或当前SDK能力核验。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第4章-4.14.3-双索引工具与ReAct问答]] | 多文档双工具索引、ReAct与占位web扩展 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.10.5-多轮精炼与生成约束]] | Emotion Prompt字典与PromptTemplate对象构造 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.10.3-三元组抽取与图索引实践]] | 知识图谱索引/关键词提取/Neo4j存储接口 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.10.1.2.1-向量关键词与混合检索]] | FAISS封装、BM25Retriever和512节点 | 检索三方式 |
| [[AI产品经理知识星球第4章-4.2.2-结构语义与命题检索]] | 结构parser、语义90、窗口与命题抽取；无DenseX检索 | 〔AI产品经理知识星球第4章-4.2.2-结构语义与命题检索 §第1–3项〕 |
| [[AI产品经理知识星球第4章-4.2.2-语义分块与超长窗口回退]] | 语义1/95、回退300与二次256/50 | 〔AI产品经理知识星球第4章-4.2.2-语义分块与超长窗口回退 §（6）滑动窗口+关键词语义切片〕 |
| [[AI产品经理知识星球第4章-4.2.2-句子边界分块]] | SentenceSplitter 512/50与三节点展示 | 〔AI产品经理知识星球第4章-4.2.2-句子边界分块 §技术实现方案〕 |
| [[AI产品经理知识星球第4章-4.2.2-固定大小分块]] | 节点生成与两组切片展示 | 〔AI产品经理知识星球第4章-4.2.2-固定大小分块 §（1）固定大小分块〕 |

## 生命周期

当前状态：未知（unknown）。依据是课程代码未给版本或维护信息，本轮未查当前接口。最近变动：2026-10-23登记此课程用法，无可核验的版本变更记录。

## 相关

- [[固定长度分块与边界重叠]]
- [[文档分块的粒度与语义完整性]]
- [[AI产品经理知识星球第4章-4.2.2-固定大小分块]]
