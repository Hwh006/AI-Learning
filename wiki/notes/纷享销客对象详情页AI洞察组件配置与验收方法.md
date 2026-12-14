---
type: note
note_type: methodology
title: 纷享销客对象详情页AI洞察组件配置与验收方法
tags: [纷享销客, 对象详情页, AI洞察组件, 布局配置, 输出验证, 权限排查]
sources: [sources/纷享销客-如何配置使用AI洞察组件-20260916.md, sources/纷享销客工程师助手Agent帮助页-20261014.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客对象详情页AI洞察组件配置与验收方法

> 在已满足License和详情布局权限的前提下，把AI洞察组件挂到目标对象详情页，按输出结构或交互诉求配置模板/Agent，发布后逐项核验数据、存储和入口权限。

## 适用场景与问题

当需要在CRM对象详情页展示基于当前记录的AI洞察，并可能把结果保存供后续查看或BI使用时，可按本方法配置。提示词模板与Agent适用条件不同，开始配置前先看[[纷享销客对象详情页提示词模板与AI Agent洞察方式的选择]]；配置机制、读取权限与交互边界见[[纷享销客对象详情页AI洞察组件的配置与交互机制]]。

## 配置前确认

- 企业已购买并启用AI License，当前配置账号拥有对象详情页布局配置权限。[AI洞察组件帮助页原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:24>) [AI洞察组件帮助页原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:25>)
- 模板路径需要先在AI平台管理准备提示词模板；Agent路径需要已配置可用Agent、场景和按钮。[AI洞察组件帮助页原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:26>) [AI洞察组件帮助页原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:27>)
- 若保存洞察结果，先确认目标字段或关联对象已创建，并且字段类型与输出格式匹配。[AI洞察组件帮助页原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:28>)

## 添加组件并选择方式

1. 进入后台管理的对象管理，选择目标对象和需要修改的详情页布局。[AI洞察组件帮助页原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:36>)
2. 在布局设计器左侧找到AI洞察，拖入详情页目标位置；在右侧属性面板选择提示词模板或AI Agent。[AI洞察组件帮助页原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:40>) [AI洞察组件帮助页原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:44>)

![详情布局中的AI洞察组件及属性面板](../assets/fxiaoke-help/ai-insight-5b00/image-01.png)
左侧组件库可选AI洞察，中间显示组件在客户详情布局中的位置，右侧提供洞察方式、结果存储和显示条件设置；先用这一面板确认组件挂载位置和配置入口。

## 提示词模板路径

1. 在组件属性中选择已配置模板；没有适用模板时，先到后台管理的AI平台管理新建并调试。[AI洞察组件帮助页原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:57>)
2. 按输出类型选择落点：文本结果保存至当前对象文本字段；JSON结构化结果保存至关联对象，帮助页举例可供BANT图表、C139雷达图等BI组件使用。[AI洞察组件帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:61>) [AI洞察组件帮助页原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:62>)
3. 在AI平台管理核对输入变量、输出格式和示例结果，保存前用测试数据检查输出是否稳定。[AI洞察组件帮助页原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:68>)

![提示词模板的JSON输出字段及测试预览](../assets/fxiaoke-help/ai-insight-5b00/image-02.png)
截图左侧为BANT提示内容和结果预览，底部输出设置列出content、Budget、Authority、Need、Timeline等字段和string类型。配置者可据此核对JSON结构和目标字段，而不能把示例文本当作验证过的业务结果。

## AI Agent路径

1. 在组件属性切换到AI Agent，选择已配置Agent并设置默认对话内容；默认内容帮助Agent识别意图和返回目标洞察。[AI洞察组件帮助页原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:84>)
2. 到AI平台管理检查Agent已绑定适用技能，技能对象范围和能力与当前详情页一致。[AI洞察组件帮助页原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:90>)
3. 按需配置关联对象结果存储、显示Agent中已有的动作按钮和开启AI对话。开启对话后，用户可点击提问AI进入全局AI Chat，系统切换到绑定的Agent并带入本次洞察上下文。[AI洞察组件帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:98>) [AI洞察组件帮助页原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:99>) [AI洞察组件帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:100>) [AI洞察组件帮助页原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:116>)

![Agent选择、默认提示和组件交互选项](../assets/fxiaoke-help/ai-insight-5b00/image-05.png)
属性面板选择“客户洞察”Agent并填写默认对话内容，可见结果存储、按钮配置和AI对话开关；逐项核对当前业务需使用的选项。

![Agent技能与动作按钮配置](../assets/fxiaoke-help/ai-insight-5b00/image-06.png)
技能页有“解释地址”“BANT洞察”等技能卡及操作数；按钮页列出“下一步建议”“知识库”等名称和动作。应确认Agent绑定技能和外露按钮均与当前对象和用户任务对应。

## 发布与用户侧验收

布局发布后，进入目标对象记录详情页，检查：

- 组件是否在预期详情布局和显示条件下出现，且用户能读取正确对象数据。[AI洞察组件帮助页原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:74>) [AI洞察组件帮助页原文，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:135>) [AI洞察组件帮助页原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:136>) [AI洞察组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:13>) [AI洞察组件帮助页原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:36>)
- 文本或JSON结果是否写入配置的字段/关联对象，能否被预期的下游使用。[AI洞察组件帮助页原文，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:137>)
- Agent模式下提问AI是否打开绑定Agent并带入当前洞察，外露按钮是否仅对有权限的用户显示、执行结果是否符合Agent动作定义。[AI洞察组件帮助页原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:138>) [AI洞察组件帮助页原文，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:139>) [AI洞察组件帮助页原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:13>) [AI洞察组件帮助页原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:39>)

![详情页洞察卡片和提问AI入口](../assets/fxiaoke-help/ai-insight-5b00/image-08.png)
详情页卡片展示BANT维度结果，右上方可见提问AI入口，右侧为相关团队和动态区域；用于检查洞察卡和追问入口是否出现在预期详情位置。

![提问AI后上下文进入全局Chat](../assets/fxiaoke-help/ai-insight-5b00/image-09.png)
右侧Chat面板标题为客户洞察，面板里保留本次洞察内容并提供输入框；用实际配置验证Chat是否绑定正确Agent并继承当前结果。

![Agent按钮和运行结果](../assets/fxiaoke-help/ai-insight-5b00/image-10.png)
截图中可见“下一步建议”按钮和运行完毕的返回文本；在当前租户中需进一步核实按钮权限和预期业务动作，截图不能代替真实权限/运行验收。

## 按现象排查

| 现象 | 优先核对 |
|---|---|
| 找不到AI洞察组件 | 确认企业已购买AI License，并检查当前账号的后台布局配置权限。[AI洞察组件帮助页原文，第 145 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:145>) |
| 没有可选模板或Agent | 先确认AI平台管理中已完成相应配置并启用。[AI洞察组件帮助页原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:146>) |
| 洞察结果无法保存 | 核对模板输出类型和目标字段类型，确认关联对象及字段权限。[AI洞察组件帮助页原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:147>) |
| 前台不显示提问AI | 确认组件开启AI对话，且绑定可用Agent。[AI洞察组件帮助页原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:148>) |
| Agent按钮未显示或不可执行 | 检查Agent按钮是否启用、组件是否选择显示按钮、当前用户权限及数据状态。[AI洞察组件帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:127>) [AI洞察组件帮助页原文，第 149 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:149>) |

## 失效边界

该方法按帮助页展示的2026-09-16配置说明整理；在目标租户实际使用前，仍需验证License、Agent/模板状态、字段和用户权限。该帮助页截图中的客户资料和BANT洞察内容为示例。底层数据读取、写入事务和Agent动作业务结果未在此页说明，不能从界面配置推断这些结果。[AI洞察组件帮助页原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:4>) [AI洞察组件帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/5b00-如何配置使用-AI-洞察组件/article.md:127>)

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 首次整理对象详情页组件、模板/Agent配置分支及验收排查 | 依据一份2026-09-16标注的帮助页起草 |

## 工程师助手阶段组件补充（2026-10-14帮助页）

帮助页示例将工单摘要、解决方案推荐、备件消耗推荐和工单完工总结拆成四个组件，分别绑定工程师助手及对应SKILL，任务文本引用当前工单字段，并按服务阶段设置自动触发和显示条件。状态条件需匹配企业当前字段与流程；不要直接照搬旧状态代码。[工程师助手Agent帮助页原文，第 194 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:194>) [工程师助手Agent帮助页原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:198>) [工程师助手Agent帮助页原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:199>) [工程师助手Agent帮助页原文，第 200 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:200>) [工程师助手Agent帮助页原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:201>) [工程师助手Agent帮助页原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:212>) [工程师助手Agent帮助页原文，第 213 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:213>) [工程师助手Agent帮助页原文，第 216 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:216>)

企业启用移动端独立布局时，移动端重复配置并分别发布。用测试工单检查阶段切换、组件显示、输出内容和PC/移动端位置；首页路线/备件卡是另一配置表面，不在详情布局中替代这四个组件。[工程师助手Agent帮助页原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:188>) [工程师助手Agent帮助页原文，第 224 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:224>) [工程师助手Agent帮助页原文，第 225 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:225>) [工程师助手Agent帮助页原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:242>) [工程师助手Agent帮助页原文，第 243 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:243>)

![工单详情布局中的工程师助手AI洞察组件属性](../assets/fxiaoke-help/engineer-assistant-3199/image-12.png)

属性面板可见所选Agent、SKILL、插入字段、自动触发和显示条件选项。截图是配置示例，不能代替企业实际状态核对。

## 相关
- [[纷享销客工程师助手Agent]]
- [[纷享销客服务通工程师助手的工单阶段AI协同方案]]

- [[纷享销客对象详情页AI洞察组件的配置与交互机制]]：解释步骤涉及的组件配置、结果与权限机制。
- [[纷享销客服务通工单阶段AI洞察机制]]：查看工单阶段对应的四类工程师助手洞察。
- [[纷享销客工程师助手Agent帮助页-20261014]]：回查阶段配置与发布要求。
- [[纷享销客对象详情页提示词模板与AI Agent洞察方式的选择]]：先根据分析结构和交互目标确定配置分支。
- [[纷享销客-如何配置使用AI洞察组件-20260916]]：查看本方法的直接帮助页证据。
- [[纷享销客AI Chat组件配置、使用与验收排查方法]]：排查全局AI Chat自身的配置和使用问题。
- [[纷享销客]]：查看品牌产品能力索引。
