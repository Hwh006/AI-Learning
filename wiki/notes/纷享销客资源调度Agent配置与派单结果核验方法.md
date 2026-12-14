---
type: note
note_type: methodology
title: 纷享销客资源调度Agent配置与派单结果核验方法
tags: [纷享销客, 服务通, 资源调度Agent, 工程师派单, 自动派单, 手动派单AI推荐, 派单结果核验]
sources: [sources/纷享销客-资源调度Agent帮助页-20261013.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客资源调度Agent配置与派单结果核验方法

> 面向要启用资源调度Agent的服务通管理员，以及要检查推荐并完成工单指派的派单员。方法依据2026-10-13帮助页；配置前仍须核实本企业已开通能力和操作者权限。

## 适用条件

先确认企业已开通资源调度Agent，配置人有派单规则配置权限，派单员有工单指派权限；管理员还需在Agent管理中启用Agent。工单应填写客户、服务地址、预约时间和技能等信息。帮助页说明信息缺失时系统仍可能给出推荐，因此字段不全时不要把推荐卡当作数据完整性校验。[资源调度Agent帮助页原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:35>) [资源调度Agent帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:38>) [资源调度Agent帮助页原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:47>) [资源调度Agent帮助页原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:52>)

帮助页只说明推荐企业内部工程师，不包括服务组、服务商或服务商工程师。截图中的姓名、规则字段、权重和数据仅是界面示例；不能从截图推定当前租户已启用或默认权重。[资源调度Agent帮助页原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:48>) [资源调度Agent帮助页原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:54>)

## 管理员启用与规则配置

1. 在Agent管理中打开资源调度Agent，确认已启用，向使用人员开放并检查名称、角色说明和欢迎语后保存。未启用时，派单规则中不会出现Agent选项。[资源调度Agent帮助页原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:58>) [资源调度Agent帮助页原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:60>) [资源调度Agent帮助页原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:63>) [资源调度Agent帮助页原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:66>)

2. 按使用方式配置规则，二者可在各自规则中存在：
   - 自动派单：在自动派单规则中选择工程师为指派对象、动态匹配为指派模式，将派单决策设为资源调度Agent；配置评分模型并选择异常兜底规则。未选择Agent时继续沿用原派单决策。[资源调度Agent帮助页原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:73>) [资源调度Agent帮助页原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:76>) [资源调度Agent帮助页原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:78>) [资源调度Agent帮助页原文，第 80 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:80>) [资源调度Agent帮助页原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:82>) [资源调度Agent帮助页原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:85>)
   - 手动派单：先设置工程师范围，可选全部、指定工程师、函数过滤或条件过滤；再开启AI推荐并配置评分模型。历史手动派单规则默认关闭AI推荐，关闭后仍由派单员按原方式选择。[资源调度Agent帮助页原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:107>) [资源调度Agent帮助页原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:111>) [资源调度Agent帮助页原文，第 113 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:113>) [资源调度Agent帮助页原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:117>)

3. 评分模型围绕技能、SLA、距离、可用性和负载设置要求及相对重要性。保存前检查完整性。评分只用于排序，不替代既有权限、服务组、技能校验、动态匹配和工程师资格判断；原文未给默认权重或计算公式。[资源调度Agent帮助页原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:90>) [资源调度Agent帮助页原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:95>) [资源调度Agent帮助页原文，第 97 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:97>) [资源调度Agent帮助页原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:103>)

## 派单员复核与结果核验

打开待指派工单并进入指派工程师节点，查看系统加载的首选推荐、匹配度、距离、负载和更多候选。核对推荐理由和风险、SLA压力、现场距离、工程师负载及工单信息完整度；帮助页明确要求未核对前不要直接采纳。[资源调度Agent帮助页原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:127>) [资源调度Agent帮助页原文，第 131 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:131>) [资源调度Agent帮助页原文，第 144 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:144>) [资源调度Agent帮助页原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:146>) [资源调度Agent帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:150>)

认为首选合适时采纳；若其他推荐更合适，可采纳其他候选；也可从仍符合派单条件的工程师中另选。采纳失败时系统不修改原指派结果，派单员可继续使用手动方式。[资源调度Agent帮助页原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:156>) [资源调度Agent帮助页原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:159>) [资源调度Agent帮助页原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:160>) [资源调度Agent帮助页原文，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:165>) [资源调度Agent帮助页原文，第 166 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:166>)

到“派单/质检 AI 结果查询 > AI 派单建议”检查派单方式、推荐工程师、最终指派人、是否采纳和状态，再对照流程日志。验收时使用一张信息完整的测试工单，逐一确认Agent启用、自动规则出现Agent决策、手动规则开启推荐后节点展示理由和风险、采纳后回填工单，以及结果查询可找到记录。关闭手动推荐或让推荐失败时，仍可按原流程人工指派。[资源调度Agent帮助页原文，第 172 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:172>) [资源调度Agent帮助页原文，第 174 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:174>) [资源调度Agent帮助页原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:177>) [资源调度Agent帮助页原文，第 184 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:184>) [资源调度Agent帮助页原文，第 186 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:186>) [资源调度Agent帮助页原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:188>) [资源调度Agent帮助页原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:190>) [资源调度Agent帮助页原文，第 191 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:191>)

## 无推荐时的排查

- 规则中没有资源调度Agent选项：确认企业已开通能力，并在Agent管理中启用；自动派单还要将对象设为工程师、模式设为动态匹配。[资源调度Agent帮助页原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:199>) [资源调度Agent帮助页原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:201>) [资源调度Agent帮助页原文，第 203 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:203>) [资源调度Agent帮助页原文，第 204 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:204>)
- 指派节点没有AI推荐：确认命中的手动派单规则已开启AI推荐，且当前工程师仍符合条件；推荐失败时节点保留原工程师列表。[资源调度Agent帮助页原文，第 206 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:206>) [资源调度Agent帮助页原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:208>) [资源调度Agent帮助页原文，第 210 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:210>)
- 推荐内容与实际情况不符：先核对工单信息、工程师状态、理由和风险，不要先假设评分阈值或公式。[资源调度Agent帮助页原文，第 144 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:144>) [资源调度Agent帮助页原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:148>)

## 版本与证据边界

本方法依据页面标注日期为2026-10-13的帮助页。帮助页中的名称、人员、评分和启用状态仅是截图示例；该页没有说明评分默认值、计算公式、准确率或当前租户状态。产品机制的跨来源说明见[[纷享销客资源调度Agent的工程师推荐与派单兜底机制]]；规则路径分工见[[纷享销客自动派单与手动派单AI推荐的职责边界]]。[资源调度Agent帮助页原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/30ee-资源调度Agent/article.md:4>)

## 相关

- [[纷享销客资源调度Agent的工程师推荐与派单兜底机制]]：解释候选资格、评分、人工采纳和兜底原理。
- [[纷享销客自动派单与手动派单AI推荐的职责边界]]：查看自动规则与手动推荐的职责划分。
- [[纷享销客资源调度Agent]]：查看具名Agent信息与相关帮助页来源。
- [[纷享销客-资源调度Agent帮助页-20261013]]：回到原文摘录及八张界面截图。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 根据2026-10-13帮助页整理启用、两类规则、人工核对、派单结果和排障路径 | 首次创建 |
