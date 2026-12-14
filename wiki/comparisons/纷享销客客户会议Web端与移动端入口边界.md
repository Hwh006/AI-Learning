---
type: comparison
comparison_type: partition
title: 纷享销客客户会议Web端与移动端入口边界
sources: [sources/纷享销客-客户会议Agent帮助页.md]
status: draft
tags: [纷享销客, 客户会议, Web端, 移动端, 速记, 外勤录音, 销售记录]
---
# 纷享销客客户会议Web端与移动端入口边界

> Web端承接速记、销售记录文件上传及在线会议入口；移动端承接外勤录音；ShareAgent和业务详情页两端均可发起会议，但能力组合不同。

## 对比表

| 对比维度 | Web端 | 移动端 | 判据 |
|---|---|---|---|
| 速记入口 | 录音、在线会议、上传会议文件 | 不支持 | 若要从速记录音、开在线会议或上传会议文件，使用Web端。[客户会议Agent帮助页，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:136>) |
| ShareAgent入口 | 录音、在线会议 | 录音 | 如果要发起在线会议，则使用Web端；若只需现场录音，两端均可。[客户会议Agent帮助页，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:137>) |
| 外勤入口 | 不支持 | 录音 | 外勤窗口里的录音动作只出现在移动端，且需管理员配置实时录音动作。[客户会议Agent帮助页，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:138>) [客户会议Agent帮助页，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:199>) |
| 客户/线索/联系人/商机详情页 | 录音、在线会议 | 录音 | 若从业务对象详情进入并需要在线会议，则使用Web端；移动端详情页仅列录音。[客户会议Agent帮助页，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:139>) |
| 销售记录 | 在互动语料字段上传会议文件 | 不支持 | 已有会议文件需附到销售记录时使用Web端销售记录的互动语料字段。[客户会议Agent帮助页，第 140 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:140>) |

## Web端的适用边界

Web端提供速记录音与在线会议、速记上传会议文件、销售记录互动语料上传；ShareAgent和业务对象详情页也可发起在线会议。[客户会议Agent帮助页，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:136>) [客户会议Agent帮助页，第 140 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:140>)

## 移动端的适用边界

移动端可从ShareAgent、业务详情页发起录音，亦可通过已配置的外勤动作发起录音；帮助页表格未列移动端速记或销售记录文件上传能力。[客户会议Agent帮助页，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:137>) [客户会议Agent帮助页，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:139>) [客户会议Agent帮助页，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:192>)

## 边界规则

- 如果从移动外勤发起录音，则先确认管理员已完成外勤动作配置；缺少配置时入口不显示。[客户会议Agent帮助页，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:198>) [客户会议Agent帮助页，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:199>)
- 需要上传已有会议文件时，选择Web端速记或销售记录入口；移动端矩阵列为不支持。
- 需要在线会议时，使用Web端速记、ShareAgent或业务详情页；移动端矩阵只列录音。
- 该矩阵描述帮助页标注时点，不证明当前租户的权限或菜单已经配置。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 速记入口 | [客户会议Agent帮助页，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:136>) | EXTRACTED |
| ShareAgent入口 | [客户会议Agent帮助页，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:137>) | EXTRACTED |
| 外勤入口 | [客户会议Agent帮助页，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:138>) [客户会议Agent帮助页，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:199>) | EXTRACTED |
| 客户/线索/联系人/商机详情页 | [客户会议Agent帮助页，第 139 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:139>) | EXTRACTED |
| 销售记录 | [客户会议Agent帮助页，第 140 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:140>) [客户会议Agent帮助页，第 164 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:164>) | EXTRACTED |

## 相关

- [[纷享销客客户互动Agent]]：查看会议录音所属Agent的其他能力与来源。
- [[纷享销客客户会议策略生成机制]]：比较不同入口后，查看会前如何生成会议策略。
- [[纷享销客-客户会议Agent帮助页]]：回查完整入口矩阵和截图。
