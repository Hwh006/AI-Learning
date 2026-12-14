---
type: comparison
title: 纷享销客分析Agent的AI可见与AI洞察入口边界
comparison_type: partition
status: draft
sources: [sources/纷享销客-分析Agent.md]
tags: [纷享销客, 分析Agent, AI可见, AI洞察, 配置边界]
---
# 纷享销客分析Agent的AI可见与AI洞察入口边界
> AI可见控制资源是否可被分析Agent调用，AI洞察开关控制用户能否从统计图或驾驶舱入口发起洞察；两者可以同时配置，且都不替代原权限校验。

## 对比表

| 维度 | AI可见 | AI洞察入口 | 判据 |
|---|---|---|---|
| 控制对象 | 统计图、驾驶舱、报表、拼表及统计指标是否可供Agent调用 | 统计图或驾驶舱页面是否出现AI洞察入口 | 看设置目的：Agent检索/生成范围，或在当前资源发起洞察 |
| 配置位置 | 新建/编辑资源页，报表/拼表或指标列表 | 统计图编辑态的AI洞察开关；驾驶舱启用AI洞察 | 看管理员正在配置的资源属性 |
| 对原能力的影响 | 关闭不影响BI内查看、订阅、分享、导出 | 入口启用不等于资源权限扩大 | 分别检查BI原权限和入口条件 |
| 用户侧条件 | 资源AI可见且仍需通过原功能权限、数据权限校验 | 用户能查看资源、已启用洞察且页面提供入口 | 按当前资源与用户的实际状态核对 |
| 已知限制 | 报表交叉表不支持AI可见设置 | 图表/驾驶舱入口需管理员启用 | 资源类型和页面入口决定是否适用 |

[分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>) [分析Agent原文，第 254 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:254>)

## AI可见的适用边界

当管理员要控制分析Agent能否召回或使用统计图、驾驶舱、报表、拼表或指标时，检查AI可见。该设置不关闭资源在BI中的原功能，也不授予任何用户额外查看权限。[分析Agent原文，第 256 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:256>)

详见[[纷享销客分析Agent资源AI可见与既有权限校验机制]]。

## AI洞察入口的适用边界

当管理员要让用户从某张统计图或驾驶舱页面发起当前资源的洞察时，检查该资源的AI洞察开关。用户还需具有查看权限，且所在页面提供入口。[分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>)

详见[[纷享销客分析Agent的AI洞察结果与入口机制]]。

## 边界规则

二者分别解决“资源是否进入Agent调用范围”和“能否从资源页面启动洞察”，不是互斥选项。判断资源能否被召回时先核AI可见，再核用户既有功能权限和数据权限；判断洞察入口是否可用时核资源开关、用户查看权限和页面入口。即使AI可见已开启，也不能据此推断洞察入口已开启；反过来也不能从有洞察入口推断资源可被自然语言问数召回。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 控制对象 | [分析Agent原文，第 256 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:256>) 与 [分析Agent原文，第 231 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:231>) | EXTRACTED |
| 配置位置 | [分析Agent原文，第 239 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:239>) 与 [分析Agent原文，第 260 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:260>) | EXTRACTED |
| 对原能力的影响 | [分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>) | EXTRACTED |
| 用户侧条件 | [分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>)、[分析Agent原文，第 173 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:173>)、[分析Agent原文，第 161 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:161>)、[分析Agent原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:177>) | EXTRACTED |
| 已知限制 | [分析Agent原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:272>) | EXTRACTED |

## 相关

- [[纷享销客分析Agent资源AI可见与既有权限校验机制]]
- [[纷享销客分析Agent的AI洞察结果与入口机制]]
- [[纷享销客-分析Agent]]
