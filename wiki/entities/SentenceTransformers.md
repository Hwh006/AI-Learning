---
type: entity
title: 句向量与重排工具（Sentence Transformers）
aliases: [SentenceTransformers, Sentence Transformers]
entity_type: 工具
sources: [sources/AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型.md, sources/AI产品经理知识星球第4章-4.2.4-候选重排与电商流水线.md, sources/AI产品经理知识星球第4章-4.2.5.8-领域嵌入微调.md, sources/AI产品经理知识星球第4章-4.10.10.2-同义候选与术语向量索引.md, sources/AI产品经理知识星球第5章-5.0.5.1-长期经验向量检索与维护.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: ["SentenceTransformers"]
---

# 句向量与重排工具（Sentence Transformers）

> 课程用于稠密表示和CrossEncoder重排的工具库。

## 是什么

课程嵌入类型表中的稠密表示示例。 本页只登记课程说法。〔AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型 §开篇〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 课程写法 | Sentence Transformers | 〔AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型 §开篇〕 |
| 定性等级 | 检索好、复杂度中；句子/段落，未给具体模型 | 〔AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型 §开篇〕 |

## 素材中的定位

- EXTRACTED：本节SentenceTransformer加载all-MiniLM-L6-v2，将content和query_text分别encode；没有校验编码输出与Milvus声明768维一致，也没有执行或版本记录。〔AI产品经理知识星球第5章-5.0.5.1-长期经验向量检索与维护：集合、嵌入与检索代码〕

- EXTRACTED：本节用encode和util.cos_sim生成候选矩阵；双循环筛所有>0.8，非唯一最近词。细节见 [[余弦同义候选生成与等价核对]]；未运行或核现接口。〔AI产品经理知识星球第4章-4.10.10.2-同义候选与术语向量索引〕

- EXTRACTED：本节用SentenceTransformer(m3e-small)和mine_hard_negatives做候选挖掘，见 [[难负例挖掘与伪负例检查]]；版本与输出schema未核，不据此认定formatter可直接运行。〔AI产品经理知识星球第4章-4.2.5.8-领域嵌入微调 Qwen3微调示例〕

- EXTRACTED：电商代码from sentence_transformers import CrossEncoder，默认ms-marco-MiniLM-L-6-v2，predict文本对后排序；参见 [[电商搜索召回粗排与业务重排方案]]，并非已实现完整检索服务。同课程不同页不等于独立效果核验。〔AI产品经理知识星球第4章-4.2.4-候选重排与电商流水线 §10〕

- EXTRACTED：在 [[嵌入表示与向量语义邻近]] 类型表中登记作者分类；不凭定性等级推断当前最优或性能。〔AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型 §开篇〕

## 出现记录

| 素材 | 说法 | 位置 |
|---|---|---|
| [[AI产品经理知识星球第5章-5.0.5.1-长期经验向量检索与维护]] | 本节SentenceTransformer加载all-MiniLM-L6-v2，将content和query_text分别encode；没有校验编码输出与Milvus声明768维一致，也没有执行或版本记录。 | 集合、嵌入和查询示例 |
| [[AI产品经理知识星球第4章-4.10.10.2-同义候选与术语向量索引]] | 术语余弦候选筛选和多语言模型加载 | 本节正文与示例 |
| [[AI产品经理知识星球第4章-4.2.5.8-领域嵌入微调]] | 初始嵌入与mine_hard_negatives | 〔AI产品经理知识星球第4章-4.2.5.8-领域嵌入微调 Qwen3微调示例〕 |
| [[AI产品经理知识星球第4章-4.2.4-候选重排与电商流水线]] | CrossEncoder两段商品排序实现 | 〔AI产品经理知识星球第4章-4.2.4-候选重排与电商流水线 §10〕 |
| [[AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型]] | 课程嵌入类型表中的稠密表示示例。 | 〔AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型 §开篇〕 |

## 生命周期

当前状态：未知（unknown）。依据：本轮仅核对课程材料，未查当前版本、接口、价格或维护状态。最近变动：2026-10-23登记本课程用法，素材未给版本变更记录。

## 相关

- [[嵌入表示与向量语义邻近]]
- [[AI产品经理知识星球第4章-4.2.5.2-嵌入模型与类型]]
