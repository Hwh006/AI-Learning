---
type: entity
title: 示例向量存储（Chroma）
aliases: [Chroma, ChromaDB]
entity_type: 工具
sources: [sources/AI产品经理知识星球第4章-4.2.3.4-父子索引与监控.md, sources/AI产品经理知识星球第4章-4.2.5.7-向量存储与SQL分工.md, sources/AI产品经理知识星球第5章-5.0.5.4-MemPalace原文空间时序与分层加载.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: ["Chroma"]
---

# 示例向量存储（Chroma）

> 课程用于父子索引中子片段向量存储的工具。

## 是什么

课程用于父子索引中子片段向量存储的工具。 本页只登记课程说法。〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §开篇〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 实例参数 | collection_name=split_parents，embedding_function来自未定义变量 | 〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §开篇〕 |
| 查询角色 | 直接similarity_search看子块；父返回由ParentDocumentRetriever完成 | 〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §开篇〕 |
| 状态边界 | 版本、持久化及性能未提供 | 〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §开篇〕 |

## 素材中的定位

[[MemPalace]]课程称以本地ChromaDB集合mempalace_drawers保存原始documents、embeddings与wing/room/hall/date/source元数据。它承载原文和向量，不自动等同另一个SQLite时序图；相关组织见 [[主题空间组织与跨域记忆遍历]]。〔[[AI产品经理知识星球第5章-5.0.5.4-MemPalace原文空间时序与分层加载]] 记忆三层架构；EXTRACTED（课程说法）〕

- EXTRACTED：数据库父页按2024语境将Chroma列作开源、可自托管持久存储，见 [[向量存储与相似性查询]]；与前节内存父块示例不混同，当前版本未核验。〔AI产品经理知识星球第4章-4.2.5.7-向量存储与SQL分工 开篇列表〕

- EXTRACTED：在 [[父子分块的定位与上下文回溯]] 的代码路径承接子向量，父原文由内存store保存，两层不可混为一个返回。〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §开篇〕

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第5章-5.0.5.4-MemPalace原文空间时序与分层加载]] | [[MemPalace]]课程称以本地ChromaDB集合mempalace_drawers保存原始documents、embeddings与wing/room/hall/date/source元数据 | 记忆三层架构 |
| [[AI产品经理知识星球第4章-4.2.5.7-向量存储与SQL分工]] | 课程自托管持久向量存储候选 | 〔AI产品经理知识星球第4章-4.2.5.7-向量存储与SQL分工 开篇列表〕 |
| [[AI产品经理知识星球第4章-4.2.3.4-父子索引与监控]] | 课程用于父子索引中子片段向量存储的工具。 | 〔AI产品经理知识星球第4章-4.2.3.4-父子索引与监控 §开篇〕 |

## 生命周期

当前状态：未知（unknown）。依据：本轮仅核对课程材料，未查当前版本、接口、价格或维护状态。最近变动：2026-10-23登记本课程用法，素材未给版本变更记录。

## 相关

- [[父子分块的定位与上下文回溯]]
- [[AI产品经理知识星球第4章-4.2.3.4-父子索引与监控]]
