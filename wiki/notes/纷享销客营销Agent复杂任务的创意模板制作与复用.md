---
type: note
note_type: methodology
title: 纷享销客营销Agent复杂任务的创意模板制作与复用
tags: [纷享销客, 营销Agent, 创意模板, 提示词变量, 人工检查]
sources: [sources/纷享销客-营销Agent.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-10
updated: 2026-11-10
---
# 纷享销客营销Agent复杂任务的创意模板制作与复用

> 当营销任务常用且要求复杂时，把稳定要求整理为提示词创意模板，将每次变化的信息做成变量；调用后查看生成结果，再由人员决定是否保存使用。

## 适用场景与问题

适用于营销团队反复执行复杂、结构相近的内容任务，例如带文案、图片风格、尺寸和元素限制的宣传海报。若任务只是临时提问或每次需求结构都完全不同，模板能否复用需要先确认，不应为了建模板而增加维护成本。帮助页将创意模板用于常用复杂场景，并以指定尺寸作图为例。[营销Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:37>) [营销Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:51>)

## 把稳定要求和每次变化的信息拆开

先列出每次生成都要遵循的内容要求，再找出每次任务会变化的输入。帮助页海报模板将主题、副标题和额外文案作为文本变量，将视觉风格、输出尺寸和图片元素作为选择变量。变量项只是示例，团队应按实际任务调整，不把该示例当通用字段合同。[营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>) [营销Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:51>)

## 创建并保存创意

在营销AI进入“创意”并新建创意，填写模板内容、设置变量后保存。帮助页说明可以先在CRM更多应用的知识库中创建营销AI创意模板知识库，再用于保存模板；该路径、当前权限和知识库范围要在租户界面确认。[营销Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:43>) [营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>)

## 调用模板并检查结果

在对话窗口选择“创意-使用创意”，填写本次变量并提交。查看生成效果后，再决定是否保存使用。帮助页没有说明必须检查哪些质量项；可依据模板里写明的要求逐项比对输入和输出，例如查看文案是否完整、尺寸或元素是否符合当前需求。逐项检查属于基于模板约束的 INFERRED 做法，不是产品自动校验能力。[营销Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:57>) [营销Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:67>)

需要理解模板的结构和变量机制时，查看 [[纷享销客营销Agent创意模板变量化与调用机制]]；即时提示词与模板的任务边界见 [[纷享销客营销Agent直接提示词与创意模板适用边界]]。

## 失效边界

帮助页的模板提示中有严格的尺寸、风格和文案限制，但没有提供生成结果准确度、尺寸校验功能、变量必填规则、模板共享权限、修改版本记录或失败重试办法。提示词里的“必须”要求不等于生成保证。若当前租户不能访问相应知识库或创意入口，应先核对插件开通和权限；产品配置入口见 [[纷享销客营销通]]。活动资产生成后的人工调整和保存流程见 [[纷享销客营销Agent活动内容生成与优化参考方案]]。[营销Agent原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:15>) [营销Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:51>)

## 相关

- [[纷享销客营销Agent创意模板变量化与调用机制]]：理解模板化复用的输入、变量与调用边界。
- [[纷享销客营销Agent直接提示词与创意模板适用边界]]：判断什么时候选择即时对话，什么时候沉淀模板。
- [[纷享销客营销Agent活动内容生成与优化参考方案]]：查看模板生成结果在营销活动中的流转。
- [[纷享销客营销Agent提示词驱动的内容生成与人工接管机制]]：查看即时提示词生成路径。
- [[纷享销客营销通]]：核对产品实体和当前帮助材料范围。
- [[纷享销客-营销Agent]]：回查原文和截图。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-10 | 首版，整理复杂营销任务的模板化、变量设计、保存、调用和人工检查。 | 将帮助页可复用操作链转成有边界的draft方法。 |
