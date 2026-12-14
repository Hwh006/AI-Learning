---
type: concept
title: 纷享销客对象详情页AI Chat组件嵌入与权限边界机制
concept_type: 机制
sources: [sources/纷享销客-如何配置使用AI Chat组件-20260916.md]
status: draft
tags: [纷享销客, AI Chat, 对象详情页, Agent绑定, 组件显示条件, 数据权限, 字段权限, 多轮对话]
---
# 纷享销客对象详情页AI Chat组件嵌入与权限边界机制

> 将指定AI Agent的对话嵌入对象详情页，让用户在当前业务记录上下文中获取辅助信息，同时保留原有数据和Agent权限范围。

## 是什么

AI Chat是对象详情页布局中的对话组件。配置人把组件放入目标对象详情布局并绑定一个已创建、启用的AI Agent；业务用户查看一条对象记录时，可在不离开详情页的情况下向该Agent提问、查看结果并继续追问。[AI Chat组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:13>) [AI Chat组件帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:19>)

## 有什么用

用户无需离开对象详情页，可基于当前对象数据查询历史信息、获取跟进建议、话术或产品建议。该帮助页描述的是产品使用方式，不提供查询准确率或经营效果的测量结果。[AI Chat组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:13>)

## 怎么运作

1. 管理员在对象详情页布局加入AI Chat并绑定一个目标Agent。
2. 组件显示条件依据配置的数据状态、业务类型或用户范围决定AI Chat是否出现。
3. 用户在目标记录详情页输入问题；前台对话按绑定Agent的场景、知识和动作配置运行，并可基于上下文继续对话。
4. Agent可处理的资料仍受当前用户已有数据/知识访问范围及Agent自身配置约束。显示条件只控制组件是否展示，不会扩大用户原有的数据权限、字段权限或Agent权限。[AI Chat组件帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:38>) [AI Chat组件帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:38>) [AI Chat组件帮助页原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:45>)

## 怎么用

配置时需先满足AI License启用、操作者具备详情页布局配置权限、Agent已创建并启用等条件，并核对Agent数据范围、知识来源和动作权限是否适合目标用户。用户侧从对象记录详情打开组件，提交明确问题，查看结果并按上下文追问。价格、合同、承诺和关键决策相关回答，应结合原始业务数据由人工确认。[AI Chat组件帮助页原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:17>) [AI Chat组件帮助页原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:18>) [AI Chat组件帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:20>) [AI Chat组件帮助页原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:70>)

## 适用场景

适用于用户需要在客户或其他业务对象详情页保持数据上下文并直接获取Agent帮助的场景，例如查询客户历史、生成跟进建议或推荐沟通话术。它不是Agent管理或数据授权界面；Agent创建与数据、知识、动作权限需先在相应管理配置中处理。[AI Chat组件帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:61>)

## 容易混的点

- AI Chat在详情页提供多轮文字对话；对象页面AI洞察机制关注洞察结果/HTML产物展示，细节见[[纷享销客对象页面AI洞察HTML产物展示机制]]。
- 对象详情页AI产物关联组件用于把文件产物关联至客户/商机记录并进行文件操作，和对话组件不是同一功能，见[[纷享销客对象详情页AI产物关联组件机制]]。
- 组件显示条件控制是否展示，不等于授权查看记录、字段或Agent资源。[AI Chat组件帮助页原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:45>)

## 失效边界

如果AI License未启用、布局权限不足、Agent未创建/启用或显示条件不成立，组件可能无法配置或不显示；原文没有列出License档位、条件表达式语法或权限不足的错误信息。即使组件可见，回答范围仍依用户原有数据/知识权限与Agent配置；原文要求对价格、合同、承诺及关键决策由人工对照原始业务数据确认。帮助页标注日期为2026-09-16，配置界面截图不证明当前租户已启用。原文未提供数值化的准确率或效果口径。[AI Chat组件帮助页原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:4>) [AI Chat组件帮助页原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:45>) [AI Chat组件帮助页原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:70>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-如何配置使用AI Chat组件-20260916]] [AI Chat组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:13>) [AI Chat组件帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:38>) | 组件嵌入、对象上下文问答及Agent绑定 | 帮助页明示；日期限定 |
| [[纷享销客-如何配置使用AI Chat组件-20260916]] [AI Chat组件帮助页原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:45>) [AI Chat组件帮助页原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:81>) | 组件显示条件与用户既有数据/知识/Agent权限边界 | 帮助页明示 |

## 相关

- [[纷享销客AI知识库2.0前后台职责与Agent知识范围机制]]：仅当绑定的Agent实际使用知识库2.0时，参照其前后台资源权限与Agent知识范围边界；本AI Chat帮助页未指定知识库版本。
- [[纷享销客AI Chat组件配置、使用与验收排查方法]]：查看配置、发布验收及常见问题排查动作。
- [[纷享销客对象页面AI洞察HTML产物展示机制]]：对照对象页AI洞察结果/HTML呈现机制。
- [[纷享销客对象详情页AI产物关联组件机制]]：对照文件产物关联、查看与处理机制。
- [[纷享销客-如何配置使用AI Chat组件-20260916]]：回查帮助页全文与截图。
- [[纷享销客]]：查看品牌产品与帮助页索引。

![AI Chat组件布局属性](../assets/fxiaoke-help/254a-ai-chat-component/image-01.png)

编辑器左侧选中AI Chat组件，中间客户详情布局中组件占位已出现，右侧属性面板显示组件标题、业务助手下拉框和显示条件区域；此图用于说明布局/属性设置位置，不代表目标租户配置状态。
