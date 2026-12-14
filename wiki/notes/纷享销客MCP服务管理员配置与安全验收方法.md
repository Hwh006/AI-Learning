---
type: note
note_type: methodology
title: 纷享销客MCP服务管理员配置与安全验收方法
sources: [sources/纷享销客-MCP服务管理员配置指南-20261027.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-14
tags: [纷享销客, MCP服务, 管理员配置, 最小权限, 安全验收]
---
# 纷享销客MCP服务管理员配置与安全验收方法

> 按2026-10-27帮助页配置MCP服务与客户端授权，并检查工具、权限和令牌安全边界；不是当前租户状态或实施确认。

## 适用场景

面向需要创建或调整纷享销客MCP服务、划定可调用工具并将服务交付给员工的管理员。该帮助页列出的角色是CRM管理员或系统管理员；企业还需满足已订购MCP调用次数包或已开通15天试用的页面前置。实际权限和可用套餐要在当前租户另行核实。[MCP服务管理员配置指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:17>) [MCP服务管理员配置指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:18>)

## 操作步骤

1. 在CRM管理后台打开“MCP服务”，新建服务，填写名称和说明，并按业务需要勾选授权工具。帮助页建议按部门、角色或场景拆分服务，只开放业务需要的工具；可通过不同应用控制不同角色可调用的工具列表。[MCP服务管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:23>) [MCP服务管理员配置指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:27>) [MCP服务管理员配置指南原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:31>) [MCP服务管理员配置指南原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:32>) [MCP服务管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:40>) [MCP服务管理员配置指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:42>)
2. 在授权方式中按客户端能力配置PKCE、User Token，或按帮助页建议同时开放两种方式。页面将PKCE列为支持OAuth客户端的优先方式；User Token供不支持OAuth的客户端按需使用。[MCP服务管理员配置指南原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:48>) [MCP服务管理员配置指南原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:52>) [MCP服务管理员配置指南原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:53>) [MCP服务管理员配置指南原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:55>)
3. 保存服务后，从服务列表查看并复制URL，将URL和允许的授权方式交给使用该服务的员工。页面给出的URL由企业标识和服务API Name组成。[MCP服务管理员配置指南原文，第 59 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:59>) [MCP服务管理员配置指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:60>) [MCP服务管理员配置指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:61>) [MCP服务管理员配置指南原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:63>) [MCP服务管理员配置指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:68>)
4. 若启用User Token，员工在个人中心的访问令牌入口创建令牌并复制给自己的客户端。将令牌当作敏感凭证处理：不要转发或写入公开脚本/代码仓库；怀疑泄露时停用并重新生成。90天或7天是帮助页的期限建议，不代表系统默认。[MCP服务管理员配置指南原文，第 80 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:80>) [MCP服务管理员配置指南原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:82>) [MCP服务管理员配置指南原文，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:86>) [MCP服务管理员配置指南原文，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:87>) [MCP服务管理员配置指南原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:91>) [MCP服务管理员配置指南原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:93>) [MCP服务管理员配置指南原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:94>) [MCP服务管理员配置指南原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:95>) [MCP服务管理员配置指南原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:96>)
5. 按帮助页流程联系对应客服经理开通调用包；页面示例为“10万次”包，可叠加。次数按企业每日总工具调用数描述，一次查询/修改可能调用多个工具。调用消耗归外部Agent平台配额，不计纷享算粒；具体当前商品、价格和配额需另核。[MCP服务管理员配置指南原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:100>) [MCP服务管理员配置指南原文，第 101 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:101>) [MCP服务管理员配置指南原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:102>) [MCP服务管理员配置指南原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:106>) [MCP服务管理员配置指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:107>) [MCP服务管理员配置指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:108>) [MCP服务管理员配置指南原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:109>) [MCP服务管理员配置指南原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:111>) [MCP服务管理员配置指南原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:112>)

## 验收检查

- 在客户端录入服务URL并完成授权；按页面建议先请求完整工具列表，再进行一次CRM数据查询，分别确认工具可列出和查询有返回。此为帮助页验收目标，不证明某个租户已配置成功，也不替代CRM数据权限检查。[MCP服务管理员配置指南原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:116>) [MCP服务管理员配置指南原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:117>) [MCP服务管理员配置指南原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:118>) [MCP服务管理员配置指南原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:119>)
- 修改授权方式后，帮助页说明已建立连接不受影响，新建连接按新配置执行；因此变更验证应使用新连接，既有连接是否需重建按实际配置另核。[MCP服务管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:19>) [MCP服务管理员配置指南原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:125>)
- 帮助页将服务URL、授权范围与工具配置变更的即时生效范围限定为新建连接。不要据此推断其他设置或既有连接的迁移行为。[MCP服务管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:19>)

## 失效边界

- 页面标注日期为2026-10-27；调用包、15天试用、10万次/日及令牌期限建议均为该页口径，不代表当前租户许可、价格、配额或默认值。[MCP服务管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:4>) [MCP服务管理员配置指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:18>) [MCP服务管理员配置指南原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:93>) [MCP服务管理员配置指南原文，第 101 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:101>) [MCP服务管理员配置指南原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:106>)
- 页面没有完整说明客户端兼容矩阵、授权后CRM数据范围、调用失败恢复或对象规则失败时的返回/回滚合同。
- 七张图是帮助页界面示例；其中服务状态、工具、URL、人员和令牌值不代表当前租户事实。

## 相关

- [[纷享销客MCP服务开通、授权与调用边界机制]]：查看开通、授权范围、CRM数据权限与调用边界。
- [[纷享销客MCP服务]]：查看具名服务实体。
- [[纷享销客创建MCP服务并完成首次客户端调用的方法]]：查看快速上手页的建服与首次调用流程。
- [[纷享销客MCP多客户端授权接入与个人令牌管理方法]]：查看员工端不同客户端配置。
- [[纷享销客MCP的PKCE与User Token授权选择]]：比较两种授权方式的适用条件。

## 来源与证据

| 来源与位置 | 支持内容 |
|---|---|
| [[纷享销客-MCP服务管理员配置指南-20261027]] | 2026-10-27帮助页中的管理员角色与开通前置、最小权限工具配置、授权方式/URL交付、令牌安全、调用计量和客户端验收。 |

## 版本历史

| 版本 | 日期 | 变更 |
|---|---|---|
| v1 | 2026-11-14 | 依据2026-10-27帮助页整理管理员创建、授权、URL交付、令牌安全与客户端验收方法。 |
