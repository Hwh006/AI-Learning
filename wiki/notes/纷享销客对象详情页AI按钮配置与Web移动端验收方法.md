---
type: note
note_type: methodology
title: 纷享销客对象详情页AI按钮配置与Web移动端验收方法
tags: [纷享销客, AI按钮, AI Agent, 对象详情页, Web端布局, 移动端布局, 配置验收, 权限核验]
sources: [sources/纷享销客-如何配置使用AI按钮组件-20260916.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客对象详情页AI按钮配置与Web移动端验收方法

> 为对象详情页配置AI Agent快捷入口，并分别发布Web和移动端布局，最后按用户权限验证显隐和唤起结果。

## 适用场景与问题

当业务用户需要从某类对象的详情页一键打开已配置的AI Agent，配置人员需要同时处理按钮本身、Agent绑定和各终端布局。该方法针对帮助页所述AI License、按钮管理、详情页布局和Agent均已具备或可配置的场景；不负责创建Agent内部逻辑，也不负责授予用户数据权限。[如何配置使用 AI 按钮组件原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:17>) [如何配置使用 AI 按钮组件原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:18>) [如何配置使用 AI 按钮组件原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:19>)

## 配置前明确Agent与目标范围

先确定目标对象、使用终端、目标用户、显示条件及Agent可处理的数据范围。检查目标Agent已创建并启用，Agent配置和用户权限能够支撑所需数据、动作及结果；按钮后续只会唤起该Agent，不能替代Agent授权或校验其访问范围。[如何配置使用 AI 按钮组件原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:20>) [如何配置使用 AI 按钮组件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:47>)

## 创建按钮并绑定Agent

1. 进入后台管理的对象管理，选择目标对象并打开按钮管理。[如何配置使用 AI 按钮组件原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:28>)
2. 新建UI按钮，填写名称、API Name和必要说明；将执行动作设为“唤起 AI Agent”。[如何配置使用 AI 按钮组件原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:32>) [如何配置使用 AI 按钮组件原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:36>)
3. 在动作配置里选择目标Agent并保存按钮。[如何配置使用 AI 按钮组件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:42>)

![按钮配置表单与Agent绑定弹窗](../assets/fxiaoke-help/b71d-ai-button/image-01.png)

图中可核对UI按钮类型、名称/API Name、详情页按钮位置和显隐选项；Agent绑定图显示“唤起AI Agent”动作及目标Agent选择弹窗。名称和“客户洞察”均是界面示例，不是必填固定文本。

## 分别配置Web与移动端布局

Web端打开目标对象的Web详情页布局，在标题组件的按钮配置中找到新按钮，设置显示/隐藏和排列位置，再保存并发布。发布作用于命中该布局的用户。[如何配置使用 AI 按钮组件原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:55>) [如何配置使用 AI 按钮组件原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:59>) [如何配置使用 AI 按钮组件原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:65>)

![Web端标题区域中的AI按钮布局配置](../assets/fxiaoke-help/b71d-ai-button/image-03.png)

截图中PC端布局的客户标题区域预览了AI按钮，右侧属性面板列出按钮管理项。实际布局应由配置人员按本租户的对象布局和用户范围设置。

移动端需打开移动端详情页布局，再在按钮管理中设置该按钮显隐和顺序并保存发布。若移动端采用独立配置，按移动布局预览检查位置；若沿用PC布局，也要实际验证结果。原文明确Web配置不会自动同步到移动端，因此不能只验Web。[如何配置使用 AI 按钮组件原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:89>) [如何配置使用 AI 按钮组件原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:93>) [如何配置使用 AI 按钮组件原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:99>) [如何配置使用 AI 按钮组件原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:110>)

![移动端布局模式与顶部、底部按钮管理](../assets/fxiaoke-help/b71d-ai-button/image-06.png)

界面提供沿用PC端布局/独立配置布局选择，按钮管理区域分顶部按钮和底部按钮并支持排序。截图展示可配置位置，不说明具体租户应采用何种模式。

## 在目标用户下验收入口与Agent

分别用目标Web和移动端用户打开符合条件的对象详情记录，核对AI按钮的显示位置、名称和顺序；点击后确认打开AI Chat且切换到正确绑定Agent。检查用户有权访问的数据与操作范围没有因按钮入口扩大；无License、无操作权限或显隐条件不满足时，预期是不可见或不可执行。[如何配置使用 AI 按钮组件原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:73>) [如何配置使用 AI 按钮组件原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:79>) [如何配置使用 AI 按钮组件原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:118>) [如何配置使用 AI 按钮组件原文，第 122 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:122>)

![Web对象详情页按钮和AI Chat欢迎界面](../assets/fxiaoke-help/b71d-ai-button/image-04.png)

Web截图可见对象标题的AI按钮；相邻截图展示点击后的AI Chat欢迎语和输入区。截图中的客户与洞察内容是示例画面，且本页截图没有显示用户提问后的返回结果。

![移动对象详情页AI按钮及Chat入口](../assets/fxiaoke-help/b71d-ai-button/image-07.png)

移动截图左侧底部工具栏出现AI按钮，右侧是已打开的AI Chat欢迎面板；用于检查移动入口位置和打开后的界面状态，不证明Agent已经完成某项分析。

## 按配置结果排查

- 执行动作列表中没有“唤起 AI Agent”：检查企业是否购买并启用AI License及相关功能授权。
- 没有可绑定Agent：回AI平台管理确认目标Agent已创建并启用。
- Web有按钮、移动端没有：检查移动端详情页布局是否单独配置、保存并发布。
- 前台找不到按钮：依次检查按钮状态、布局发布、显隐条件及用户是否命中布局。
- 打开了错误Agent：回按钮管理确认当前按钮绑定对象。
- Agent动作失败：检查Agent动作配置、当前记录状态及用户对象/字段/操作权限。[如何配置使用 AI 按钮组件原文，第 128 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:128>) [如何配置使用 AI 按钮组件原文，第 129 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:129>) [如何配置使用 AI 按钮组件原文，第 130 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:130>) [如何配置使用 AI 按钮组件原文，第 131 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:131>) [如何配置使用 AI 按钮组件原文，第 132 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:132>) [如何配置使用 AI 按钮组件原文，第 133 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:133>)

## 失效边界

License、操作权限或Agent前置条件缺失，会让创建/绑定流程无法按帮助页完成；Web与移动端未分别检查，会漏掉一端的布局缺口。点击按钮只说明入口动作被触发，不能由按钮存在推断Agent能访问哪些数据或执行哪些动作。帮助页没有提供成功率、响应时间或效果阈值，故不把“智能比价、生成报告、客户分析”举例当成实际验收指标。[如何配置使用 AI 按钮组件原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:13>) [如何配置使用 AI 按钮组件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:47>) [如何配置使用 AI 按钮组件原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:110>)

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 首版：记录AI按钮创建、Agent绑定、Web/移动端配置和验收排查 | 基于标注日期为2026-09-16的帮助页 |

## 相关

- [[纷享销客对象详情页AI按钮唤起Agent与显示边界机制]]：查看按钮的职责与权限边界。
- [[纷享销客-如何配置使用AI按钮组件-20260916]]：回查帮助页原文和截图。
- [[纷享销客对象详情页AI Chat组件嵌入与权限边界机制]]：对照内嵌式对话组件。
- [[纷享销客对象详情页AI洞察组件的配置与交互机制]]：区分按钮入口与洞察结果组件。
- [[纷享销客AI Chat组件配置、使用与验收排查方法]]：查看用户侧AI Chat使用和故障排查。
- [[纷享销客]]：回查品牌帮助页索引。
