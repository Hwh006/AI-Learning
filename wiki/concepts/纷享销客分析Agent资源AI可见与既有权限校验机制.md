---
type: concept
title: 纷享销客分析Agent资源AI可见与既有权限校验机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-分析Agent.md]
tags: [纷享销客, 分析Agent, AI可见, 功能权限, 数据权限]
---
# 纷享销客分析Agent资源AI可见与既有权限校验机制
> AI可见设置资源是否进入分析Agent的可调用范围；调用时仍执行原有功能权限和数据权限校验。

## 是什么

AI可见是统计图、驾驶舱、报表、拼表和统计指标可供分析Agent调用的管理设置。它控制的是Agent的资源召回或生成范围，不改变相应业务资源在BI中的既有查看、订阅、分享、导出能力，也不代替用户原有权限检查。[分析Agent原文，第 254 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:254>)

## 有什么用

管理员可排除测试报表或不适合问答的资源，减少这些资源对Agent回答的干扰；指标设为AI不可见后，不参与分析Agent召回和生成。[分析Agent原文，第 256 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:256>) [分析Agent原文，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:265>)

## 怎么运作

1. 新建或编辑统计图、驾驶舱、报表和拼表时，可以设置AI可见；帮助页说明新建时默认开启。[分析Agent原文，第 260 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:260>)
2. 报表/拼表列表提供状态列和单条、批量设置；统计指标列表也提供单条或批量设置入口。[分析Agent原文，第 261 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:261>)
3. 能否操作受蜂巢平台License约束，且仅CRM管理员和报表管理员可操作；批量混选时系统只对支持资源生效并二次确认。[分析Agent原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:271>)
4. 用户请求召回或生成时，AI可见只是可调用范围条件；系统还校验用户的原有功能权限和数据权限。[分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>)

![报表列表AI可见状态和操作](../assets/fxiaoke-help/a62c-image-19.png)
截图显示报表列表中的AI可见状态列以及单条、批量操作入口。[分析Agent原文，第 261 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:261>)

![统计指标AI可见操作](../assets/fxiaoke-help/a62c-image-20.png)
截图显示统计指标列表中的AI可见设置，可单条或批量调整。[分析Agent原文，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:265>)

## 怎么用

管理员先确认目标资源类型支持设置，再在资源编辑/创建页或对应列表设置AI可见。设置后仍需以具体用户身份确认资源是否可被正常访问，因为关闭AI可见不会撤销原BI权限，开启也不会跳过功能权限或数据权限检查。

## 适用场景

- 限制测试或不适合自然语言分析的资源进入Agent调用范围。
- 统计指标需要从Agent召回与生成中排除。
- 排查资源能在BI中打开、但Agent不能调用的情况时，分别核对AI可见和用户原权限。

## 容易混的点

AI可见不等于用户可见，也不是数据权限授权。它仅表示该资源允许进入Agent调用范围；系统仍按原权限判定用户能否取得数据。它也不等于AI洞察入口开关：AI可见针对资源召回/生成，洞察开关针对从资源页面发起洞察，详见[[纷享销客分析Agent的AI可见与AI洞察入口边界]]。

## 失效边界

- 报表交叉表不支持AI可见配置，列表无状态列和操作入口。[分析Agent原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:272>)
- 混选统计图、驾驶舱等资源执行批量设置时，仅对支持项生效并二次确认。[分析Agent原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:272>)
- 即使AI可见开启，原有功能权限或数据权限不满足时，仍不能据此推断用户可访问数据。[分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>)

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [分析Agent原文，第 256 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:256>)、[分析Agent原文，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:265>) | AI可见对象、指标处理和管理目的 | EXTRACTED |
| [分析Agent原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:271>)、[分析Agent原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:272>)、[分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>) | 操作者、License、资源例外和原权限边界 | EXTRACTED |

## 相关

- [[纷享销客分析Agent自然语言问数与资源召回生成机制]]
- [[纷享销客分析Agent的AI洞察结果与入口机制]]
- [[纷享销客分析Agent的AI可见与AI洞察入口边界]]
- [[纷享销客-分析Agent]]
