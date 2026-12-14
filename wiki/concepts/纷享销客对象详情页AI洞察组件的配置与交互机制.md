---
type: concept
title: 纷享销客对象详情页AI洞察组件的配置与交互机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-如何配置使用AI洞察组件-20260916.md]
tags: [纷享销客, 对象详情页, AI洞察组件, 提示词模板, AI Agent, 结果存储]
---
# 纷享销客对象详情页AI洞察组件的配置与交互机制

> 在CRM对象详情页挂载AI洞察组件后，可通过提示词模板或AI Agent生成当前对象的分析结果；结果读取受当前用户权限约束，模板和Agent路径的存储与后续交互方式不同。

## 是什么

AI洞察组件是对象详情页布局中的分析展示组件。帮助页列举商机BANT、成交概率、风险提示和跟进建议作为洞察示例；这些是产品文档场景，不是已核验客户记录或准确性结论。[AI洞察组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:13>)

它提供两种洞察方式：提示词模板面向结构固定、规则明确的分析；AI Agent面向需要意图识别、连续对话或执行动作的分析。[AI洞察组件帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:19>) [AI洞察组件帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:20>)

## 有什么用

组件把当前对象上下文中的分析结果放到对应详情页，用户查看对象记录时无需离开当前详情即可查看洞察。具体布局位置和显示条件由对象详情页配置控制；组件读取、展示的数据仍受当前用户对象权限、字段权限和数据权限约束。[AI洞察组件帮助页原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:36>) [AI洞察组件帮助页原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:49>)

## 怎么运作

### 组件挂载和权限

管理员在后台对象管理中选择目标对象及详情页布局，将AI洞察组件拖入页面目标位置，再从右侧属性面板选择提示词模板或AI Agent。帮助页要求企业启用AI License，操作者具有对象详情布局配置权限；组件不会因此绕过当前用户的数据访问权限。[AI洞察组件帮助页原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:24>) [AI洞察组件帮助页原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:25>) [AI洞察组件帮助页原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:36>) [AI洞察组件帮助页原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:40>)

### 提示词模板路径

组件选择一个已准备好的提示词模板。模板输出为文本时可保存至当前对象的文本字段；输出为JSON时可保存到关联对象，供BANT图表、C139雷达图等BI组件使用。保存前需确认模板变量、输出格式、示例结果与目标对象/字段相配，并用测试数据检查输出稳定性。[AI洞察组件帮助页原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:57>) [AI洞察组件帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [AI洞察组件帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>) [AI洞察组件帮助页原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:68>)

### AI Agent路径

组件选择已有Agent并提供默认对话内容，帮助Agent识别意图和返回目标洞察。Agent绑定的适用技能，其对象范围和能力应与当前详情页一致。可配置结果存储到关联对象、在组件内显示Agent已有动作按钮，以及开启“提问AI”。[AI洞察组件帮助页原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:84>) [AI洞察组件帮助页原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:90>) [AI洞察组件帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:98>) [AI洞察组件帮助页原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:99>)

开启对话后，“提问AI”会打开全局AI Chat，切到组件绑定的Agent，并将本次洞察结果带入上下文。外露按钮用于调用Agent配置的动作；按钮显示和动作能否执行受Agent配置、当前数据状态和用户权限影响。[AI洞察组件帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:100>) [AI洞察组件帮助页原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:116>) [AI洞察组件帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:127>)

## 怎么用

需要配置模板和Agent的具体步骤、发布后验收与现象排查，见[[纷享销客对象详情页AI洞察组件配置与验收方法]]。先按输出结构、交互和动作要求确认洞察方式，选择条件见[[纷享销客对象详情页提示词模板与AI Agent洞察方式的选择]]。

## 适用场景

需要在业务对象详情页呈现基于当前对象信息的洞察时，可配置此组件。对结构固定、规则明确且结果需映射到文本字段或关联对象供BI使用的场景，帮助页给出的路径是提示词模板；需要意图识别、连续对话或执行Agent动作时，帮助页给出的路径是AI Agent。实际使用前仍需核对License、布局权限、对象/字段权限和对应配置是否可用。[AI洞察组件帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:19>) [AI洞察组件帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:20>) [AI洞察组件帮助页原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:24>) [AI洞察组件帮助页原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:28>)

## 容易混的点

本页讲对象详情页上的洞察配置、结果存储和追问交互，不是全局AI Chat自身的配置，后者见[[纷享销客对象详情页AI Chat组件嵌入与权限边界机制]]。同一类组件出现在对象列表高级布局时，挂载位置和属性范围见[[纷享销客对象列表页AI洞察组件配置机制]]。

AI洞察组件也不同于只聚焦Agent生成HTML文件和结果展示优先级的[[纷享销客对象页面AI洞察HTML产物展示机制]]：当前帮助页说明模板文本/JSON字段映射、Agent关联对象存储和Chat上下文，没有宣称所有洞察结果都是HTML。[AI洞察组件帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [AI洞察组件帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>) [AI洞察组件帮助页原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:116>)

## 失效边界

帮助页列出的AI License、布局权限和目标字段是使用前提，不代表当前租户已购买、启用或完成配置。示例客户和BANT输出只说明界面呈现方式，不证明生成质量。原文没有说明底层数据读取接口、保存事务和权限策略实现细节；不能仅凭组件可见推断用户能够访问全部对象数据。[AI洞察组件帮助页原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:24>) [AI洞察组件帮助页原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:49>)

## 来源与证据

| 来源 | 支持的内容 |
|---|---|
| [[纷享销客-如何配置使用AI洞察组件-20260916]] [AI洞察组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:13>) | 组件用途与洞察内容示例；示例不是已验证业务事实。 |
| [[纷享销客-如何配置使用AI洞察组件-20260916]] [AI洞察组件帮助页原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:49>) | 对象、字段和数据权限边界。 |
| [[纷享销客-如何配置使用AI洞察组件-20260916]] [AI洞察组件帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [AI洞察组件帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>) | 模板输出与当前对象字段/关联对象的映射。 |
| [[纷享销客-如何配置使用AI洞察组件-20260916]] [AI洞察组件帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:100>) [AI洞察组件帮助页原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:116>) | AI Chat入口及本次洞察的上下文传递。 |

## 相关

- [[纷享销客对象详情页提示词模板与AI Agent洞察方式的选择]]：判断当前分析目标更适合模板或Agent方式。
- [[纷享销客对象详情页AI洞察组件配置与验收方法]]：配置两种路径并验证输出和权限。
- [[纷享销客对象页面AI洞察HTML产物展示机制]]：查看Agent生成HTML报告时的专门呈现机制。
- [[纷享销客对象详情页AI Chat组件嵌入与权限边界机制]]：查看提问AI入口唤起的全局AI Chat配置边界。
- [[纷享销客对象列表页AI洞察组件配置机制]]：对照相同组件在对象列表高级布局中的能力范围。
- [[纷享销客]]：查找纷享销客产品能力和来源索引。

## 图片与界面说明

![对象详情布局添加AI洞察组件](../assets/fxiaoke-help/ai-insight-5b00/image-01.png)
布局设计器左侧显示AI洞察组件，中间为客户详情布局中的占位区域，右侧面板可选择提示词模板/AI Agent、结果存储对象和显示条件；图示组件挂载及入口设置。

![模板输出字段设置与预览](../assets/fxiaoke-help/ai-insight-5b00/image-02.png)
模板编辑器左侧有BANT分析提示词，右侧预览生成文本，下方输出设置列出JSON字段与类型；该界面用于核对提示词、结果格式和预览，不证明示例数据真实。

![提示词模板洞察的详情页结果](../assets/fxiaoke-help/ai-insight-5b00/image-04.png)
详情页洞察卡展示BANT各维度结论，旁边仍有客户对象字段与活动；可见模板结果以卡片形式呈现。

![Agent洞察配置面板](../assets/fxiaoke-help/ai-insight-5b00/image-05.png)
右侧设置面板选择客户洞察Agent并填写默认对话内容；下方还有结果存储、按钮配置和AI对话开关。

![Agent技能配置页](../assets/fxiaoke-help/ai-insight-5b00/image-06.png)
技能列表展示“解释地址”“BANT洞察”等技能卡和包含的操作，用于配置前核对Agent与当前对象页面的技能适用性。

![Agent按钮列表](../assets/fxiaoke-help/ai-insight-5b00/image-07.png)
按钮管理表展示按钮名、API Name、动作名称和操作入口，对应组件可外露的Agent动作。

![Agent洞察卡与提问AI入口](../assets/fxiaoke-help/ai-insight-5b00/image-08.png)
客户详情页洞察卡显示BANT结果，卡片上方可见提问AI入口，页面侧边还有相关团队和动态区域。

![提问AI后的全局Chat](../assets/fxiaoke-help/ai-insight-5b00/image-09.png)
点击提问AI后右侧打开客户洞察Agent聊天面板，已有洞察内容进入对话上下文，下方可输入后续问题。

![Agent动作按钮与结果](../assets/fxiaoke-help/ai-insight-5b00/image-10.png)
对话侧栏底部显示下一步建议按钮及其返回文本，背景中的洞察卡处于运行完毕状态；按钮结果仅为帮助页界面示例。
