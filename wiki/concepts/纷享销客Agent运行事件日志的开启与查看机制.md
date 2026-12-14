---
type: concept
concept_type: 机制
title: 纷享销客Agent运行事件日志的开启与查看机制
sources: [wiki/sources/纷享销客-Agent-Studio常见问题-20260810.md, sources/纷享销客-Agent-Studio管理员配置指南-20260811.md]
status: draft
tags: [纷享销客, Agent Studio, Agent事件日志, Query运行记录, 工具调用详情]
---
# 纷享销客Agent运行事件日志的开启与查看机制

> 需要回看Agent历史运行时，先在Agent基本信息中开启事件日志，再从设计器左侧菜单查看历次Query运行记录和工具调用详情。[Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 是什么

本机制描述纷享销客Agent事件日志的启用条件、查看入口与帮助页列出的记录内容。日志记录的是该Agent历次Query的运行记录和工具调用详情；原文没有说明更细的字段定义或底层采集实现。[Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 有什么用

当需要回看Agent曾经处理的Query及工具调用情况时，可从事件日志入口检查已有记录。它与右侧调试预览不同：FAQ将调试预览描述为测试当前草稿时查看回复、Loop过程和工具链调用；事件日志则查看已记录的历次运行。[Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 怎么运作

在Agent基本信息中开启事件日志后，系统才会记录；需要查看时，在Agent设计器左侧菜单点击“事件日志”，打开该Agent历次Query的运行记录和工具调用详情。[Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 怎么用

需要排查某次Agent执行时，先确认事件日志此前已在Agent基本信息中启用，再进入设计器左侧的事件日志菜单，按需查看Query记录和工具调用详情。帮助页只说明入口和记录内容，没有列出搜索条件或日志字段。[Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 适用场景

适用于Agent已运行后回查历史Query和工具调用；若要对当前草稿输入测试问题并观察即时回复，可使用[[纷享销客新版Agent Builder配置与调试机制]]所述调试预览。[Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 容易混的点

事件日志不是调试预览区的即时回显。调试问题会显示当前草稿Agent的回复、Loop过程和工具链调用；事件日志回答的是是否已经记录过的历史Query与工具调用详情。[Agent Studio常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:9>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

## 失效边界

FAQ明确了一个记录前提：必须先开启事件日志；未开启时该帮助页说不会记录。页面标注日期为2026-08-10，但没有说明日志保存期限、历史记录完整性、查看权限、字段结构或当前租户是否已启用，因此不能据此判断某次旧运行一定存在日志。[Agent Studio常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:4>) [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>)

### 管理员指南补充的事件字段（2026-08-11）

同日管理员指南把每次用户Query作为一个事件，列出用户输入、模型思考、工具调用输入输出、最终回答、会话开始时间、耗时和Token消耗，并再次说明必须在Agent基本信息中开启事件日志才会记录。此处只补该帮助页的字段范围，不将截图示例值当上限或常见值。[Agent Studio管理员配置指南原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:282>) [Agent Studio管理员配置指南原文，第 284 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:284>) [Agent Studio管理员配置指南原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:285>) [Agent Studio管理员配置指南原文，第 286 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:286>) [Agent Studio管理员配置指南原文，第 287 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:287>) [Agent Studio管理员配置指南原文，第 288 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:288>) [Agent Studio管理员配置指南原文，第 289 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:289>) [Agent Studio管理员配置指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:291>)

![事件日志列表和Query详情](../assets/fxiaoke-help/af31/image-21.png)

列表可见Session/Trace、起止时间、耗时和Token字段，右侧详情包含输入、工具结果与回答，帮助定位运行记录的查看区域；画面数值仅是示例。[Agent Studio管理员配置指南原文，第 293 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:293>)


## 来源与证据

本机制依据[[纷享销客-Agent-Studio常见问题-20260810]]中的运行日志问答，页面标注日期为2026-08-10，不表示当前租户已经启用事件日志。[Agent Studio常见问题原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:4>)

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [Agent Studio常见问题原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/6ae6-Agent-Studio-常见问题/article.md:23>) | 基本信息中先开启事件日志，设计器左侧菜单查看历次Query记录与工具调用详情 | EXTRACTED |
| [[纷享销客-Agent-Studio管理员配置指南-20260811]]；[Agent Studio管理员配置指南原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:282>)、[Agent Studio管理员配置指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:291>) | 管理员指南补充事件内容清单和开启前提；截图显示列表及详情字段。 | EXTRACTED；限页面标注日期为2026-08-11的帮助页。 |

## 管理员指南来源证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-Agent-Studio管理员配置指南-20260811]]；[Agent Studio管理员配置指南原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:282>)、[Agent Studio管理员配置指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:291>) | 管理员指南列出Query事件内容并要求先启用事件日志；截图显示列表与单次运行详情。 | EXTRACTED；限页面标注日期为2026-08-11的帮助页。 |

## 相关

- [[纷享销客新版Agent Builder配置与调试机制]]：区分当前草稿调试预览与历史事件日志。
- [[纷享销客Agent Studio]]：查看Agent管理后台的来源和能力记录。
- [[纷享销客]]：回查产品级来源与主题入口。
- [[纷享销客-Agent-Studio常见问题-20260810]]：查看本机制依据的完整FAQ原文摘要与摘录。
