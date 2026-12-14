---
type: note
note_type: methodology
title: 纷享销客Agent Studio新Agent配置与首次发布方法
tags: [纷享销客, Agent Studio, Agent配置, 首次发布, 模型选择, 系统提示词, Agent调试]
sources: [sources/纷享销客-Agent-Studio快速上手-20260811.md, sources/纷享销客-Agent-Studio管理员配置指南-20260811.md, sources/纷享销客-Agent-Studio用户操作指南-20260811.md, sources/纷享销客-AI-PaaS快速入门-20260810.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-12
---
# 纷享销客Agent Studio新Agent配置与首次发布方法

> 在已开通Agent Studio且用户具备相应角色的前提下，按帮助页列出的次序配置Agent、调试预览，再切换为对用户生效的使用中版本。

## 适用场景与问题

本方法适用于从Agent Studio设计器配置Agent并首次发布。快速上手页要求企业管理员先在AI平台管理开启Agent Studio权限，操作者具备管理员或配置人员角色；帮助页没有说明两种角色各自权限范围，也不能证明某个租户已完成开通。[Agent Studio快速上手原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:9>) [Agent Studio快速上手原文，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:10>)

## 操作顺序

1. 从管理后台进入“AI平台管理 → Agent Studio → Agent”。[Agent Studio快速上手原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:14>)
2. 在基本信息中填写名称、API Name和Agent设定，选择模型厂商与模型版本。管理员指南进一步列出描述、适用范围、类型、头像、欢迎语标题/正文/快捷问题等字段；具体必填状态以指南列出的字段为准。[Agent Studio快速上手原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:22>) [Agent Studio管理员配置指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:70>) [Agent Studio管理员配置指南原文，第 71 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:71>) [Agent Studio管理员配置指南原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:72>) [Agent Studio管理员配置指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:74>) [Agent Studio管理员配置指南原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:75>) [Agent Studio管理员配置指南原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:82>) [Agent Studio管理员配置指南原文，第 83 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:83>) [Agent Studio管理员配置指南原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:89>) [Agent Studio管理员配置指南原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:91>)
3. 打开“技能”菜单，从企业技能库挑选要挂载的Skill。帮助页没有要求必须挂载Skill，也未说明技能适用条件。[Agent Studio快速上手原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:23>)
4. 在“知识库”菜单绑定企业知识库，或上传本地文件。管理员指南举例可使用产品手册、话术、PDF合同或FAQ；它未提供文件解析或权限细节。[Agent Studio快速上手原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:24>) [Agent Studio管理员配置指南原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:263>) [Agent Studio管理员配置指南原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:264>)
5. 在右侧调试预览区输入问题，检查Agent回复和工具调用。管理员指南说明预览显示当前草稿版本回复、Loop过程内容及工具链信息，也支持Mock上下文会话测试；没有规定测试通过阈值、测试用例或审批门槛。[Agent Studio快速上手原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:25>) [Agent Studio管理员配置指南原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:46>) [Agent Studio管理员配置指南原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:48>)
6. 在顶栏点击“使用此版本”，发布为使用中版本并对用户生效。管理员指南定义使用中版本为用户端正在生效的版本，并说明可以复制新版本进行调试或删除非使用中版本；复制调试不是首次创建Agent的必经步骤。[Agent Studio快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:26>) [Agent Studio管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:22>) [Agent Studio管理员配置指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:24>) [Agent Studio管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:25>)

![Agent Studio设计器的分栏与预览区域](../assets/fxiaoke-help/6f28-image-01.png)

左侧导航定位基本信息、技能、知识库、上下文及事件日志；中部显示基本信息表单；右侧为调试对话预览；顶栏显示版本选择与发布/复制新建等动作。截图中的ShareAgent标题、Version 1和已启用状态是画面样例，不证明当前租户状态。[Agent Studio快速上手原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:18>) [Agent Studio快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:30>) [Agent Studio快速上手原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:31>) [Agent Studio快速上手原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:32>)

![管理员指南中的版本选择列表](../assets/fxiaoke-help/af31/image-02.png)

截图下拉列表显示版本项和状态标记，帮助定位版本选择器；不代表当前租户有相同数量版本。[Agent Studio管理员配置指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:28>)

![Agent基本信息字段区](../assets/fxiaoke-help/af31/image-05.png)

表单显示基本信息和模型配置相关区域，辅助定位需要填写的字段；遮挡内容不补猜。[Agent Studio管理员配置指南原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:62>)

![Agent系统提示词编辑区](../assets/fxiaoke-help/af31/image-06.png)

截图展示系统提示词编辑区域，便于定位身份、职责和安全等设定位置。[Agent Studio管理员配置指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:107>)

## 发布后的用户侧调用

发布后，快速入门还给出用户侧入口：有权限的人员从Web端主导航进入ShareAgent，新建会话并输入需求；示例是请求生成客户简报。该页称ShareAgent会识别意图并发现可用SubAgent处理，但没有说明内部匹配、权限检查、失败回退或结果验证规则，也不能把示例请求写成已生成成功。[AI PaaS快速入门原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:11>) [AI PaaS快速入门原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:33>)

沿[[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]查看文档明确的发现依据；需要组织会话任务并确认具体结果时，参见[[纷享销客ShareAgent会话任务表达与结果确认方法]]，不要把那篇方法中的核验步骤归因于本快速入门。

## 容易混的点

本方法从新Agent基本信息开始配置并发布；若要以现有Agent为基础复制新版本，再在新版本中调试和修改，应按[[纷享销客Agent新版本复制、调试与生效方法]]处理。二者起点不同，不能混成一条必经流程。帮助页没有说明审批或灰度发布步骤。[Agent Studio快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:26>) [Agent Studio管理员配置指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:24>)

### 描述字段与ShareAgent发现

如果配置的企业内Agent希望作为SubAgent被ShareAgent发现和调用，管理员指南将“描述”字段列为main Agent判断是否调用的依据，并建议清晰准确。该建议不提供固定模板，也不证明描述是唯一调用条件或某个租户已启用此能力。[Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) [Agent Studio用户操作指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:33>)

![Agent发现卡片与描述字段](../assets/fxiaoke-help/953e-image-03.png)

截图中“发现”页的Agent Card显示名称、版本号、描述字段及Skills卡片，红框圈出描述文本框；右侧另有调试预览。该画面用于定位字段，不把示例描述当通用模板。[Agent Studio用户操作指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:35>)

## 失效边界

页面没有说明管理员与配置人员的权限差异、模型与Skill选择标准、文件解析规则、调试通过条件、审批或灰度、回滚及版本保留策略。网页角色条件与截图显示状态不能替代对当前租户权限和实际生效版本的核验。

## 来源与证据

本方法合并三份标注日期为2026-08-11的Agent Studio帮助页与一份标注日期为2026-08-10的AI PaaS快速入门，只记录各页各自说明的配置、调用和界面范围，不推断当前租户状态。[Agent Studio快速上手原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6f28-Agent-Studio-快速上手/article.md:4>) [Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:4>) [AI PaaS快速入门原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/d17c/e77d-AI-PaaS-快速入门/article.md:4>)

## 相关

- [[纷享销客新版Agent Builder配置与调试机制]]：理解设计器布局、配置和调试区域。
- [[纷享销客Agent新版本复制、调试与生效方法]]：处理以既有Agent复制新版本的流程。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段与SubAgent发现调用边界。
- [[纷享销客-Agent-Studio快速上手-20260811]]：回查首次配置的帮助页步骤。
- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：回查字段、版本和调试界面细节。
- [[纷享销客-Agent-Studio用户操作指南-20260811]]：回查多版本与描述字段说法。
- [[纷享销客Agent Studio]]：查看Agent管理后台对象。
- [[纷享销客ShareAgent]]：查看会话入口和发现/调用边界。
- [[纷享销客]]：回查品牌级产品资料。
- [[纷享销客Agent上下文变量来源与KV注入机制]]：展开首次配置时上下文变量的来源、设置和注入边界。
- [[纷享销客Agent Studio与ShareAgent的职责边界]]：区分管理端发布与用户侧会话调用。
- [[纷享销客-AI-PaaS快速入门-20260810]]：回查页面标注日期为2026-08-10的前置权限、最短配置到发布路径及ShareAgent调用说明。
## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-12 | 合并快速上手与管理员指南、用户操作指南的首次配置、版本和调试证据 | 按官方帮助页提供可执行配置路径 |
