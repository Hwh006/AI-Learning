---
type: concept
title: 纷享销客合同送审前AI预审机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, 合同预审, 送审前检查, 条款命中, 整改建议]
---
# 纷享销客合同送审前AI预审机制
> 合同预审在正式送审前按企业审查规则检查合同，生成分级问题与条款依据，供业务人员自查和整改。

## 是什么

这是合同正式提交审核前的业务侧自检能力。系统根据企业规则分析合同文件，输出问题清单、风险级别和条款命中依据，并可由业务人员向预审助手咨询政策问答、底线判断和整改建议。

## 有什么用

把基础性问题和企业条款口径检查前移到送审之前，方便业务人员先处理问题，再决定是否提交。公告描述预审通过后可提交并衔接风险识别与专业审核，但未提供退回次数或签约周期的实测数据。

## 怎么运作

该能力要求先开通合同风险 Agent，再另行购买合同质检。开通后从销售合同详情的合同 Agents 组件发起预审，选择合同文件并查看报告；业务人员核对问题、询问预审助手、修改材料后再提交。管理后台合同审查流程中增加“预审”规则类型，可与专业审核流程分设。

## 怎么用

按前置条件配置后，从合同 Agents 组件进入对应流程；先确认所选能力和配置方式，再检查生成内容及其来源依据。具体操作入口及差异见下方证据行。

## 适用场景

适用于业务人员在正式送审前核对错字、金额大小写、必备条款、送审材料，以及企业折扣或付款口径等问题。需要专业判断的复杂条款仍应进入岗位化审核。

## 容易混的点

预审是送审前的自查；合同风险识别是依规则扫描合同；岗位化审核由专业人员逐项复核。三者可衔接，但预审报告或助手回答本身不构成法律审核结论。

## 失效边界

未开通合同风险 Agent 和合同质检时，预审不满足公告所列开通条件。公告未说明通过阈值、自动批准规则或可接受的完整文件格式清单；截图展示 docx 文件只是该次页面示例，不能据此概括支持范围。

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [【26年10月】AI产品更新说明原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:180>) | 预审后提交并衔接风险识别、专业审核的流程说明 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:190>) | 合同风险 Agent 和合同质检的开通条件 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:198>) | 合同审核分配设置入口及其用途 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:201>) | 合同审查流程新增预审规则类型 | EXTRACTED |
| [【26年10月】AI产品更新说明原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:209>) | 合同 Agents 组件中的预审入口 | EXTRACTED |

## 相关

- [[纷享销客合同审查规则驱动的AI风险识别机制]]
- [[纷享销客合同风险事项的岗位化人工审核机制]]
- [[纷享销客合同预审与多岗位风险审核协作方案]]
- [[纷享销客]]

## 图片与界面说明

![合同预审文件选择](../assets/fxiaoke-help/9ed0-image-22.png)
文件选择界面从合同附件中选取待检查文件，截图示例为 docx；此截图不能单独证明完整格式支持范围。 [【26年10月】AI产品更新说明原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:198>)

![合同预审报告](../assets/fxiaoke-help/9ed0-image-23.png)
结果页显示问题数量、风险级别及条款结果，为业务人员提供自查和整改依据。 [【26年10月】AI产品更新说明原文，第 203 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:203>)
