---
type: comparison
title: 纷享销客知识库关键词搜索、知识问答与Agent模式的资源使用边界
comparison_type: partition
sources:
  - sources/纷享销客配置产品使用条件（2026-09-20帮助页）.md
status: draft
tags:
  - 纷享销客
  - AI知识库
  - 关键词搜索
  - 知识问答
  - Agent模式
  - AI资源
---
# 纷享销客知识库关键词搜索、知识问答与Agent模式的资源使用边界

> 按帮助页标注日期2026-09-20，三类模式对应快速定位、知识直接回答和多步骤数据/工具联动；资源特点不同。原文未给出算粒用量或价格，且不能据此判断具体租户是否已开通。

## 对比表

| 维度 | 关键词搜索 | 知识问答 / Agent模式 | 判据 |
|---|---|---|---|
| 任务目标 | 快速定位原文，不生成AI答案 | 知识问答基于知识直接回答；Agent用于多步骤、CRM数据和工具联动 | 只需定位原文时选关键词搜索；需要直接回答时选知识问答；任务涉及多步骤和CRM/工具联动时选Agent。 [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) |
| 处理深度 | 定位原文，不生成回答 | 知识问答路径较短；Agent求解深度较高 | 任务以查找原文为终点时用搜索；需要回答时用知识问答；需要多步骤求解时用Agent。 [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) |
| AI资源 | 该帮助页称不消耗AI资源 | 知识问答和Agent模式均按当前规则消耗AI资源 | 管理员需先核对产品使用条件和AI资源；帮助页未给具体额度、扣额比例或价格。 [配置产品使用条件原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:33>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) |

## 关键词搜索的适用边界

当任务目标是快速定位知识原文、无需生成AI答案时，帮助页将关键词搜索列为相应模式，并称其不消耗AI资源。这是页面标注日期为2026-09-20的产品说明，不据此推断所有搜索入口的统一权限或租户当前状态。 [配置产品使用条件原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:39>) [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>)

## 知识问答与Agent模式的适用边界

需要基于知识直接得到回答时，帮助页描述知识问答“路径较短”；当任务涉及多步骤、CRM数据和工具联动时，页面把Agent模式列为适用模式，并称其求解深度更高。页面没有提供两者的质量、时延或资源用量对比，因此不加这类判据。 [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>)

## 边界规则

按帮助页明示的任务目标划界：只查找原文时使用关键词搜索；要基于知识直接回答时使用知识问答；需要多步骤处理或CRM/工具联动时使用Agent模式。帮助页还称问答和Agent按当前规则消耗AI资源，因此管理员核对产品及资源条件后，再用普通成员账号分别验证可用入口。入口出现并不代表受限操作已经执行。该划界是对帮助页产品描述的重组，不代表实际租户已开通任一模式。 [配置产品使用条件原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:31>) [配置产品使用条件原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:35>) [配置产品使用条件原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:45>) [配置产品使用条件原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:49>) [配置产品使用条件原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:50>)

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 任务目标 | [配置产品使用条件原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:39>) [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) | EXTRACTED |
| 处理深度 | [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) | EXTRACTED |
| AI资源 | [配置产品使用条件原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:41>) [配置产品使用条件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:42>) [配置产品使用条件原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/dfb9/9ad4/8f3c-配置产品使用条件/article.md:43>) | EXTRACTED |

## 相关

- [[纷享销客配置产品使用条件（2026-09-20帮助页）]]：查看原文产品组合、管理员检查项和模式表。
- [[纷享销客AI知识库2.0前后台职责与Agent知识范围机制]]：了解模式之外的前后台职责和Agent知识范围边界。
- [[纷享销客知识库开通与成员访问核验方法]]：按成员账号执行各模式入口与资源条件核验。
- [[纷享销客AI PaaS]]：查看帮助页所涉具名产品及其他日期来源。
