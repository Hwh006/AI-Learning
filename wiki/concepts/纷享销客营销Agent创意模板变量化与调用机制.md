---
type: concept
title: 纷享销客营销Agent创意模板变量化与调用机制
concept_type: 机制
sources: [sources/纷享销客-营销Agent.md]
status: draft
tags: [纷享销客, 营销Agent, 创意模板, 提示词变量, 营销任务复用]
---
# 纷享销客营销Agent创意模板变量化与调用机制

> 对常用复杂营销场景，可将作业要求沉淀为带变量的创意模板，调用时填入任务信息再生成内容；模板指令不构成输出质量保证。

## 是什么

创意模板是营销Agent帮助页中的复用能力，用于把常用复杂场景中的市场作业流程与需求保存为提示词模板，再通过变量填入当前任务信息。模板可保存到营销AI创意知识库；现有营销通实体见 [[纷享销客营销通]]。[营销Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:37>) [营销Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:39>) [营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>)

## 有什么用

对反复出现且要求较复杂的任务，模板可把相对稳定的提示内容和每次变化的信息分开，减少重复录入。帮助页把它称作推荐方式，但没有量化效率收益或团队复用率；即时对话输入与模板方式的使用边界见 [[纷享销客营销Agent直接提示词与创意模板适用边界]]。[营销Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:37>) [营销Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:39>)

## 怎么运作

1. 在营销AI的创意区新建创意，填写模板提示内容并设置变量。[营销Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:43>) [营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>)
2. 指定尺寸作图示例把内容主题、副标题、补充文案设为文本变量，把风格、尺寸和图片元素设为选择变量。该例只是可复制后调整的创意内容模板，不是所有场景的必填字段清单。[营销Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:51>)
3. 保存创意；作者说明保存前可以在CRM更多应用的知识库创建营销AI创意模板知识库。截图上的标题、封面、分类、输出类型、可见范围和知识空间等配置是界面观察，不应推广为当前所有租户固定配置，详见 [[纷享销客-营销Agent]] 来源页的图片说明。[营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>)
4. 在对话窗口选择创意、填入变量并提交；查看生成效果后保存使用。[营销Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:57>) [营销Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:67>)

新建创意界面左侧展示提示词与变量定义，右侧显示标题、封面图、分类、输出类型、可见范围等设置；调用时变量表单显示主题、副标题、文案、风格、尺寸和图片元素字段。截图中的选项与填充值仅代表当时示例界面。[营销Agent来源页，第 89 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-营销Agent.md:89>) [营销Agent来源页，第 92 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-营销Agent.md:92>)

![创意模板编辑区与创意设置](../assets/fxiaoke-help/9728-image-07.png)

![调用模板时填写变量](../assets/fxiaoke-help/9728-image-10.png)

具体操作要点整理为 [[纷享销客营销Agent复杂任务的创意模板制作与复用]]；生成后的活动资产与人工确认见 [[纷享销客营销Agent活动内容生成与优化参考方案]]。

## 怎么用

当任务在多次执行中反复出现、提示结构相对稳定而关键信息可以变量化时，可评估模板方式。对模板进行维护时，保留稳定约束，将每次变化的标题、品牌、方案、风格或尺寸等放入变量；在当前任务中提交后先查看输出，再由人员确认是否保存。此处“稳定提示结构/变化变量”的判断为根据帮助页模板样例的 INFERRED 操作建议，不是系统自动判断或模板校验功能。[营销Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:39>) [营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>) [营销Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:67>)

## 适用场景

帮助页的直接适用范围是“常用复杂场景”。示例为严格限制文字、风格、图片尺寸和视觉元素的营销海报。模板共享位置、团队可见范围和知识库权限，应以当前租户界面确认。[营销Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:39>) [营销Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:51>)

## 容易混的点

- 模板变量把每次输入的信息填入提示词，并不等于模型能按约束精确生成。帮助页给出“必须遵守”的提示示例，没有提供约束遵循率、画布尺寸校验或评测集。
- “创意模板知识库”是可供模板保存的产品位置说明，材料未描述它是否等同于企业参考资料库，二者权限、索引和引用关系未知。
- 创意模板是生成入口；活动资产的次序生成、人工调整保存及活动洞察优化属于 [[纷享销客营销Agent活动资产编排与AI工作空间优化机制]]。

## 失效边界

若每次任务都需要大量不同的提示结构，或模板变量不能表达本次需求，固定模板可能不适用；该判断是基于“常用复杂场景”的推导，不是帮助页给出的自动判定规则。材料没有说明模板版本管理、变量校验、权限审批、输出评测与失败重试。对生成图像，不应把提示中要求的尺寸、文案和风格视为已验证结果。[营销Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:51>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [营销Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:37>)、[营销Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:39>) | 推荐将常用复杂营销任务沉淀为提示词模板。 | EXTRACTED；外部帮助页说明 |
| [营销Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:43>)、[营销Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:47>)、[营销Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/ce1f/9728-营销Agent/article.md:57>) | 创意创建、设置变量、知识库保存选项及在对话中调用。 | EXTRACTED；外部帮助页说明 |

## 相关

- [[纷享销客营销通]]：创意模板属于营销通相关产品能力。
- [[纷享销客营销Agent提示词驱动的内容生成与人工接管机制]]：查看即时提示词路径。
- [[纷享销客营销Agent活动资产编排与AI工作空间优化机制]]：查看模板生成内容可能进入的活动流程。
- [[纷享销客营销Agent直接提示词与创意模板适用边界]]：比较两种任务入口。
- [[纷享销客营销Agent复杂任务的创意模板制作与复用]]：按步骤配置和复用模板。
- [[纷享销客营销Agent活动内容生成与优化参考方案]]：查看创意如何用于市场活动参考流程。
- [[纷享销客-营销Agent]]：回查原文证据与截图。
