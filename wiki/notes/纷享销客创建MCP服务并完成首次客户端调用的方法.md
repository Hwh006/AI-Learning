---
type: note
note_type: methodology
title: 纷享销客创建MCP服务并完成首次客户端调用的方法
tags: [纷享销客, MCP服务, 服务授权, 客户端连接, 首次调用]
sources: [sources/纷享销客-MCP服务快速上手-20261010.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-14
---
# 纷享销客创建MCP服务并完成首次客户端调用的方法

> 适用于管理员需要从服务创建走到员工首次查询的场景；按2026-10-10帮助页逐项确认角色、许可、客户端和CRM登录条件，并以实际工具列表及查询结果核验。帮助页中的15天试用、约30个工具和客户示例不代表当前租户事实。

## 适用前提

- 配置服务由CRM管理员执行，客户端连接由普通员工账号执行。
- 帮助页列出企业已订购MCP调用次数包或开通15天试用、客户端支持MCP协议、员工本机浏览器已登录CRM作为前置。试用时长仅是2026-10-10页面口径。[MCP服务快速上手原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:19>) [MCP服务快速上手原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:20>) [MCP服务快速上手原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:21>)

## 管理员创建服务

1. 以CRM管理员身份进入管理后台的MCP服务，选择新建。
2. 填写服务名称和说明，再勾选业务需要的授权工具；工具选择按实际业务需求，不从帮助页推导默认勾选项。
3. 在授权方式区域勾选PKCE与User Token，保存后复制系统生成的服务URL。[MCP服务快速上手原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:27>) [MCP服务快速上手原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:28>) [MCP服务快速上手原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:29>) [MCP服务快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:30>) [MCP服务快速上手原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:31>) [MCP服务快速上手原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:32>)

## 员工配置客户端并授权

1. 在支持MCP的客户端里打开MCP服务配置页，新增MCP Server并粘贴管理员复制的服务URL。
2. 点击连接；在跳出的浏览器授权页选中目标MCP服务并确认授权。
3. 若尚未能打开授权页或连接，先确认客户端支持MCP以及员工本机浏览器已登录CRM；更具体错误分支见 [[纷享销客MCP服务连接、权限与返回异常排查方法]]。[MCP服务快速上手原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:36>) [MCP服务快速上手原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:37>) [MCP服务快速上手原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:38>) [MCP服务快速上手原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:39>) [MCP服务快速上手原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:40>)

## 首次调用与结果核验

1. 在客户端对话中先输入一个CRM自然语言查询。原文以查询“客户张三科技的详情”为例；这是帮助页示例，不是实际数据。
2. 连接检查时，可输入获取当前MCP全部工具，并确认客户端返回工具列表。帮助页写“工具数量在30个左右”，仅为近似提示，不是固定验收数量。
3. 再执行一次CRM数据查询，确认客户端返回了数据。若查询不到，帮助页建议检查当前账号是否处于MCP服务使用范围内；若服务范围无误但仍无数据，CRM数据权限与其它错误分支可继续参考排查note。本帮助页未给出成功结果的字段结构或统一返回格式。[MCP服务快速上手原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:44>) [MCP服务快速上手原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:45>) [MCP服务快速上手原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:50>) [MCP服务快速上手原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:51>) [MCP服务快速上手原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:52>) [MCP服务快速上手原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:53>)

## 边界与后续核对

- 本方法按帮助页标注日期2026-10-10记录，不能证明当前许可、工具清单、员工授权或查询权限。
- 原文未列完整支持客户端、授权变更的生效时点、CRM查询结果格式、失败重试或恢复规则。
- 需要核对授权工具范围或CRM既有访问边界时，查看 [[纷享销客MCP服务开通、授权与调用边界机制]]；连接或无数据异常分支见 [[纷享销客MCP服务连接、权限与返回异常排查方法]]。

## 相关

- [[纷享销客]]：从品牌帮助索引进入MCP服务相关记录。
- [[纷享销客MCP服务]]：查看该MCP服务的具名产品索引。
- [[纷享销客MCP服务开通、授权与调用边界机制]]：了解服务和CRM权限边界。
- [[纷享销客-MCP服务快速上手-20261010]]：回查本方法的帮助页来源。
- [[纷享销客MCP多客户端授权接入与个人令牌管理方法]]：继续查看连接器、PKCE与User Token的详细客户端操作分支。

## 版本历史

| 版本 | 日期 | 变更 |
|---|---|---|
| v1 | 2026-11-14 | 依据2026-10-10帮助页整理服务创建、客户端授权连接和首次调用核验路径。 |
