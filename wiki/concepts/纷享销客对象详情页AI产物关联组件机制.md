---
type: concept
title: 纷享销客对象详情页AI产物关联组件机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年08月】AI产品更新说明.md, sources/纷享销客-如何配置使用AI产物组件-20260916.md]
tags: [纷享销客, 对象详情页, AI产物组件, 客户记录, 商机记录, 多对多关联, 产物权限, Agent产物]
---
# 纷享销客对象详情页AI产物关联组件机制

> 把Agent生成的多格式产物关联到CRM业务对象，在对象详情页按布局、入口条件和数据权限展示并管理。

## 是什么

对象详情页AI产物组件用于关联并展示Agent生成的客户洞察、拜访纪要、跟进计划等文件。帮助页列举HTML、Word、Excel、PDF和图片等格式，可将产物关联到客户、商机、联系人或其他业务对象；一份产物可关联多条对象记录，一条对象记录也可关联多份产物。[AI产物组件帮助页source，第 16 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:16>)

它与Agent产物库的关系是“生成物—业务对象”关联，而不是把原文件复制成一份CRM字段。取消当前对象关联只解除这条关系，不删除产物本身。[AI产物组件帮助页source，第 38 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:38>) [AI产物组件帮助页source，第 40 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:40>)

## 有什么用

业务人员可在客户或商机详情上下文中查找相关Agent文件并使用开放的下载、转发、全屏查看等操作；管理员可通过布局组件把产物展示在主区域、右侧栏或页签容器。2026年8月公告也将组件描述为把产物放到客户/商机记录中，减少从工作台跨页查找；该价值是公告表述，没有测量方法。[AI产品更新说明原文，第 167 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:167>) [AI产物组件帮助页source，第 24 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:24>)

## 怎么运作

1. 企业具备相应AI能力，管理员为目标对象配置并发布详情布局，目标对象开放AI产物组件。
2. Agent生成可用产物后，操作者可从对象详情页选择既有产物，也可从Agent产物列表或对话卡片选业务对象发起关联。
3. 一份产物和多条对象记录之间可以建立关联；组件按所在布局和显示条件呈现入口。布局/显示条件解决“是否展示组件入口”，用户能否看数据还受对象权限和AI产物相关团队数据权限约束。
4. 用户通过组件查看产物及其生成来源信息，执行管理员允许的操作。取消关联只移除当前对象与产物的关联，原产物仍保留在产物库。[AI产物组件帮助页source，第 22 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:22>) [AI产物组件帮助页source，第 24 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:24>) [AI产物组件帮助页source，第 26 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:26>)

组件属性可设置名称、标题显隐、最大高度、是否显示生成人/时间/文件名/类型/Agent等溯源信息、操作按钮显隐与顺序、组件显示条件。正文没有给出统一高度上限；截图中显示的210px是帮助画面的一个配置值，不是通用规格。[AI产物组件帮助页source，第 23 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:23>) [AI产物组件帮助页source，第 87 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:87>) [AI产物组件帮助页source，第 116 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:116>)

展示位置决定主要阅读形态：右侧栏默认用紧凑列表适合快速查看名称和操作；主区域适合平铺阅读报告或图表；页签容器适合按产物类型分组，页签默认使用组件名称。主区域和右侧栏可在组件支持时切换列表或平铺视图，偏好按组件记录。[AI产物组件帮助页source，第 25 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:25>)

没有关联产物时组件显示空状态，并隐藏下载、取消关联、转发和全屏查看等产物操作；有关联内容后，用户只能执行管理员开放的操作。横向空间不足时部分操作会折叠到“更多”，列表默认按生成时间倒序；在线预览和下载还受文件类型及企业版本限制。[AI产物组件帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:94>) [AI产物组件帮助页原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:138>) [AI产物组件帮助页原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:147>) [AI产物组件帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:150>)

## 怎么用

管理员在对象管理中打开目标对象的详情布局，拖入AI产物组件，设置属性与显示条件后保存并发布。用户从对象详情页点击关联入口，选择产物并核对名称、类型、生成人、生成时间和Agent；也可在Agent产物库选择目标对象，或从对话产物卡片发起关联。两种入口是可选路径，不是必须先后执行的串行步骤。[AI产物组件帮助页source，第 99 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:99>) [AI产物组件帮助页source，第 26 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:26>)

## 适用场景

适用于需在CRM对象详情上下文中查看Agent生成报告、纪要、计划或图表文件，并保留文件来源、关联对象和可用操作入口的场景。若目标是生成结构化洞察并展示在专门的分析卡片中，应查看[[纷享销客对象详情页AI洞察组件的配置与交互机制]]；本页讲的是文件产物和对象记录的关联展示机制。

## 容易混的点

- 对象详情页AI产物组件与对象列表页AI产物组件共享“产物关联”概念，但使用上下文和入口位置不同：列表页处理列表记录场景，不能把其交互细节直接推到详情页。列表侧见[[纷享销客对象列表页AI产物组件关联与展示机制]]。
- AI产物组件与AI洞察组件不是同一种页面能力。前者管理Agent输出文件与业务对象记录的关系；后者围绕详情页分析结果和交互入口组织内容，见[[纷享销客对象页面AI洞察HTML产物展示机制]]。
- 组件显示条件、布局和对象数据权限承担不同作用。页面入口可显示，不等于用户具有读取其中产物数据的权限；团队角色可分别设只读、读写或禁用权限。[AI产物组件帮助页source，第 24 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:24>)
- “取消关联”不等于删除Agent产物。它只解除当前对象记录关系；原始产物在产物库中的状态应另行确认。[AI产物组件帮助页source，第 40 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:40>)

## 失效边界

- 帮助页标注日期为2026-09-16。企业购买并启用相应AI能力、布局发布和权限配置是使用前提，不能据此推断当前租户已启用。[AI产物组件帮助页source，第 19 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:19>) [AI产物组件帮助页source，第 115 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:115>)
- 截图中的210px最大高度值只是界面配置示例；正文没有给出组件高度统一上限，也未说明系统允许的最小/最大范围。[AI产物组件帮助页source，第 87 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:87>) [AI产物组件帮助页source，第 116 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:116>)
- 产物是否能在线预览取决于文件类型和企业当前版本；不支持在线预览时需要下载。帮助页没有交代底层存储、版本覆盖、权限继承细节，不能由界面按钮推断。[AI产物组件帮助页source，第 27 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:27>)
- 截图中的公司资料、金额、状态和洞察结论只证明界面示例内容，不证明真实客户情况、业务执行结果或模型准确性。

## 来源与证据

| 来源与位置 | 提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-【26年08月】AI产品更新说明]] [AI产品更新说明原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:162>) [AI产品更新说明原文，第 167 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/778e-【26年08月】AI产品更新说明/article.md:167>) | 组件关联客户/商机产物、布局展示和操作项的初始说明 | 帮助公告明示，日期限定2026-08 |
| [[纷享销客-如何配置使用AI产物组件-20260916]] [AI产物组件帮助页source，第 22 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:22>) [AI产物组件帮助页source，第 24 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:24>) [AI产物组件帮助页source，第 26 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:26>) | 文件范围、多对多关系、配置前提、权限、入口及操作说明 | 帮助页文字明示；按页面日期限定 |
| [[纷享销客-如何配置使用AI产物组件-20260916]] [AI产物组件帮助页source，第 87 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:87>) [AI产物组件帮助页source，第 102 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:102>) [AI产物组件帮助页source，第 111 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:111>) | 布局属性、角色权限设置、Agent对话卡片等帮助界面示例 | 截图观察，不表示当前租户配置或实际关联成功 |

## 相关

- [[纷享销客对象详情页AI产物组件配置、关联与验收方法]]：按配置前提、布局与关联入口完成设置和发布验收。
- [[纷享销客对象列表页AI产物组件关联与展示机制]]：查看对象列表场景下的关联与展示入口。
- [[纷享销客对象页面AI洞察HTML产物展示机制]]：辨析AI洞察HTML展示与多格式产物关联。
- [[纷享销客-如何配置使用AI产物组件-20260916]]：回查本机制的帮助页原文整理与截图。
- [[纷享销客]]：查看产品级来源索引及能力记录。

## 图片与界面说明

![布局设计器中的AI产物组件属性](../assets/fxiaoke-help/ai-artifact-630a/image-01.png)
右侧属性面板展示组件名称、标题显隐、210px高度示例、溯源信息、按钮列表和显示条件；该图说明管理员配置入口，不代表通用默认值。

![详情布局中的AI产物选择弹窗](../assets/fxiaoke-help/ai-artifact-630a/image-05.png)
弹窗列出产物名称、类型、生成人、生成时间和Agent，并提供勾选、分页、确定和取消；用于说明对象详情侧的产物核对和关联步骤。

![AI产物团队角色权限设置](../assets/fxiaoke-help/ai-artifact-630a/image-06.png)
界面按团队角色和数据类型列出只读、读写、禁用选项；图中禁用项处于选中状态，仅为帮助截图观察。

![Agent对话产物卡片的关联入口](../assets/fxiaoke-help/ai-artifact-630a/image-09.png)
对话中展示HTML洞察产物卡及关联对象数据入口，用户消息提出关联到客户对象，Agent随后澄清需先上传文件并查找记录；画面说明Agent侧入口，不证明已完成关联。
