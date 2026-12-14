---
type: note
note_type: methodology
title: 纷享销客ShareCRM CLI首次安装授权与Agent首跑方法
tags: [纷享销客, ShareCRM CLI, Node.js, 浏览器授权, Agent Skill]
sources: [wiki/sources/纷享销客-CLI工具快速上手-20261102.md, wiki/sources/纷享销客-CLI工具常见问题-20261102.md]
author: human
version: 2
status: draft
searchable: true
created: 2026-11-14
updated: 2026-11-14
---
# 纷享销客ShareCRM CLI首次安装授权与Agent首跑方法

> 按帮助页列出的前置条件安装ShareCRM CLI、初始化环境、完成浏览器授权并安装Skill，再运行一次自然语言CRM查询核验链路；这不证明当前设备或租户已满足条件。

## 适用场景与问题

适用于首次按帮助页尝试本机CLI调用的人员。页面标注日期为2026-11-02。它要求员工账号、管理员预先创建企业自建应用并设置授权模式和API权限、Node.js 18.17或以上，以及企业开通“MCP+CLI调用10万次”资源包；这些是文档前置，不代表当前企业已经具备。CLI对象说明见[[纷享销客ShareCRM CLI]]，常用命令和已授权后的调用入口见[[纷享销客ShareCRM CLI常用命令与Agent调用方法]]。[CLI工具快速上手原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:4>) [CLI工具快速上手原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:17>) [CLI工具快速上手原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:18>) [CLI工具快速上手原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:19>)

## 安装并初始化

1. 在终端执行`node -v`检查Node版本。未显示版本时按帮助页下载LTS版；macOS也列出`brew install node`。安装后复查版本不低于18.17。[CLI工具快速上手原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:25>) [CLI工具快速上手原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:27>) [CLI工具快速上手原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:29>)
2. 安装CLI：`npm install -g @share-crm/sharecrm-cli`，再用`sharecrm -V`确认安装。帮助页特别提醒不要以`sudo`运行安装或授权命令，理由是root运行可能导致密钥不能写入个人钥匙串。[CLI工具快速上手原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:36>) [CLI工具快速上手原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:39>) [CLI工具快速上手原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:41>)
3. 运行`sharecrm config init`，按交互选择语言和环境。页面称本地CLI版本达到1.1.10时，执行命令会检查更新并询问是否升级；版本号和提示仅是该帮助页口径。[CLI工具快速上手原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:45>) [CLI工具快速上手原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:50>) [CLI工具快速上手原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:54>)

## 完成浏览器授权

帮助页建议先在浏览器登录CRM，再运行`sharecrm auth login`。在打开的页面选择要授权的应用，确认授权范围并授权，最后返回终端检查登录授权信息。实际可选应用、授权范围和当前登录状态需在目标环境核验。[CLI工具快速上手原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:60>) [CLI工具快速上手原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:61>) [CLI工具快速上手原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:65>) [CLI工具快速上手原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:69>) [CLI工具快速上手原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:73>)

## 安装Skill并验证首次调用

帮助页推荐通过`npx skills add fsxiaoke/sharecrm-cli-skills --skill sharecrm -g -y`安装ShareCRM Skill；可用`--agent`指定Claude Code、Codex或Cursor，也列出脚本安装途径。安装后在Agent客户端用`/skills`确认列表中出现`sharecrm`，再提交自然语言CRM查询。核对Agent是否调用命令并返回CRM数据；这是帮助页给出的预期验证，不代表准确率、稳定性或真实环境已验证。[CLI工具快速上手原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:82>) [CLI工具快速上手原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:85>) [CLI工具快速上手原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:90>) [CLI工具快速上手原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:96>) [CLI工具快速上手原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:98>)

## 安装与授权故障排查

- 安装ShareCRM Skill多次失败时，页面将常见原因指向GitHub网络不稳定；可联系产品经理获取本地安装包后离线安装。[CLI工具常见问题原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:11>)
- `sharecrm auth login`授权页没有可选应用时，请应用管理员核查企业自建应用是否已创建，以及当前账号是否在应用使用范围内。[CLI工具常见问题原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:18>)
- 操作对象时返回`DISABLED_0BJECT`且`write_db`为`false`，该帮助页解释为对象尚未支持CLI操作；将需求反馈给纷享客服。它没有列出完整支持对象清单。[CLI工具常见问题原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:27>)
- `auth login`因钥匙串报错时，帮助页优先建议不使用`sudo`，直接运行`sharecrm auth login`；检查当前用户的`login`钥匙串未锁定且具有读写权限。若授权进程卡住，可按`Ctrl + C`终止后不加`sudo`重试。原文也提到必须使用`sudo`时可提前解锁root钥匙串或改用环境变量保存凭证。[CLI工具常见问题原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:36>) [CLI工具常见问题原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:41>) [CLI工具常见问题原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:42>) [CLI工具常见问题原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:43>) [CLI工具常见问题原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:44>)
- 登录授权提示企业未开通CRM CLI时，帮助页建议管理员联系纷享客服开通；不能由此判断目标企业当前是否已开通。[CLI工具常见问题原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:48>)

## 失效边界

本帮助页没有展开API权限设置步骤、授权范围的业务含义、CLI错误排查或失败恢复方法。未看到本机登录成功、Skill已安装或查询结果时，不应将示例图或预期结果当作环境验收结论。管理员应用配置见帮助页后续的CLI管理员配置指南；Agent调用操作及开放命令查看见[[纷享销客ShareCRM CLI常用命令与Agent调用方法]]。

## 来源与相关知识

- [[纷享销客]]：从品牌索引回查该帮助页的日期限定产品范围。
- [[纷享销客-CLI工具快速上手-20261102]]：原文来源及步骤证据。
- [[纷享销客-CLI工具常见问题-20261102]]：回查安装、授权和钥匙串故障的页面说明；建议限于该帮助页。
- [[纷享销客ShareCRM CLI]]：核对工具对象边界。
- [[纷享销客ShareCRM CLI常用命令与Agent调用方法]]：查看CLI命令帮助和已授权后的使用方式。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：了解管理员侧操作定义与CLI映射；这是相邻的配置机制，不是本篇安装步骤。

## 版本历史
| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-14 | 依据快速上手帮助页整理首次安装、环境初始化、浏览器授权、Skill安装和首次查询验证 | 将分散的前置与操作步骤组织为可复用的首次使用方法 |
| v2 | 2026-11-14 | 增加2026-11-02帮助页列出的Skill安装失败、授权应用不可选、对象未支持和钥匙串故障排查 | 首次使用流程后补入页面明确的故障条件与恢复动作 |
