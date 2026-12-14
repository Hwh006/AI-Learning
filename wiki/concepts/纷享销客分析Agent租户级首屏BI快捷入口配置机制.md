---
type: concept
title: 纷享销客分析Agent租户级首屏BI快捷入口配置机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【26年04月】AI产品更新说明.md]
tags: [纷享销客, 分析Agent, BI报表, 租户级配置, 首屏快捷入口, 版本启用]
---
# 纷享销客分析Agent租户级首屏BI快捷入口配置机制
> 管理员复制分析Agent版本后，可将一个BI统计图配置为首屏快捷入口并启用该版本。

## 是什么

分析Agent租户级首屏快捷配置允许企业把常用BI统计图作为用户进入助手时可直接点击的快捷项。配置对象是快捷功能中的BI报表模块；公告没有说明推荐逻辑如何生成或排序。[AI产品更新说明原文，第 408 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:408>) [AI产品更新说明原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:424>)

## 有什么用

企业可将高频分析入口与其业务关注点匹配，减少用户进入分析Agent后重复输入问题。公告所称80%启动效率提升没有基线和评估口径，只保留为产品主张。[AI产品更新说明原文，第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:404>) [AI产品更新说明原文，第 408 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:408>)

## 怎么运作

1. 管理员进入Agent Studio中的智能数据分析助手编辑页。[AI产品更新说明原文，第 416 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:416>)
2. 复制新建一个版本并编辑该版本。[AI产品更新说明原文，第 420 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:420>)
3. 在快捷功能中选择“业务操作—BI报表”，从预设或自定义统计图中选择一个模块；当前说明为单选。[AI产品更新说明原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:424>)
4. 图标、入口名称与简介自动带出所选图表信息，仍可编辑。[AI产品更新说明原文，第 428 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:428>)
5. 保存设置后，另行点击“使用此版本”完成版本切换。[AI产品更新说明原文，第 432 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:432>)

## 怎么用

先复制版本，再添加BI报表快捷模块并核对入口名称/简介，保存后确认切换到新版本。截图中显示了选择统计图、编辑入口并启用版本的步骤。[AI产品更新说明原文，第 420 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:420>) [AI产品更新说明原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:424>) [AI产品更新说明原文，第 428 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:428>) [AI产品更新说明原文，第 432 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:432>)

## 适用场景

适用于需要为租户用户提供一键进入特定BI统计图的场景；按业务高频入口选图，避免将不同企业的分析习惯视为统一默认值。[AI产品更新说明原文，第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:404>) [AI产品更新说明原文，第 408 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:408>)

## 容易混的点

本页讲管理员配置首屏快捷BI报表，不是自然语言问数的图表检索/生成，也不是统计图打开后的AI洞察生成入口。两者可同时存在，但机制不同。[AI产品更新说明原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:424>)

## 失效边界

本公告虽称“首屏推荐问题”，配置步骤实际落在BI报表模块，只证明图表快捷入口配置。没有说明自由文本问题如何添加、推荐排序、版本回滚或租户权限继承。80%提升属未测量公告主张。[AI产品更新说明原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:424>) [AI产品更新说明原文，第 432 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:432>) [AI产品更新说明原文，第 408 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:408>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:404>)；该行所在主题说明见本source。 | 结构化原文 |
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 408 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:408>)；该行所在主题说明见本source。 | 结构化原文 |
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 416 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:416>)；该行所在主题说明见本source。 | 结构化原文 |
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 420 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:420>)；该行所在主题说明见本source。 | 结构化原文 |
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 424 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:424>)；该行所在主题说明见本source。 | 结构化原文 |
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 428 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:428>)；该行所在主题说明见本source。 | 结构化原文 |
| [[纷享销客-【26年04月】AI产品更新说明]]：本次公告中的机制与适用边界。 | [AI产品更新说明原文，第 432 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/870b-【26年04月】AI产品更新说明/article.md:432>)；该行所在主题说明见本source。 | 结构化原文 |

## 图片与界面说明

![手机端分析Agent快捷入口](../assets/fxiaoke-help/870b-image-39.png)
首屏显示多个BI快捷卡片及对话输入框，展示用户进入后可直接选择的业务入口。

![BI报表入口配置表单](../assets/fxiaoke-help/870b-image-42.png)
表单选择业务操作与BI报表，并设置目标统计图、入口名称和简介。

![统计图模块单选弹窗](../assets/fxiaoke-help/870b-image-43.png)
弹窗列出预设和自定义统计图并标出单选项。

![保存并使用配置版本](../assets/fxiaoke-help/870b-image-44.png)
页面显示已选统计图和编辑后的入口名称/简介，以及保存与使用此版本按钮。

![配置完成后的手机端入口](../assets/fxiaoke-help/870b-image-45.png)
手机首屏显示配置后的TOP10销售报表快捷项与其它业务入口。

## 相关

- [[纷享销客分析Agent]]
- [[纷享销客分析Agent的AI洞察结果与入口机制]]
- [[纷享销客-【26年04月】AI产品更新说明]]
