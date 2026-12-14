---
type: note
note_type: methodology
title: 纷享销客ShareCRM CLI常用命令与Agent调用方法
tags: [纷享销客, ShareCRM CLI, sharecrm auth, 命令帮助, Agent Skill, CRM操作]
sources: [wiki/sources/纷享销客-CLI工具用户操作指南-20261027.md]
author: human
version: 1
status: draft
searchable: true
created: 2026-11-14
---
# 纷享销客ShareCRM CLI常用命令与Agent调用方法

> 按帮助页整理ShareCRM CLI开始前核对、命令查询、本地授权管理及Agent调用步骤；不代表当前租户具备相应配置或权限。

## 适用场景与问题

准备使用帮助页所述sharecrm CLI时，先确认企业应用/API权限、CLI、官方Skill和本地授权等前置，再从命令帮助查找操作入口；在Claude Code或openclaw中使用时，检查对应Agent环境已安装`sharecrm` Skill，然后用自然语言说明CRM任务。这里所指的工具对象见[[纷享销客ShareCRM CLI]]。该指南标注日期为2026-10-27，未说明CLI下载、安装命令，也未证明当前租户或本机状态。[CLI工具用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:4>) [CLI工具用户操作指南原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:16>) [CLI工具用户操作指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:18>)

## 开始前核对

页面把以下条件列为开始前准备：已执行`sharecrm auth login`；管理员已创建企业自建应用并配置API权限；本地已安装sharecrm CLI及官方Skill。这里复述的是帮助页要求，不代表这些配置已在当前企业完成。[CLI工具用户操作指南原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:16>) [CLI工具用户操作指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:17>) [CLI工具用户操作指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:18>)

## 查找命令与管理本地授权

1. 执行`sharecrm --help`查看所有可用命令；执行`sharecrm -h`查看一级命令；在具体命令后追加`--help`查看其说明。[CLI工具用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:22>) [CLI工具用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:23>) [CLI工具用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:27>) [CLI工具用户操作指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:28>)
2. 用`sharecrm auth status`查看帮助页所称的本地授权状态。首次使用前通过`sharecrm auth login`完成授权；若要清除本地授权状态，使用`sharecrm auth logout`。[CLI工具用户操作指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:36>) [CLI工具用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:37>) [CLI工具用户操作指南原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:38>)
3. 需要重新选择语言或环境时执行`sharecrm config init`。页面称本地版本达到1.1.10以上时会在执行命令时自动检查更新；选择稍后升级后，下次执行会再提示。这些阈值和行为仅按该帮助页记载，不用于判定当前客户端版本。[CLI工具用户操作指南原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:47>) [CLI工具用户操作指南原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:48>) [CLI工具用户操作指南原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:49>)

## 在Agent中使用CLI

在Claude Code或openclaw中先确认已安装`sharecrm` Skill，再以自然语言描述要完成的CRM任务。Claude Code示例要求确认Agent找到命令并提交参数；帮助页把“返回CRM数据”列为预期结果。照此核验帮助页示例步骤即可，但截图或预期说明不证明当前环境已执行、结果准确或每项操作都可用。该自然语言请求与Agent/Skill/CLI的职责链见[[纷享销客ShareAgent的意图驱动CRM对象操作机制]]。[CLI工具用户操作指南原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:55>) [CLI工具用户操作指南原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:56>) [CLI工具用户操作指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:60>) [CLI工具用户操作指南原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:64>) [CLI工具用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:68>) [CLI工具用户操作指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:74>) [CLI工具用户操作指南原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:78>) [CLI工具用户操作指南原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:82>)

### 查看企业开放操作范围

如果需要确认当前企业允许查看的CLI操作列表，帮助页给出的入口是CRM管理后台“Agent操作库”。指南称该菜单需企业开通AI平台后才可见；具体操作库条目的配置与CLI映射见[[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]。该链接解释后台配置机制，本方法不把查看列表等同于个人已获授权或操作一定可执行。[CLI工具用户操作指南原文，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:86>) [CLI工具用户操作指南原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:90>) [CLI工具用户操作指南原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:92>)

## 结果核对与边界

- `sharecrm --help`、`sharecrm -h`及子命令`--help`分别给出命令清单、一级命令及对应命令说明。[CLI工具用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:23>) [CLI工具用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:27>) [CLI工具用户操作指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:28>)
- `sharecrm auth status`用于查看该CLI报告的授权状态；执行`logout`会清除本地授权状态。帮助页没有描述令牌类型、数据权限范围或退出后的服务端状态。[CLI工具用户操作指南原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:37>) [CLI工具用户操作指南原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:38>)
- 如果Agent未找到操作或没有返回数据，本帮助页未提供故障诊断步骤、权限错误分类、重试策略或恢复方法；不要仅根据演示成功画面推断根因。

## 关联Wiki

- [[纷享销客]]：从品牌索引进入该CLI帮助来源及相关产品页。
- [[纷享销客ShareCRM CLI]]：核对本note所指产品对象及既有CLI用途说明。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：了解Agent、Skill与CLI如何分工。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：了解管理员侧操作库配置与命令映射。
- [[本地CLI与远程MCP的接入选择]]：当需要在本地CLI与远程MCP之间做方案选择时，查看比较判据。
- [[纷享销客-CLI工具用户操作指南-20261027]]：回到本方法的原始帮助页证据。

## 来源

- [[纷享销客-CLI工具用户操作指南-20261027]]：页面标注日期为2026-10-27，摘录和截图边界均按该帮助页限定。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-14 | 根据CLI用户操作指南整理前置核对、命令查询、授权管理和Agent调用 | 把单篇帮助页中的CLI常用操作整理为可复用方法 |
