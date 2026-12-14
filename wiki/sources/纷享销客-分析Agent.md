---
type: source
title: 纷享销客-分析Agent
source_path: raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md
sha256: e05ea04e25e066837d4c05729a5c4099065fac85ead54bedf7cad5b40682db29
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-10
status: draft
tags: [纷享销客, 分析Agent, ShareAgent, 自然语言问数, AI洞察, AI可见, 外部文章]
---
# 纷享销客-分析Agent

## 核心观点

帮助中心页面《分析Agent》标注日期为2026-10-30。它说明分析Agent在ShareAgent中提供自然语言或语音问数、统计图和业务分析资源召回、图表生成、AI洞察及提示词模板配置；页面还提及自动生成数据分析报告，但未说明其操作流程；管理员可设置资源AI可见，但调用仍执行既有功能权限和数据权限校验。以下仅记录该日期页面的产品说明，不能据此判断当前版本状态。

## 证据摘录

- 「分析Agent先理解用户的分析需求，再召回已有统计图或生成新的统计图，随后基于图表数据输出洞察和行动建议。」[分析Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:23>)
  可用于支持：帮助页描述的问数、图表和洞察顺序。
- 「若没有合适的已有图表，分析Agent会根据您描述的指标、时间范围和分析维度生成统计图。」[分析Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:44>)
  可用于支持：已有图表优先召回，未找到合适图表时按需求生成图表的说明。
- 「报表统计表和拼表统计表支持被召回；报表交叉表暂不支持。」[分析Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:137>)
  可用于支持：可召回报表类型的具体边界。
- 「自定义洞察提示词模板优先于系统预设模板；未配置时使用系统预设模板。」[分析Agent原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:226>)
  可用于支持：模板优先级。
- 「关闭 AI 可见不影响报表/拼表在 BI 中的查看、订阅、分享、导出等能力；分析Agent调用时仍会校验原有的功能权限和数据权限。」[分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>)
  可用于支持：AI可见开关与资源原权限的边界。

## 主题事实

### 产品定位与入口

页面将分析Agent描述为面向业务场景的对话式数据分析助手。使用前需进入ShareAgent并切换到分析Agent；该页面要求已购买蜂巢平台License和分析Agent License，且当前用户属于ShareAgent角色。原文列出业务用户、数据分析人员和管理员三类角色及对应使用方式。[分析Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:9>) [分析Agent原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:25>) [分析Agent原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:59>)

### 问数、召回和生成

统计图可来自开箱预置图表库或租户自定义图表。 自然语言请求可加入指标条件筛选，帮助页举例为“订单数量大于1000的客户有哪些”。Agent优先匹配已有统计图；无合适图表时，根据用户描述的指标、时间范围和维度生成统计图。它还可按自然语言召回报表、拼表和驾驶舱，但报表交叉表不支持召回；打开报表/拼表时不支持同时通过自然语言修改数据范围。[分析Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:37>) [分析Agent原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:42>) [分析Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:44>) [分析Agent原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:137>) [分析Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:138>)

### AI洞察与提示词模板

AI洞察基于召回或生成的统计图，可从分析Agent会话、统计图详情页、首页或自定义页面图表卡片、驾驶舱图表卡片或驾驶舱入口查看。图表设计者可配置自定义洞察提示词模板，ShareAgent会话和图表入口优先沿用自定义模板；未配置时使用系统预设模板。系统强制约束仍生效，提示词有2000字符上限且不支持多语。[分析Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:51>) [分析Agent原文，第 143 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:143>) [分析Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:157>) [分析Agent原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:188>) [分析Agent原文，第 194 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:194>) [分析Agent原文，第 227 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:227>)

### AI可见与权限

统计图、驾驶舱、报表、拼表和统计指标支持配置AI可见。设置控制资源或指标是否可供分析Agent调用；关闭AI可见不改变资源在BI内原有查看、订阅、分享和导出能力，调用时仍检查功能权限和数据权限。操作受蜂巢License约束，仅CRM管理员和报表管理员可操作。报表交叉表不支持AI可见设置。[分析Agent原文，第 254 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:254>) [分析Agent原文，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:265>) [分析Agent原文，第 271 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:271>) [分析Agent原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:272>) [分析Agent原文，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/7218/a62c-分析Agent/article.md:273>)

## 素材的可用边界

本文来自帮助中心单篇文章，页面标注日期为2026-10-30。它能支持该日期页面公开说明的功能入口、配置方法、示例界面和明示限制；不能支持当前版本是否仍相同、能力准确率、分析效果、内部实现机制、实际租户数据或业务收益。截图内的数字、名称和示例分析都只代表采集时的界面内容。

## 图片与界面说明

本页图像是采集到的原始界面截图。截图中的提问、指标结果、资源名称和样例数字只代表截图内容，不代表真实租户数据或通用效果。

| 图片 | 可见界面与功能作用 |
|---|---|
| ![分析Agent界面截图01](../assets/fxiaoke-help/a62c-image-01.png) | ShareAgent会话左下角的智能体选择区域，可切换分析Agent。 |
| ![分析Agent界面截图02](../assets/fxiaoke-help/a62c-image-02.png) | 对话结果区域显示样例统计图和AI洞察文本，展示会话式分析的呈现位置。 |
| ![分析Agent界面截图03](../assets/fxiaoke-help/a62c-image-03.png) | 分析Agent会话返回的统计图及图表操作区，可进入全屏或详情。 |
| ![分析Agent界面截图04](../assets/fxiaoke-help/a62c-image-04.png) | 会话返回一张生成统计图，界面展示图表结果；图中数值仅为样例。 |
| ![分析Agent界面截图05](../assets/fxiaoke-help/a62c-image-05.png) | 对话返回报表卡片，可点击进入报表详情。 |
| ![分析Agent界面截图06](../assets/fxiaoke-help/a62c-image-06.png) | 对话返回驾驶舱卡片，可点击打开驾驶舱详情。 |
| ![分析Agent界面截图07](../assets/fxiaoke-help/a62c-image-07.png) | 会话结果中统计图下方的AI洞察区域。 |
| ![分析Agent界面截图08](../assets/fxiaoke-help/a62c-image-08.png) | AI洞察结果文本区域，呈现图表解释和建议；样例文字不代表验证过的业务建议。 |
| ![分析Agent界面截图09](../assets/fxiaoke-help/a62c-image-09.png) | 统计图详情页的AI洞察入口及开关状态。 |
| ![分析Agent界面截图10](../assets/fxiaoke-help/a62c-image-10.png) | 首页或自定义页面图表卡片上的AI洞察入口。 |
| ![分析Agent界面截图11](../assets/fxiaoke-help/a62c-image-11.png) | 驾驶舱内统计图卡片的AI洞察入口。 |
| ![分析Agent界面截图12](../assets/fxiaoke-help/a62c-image-12.png) | 驾驶舱页面的AI洞察入口和结果面板。 |
| ![分析Agent界面截图13](../assets/fxiaoke-help/a62c-image-13.png) | 统计图编辑器的智能分析设置区域，可启用AI洞察并配置提示词。 |
| ![分析Agent界面截图14](../assets/fxiaoke-help/a62c-image-14.png) | 统计图自定义洞察提示词编辑区域与参考模板入口。 |
| ![分析Agent界面截图15](../assets/fxiaoke-help/a62c-image-15.png) | 自定义模板预览界面，用于查看提示词内容。 |
| ![分析Agent界面截图16](../assets/fxiaoke-help/a62c-image-16.png) | 驾驶舱的自定义洞察提示词配置区域。 |
| ![分析Agent界面截图17](../assets/fxiaoke-help/a62c-image-17.png) | 会话中AI洞察按自定义模板关注点输出的示例。 |
| ![分析Agent界面截图18](../assets/fxiaoke-help/a62c-image-18.png) | 统计图编辑状态下启用AI洞察的控制区域。 |
| ![分析Agent界面截图19](../assets/fxiaoke-help/a62c-image-19.png) | 报表/拼表列表中的AI可见状态及单条、批量设置操作。 |
| ![分析Agent界面截图20](../assets/fxiaoke-help/a62c-image-20.png) | 统计指标列表中的AI可见单条、批量设置操作。 |

## 关键概念与关联

- [[纷享销客ShareAgent]]：记录该Agent会话切换入口与角色身份在多份已核读材料中的有限范围。

- [[纷享销客分析Agent]]：本帮助页记录的具名产品功能。
- [[纷享销客分析Agent自然语言问数与资源召回生成机制]]：统计图及分析资源的召回/生成边界。
- [[纷享销客分析Agent问数与结果核对方法]]：提问补充信息与结果检查。
- [[纷享销客分析Agent的AI洞察结果与入口机制]]：洞察结果和入口配置。
- [[纷享销客分析Agent自定义洞察提示词模板机制]]：模板配置、优先级和保存位置。
- [[纷享销客分析Agent资源AI可见与既有权限校验机制]]：资源调用范围与原权限校验。
- [[纷享销客分析Agent的AI可见与AI洞察入口边界]]：区分资源可调用设置与洞察触发入口。
