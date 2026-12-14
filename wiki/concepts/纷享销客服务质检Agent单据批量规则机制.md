---
type: concept
title: 纷享销客服务质检Agent单据批量规则机制
concept_type: 机制
sources: [sources/纷享销客-服务质检Agent-20261014.md]
status: draft
tags: [纷享销客, 服务通, 工单质检, 客服会话质检, 文本质检, 图片质检, 触发节点, 字段回写]
---
# 纷享销客服务质检Agent单据批量规则机制

> 按业务对象、范围、质检字段和业务节点配置规则，在设定时点检查文本或图片，并将结果与说明回写到业务对象字段。

## 是什么

这是服务质检Agent面向工单、客服会话及其他业务对象的规则路径。管理员在服务通“系统设置—全功能配置—现场服务—智能服务质检”单独维护规则，与现场工单检查组图片质检分开。[服务质检Agent原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:16>) [服务质检Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:112>)

## 有什么用

规则可限定哪些业务记录进入检查，选择文本或图片检查，按提交、审批或字段更新等节点触发，并把质检结果和说明放回设定字段。异常结果可以通过CRM、App或短信提醒；不设通知时仍可到单据详情或质检结果查询。[服务质检Agent原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:125>) [服务质检Agent原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:158>) [服务质检Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:168>) [服务质检Agent原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:180>) [服务质检Agent原文，第 184 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:184>)

## 怎么运作

1. 管理员创建规则，选工单、客服会话或其他业务对象并设置数据范围，确认不会包含无关单据。[服务质检Agent原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:123>) [服务质检Agent原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:127>)
2. 按要检查的内容选择文本或图片。填单规范、响应时效等走文本质检；单据照片规范走图片质检；同一对象两类都检查时分别建规则。[服务质检Agent原文，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:135>) [服务质检Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:138>)
3. 指定检查字段、质检要求和合格标准；图片质检按需配置对比图库，核对字段和标准与适用范围相匹配。[服务质检Agent原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:146>) [服务质检Agent原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:148>) [服务质检Agent原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:150>)
4. 选择提交、审批或字段更新等触发节点。截图还显示字段更新规则可配置变更前后条件；此项属于界面观察。系统只在设定节点执行。[服务质检Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:157>) [服务质检Agent原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:162>) [服务质检Agent原文，第 164 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:164>)
5. 分别设置质检结果和说明的回写字段，保存并启用规则，用测试单据验证；需要跟进时再配置通知方式和接收对象。[服务质检Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:168>) [服务质检Agent原文，第 171 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:171>) [服务质检Agent原文，第 179 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:179>)
6. 服务管理人员在业务单据详情或质检结果查询中查看回写内容，筛选不合格/异常记录并复核。没有启用规则的对象不会生成质检记录。[服务质检Agent原文，第 222 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:222>) [服务质检Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:229>)

## 怎么用

配置前先确认目标业务对象、适用范围、检查字段、标准、触发时点与结果字段。每个目标对象应通过测试单据验证是否在预期节点触发以及结果/说明是否回写；未回写时按帮助页建议检查规则启用、对象范围、触发时机和回写字段。通知是可选项，不应误认为质检记录生成的必要条件。[服务质检Agent原文，第 245 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:245>) [服务质检Agent原文，第 257 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:257>) [服务质检Agent原文，第 184 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:184>)

## 适用场景

适用于针对一类业务单据或客服会话批量检查内容规范，并需要在特定业务节点自动检查、回写结果或提醒负责人的场景。现场工单检查组图片项的即时提示属于另一条路径，见 [[纷享销客服务质检Agent现场图片质检机制]]。[服务质检Agent原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:31>) [服务质检Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:64>)

## 容易混的点

批量路径中的图片质检与现场图片质检都可能使用图片和参考图库，但前者由对象规则在业务节点处理单据字段并可回写结果，后者由检查组提交触发并在图片旁给工程师提示。两类文本和图片检查也不是同一条规则；同对象双检需分别配置。[服务质检Agent原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:109>) [服务质检Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:138>)

## 失效边界

对象范围配错会检查无关单据；字段、标准与对象范围不匹配会导致结果不适用；触发节点、结果/说明字段未正确配置会使任务不执行或结果无法回写。未启用规则的对象不生成质检记录，旧流程继续。页面没有提供误报率、准确率、规则优先级、通知重试、字段权限或接口契约，不能推断这些产品行为。[服务质检Agent原文，第 129 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:129>) [服务质检Agent原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:150>) [服务质检Agent原文，第 229 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:229>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-服务质检Agent-20261014]]：[服务质检Agent原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:112>)、[服务质检Agent原文，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:123>)、[服务质检Agent原文，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:135>)、[服务质检Agent原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:157>)、[服务质检Agent原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:168>) | 规则入口、对象/范围、检查类型、触发与写回流程。 | EXTRACTED |
| [[纷享销客-服务质检Agent-20261014]]：[服务质检Agent原文，第 164 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:164>)、[服务质检Agent原文，第 173 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:173>)、[服务质检Agent原文，第 186 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:186>) | 触发配置、回写字段和异常通知控件截图。 | OBSERVED |

## 相关

- [[纷享销客-服务质检Agent-20261014]]：回查规则配置步骤和界面。
- [[纷享销客服务质检Agent现场图片质检机制]]：查看现场检查组的独立图片路径。
- [[纷享销客服务质检Agent现场图片质检与单据批量质检]]：明确规则路径的适用对象与界限。
- [[纷享销客服务质检配置与结果核验方法]]：按对象与业务节点验收配置。
- [[纷享销客服务质检Agent]]：查看具名组件身份。
- [[纷享销客服务通]]：查看帮助页中系统设置所处的模块。
