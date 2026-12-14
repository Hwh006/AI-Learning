---
type: note
note_type: methodology
title: 纷享销客Agent新版本复制、调试与生效方法
tags: [纷享销客, Agent版本, 复制新建, Agent调试, 使用中版本, 发布]
sources: [wiki/sources/纷享销客-Agent-Studio常见问题-20260810.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-12
---
# 纷享销客Agent新版本复制、调试与生效方法

> 需要发布Agent新版本时，帮助页给出的顺序是复制当前版本、在新版本调试和修改，再将其切换为使用中版本；最后一步才对用户生效。[Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) [Agent Studio常见问题原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:14>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>)

## 适用场景

适用于要基于当前Agent版本制作新版本并在调试后切换给用户使用的情境。该帮助页说明了复制和生效的基本流程，没有描述审批、灰度、回滚或多版本并行策略。[Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>)

## 操作顺序

1. 在顶栏点击“复制新建”，基于当前版本创建一个新版本。新版本是后续修改的对象。[Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>)
2. 在新版本中进行调试和修改。FAQ把调试与修改放在新版本阶段，未指定调试用例或验收门槛。[Agent Studio常见问题原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:14>)
3. 调试完成后点击“使用此版本”。帮助页将这一动作描述为切换为使用中版本并对用户生效；因此应把它识别为版本切换和生效节点。[Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>)

如果需要先理解调试预览区的观察内容，可看[[纷享销客新版Agent Builder配置与调试机制]]；本方法不把某一种预览结果或通过标准补成帮助页规定。



## 新帮助页的版本选择和删除边界

2026-08-11标注的用户指南明确，顶栏可切换编辑版本，“使用中版本”代表用户端当前生效版本；非使用中版本可切换为使用中并对用户生效，也可复制当前版本用于调试。页面还把删除范围限定为非使用中的Agent版本。该帮助页没有说明回滚、版本审批或保留时长。[Agent Studio用户操作指南原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:21>) [Agent Studio用户操作指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:25>) [Agent Studio用户操作指南原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:26>) [Agent Studio用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:27>)

![Agent版本列表和使用中状态](../assets/fxiaoke-help/953e-image-02.png)

截图展示顶栏版本下拉框中Version 1的“已启用”标记及Version2至Version6选项，还可见编辑、复制新建和退出按钮。它用于定位版本选择和复制入口，截图状态仅为画面观察，不代表当前租户版本状态。[Agent Studio用户操作指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/953e-Agent-Studio-用户操作指南/article.md:29>)

## 失效边界

本方法只覆盖FAQ明确的三段操作：复制新建、在新版本调试和修改、切换使用并对用户生效。页面未说明审批、灰度发布、回滚方式、版本保留策略或调试完成的判定标准；这些事项需要在实际发布流程中另行确认。[Agent Studio常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:13>) [Agent Studio常见问题原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:14>) [Agent Studio常见问题原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:15>)

## 来源与证据

本方法依据[[纷享销客-Agent-Studio常见问题-20260810]]的“如何发布Agent的新版本”回答，限定为该帮助页提供的产品操作次序。[Agent Studio常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:4>)

## 相关
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：区分首次配置发布与基于现有版本复制调试后的发布。
- [[纷享销客-Agent-Studio用户操作指南-20260811]]：回查帮助页给出的使用中版本、版本切换和删除范围。

- [[纷享销客新版Agent Builder配置与调试机制]]：理解Agent设计器配置与调试能力。
- [[纷享销客Agent Studio]]：查看对应管理后台产品入口。
- [[纷享销客]]：回查产品级来源与能力入口。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-12 | 首次整理Agent新版本复制、调试和用户生效步骤 | 基于Agent Studio常见问题帮助页 |
