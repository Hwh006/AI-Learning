---
type: concept
title: 纷享销客AI PaaS模型、RAG与内置AI操作的算粒计费机制
concept_type: 机制
sources: [sources/纷享销客-计费与用量管理概述-20260810.md, sources/纷享销客-计费与用量管理快速上手-20260810.md, sources/纷享销客-计费与用量管理常见问题-20260810.md, sources/纷享销客-计费与用量管理管理员配置指南-20260810.md]
status: draft
tags: [纷享销客, AI PaaS, 算粒计费, 模型调用费用, RAG费用, AI操作费用, 用量估算]
---
# 纷享销客AI PaaS模型、RAG与内置AI操作的算粒计费机制

> 说明模型token、RAG索引与检索、平台内置AI操作如何形成算粒消耗，以及帮助页数字能支持什么估算。

## 是什么

算粒是该帮助页所述AI平台统一计费单位，页面标注日期为2026-08-10时给出的换算是1算粒=0.10元人民币。使用对话、工作流、开发和调试时，平台按实际token等资源消耗自动扣额。截图把费用拆为模型费用、RAG费用和AI操作费用；三者的计量对象不同，不能仅凭一次任务的模型token费用代表全部消耗。[计费与用量管理概述原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:7>) [计费与用量管理概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:11>)

## 有什么用

估算或排查AI功能用量时，可以先把费用归到模型调用、知识索引/检索和平台内置操作，再分别核对输入输出token、索引处理量、检索次数及操作次数。这样的拆分可以解释为什么同一个业务请求可能同时涉及模型与工具费用，也避免把厂商价目表误当成单次任务总价。该帮助页未给出当前租户的实际账单、计费周期或完整结算公式。

## 怎么运作

![算粒计费分类与费用示例](../assets/fxiaoke-help/6504-ai-billing/image-01.png)

画面将计费分为三栏：模型费用、RAG费用和AI操作费用。模型栏展示输入/输出token与模型单价相乘、Agent新对话意图识别与规划、Flow中的AI操作节点，以及自定义模型不免除内置AI操作费用等说明；RAG栏列知识文件切块/向量化、索引创建和检索；AI操作栏列联网搜索、CRM对象创建与查询、知识检索及文档解析。图中数字是帮助页示例，不是租户账单。[计费与用量管理概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:13>)

1. 模型调用：输入文本、上下文和模型选择形成输入token，模型生成输出token；按两类token的数量分别乘该模型相应单价折算。图中以DeepSeek-v3.2举例，新对话意图识别与规划约0.05–0.15算粒，具体随上下文等因素变化；多次规划调用会增加费用。此区间是图示示例，不是固定单价。[计费与用量管理概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:13>)
2. RAG处理与检索：文件上传后可经过切块、向量化和索引创建；此过程按处理量产生费用。后续提示词、工作流或知识库工具检索知识块时另有检索费用。图示给出文档约0.1算粒/页、图片0.1算粒/张的示例，不能替代文件类型、实际页数与当前价格核算。[计费与用量管理概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:13>)
3. 内置AI操作：联网搜索、CRM对象创建/查询、知识库检索、文档解析等可单独产生AI操作费用；复杂度、解析模型和文件大小等会影响图中展示的区间。Flow按其中的AI操作节点计费。使用自定义模型时，模型调用费用口径不同，但平台内置AI操作仍按其规则计费，帮助页称不支持自定义模型替代这些内置操作。[计费与用量管理概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:13>)
4. 价目换算：帮助页后半列出百度文心一言、阿里云、腾讯混元、字节跳动豆包和智谱各模型的场景、上下文长度、输入/输出人民币单价及算粒消耗。换算关系在表内体现为人民币单价乘10得到算粒单价；同名模型若在不同厂商表格中出现，须保留各表上下文与标价，不能合并推断为同一服务配置。[计费与用量管理概述原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:19>) [计费与用量管理概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:27>) [计费与用量管理概述原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:47>) [计费与用量管理概述原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:61>) [计费与用量管理概述原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:74>)

## 文本token的快速估算

另一份标注日期为2026-08-10的快速上手帮助页给出两条粗估比例：中文“字数×1.2≈token数”，英文“单词数×1.3≈token数”。它估的是文本token数量，不是精确tokenizer结果，也不是将字符或单词直接换算成算粒或人民币；粗估费用仍需结合实际输入/输出token、适用模型价格，以及本页说明的RAG与AI操作等其他费用类别。[计费与用量管理快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c907-计费与用量管理快速上手/article.md:14>) [计费与用量管理快速上手原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c907-计费与用量管理快速上手/article.md:15>)

## 管理员估算中的Agent、Flow与RAG

2026-08-10管理员指南把Agent单轮估算拆为意图识别、提示词模板、AI操作和最终内容整合，并建议先数清各AI操作，再参考区间；Flow则按节点盘点模板与AI操作。该指南还列出搜索、对象创建/查询、知识检索等每次估算范围，文本解析费用随文件类型和分辨率变化。[计费与用量管理管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:13>) [计费与用量管理管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:22>) [计费与用量管理管理员配置指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:28>) [计费与用量管理管理员配置指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:36>)

同一指南称RAG估算同时考虑切片向量化入库和问题召回，PDF、图片分别列出按页/张的入库参考值，但未给召回单价。[计费与用量管理管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:40>) [计费与用量管理管理员配置指南原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:44>) [计费与用量管理管理员配置指南原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:45>)

该指南另把“输入字符数×字符token转换比例”称为各阶段算粒数，中文比例1.2、英文1.3；它没有说明如何从比例得到token数及模型费用。另一份快速上手材料中的比例是token数量粗估口径，不能据此把此处表达补成完整计费公式。七个场景值明确是正常使用均值参考，会随任务复杂度变化，不能当作租户账单或实测性能。预算工作表步骤见[[纷享销客AI PaaS预算消耗估算方法]]。[计费与用量管理管理员配置指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:15>) [计费与用量管理管理员配置指南原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/fea6-计费与用量管理管理员配置指南/article.md:49>)

## 怎么用

页面标注日期为2026-08-10的常见问题另列出消耗偏高的四类原因及对应建议：高端模型可通过A/B test评估经济模型、历史对话累积时定期重置会话、频繁调用时合并任务、多轮推理循环注入较多提示词和工具定义时精简挂载并优化指令。原文没有给A/B test设计、质量阈值、固定重置周期或节省比例；具体排查顺序见[[纷享销客AI PaaS用量核对与消耗控制方法]]。[计费与用量管理常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c973-计费与用量管理常见问题/article.md:15>) [计费与用量管理常见问题原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c973-计费与用量管理常见问题/article.md:16>) [计费与用量管理常见问题原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c973-计费与用量管理常见问题/article.md:17>) [计费与用量管理常见问题原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c973-计费与用量管理常见问题/article.md:18>)

做费用估算时，按目标功能分别收集模型名称及实际输入/输出token、RAG文件页数/图片数和索引处理量、检索次数、内置AI操作类型与次数，再采用核算时有效的模型价目和操作计价规则计算。将结果与平台实际用量明细核对。该帮助页的厂商表格仅为2026-08-10页面快照，且图中没有租户级用量、折扣、账期和结算规则，因此不能单独用来预测租户账单。

## 适用场景

适用于理解帮助页中的算粒计费分类、识别AI任务可能包含的费用来源，以及设计用量核查所需的记录字段。若要确定当前可用模型、实时费率、实际消耗或合同账单，应查对应时点的产品配置、租户用量明细与计费文件；本页不替代这些数据。

## 容易混的点

- 模型费不等于一次AI任务的全部费用：同一流程还可能触发RAG索引/检索和平台内置AI操作。
- 自定义模型不等于所有AI能力免费：图示明确指出内置AI操作仍计费，且不支持通过自定义模型代替。
- 厂商模型价目表不等于当前可选模型或当前价格；同名模型的不同厂商分组及上下文范围按原表分别记录。
- 图中的算粒区间和每页/每图示例不等于某个租户的实测用量，也不能外推出统一的业务请求成本。
- 企业专属语义建模的初始化与增量更新生命周期见 [[纷享销客企业专属语义建模与算粒更新生命周期机制]]；该页讨论具体语义更新，不替代此处的平台费用分类。

## 失效边界

1算粒=0.10元、图中的0.05–0.15算粒新对话示例、约0.1算粒/页或/张的RAG示例、以及AI操作费用区间都来自2026-08-10帮助页或其截图。模型费用随模型单价与实际输入/输出token变动；RAG与AI操作费用随处理量、检索次数、操作类型和复杂度变化。页面没有披露目标租户用量、计费周期、折扣、实时价格、当前模型服务可用性或完整账单，因此这些数字不能证明现价、租户实际费用或不同任务的横向成本。遗漏某一费用类别会造成估算偏低；核算时应以当前价目、实际资源明细和租户账单为准。[计费与用量管理概述原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:7>) [计费与用量管理概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:11>) [计费与用量管理概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:13>) [计费与用量管理概述原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:19>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-计费与用量管理概述-20260810]]；[计费与用量管理概述原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:7>)、[计费与用量管理概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:11>) | 统一计费单位、人民币换算和按实际token资源扣额的正文口径。 | EXTRACTED |
| [[纷享销客-计费与用量管理常见问题-20260810]]；[计费与用量管理常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c973-计费与用量管理常见问题/article.md:9>) [计费与用量管理常见问题原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c973-计费与用量管理常见问题/article.md:26>) | 明确1算粒=0.10元的帮助页口径；PDF/图片向量化入库示例单价及按问题召回切片的额外成本 | 页面标注日期2026-08-10；不能证明当前租户价格或账单 |
| [[纷享销客-计费与用量管理快速上手-20260810]]；[计费与用量管理快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c907-计费与用量管理快速上手/article.md:9>)、[计费与用量管理快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c907-计费与用量管理快速上手/article.md:10>)、[计费与用量管理快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c907-计费与用量管理快速上手/article.md:14>)、[计费与用量管理快速上手原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/c907-计费与用量管理快速上手/article.md:15>) | 快速上手页补充中文字数×1.2和英文单词数×1.3的token粗估比例，以及算粒单位和自动扣额口径；该比例不等于精确token数或费用。 | EXTRACTED |
| [计费规则截图，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:13>) | 模型、RAG和AI操作三个费用类别及图示中的触发说明、示例区间。 | OBSERVED |
| [计费与用量管理概述原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:19>)、[计费与用量管理概述原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:27>)、[计费与用量管理概述原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:47>)、[计费与用量管理概述原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:61>)、[计费与用量管理概述原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/f164/6504-计费与用量管理概述/article.md:74>) | 五家厂商模型价目按原表分组记录，供识别页面快照字段；不代表当前报价或租户选用。 | EXTRACTED |

## 相关

- [[纷享销客-计费与用量管理常见问题-20260810]]：回查算粒换算、消耗原因/建议、用量入口和知识库问答额外成本。
- [[纷享销客AI PaaS用量核对与消耗控制方法]]：查看该帮助页的用量查看与消耗排查方法。

- [[纷享销客-计费与用量管理概述-20260810]]：回查帮助页正文、费用示例截图和厂商模型表。
- [[纷享销客-计费与用量管理快速上手-20260810]]：回查算粒自动扣额说明与token粗估比例。
- [[纷享销客-计费与用量管理管理员配置指南-20260810]]：回查Agent/Flow/RAG预算估算依据和场景值边界。
- [[纷享销客AI PaaS预算消耗估算方法]]：按工作负载拆解事前预算估算。
- [[纷享销客AI PaaS]]：查看该计费机制所属产品的能力与其他帮助页记录。
- [[纷享销客]]：从品牌实体查阅产品帮助资料索引。
- [[纷享销客企业专属语义建模与算粒更新生命周期机制]]：对照语义模型更新所涉及的特定算粒成本与恢复边界。
