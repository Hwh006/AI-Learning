---
type: concept
title: 纷享销客TPM活动举证AI画框检核机制
concept_type: 机制
sources: [wiki/sources/纷享销客-【26年03月】AI产品更新说明.md]
status: draft
tags: [纷享销客, TPM营销活动, 活动举证, AI图片识别, 陈列检核, 识别画框, 人工检核]
---
# 纷享销客TPM活动举证AI画框检核机制

> TPM活动检核页面可查看AI识别后标注商品陈列位置的举证图片；识别画框是检核输入，不能单凭它推断活动已自动通过。

## 是什么

这是纷享销客2026-03-07更新中描述的TPM活动举证图片AI识别能力。系统识别商品陈列位置并在图片中标框，检核人员可在活动检核页面查看上报图片及AI识别结果。公告将该项标为灰度、web端、对现有系统无影响。[纷享销客3月AI产品更新原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:68>) [纷享销客3月AI产品更新原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:70>) [纷享销客3月AI产品更新原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:73>)

## 有什么用

业代拜访门店时，人工逐张检查上报图片可能难以核实真实性；公告称AI画框能标出商品陈列位置，使后台检核人员查看识别效果。公告提到节省检核时间、提升准确率，但没有给出量化证据，不能当作已验证效果。[纷享销客3月AI产品更新原文，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:77>) [纷享销客3月AI产品更新原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:81>)

## 怎么运作

### 识别结果呈现

上报图片进入活动检核后，AI识别商品陈列位置并标注画框。界面示例可见货架、堆箱等商品陈列图片上的彩色框，右侧检核明细列出货架层数、散红袋数、小包装组数、堆箱数、地堆个数等项目，并显示当前数量、数量标准、AI识别数量及检核数量输入框。[纷享销客3月AI产品更新原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:81>) [纷享销客3月AI产品更新原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:85>)

![活动举证照片中的AI识别画框及检核项目](../assets/fxiaoke-help/e7e3-image-05.jpg)

左侧多张上报照片中出现商品位置框选；右侧列出检核项目、标准值、AI识别数量及检核数量输入框。画面可见合格/不合格操作入口，不能据此断定AI识别结果已自动决定最终审核状态。

### 活动检核入口

原文操作说明先在活动检核列表选择活动，再进入检核页检查参与活动门店上报的举证图片。截图中活动列表带筛选项并将“检核”操作框出；后续详情中可查看图片和右侧检核明细。[纷享销客3月AI产品更新原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:91>) [纷享销客3月AI产品更新原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:95>)

![活动检核列表中的检核入口](../assets/fxiaoke-help/e7e3-image-06.png)

列表页可按活动类型、经销商和日期筛选；一个活动行显示“检核”操作。筛选值为界面样例，不代表正式活动数据。

## 怎么用

1. 进入活动检核列表并选择需要检查的活动。
2. 打开检核页，查看参与活动门店上报的图片及画框标注。
3. 对照当前页面显示的检核项目、识别数量和人工检核控件核对结果；此步骤基于截图中控件作操作核验，不代表原文声明人工复核是所有租户的强制流程。
4. 将识别结果视为辅助检查信息；公告的“取代人工核对”价值描述与图片内人工检核表单并存，按目标租户实际功能核验自动判定边界。

## 适用场景

- 后台检核人员查看参与TPM活动门店提交的陈列照片和AI标注结果。
- 需要核对系统展示的是AI定位框还是人工检核结论时。

## 容易混的点

- AI识别画框是商品位置标注；图片中的“检核数量”输入与合格/不合格按钮是检核界面控件，不证明AI直接提交了最终结论。
- 公告正文称“取代人工核对”，截图却展示后台人工检核并保留人工输入和结果操作；两类证据并列，不能解释为已经无人审核或把截图标成特定租户配置。
- 本页是后台web活动检核视角；业代端在外勤日历查看异常结果的更新是另一问题，见[[纷享销客外勤日历活动举证AI异常提醒机制]]。两项更新都涉及举证AI结果，但原文没有说明它们构成同一状态流转。

## 失效边界

- 本项在页面标注日期2026-03-07的公告中标为灰度、web端、对现有系统无影响；不能推断当前租户是否启用。[纷享销客3月AI产品更新原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:70>) [纷享销客3月AI产品更新原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:73>)
- 原文未给出识别准确率、陈列合格阈值、样本覆盖、错误处理、人工复核是否强制或审核结果自动化范围。
- “检核耗时缩短”和“准确率提升”是未提供量化数据的公告效果表述。[纷享销客3月AI产品更新原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:81>)
- 图中门店、图片、当前数量、标准数量和AI识别数量是界面样例，不作实际门店检核结论。

## 来源与证据

| 主题 | 依据与定位 | 置信度 |
|---|---|---|
| 图片识别场景 | [纷享销客3月AI产品更新原文，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:77>) | EXTRACTED |
| 识别输出及效果主张 | [纷享销客3月AI产品更新原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:81>) | EXTRACTED，效果无量化口径 |
| 后台查看画框 | [纷享销客3月AI产品更新原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:85>) 图片5/7 | EXTRACTED/图证 |
| 检核入口和查看动作 | [纷享销客3月AI产品更新原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:91>) [纷享销客3月AI产品更新原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/e7e3-【26年03月】AI产品更新说明/article.md:95>) 图片6 | EXTRACTED/图证 |

## 相关

[[纷享销客]] · [[纷享销客-【26年03月】AI产品更新说明]] · [[纷享销客外勤日历活动举证AI异常提醒机制]]
