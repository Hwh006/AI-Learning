---
type: concept
title: 纷享销客分析Agent自定义洞察提示词模板机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-分析Agent.md, sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, 分析Agent, AI洞察, 提示词模板, 模板优先级]
---
# 纷享销客分析Agent自定义洞察提示词模板机制
> 图表设计者可为统计图或驾驶舱设置自定义洞察提示词；有自定义内容时优先使用该模板，未配置时使用系统预设模板。

## 是什么

自定义洞察提示词模板是图表或驾驶舱级的洞察指引，供AI洞察聚焦目标达成、异常区域、客户或产品变化、经营风险等关注点。系统强制约束仍生效，帮助页没有说明提示词可覆盖安全或数据边界。[分析Agent原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:188>)

## 有什么用

将图表设计者希望反复关注的问题沉淀在资源配置中，让统计图入口和ShareAgent会话里的洞察优先沿用，而不用每次重述相同关注点。[分析Agent原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:188>)

## 怎么运作

1. 图表设计者进入统计图编辑态，在智能分析面板启用AI洞察，填写自定义提示词或插入当前图表类型的系统预设参考模板后编辑，并保存图表。文本不超过2000字符；已有自定义内容时再次插入系统参考模板会提示是否覆盖。[分析Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:204>)[分析Agent原文，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:192>)
2. 驾驶舱使用类似配置方式，插入与驾驶舱类型相应的系统预设提示词。[分析Agent原文，第 206 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:206>)
3. 在ShareAgent中可以反复调整分析角度后提炼模板。若图表是新生成的，先保存图表，再保存提示词。具有统计图新建或编辑权限时保存为图表级模板；无该权限时保存至个人UserAgent Memory。[分析Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:217>) [分析Agent原文，第 218 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:218>)[分析Agent原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:212>)
4. 使用时，自定义模板优先于系统预设；未配置时回退到系统预设。模板不支持多语，切换语言后仍按原文交给模型理解。[分析Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:226>) [分析Agent原文，第 227 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:227>)[分析Agent原文，第 224 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:224>)

![统计图智能分析配置界面](../assets/fxiaoke-help/a62c-image-13.png)
截图可见统计图编辑器的智能分析区域，包含AI洞察启用和自定义模板配置入口。[分析Agent原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:190>)

![提示词模板编辑区域](../assets/fxiaoke-help/a62c-image-14.png)
截图显示自定义洞察提示词编辑器与参考模板入口，可见配置位置和编辑界面。[分析Agent原文，第 194 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:194>)

2026年10月11日更新把同一类自定义洞察提示词扩展到驾驶舱全局-AI配置：设计者可给整舱设置模板，查看者从驾驶舱详情页的AI洞察入口调用。公告支持插入驾驶舱预设参考模板。该更新明确了驾驶舱级配置入口和整舱作用范围，但没有说明驾驶舱模板与统计图级模板同时配置时的优先级；该冲突应保留待核，而不沿用其他上下文的规则推断。[【26年10月】AI产品更新说明原文，第 634 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:634>) [【26年10月】AI产品更新说明原文，第 650 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:650>) [【26年10月】AI产品更新说明原文，第 658 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:658>)

## 怎么用

配置前确认用户具有统计图编辑权限、图表已创建并可进入编辑态；明确希望洞察关注的业务问题，再保存图表配置。预览模板并重新发起洞察，检查输出是否聚焦预期问题；不要将提示词当作数据口径定义或准确性保证。[分析Agent原文，第 235 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:235>) [分析Agent原文，第 220 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:220>)

## 适用场景

适用于同一统计图或驾驶舱反复关注同一组分析方向、希望减少会话中重复说明的情况。模板按图表或驾驶舱资源配置，不等同于所有问数请求的全局提示词。

## 容易混的点

- 系统预设模板提供按图表/驾驶舱类型组织的通用思路；自定义模板由设计者设定并优先使用。
- 图表级模板和个人UserAgent Memory保存位置取决于图表新建或编辑权限；不能将二者说成同一共享范围。
- AI洞察入口开关决定资源是否能从相应页面触发洞察；模板决定洞察的关注角度，二者不是同一配置，详见[[纷享销客分析Agent的AI洞察结果与入口机制]]。

## 失效边界

提示词长度超过2000字符不符合帮助页限制；模板不支持多语；新生成图表需先保存图表再保存提示词。页面没有说明模板更新后的版本历史、跨资源继承或多模板冲突规则，不应假设存在这些能力。[分析Agent原文，第 194 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:194>) [分析Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:217>)

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [分析Agent原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:188>)、[分析Agent原文，第 194 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:194>)、[分析Agent原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:204>) | 模板范围、配置和参考模板行为 | EXTRACTED |
| [分析Agent原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:217>)、[分析Agent原文，第 218 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:218>)、[分析Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:226>)、[分析Agent原文，第 227 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:227>) | 会话保存位置、优先级和多语限制 | EXTRACTED |

## 相关

- [[纷享销客分析Agent的AI洞察结果与入口机制]]
- [[纷享销客分析Agent的AI可见与AI洞察入口边界]]
- [[纷享销客-分析Agent]]
- [[纷享销客-【26年10月】AI产品更新说明]]
- [[纷享销客经营驾驶舱自定义AI洞察配置与周会复盘方案]]

## 图片与界面说明

![驾驶舱全局AI配置](../assets/fxiaoke-help/9ed0-image-57.png)
编辑器右侧面板显示AI洞察开关和自定义提示词模板入口；这是驾驶舱整舱配置位置。 [【26年10月】AI产品更新说明原文，第 648 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:648>)

![驾驶舱AI洞察结果](../assets/fxiaoke-help/9ed0-image-60.png)
侧边Agent展示针对当前看板的文字解读，左侧仍可见日期/员工筛选与统计卡片；画面数字为演示样例。 [【26年10月】AI产品更新说明原文，第 660 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:660>)
