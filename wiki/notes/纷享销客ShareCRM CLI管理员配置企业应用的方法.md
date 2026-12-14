---
type: note
title: 纷享销客ShareCRM CLI管理员配置企业应用的方法
note_type: methodology
status: draft
author: human
created: 2026-11-14
version: 1
sources: [sources/纷享销客-CLI工具管理员配置指南-20261102.md]
tags: [纷享销客, ShareCRM CLI, 管理员, 企业自建应用, 配置]
---
# 纷享销客ShareCRM CLI管理员配置企业应用的方法

> 适用于按2026-11-02帮助页为ShareCRM CLI配置企业自建应用的管理员操作；需要应用列表权限。此流程记录帮助页步骤，不代表目标企业已经开通CLI或完成配置。

## 操作前确认

- 管理员账号需要有“应用列表”权限。
- 使用员工本机需要已安装Node.js与CLI工具；本note不覆盖安装过程，可参阅[[纷享销客ShareCRM CLI首次安装授权与Agent首跑方法]]。
- 确认企业选择新建应用还是在已有应用上追加配置。帮助页称后者无需重复创建。[CLI工具管理员配置原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:17>) [CLI工具管理员配置原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:18>) [CLI工具管理员配置原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:31>)

## 配置企业自建应用

1. 登录CRM后台并进入“应用列表”；创建企业自建应用，或选择已有应用追加CLI配置。
2. 输入应用名称。创建完成后重新进入应用编辑页面。
3. 在应用编辑页开启“开发者模式”，在授权模式中选择“Device Flow”。
4. 按业务需要设置IP允许清单。帮助页说留空或填写 `0.0.0.0-255.255.255.255` 可允许全部IP；该例说明配置效果，不是开放全部来源的建议。
5. 进入“API权限”配置区，按业务需要勾选权限项并保存。页面建议只开放业务真正需要的权限。[CLI工具管理员配置原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:23>) [CLI工具管理员配置原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:27>) [CLI工具管理员配置原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:33>) [CLI工具管理员配置原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:37>) [CLI工具管理员配置原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:41>) [CLI工具管理员配置原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:42>) [CLI工具管理员配置原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:43>) [CLI工具管理员配置原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:47>) [CLI工具管理员配置原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:51>) [CLI工具管理员配置原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:52>) [CLI工具管理员配置原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:56>) [CLI工具管理员配置原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:59>)

![Device Flow授权与IP范围配置示例](../assets/fxiaoke-help/CLI工具管理员配置指南-20261102/image-04.png)

图中授权模式、授权范围和IP地址为帮助页样例，不表示当前租户配置。

![API权限配置示例](../assets/fxiaoke-help/CLI工具管理员配置指南-20261102/image-05.png)

图中勾选状态是界面样例；真实配置以目标企业当前应用设置为准。

## 结果与边界

帮助页称授权模式和API权限变更对接入该应用的员工立即生效。保存本身是原文写出的操作终点，页面没有提供独立的配置验收步骤、API权限清单或具体权限到命令的映射；需要验证可用操作时，应在目标企业的实际应用授权和CLI环境中另行核对，不把截图当作验证结果。[CLI工具管理员配置原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:19>) [CLI工具管理员配置原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:58>)

## 相关

- [[纷享销客]]：返回品牌实体来源索引，并核对不同帮助页的日期限定记录。

- [[纷享销客ShareCRM CLI企业自建应用授权与数据边界机制]]：理解应用授权、访问来源与API权限边界。
- [[纷享销客ShareCRM CLI首次安装授权与Agent首跑方法]]：继续核对员工端安装、首次授权和CLI调用。
- [[纷享销客ShareCRM CLI]]：查看产品实体与其他CLI帮助页。
- [[纷享销客-CLI工具管理员配置指南-20261102]]：回查本方法依据的帮助页。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-14 | 首次整理CLI企业自建应用管理员配置步骤 | 根据2026-11-02帮助页形成可复用配置方法 |
