---
type: concept
title: 纷享销客对象详情页AI按钮唤起Agent与显示边界机制
concept_type: 机制
sources: [sources/纷享销客-如何配置使用AI按钮组件-20260916.md]
status: draft
tags: [纷享销客, AI按钮, AI Agent, 对象详情页, 按钮触发, 显示条件, 用户权限, Web端, 移动端]
---
# 纷享销客对象详情页AI按钮唤起Agent与显示边界机制

> 对象详情页的AI按钮只提供启动入口；按钮何时可见、Agent能访问什么，分别由布局条件和Agent/用户权限约束。

## 是什么

AI按钮是对象详情页中的一种UI按钮动作：配置时绑定一个已经配置的AI Agent，用户点击后系统打开AI Chat并运行该Agent。它把入口放在业务对象详情页中，但不在按钮本身定义Agent的知识、动作或数据访问范围。[如何配置使用 AI 按钮组件原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:13>) [如何配置使用 AI 按钮组件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:47>)

## 有什么用

该入口让用户从正在查看的对象记录直接打开指定Agent，帮助缩短从业务上下文到AI任务的入口路径。帮助页举例包括智能比价、生成报告和客户分析；这些是已配置任务的例子，不代表按钮内置了这些分析能力，也没有给出使用成效数据。[如何配置使用 AI 按钮组件原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:13>)

## 怎么运作

1. 管理员创建UI按钮并将执行动作设为“唤起 AI Agent”，随后选择并保存目标Agent。输入是按钮配置和已创建、启用的Agent；输出是详情页中一个指向该Agent的触发入口。[如何配置使用 AI 按钮组件原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:32>) [如何配置使用 AI 按钮组件原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:36>) [如何配置使用 AI 按钮组件原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:42>)
2. 目标详情布局决定按钮的显示位置、显隐条件及排列。Web配置位于详情页标题组件；移动端另有独立布局/按钮管理，若选择独立布局则可单独配置移动端位置和排序。[如何配置使用 AI 按钮组件原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:59>) [如何配置使用 AI 按钮组件原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:93>)
3. 用户在目标对象详情页点击按钮后，系统打开AI Chat并切换到绑定Agent。按钮控制“从哪里进入”和“调用哪个已绑定Agent”，不决定Agent的业务处理逻辑。[如何配置使用 AI 按钮组件原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:79>) [如何配置使用 AI 按钮组件原文，第 105 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:105>)
4. Agent可读数据、可执行动作及返回内容由Agent配置和当前用户权限共同约束。按钮显隐条件决定入口是否展示；不能据此推断权限被扩大或Agent已获额外数据访问。[如何配置使用 AI 按钮组件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:47>)

## 怎么用

把它当作详情页的Agent启动入口配置：先确保企业已购买并启用AI License，操作人有目标对象的按钮管理和详情布局权限，目标Agent已创建且启用；再选好面向的终端、显示条件、用户和数据范围。Agent权限范围须在Agent及用户权限侧核对，不能用按钮显示条件代替。示例界面显示按钮名称/API Name/按钮位置和Agent选择弹窗；这些画面说明配置点，不代表样例名称或角色是固定值。

![UI按钮创建配置和Agent绑定界面](../assets/fxiaoke-help/b71d-ai-button/image-01.png)

图中可见UI按钮类型、名称、API Name、详情页位置与显隐选项；第二张图显示动作步骤“唤起AI Agent”、Agent选择弹窗和角色示例。两图分别用于核对按钮对象配置和绑定入口。[如何配置使用 AI 按钮组件原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:38>) [如何配置使用 AI 按钮组件原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:44>)

![Web标题组件中的AI按钮](../assets/fxiaoke-help/b71d-ai-button/image-03.png)

PC布局预览的对象标题区显示AI按钮，右侧按钮列表可管理该入口；这是布局配置界面，不是前台权限验证结果。[如何配置使用 AI 按钮组件原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:61>)

![点击按钮后打开AI Chat欢迎面板](../assets/fxiaoke-help/b71d-ai-button/image-05.png)

画面显示打开的AI Chat与客户洞察Agent欢迎语、空白输入区以及建议/知识库入口；截图没有用户提问或实际Agent结果，因此只能支持入口打开的界面观察。[如何配置使用 AI 按钮组件原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:81>)

## 适用场景

适用于把已配置Agent作为特定对象详情页的快捷入口，并需要分别控制Web/移动端呈现位置的场景。若需求是让用户在详情页持续查看对话面板，需另查[[纷享销客对象详情页AI Chat组件嵌入与权限边界机制]]；若需求是查看对象页面内的AI洞察结果卡片，需另查[[纷享销客对象详情页AI洞察组件的配置与交互机制]]。这些组件可能同屏出现，但不是同一种入口或配置对象。

## 容易混的点

- 与详情页内嵌AI Chat不同：AI按钮是需要用户点击的动作入口，点击后另行打开AI Chat；AI Chat组件是布局中嵌入的对话区域。
- 与AI洞察组件不同：AI洞察组件呈现洞察结果或提问入口；按钮本身只调用绑定Agent，不承担洞察内容生成和结果卡片配置。帮助页截图可同时出现这些组件，不能因为同屏就把它们合为同一功能。
- “按钮可见”不等于“Agent可访问”：显示条件、布局命中和用户权限是不同边界，入口可见并不授予数据、字段或操作权限。[如何配置使用 AI 按钮组件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:47>) [如何配置使用 AI 按钮组件原文，第 122 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:122>)

## 失效边界

没有启用AI License、操作者缺少按钮管理/详情布局配置权限、目标Agent未创建或未启用时，不能按帮助页的配置路径完成按钮或绑定；发布后前台不显示时，应核查按钮启用、布局发布、显隐条件、布局用户范围和当前用户权限。Web完成配置不会自动使移动端出现同一按钮，移动端需单独配置布局。[如何配置使用 AI 按钮组件原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:17>) [如何配置使用 AI 按钮组件原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:18>) [如何配置使用 AI 按钮组件原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:19>) [如何配置使用 AI 按钮组件原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:110>)

页面没有给出AI按钮运行时的错误码、Agent失败后的重试机制、显隐表达式语法或结果质量阈值；“可用于智能比价/报告/客户分析”是帮助页列出的任务举例，不是已验证效果。数字口径：原文未提供性能或效果量化指标。[如何配置使用 AI 按钮组件原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:13>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [纷享销客-如何配置使用AI按钮组件-20260916，第 13 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI按钮组件-20260916.md:13>)；[如何配置使用 AI 按钮组件原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:13>) | UI按钮动作唤起绑定Agent并打开AI Chat | EXTRACTED；帮助页描述 |
| [纷享销客-如何配置使用AI按钮组件-20260916，第 22 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI按钮组件-20260916.md:22>)；[如何配置使用 AI 按钮组件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:47>) | 按钮入口与Agent/用户权限边界 | EXTRACTED；帮助页描述 |
| [纷享销客-如何配置使用AI按钮组件-20260916，第 26 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI按钮组件-20260916.md:26>)；[如何配置使用 AI 按钮组件原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/b71d-如何配置使用-AI-按钮组件/article.md:110>) | Web与移动端分别配置 | EXTRACTED；帮助页描述 |
| [纷享销客-如何配置使用AI按钮组件-20260916，第 48 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI按钮组件-20260916.md:48>) | 截图可见对象标题AI按钮和打开后的空白AI Chat欢迎面板 | OBSERVED；不能证明实际执行结果 |

## 相关

- [[纷享销客-如何配置使用AI按钮组件-20260916]]
- [[纷享销客对象详情页AI按钮配置与Web移动端验收方法]]
- [[纷享销客对象详情页AI Chat组件嵌入与权限边界机制]]
- [[纷享销客AI Chat组件配置、使用与验收排查方法]]
- [[纷享销客对象详情页AI洞察组件的配置与交互机制]]
- [[纷享销客]]
