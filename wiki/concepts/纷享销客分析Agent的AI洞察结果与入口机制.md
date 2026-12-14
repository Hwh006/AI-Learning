---
type: concept
title: 纷享销客分析Agent的AI洞察结果与入口机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-分析Agent.md]
tags: [纷享销客, 分析Agent, AI洞察, 图表入口, 驾驶舱]
---
# 纷享销客分析Agent的AI洞察结果与入口机制
> AI洞察以当前召回或生成的图表为依据，可在分析Agent会话中自动呈现，也可由管理员启用的统计图或驾驶舱入口触发。

## 是什么

AI洞察是分析Agent基于统计图或驾驶舱当前数据生成的数据总结、趋势分析、异常或差异识别及参考性决策和行动建议。用户可从会话和已配置资源入口获取洞察；入口是否可用同时受当前用户查看权限和管理员开关影响。[分析Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:51>)

## 有什么用

用户可在问数结果旁阅读图表解释，或直接从图表/驾驶舱页面打开当前资源的洞察，减少手动反复对比。帮助页未提供洞察准确率或业务成效数据，因此输出需结合图表与业务口径核对。

## 怎么运作

- 会话路径：用户输入需求，Agent召回或生成统计图，然后在图表下方显示AI洞察区域。[分析Agent原文，第 143 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:143>)
- 资源入口路径：管理员为统计图或驾驶舱启用AI洞察，用户须有查看权限且页面提供入口，随后可从详情页或资源卡片启动洞察。[分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>)
- 统计图入口位于详情页、首页/自定义页面图表卡片或驾驶舱图表卡片；驾驶舱还可从驾驶舱详情页和驾驶舱卡片进入。具体位置随页面类型不同。[分析Agent原文，第 161 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:161>) [分析Agent原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:162>) [分析Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:163>) [分析Agent原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:177>) [分析Agent原文，第 178 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:178>)[分析Agent原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:159>)

![会话中的AI洞察区域](../assets/fxiaoke-help/a62c-image-07.png)
界面显示统计图下方的AI洞察区域，是会话式洞察入口的所在位置。[分析Agent原文，第 145 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:145>)

![统计图详情页的AI洞察入口](../assets/fxiaoke-help/a62c-image-09.png)
截图显示图表详情页面的AI洞察入口，用户进入图表详情后可从该入口查看当前图表洞察。[分析Agent原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:155>)

## 怎么用

需要在统计图入口发起时，先确认用户能查看图表、管理员已启用AI洞察且当前页面提供入口。若入口不显示，按顺序核对资源开关、当前查看权限和页面入口；管理员开启开关需有统计图编辑权限并保存设置。[分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>) [分析Agent原文，第 235 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:235>) [分析Agent原文，第 287 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:287>)

## 适用场景

- 在对话问数结果下查看当前统计图的总结和趋势分析。
- 从已启用的统计图或驾驶舱页面发起该资源的洞察。

## 容易混的点

AI洞察开关控制的是用户能否从资源入口发起洞察；AI可见控制的是资源能否被分析Agent召回或用于生成。两者职责不同，可同时配置。边界见[[纷享销客分析Agent的AI可见与AI洞察入口边界]]。

## 失效边界

图表或驾驶舱没有启用AI洞察、用户没有查看权限、所在页面没有提供入口时，不能按帮助页描述从该资源入口查看。洞察只基于当前资源输出；页面未说明会自动纠错原始数据，也没有提供效果指标。[分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>) [分析Agent原文，第 173 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:173>)

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [分析Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:51>)、[分析Agent原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:54>)、[分析Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:55>)、[分析Agent原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:149>) | 洞察输出范围与会话位置 | EXTRACTED |
| [分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>)、[分析Agent原文，第 161 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:161>)、[分析Agent原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:162>)、[分析Agent原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:163>)、[分析Agent原文，第 173 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:173>)、[分析Agent原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:177>)、[分析Agent原文，第 178 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:178>)、[分析Agent原文，第 243 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:243>) | 入口位置、前提、配置与撤销 | EXTRACTED |

## 相关

- [[纷享销客分析Agent自定义洞察提示词模板机制]]
- [[纷享销客分析Agent资源AI可见与既有权限校验机制]]
- [[纷享销客分析Agent的AI可见与AI洞察入口边界]]
- [[纷享销客-分析Agent]]
