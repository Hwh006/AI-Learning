---
type: note
note_type: methodology
title: 纷享销客客户情报Agent在Skill设计中的CLI发现方法
tags: [纷享销客, 客户情报Agent, Skill设计, CLI发现, 情报查询]
sources: [sources/纷享销客-情报信息CLI清单与选用指南.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-11
---
# 纷享销客客户情报Agent在Skill设计中的CLI发现方法

> 设计Skill需要客户情报能力但还不知道具体CLI时，先描述业务场景和目标信息，再让客户情报Agent列出候选命令、可查数据与用途，最后回到操作目录核对完整CLI和可用范围。

## 适用场景与问题

Skill设计者知道要解决什么业务问题，例如合作前需要了解企业风险，却不知道后台有哪些命令可用。帮助页建议先向客户情报Agent说明Skill场景和希望获取的信息，再咨询适用CLI；无需预先知道命令名称。[情报信息 CLI 清单与选用指南原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:180>)

## 从业务问题发现候选CLI

提问时提供目标对象类型、业务情景和希望获得的信息，并要求Agent说明适用CLI、每条CLI能查询的数据及用途。这样先从需求确定数据范围，而不是仅凭CLI名称猜测能力。帮助页示例是为客户合作前背景核查Skill咨询外部风险信息，并要求说明风险CLI、风险数据类型和选择方法。这个问答是设计咨询示例，不是某个企业的实际风险查询或已执行结果。

![客户情报Agent的风险CLI咨询示例](../assets/fxiaoke-help/情报信息CLI清单与选用指南/image-02.png)
截图中用户提出合作前风险核查Skill咨询，Agent用`sharecrm intelligence risk conc`示例和ActionType表解释可查询类型；画面演示如何发现CLI，不显示某家企业的实际查询结果。[情报信息 CLI 清单与选用指南原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:190>) [[纷享销客客户情报Agent后台情报CLI目录与字段映射机制]]解释后台怎样核对操作目录、Method和CLI。

## 回到操作目录核对

拿到候选后，按Agent操作库中的名称、指令、类别、Method和CLI逐项核对。API Name是操作标识，Method是方法名，Skill中需记录完整CLI；不能把API Name直接当作Method，也不要由模糊名称自行拼接命令。[情报信息 CLI 清单与选用指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:42>) 同时确认需求属于中国大陆企业情报还是Global海外B2B目录；目录边界见[[纷享销客客户情报Agent中国大陆与Global情报CLI适用边界]]。需要同一company、risk或ip类别中多种数据时，再按[[纷享销客客户情报Agent单类型与多类型组合查询边界]]核实单类型与conc命令的差别。

操作目录中能看到哪些项目，取决于当前租户权限、已开通能力和产品版本；帮助页仅说明部分预设CLI已接入客户情报Agent。因而，Agent列出的候选和手册目录本身都不能单独证明当前租户已开通或已能执行该命令。[情报信息 CLI 清单与选用指南原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:44>) [[纷享销客客户情报Agent]]实体页记录该产品在已核读材料中的出现情况及日期范围。

## 目录缺少目标信息时

如果目标是Global企业的产业链或合作历史，本文帮助页说明Global命令清单没有独立接口，并建议使用Web Search补充官网、公告和合作案例证据。不要把网页搜索说成Global CLI，也不要把单篇帮助页未列出的能力推断成产品在所有场景下都不支持。[情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>)

## 失效边界

- 本方法用于发现并核对候选CLI，不代替后台权限配置、租户开通检查或实际调用验证。
- 风险背景核查等示例用于说明如何提问，不代表Agent已执行真实主体查询或已返回事实。
- 帮助页的CLI清单标注日期为2026-11-05；当前租户实际可见和可调用能力需按当前环境核实。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-11 | 根据CLI清单帮助页整理场景驱动的CLI发现与核对方法。 | 首次起草 |

## 依据

原文目录、完整CLI表和提问示例见[[纷享销客-情报信息CLI清单与选用指南]]。

## 相关方法

- [[纷享销客客户情报Agent后台情报CLI目录与字段映射机制]]：了解目录字段和命令核对入口。
- [[纷享销客客户情报Agent中国大陆与Global情报CLI适用边界]]：按主体范围选择目录。
- [[纷享销客客户情报Agent单类型与多类型组合查询边界]]：按查询类型数量选CLI。
- [[纷享销客客户情报Agent]]：查看具名产品的来源记录和能力范围。
- [[纷享销客-情报信息CLI清单与选用指南]]：回查原始目录及示例。
