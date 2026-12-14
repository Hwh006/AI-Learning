---
type: concept
title: 纷享销客外勤日历活动举证AI异常提醒机制
concept_type: 机制
sources: [wiki/sources/纷享销客-【26年03月】AI产品更新说明.md]
status: draft
tags: [纷享销客, 外勤日历, 活动举证, AI识别异常, 合格/异常, 重拍提示, 移动端体验]
---
# 纷享销客外勤日历活动举证AI异常提醒机制

> 活动举证启用AI识别后，业代可在APP外勤日历查看合格或异常结果；页面提示结果，不说明重拍后的复检闭环。

## 是什么

这是纷享销客TPM活动举证的一项移动端体验更新。业代提交启用AI识别的活动举证后，外勤日历直接展示AI识别合格或异常结果，无需先进入执行详情确认。公告将此项标为灰度、体验变更、适用APP；这些状态限于2026-03-07公告时点。[纷享销客3月AI产品更新原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:103>) [纷享销客3月AI产品更新原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:106>)

## 有什么用

公告描述的改进是减少业代为查看举证AI结果而反复打开执行详情的操作，让识别结果在外勤日历活动卡片中可见。结果提示的样例有助于业代知道异常原因，但文档没有量化效率变化。[纷享销客3月AI产品更新原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:110>) [纷享销客3月AI产品更新原文，第 115 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:115>)

## 怎么运作

### 显示前提

该更新用于活动举证动作已启用AI识别的情形。公告描述为举证提交后，系统在外勤日历页自动展示AI识别结果；原文称这一项是页面交互优化，不需额外的特殊配置。[纷享销客3月AI产品更新原文，第 114 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:114>) [纷享销客3月AI产品更新原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:125>)

### 日历与详情页的结果提示

截图左侧是外勤日历，活动举证图标带有异常角标；右侧活动举证详情显示“AI检测到：疑似倒箱，建议倒箱重拍”和“系统判定结果：不合格”，图片缩略图附有异常提示。该画面说明异常结果可见于活动日历/详情，不代表每种异常都采用同一文案或重拍一定能变为合格。[纷享销客3月AI产品更新原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:119>)

![外勤日历活动举证异常角标及详情提示](../assets/fxiaoke-help/e7e3-image-08.png)

日历中的活动举证图标带异常角标；活动详情显示疑似倒箱提示、不合格结果和多张异常照片缩略图。截图是一个界面示例，不代表所有AI检核规则。

## 怎么用

1. 先确认对应活动举证动作已启用AI识别。
2. 提交举证后，在外勤日历活动卡片查看识别结果状态；需要了解异常原因时可进入相应活动举证详情查看具体提示。
3. 对需要重拍的情况，按界面提示处理；本文未说明重新提交后的再次识别或复核流程，不能据此承诺闭环完成。

## 适用场景

- 业代完成外勤活动举证后，需要尽快得知AI识别合格或异常结果。
- 用户希望从外勤日历发现异常，而不是逐条进入执行详情检查时。

## 容易混的点

- 日历提醒是结果展示入口；AI识别算法、判定阈值和后台检核仍属于另一个问题，可参见[[纷享销客TPM活动举证AI画框检核机制]]。两项公告都涉及活动举证AI，但未说明它们是同一业务状态链。
- 截图的疑似倒箱和重拍提示是一个异常示例，不是全部异常原因或普遍处理规则。
- 公告状态“灰度”只说明页面标注日期时的产品更新状态，不代表当前租户已启用。[纷享销客3月AI产品更新原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:103>)

## 失效边界

- 使用前提是活动举证动作已启用AI识别；更新本身被说明为外勤日历页面的交互优化，不提供启用AI识别的操作步骤。[纷享销客3月AI产品更新原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:125>)
- 文档没有描述异常结果的阈值、分级、通知延迟、日历角标消除时机、重拍后重新识别、人工复核或最终通过状态。
- 页面标注发布日期2026-03-07，功能状态灰度、系统影响体验变更；需在目标租户核实当前可用性。[纷享销客3月AI产品更新原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:103>) [纷享销客3月AI产品更新原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:104>)

## 来源与证据

| 主题 | 依据与定位 | 置信度 |
|---|---|---|
| 查看问题及日历提醒目标 | [纷享销客3月AI产品更新原文，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:110>) | EXTRACTED |
| 提交后展示结果 | [纷享销客3月AI产品更新原文，第 114 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:114>) | EXTRACTED |
| AI识别前提与交互更新范围 | [纷享销客3月AI产品更新原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:125>) | EXTRACTED |
| 异常截图提示 | [纷享销客3月AI产品更新原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:119>) 图片8 | 图证 |

## 相关

[[纷享销客]] · [[纷享销客-【26年03月】AI产品更新说明]] · [[纷享销客TPM活动举证AI画框检核机制]]
