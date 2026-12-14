---
type: concept
title: 纷享销客语义检索索引的提示词变量与Agent RAG调用机制
concept_type: 机制
sources: [sources/纷享销客-语义检索索引用户操作指南-20260810.md]
status: draft
tags: [纷享销客, AI PaaS, 语义检索索引, 提示词模板变量, Agent RAG, 分段召回]
---
# 纷享销客语义检索索引的提示词变量与Agent RAG调用机制

> 已创建的语义检索索引可通过提示词模板变量或Agent的RAG知识库操作被调用；两种入口都把召回分段用于生成文本，但查询来源和配置位置不同。

## 是什么

这是 [[纷享销客AI PaaS]] 中消费语义检索索引的两种调用机制：提示词模板把索引作为一种变量类型，Agent则把索引关联到RAG知识库操作。帮助页把两者称为使用创建好的索引，不涉及创建参数或索引内部检索算法。[语义检索索引用户操作指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:11>) [语义检索索引用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:15>) [语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>)

## 有什么用

模板变量让提示词模板直接取得索引分段并将其作为生成输入；Agent操作把知识检索封装为Agent可配置的操作，运行时从上下文提取用户查询，再返回生成文本。帮助页没有声称两者质量、速度或适用范围不同，不应把入口差异说成性能取舍。[语义检索索引用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:23>) [语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>)

## 怎么运作

- 提示词模板路径：在模板中插入语义检索索引类型的变量，选定具体索引；给变量配置查询内容与返回数据条数；变量返回索引分段后，结合模板提示词生成文本。[语义检索索引用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:15>) [语义检索索引用户操作指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:19>) [语义检索索引用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:23>)
- Agent路径：在Agent操作库添加RAG知识库类型操作并关联一个索引；执行时从上下文提取用户查询，使用所关联索引召回分段，再生成文本返回用户。[语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>)

![提示词模板插入语义索引变量](../assets/fxiaoke-help/d1db-语义检索索引用户操作指南/image-01.png)
图1的“输入变量”弹窗显示语义检索索引变量类型和索引选择控件，体现模板的检索数据源配置位置。

![设置查询内容与返回条数](../assets/fxiaoke-help/d1db-语义检索索引用户操作指南/image-02.png)
图2的查询内容框放入“用户提问”变量，返回条数控件当前显示5。5是画面示例，不代表默认值、上限或推荐值。

![模板生成预览中的检索分段](../assets/fxiaoke-help/d1db-语义检索索引用户操作指南/image-03.png)
图3的提示词预览显示RAG测试.retriever变量返回article-chunk内容，生成文本区域展示据此撰写的客户分析报告。它说明界面展示了分段与生成结果，不证明报告准确或输入数据真实。

![Agent的RAG知识库操作设置](../assets/fxiaoke-help/d1db-语义检索索引用户操作指南/image-04.png)
图4侧栏将操作类型设为“语义索引问答”，并展示RAG Index ApiName、名称、API Name、指令和输入字段设置；用户指令字段类型String且标为必填。画面是配置界面，不展示运行结果或权限面板。

索引创建、类型选择、字段及分段配置由 [[纷享销客语义检索索引的创建与字段配置方法]] 承接；本页只讲创建完成后怎样被模板或Agent调用。

## 怎么用

需要在提示词模板中使用检索结果时，可按帮助页在模板插入索引变量，并分别设定所选索引、查询内容、返回条数，再把返回分段与提示词组合生成。需要让Agent执行检索时，则在操作库选择RAG知识库操作、关联索引，并配置用户指令等字段。上述是对帮助页操作步骤的整理，不代表所有AI功能都必须使用同一路径。[语义检索索引用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:15>) [语义检索索引用户操作指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:19>) [语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>)

若需要建立索引或判断本地文档/业务对象等类型，应转到 [[纷享销客语义检索索引的创建与字段配置方法]]。预览中的5条返回数仅为当时截图值；帮助页未给可泛化的条数建议或质量阈值。[语义检索索引用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:21>)

## 适用场景

本机制适用于已有语义检索索引、需要把其分段召回接入提示词生成或Agent问答的情形。提示词变量和Agent RAG是帮助页列出的两种入口；它没有说明能否组合使用，也没有说明入口是否存在适用范围差异。[语义检索索引用户操作指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:11>)

## 容易混的点

- 索引创建配置与索引消费是不同环节。创建时如何上传数据、定义索引范围和分段，见 [[纷享销客语义检索索引的创建与字段配置方法]]；本页不把管理员配置步骤重述为运行时调用。
- 模板变量在提示词模板中显式设置查询内容与返回数量；Agent操作的帮助页表述是从上下文提取用户查询。两者入口不同，但原文没有证明其底层召回算法不同。[语义检索索引用户操作指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:19>) [语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>)
- 通用Agent RAG架构讨论会谈到规划器如何选择检索工具，但这份产品帮助页仅说明一个RAG操作如何配置和执行；产品操作不能外推成自主规划或多工具编排。可对照 [[检索管道作为智能体工具]]，但该通用概念并非本产品设置的说明页。

## 失效边界

该帮助页没有给出失效阈值、返回条数上限、召回准确率或质量验收办法。截图中的返回条数5只是示例控件值；若把它当默认或硬上限会超出证据。若查询与索引内容不匹配，召回结果是否为空、如何处理未命中或越权数据，材料均未说明；调用前应按当前租户配置确认这些边界，但这一核对建议是基于未知项的 INFERRED 做法。[语义检索索引用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:21>) [语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>)

## 来源与证据

| 来源与位置 | 内容 | 置信度 |
|---|---|---|
| [语义检索索引用户操作指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:15>)、[语义检索索引用户操作指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:19>)、[语义检索索引用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:23>) | 模板插入变量、选择索引、配置查询与返回数，使用返回分段生成文本。 | EXTRACTED |
| [语义检索索引用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:29>) | Agent添加RAG知识库操作、关联索引、从上下文取查询并返回生成文本。 | EXTRACTED |
| [语义检索索引用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/3191/d1db-语义检索索引用户操作指南/article.md:21>) | 截图当前返回条数控件值为5，仅作为界面样例观察。 | OBSERVED |

## 相关

- [[纷享销客语义检索索引的创建与字段配置方法]]：回查索引准备与管理员配置。
- [[纷享销客-语义检索索引用户操作指南-20260810]]：回查两种调用入口及截图原文。
- [[纷享销客AI PaaS]]：回查该能力所属的平台产品。
- [[纷享销客]]：回查该产品帮助页对应的品牌产品范围。
- [[检索管道作为智能体工具]]：了解通用Agent将检索能力作为操作工具时的更广泛编排讨论；它不代表纷享产品实现细节。
