---
type: comparison
title: 纷享销客对象详情页提示词模板与AI Agent洞察方式的选择
comparison_type: select
status: draft
sources: [sources/纷享销客-如何配置使用AI洞察组件-20260916.md]
tags: [纷享销客, 对象详情页, 提示词模板, AI Agent, AI洞察, 洞察方式选择]
---
# 纷享销客对象详情页提示词模板与AI Agent洞察方式的选择

> 需要结构固定、规则明确的分析时选择提示词模板；需要意图识别、连续对话或执行动作时选择AI Agent，具体配置仍需匹配输出字段与用户权限。

## 对比表

| 维度 | 提示词模板 | AI Agent | 判据 |
|---|---|---|---|
| 适用任务 | 输出结构固定、规则明确的分析 | 需要意图识别、连续对话或执行动作 | 需求能否在模板规则和固定输出中表达；是否需要理解用户意图、保持追问或触发动作。[帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:19>) [帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:20>) |
| 结果格式与落点 | 文本结果可存当前对象文本字段；JSON结果可存关联对象并供BI组件使用 | 可配置结果存储到关联对象 | 是否需要文本字段，还是结构化结果供图表使用；Agent帮助页未给出文本/JSON格式映射说明。[帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>) [帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:98>) |
| 后续交互 | 本帮助页未说明模板方式下的AI Chat追问或Agent动作 | 可外露Agent按钮并开启提问AI；提问AI会把本次洞察作为上下文传给绑定Agent | 是否需要生成后继续对话或从组件执行Agent已配置动作。[帮助页原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:99>) [帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:100>) [帮助页原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:116>) |
| 共同前提 | 企业启用AI License、配置者拥有对象详情页布局配置权限，目标字段/关联对象和输出格式匹配 | 企业启用AI License、配置者拥有对象详情页布局配置权限，预先配置可用Agent、场景和按钮 | 先确认当前租户满足相应前提，再选洞察路径；组件读取和展示仍受当前用户对象、字段和数据权限约束。[帮助页原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:24>) [帮助页原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:25>) [帮助页原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:26>) [帮助页原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:27>) [帮助页原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:28>) [帮助页原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:49>) |

## 提示词模板的适用边界

选模板的信号是：分析规则和期望输出结构能够预先定义；输出可为文本或JSON，且需要写入当前对象文本字段或关联对象供BI组件继续使用。模板输入变量、输出格式与示例结果应先检查，并用测试数据确认输出稳定。[帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:19>) [帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>) [帮助页原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:63>) [帮助页原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:64>) [帮助页原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:65>) [帮助页原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:66>) [帮助页原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:67>) [帮助页原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:68>)

## AI Agent的适用边界

选Agent的信号是：洞察需要先识别意图、继续多轮交流，或从组件执行已配置动作。配置时需确认Agent绑定适用技能的对象范围和能力与详情页一致；存储、按钮和AI对话是可按需设置的能力。按钮能否显示和动作能否执行还受Agent配置、当前数据状态和用户权限影响。[帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:20>) [帮助页原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:90>) [帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:127>)

## 怎么选

- 目标是规则明确的分析，且需把文本写入对象字段或把JSON供关联BI组件使用：选提示词模板。
- 目标是对话式意图识别、基于当前洞察继续追问，或点击按钮调用Agent动作：选AI Agent。
- 若同一组件配置需同时满足两类需求，本帮助页没有说明单个组件能否并用两种洞察方式，也没有说明应部署多个组件；应先按当前产品界面和实际布局能力核验，不把双路支持推断为已说明的组合方案。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 适用任务 | [[纷享销客-如何配置使用AI洞察组件-20260916]] [帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:19>) [帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:20>) | EXTRACTED |
| 结果格式与落点 | [[纷享销客-如何配置使用AI洞察组件-20260916]] [帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>) [帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:98>) | EXTRACTED |
| 后续交互 | [[纷享销客-如何配置使用AI洞察组件-20260916]] [帮助页原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:99>) [帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:100>) [帮助页原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:116>) | EXTRACTED |
| 共同前提 | [[纷享销客-如何配置使用AI洞察组件-20260916]] [帮助页原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:24>) [帮助页原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:25>) [帮助页原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:26>) [帮助页原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:27>) [帮助页原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:28>) [帮助页原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:49>) | EXTRACTED |

## 相关

- [[纷享销客对象详情页AI洞察组件的配置与交互机制]]：查看组件自身的配置机制、权限和存储边界。
- [[纷享销客对象详情页AI洞察组件配置与验收方法]]：按所选路径执行配置并验收。
- [[纷享销客]]：查看产品能力和来源索引。
