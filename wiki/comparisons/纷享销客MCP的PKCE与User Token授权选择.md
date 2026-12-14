---
type: comparison
title: 纷享销客MCP的PKCE与User Token授权选择
comparison_type: select
sources: [sources/纷享销客-MCP服务用户操作指南-20261109.md, sources/纷享销客-AI开放平台核心术语-20261027.md]
status: draft
tags: [纷享销客, MCP服务, PKCE, User Token, OAuth授权, 个人令牌]
---
# 纷享销客MCP的PKCE与User Token授权选择

> 客户端支持OAuth且管理员已配置PKCE时按帮助页建议优先PKCE；客户端不支持OAuth时，才使用管理员启用的User Token及个人令牌路径。

## 对比表

| 维度 | PKCE授权 | User Token | 判据 |
|---|---|---|---|
| 适用条件 | 客户端支持OAuth，管理员已配置支持PKCE的MCP服务 | 客户端不支持OAuth，管理员启用User Token且员工已创建个人令牌 | 原文明确User Token用于不支持OAuth的客户端，并要求管理员先配置；PKCE同样要求管理员前置。 |
| 配置方式 | 按客户端界面添加管理员提供的服务URL，通过浏览器确认授权 | 个人中心创建公司授权令牌，再依客户端拼接URL或导入标准参数 | PKCE不需手工拼接令牌；User Token需要保管并在对应客户端填入。 |
| 凭证与安全 | 帮助页称PKCE安全性更高并推荐优先使用 | 用户令牌是敏感凭证；页面建议设90天，安全要求更高时设7天，怀疑泄露立即停用重建 | OAuth可用时按页面推荐PKCE；只有不支持OAuth的客户端才走User Token并遵循凭证安全建议。 |
| 客户端细节 | Cursor、Codex、WorkBuddy分别按客户端流程发起身份验证 | 飞书/企业微信/Codex等参数名、传输选项存在差异，按对应小节配置 | 不把`apiKey`、`apikey`或传输方式从一个客户端泛化到其他客户端。 |

已上架纷享CRM连接器的Agent办公平台是另一种免手填配置的产品入口，不与PKCE/User Token作为同层认证候选混写；该路径见[[纷享销客MCP服务开通、授权与调用边界机制]]与操作方法页。帮助页列出平台名仅限页面日期口径。[MCP服务用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:22>)

## PKCE的适用边界

管理员先配置支持PKCE的MCP服务。员工在Cursor、Codex或WorkBuddy等客户端按对应界面添加管理员提供的服务URL，再发起连接/身份验证并在浏览器确认。帮助页称其无需手工拼接令牌、安全性更高并推荐优先使用；没有提供完整OAuth兼容客户端及版本矩阵。[MCP服务用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:68>) [MCP服务用户操作指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:70>) [MCP服务用户操作指南原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:76>) [MCP服务用户操作指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:108>) [MCP服务用户操作指南原文，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:127>)

本页只比较帮助页归入MCP服务的PKCE和用户令牌；2026-10-27术语页[[纷享销客-AI开放平台核心术语-20261027]]把Device Flow归入CLI工具，因此不把它作为第三种MCP授权方式。术语页中的安全等级也是帮助页标签，并非完整安全评估。[AI开放平台核心术语原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:26>) [AI开放平台核心术语原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:27>) [AI开放平台核心术语原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:28>) [AI开放平台核心术语原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:35>) [AI开放平台核心术语原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:36>) [AI开放平台核心术语原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/ce91-AI-开放平台核心术语/article.md:37>)

## User Token的适用边界

帮助页仅将User Token列为不支持OAuth客户端的接入方式，前置是管理员启用该授权方式且用户创建了个人令牌。令牌之后按不同客户端的URL参数和导入能力配置。页面未给出自动续期、失效恢复或令牌轮换机制。[MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:159>) [MCP服务用户操作指南原文，第 167 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:167>) [MCP服务用户操作指南原文，第 171 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:171>) [MCP服务用户操作指南原文，第 174 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:174>) [MCP服务用户操作指南原文，第 175 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:175>)

## 怎么选

1. 先确认客户端是否支持OAuth。支持时，管理员若已配置PKCE服务，按页面建议优先用PKCE。
2. 客户端不支持OAuth时，确认管理员已启用User Token，再创建个人令牌并依客户端说明配置。
3. 若PKCE服务未配置，或客户端不支持OAuth且User Token未启用，帮助页未提供可替代的强制路径，应由管理员确认服务授权方式。

以上只覆盖授权方式选择，不表示MCP服务当前已开通或该账号能访问任何特定CRM对象。连接和首次调用的检查路径见[[纷享销客MCP多客户端授权接入与个人令牌管理方法]]。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 适用条件 | [MCP服务用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:68>) [MCP服务用户操作指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:70>) [MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 159 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:159>) | EXTRACTED |
| 配置方式 | [MCP服务用户操作指南原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:76>) [MCP服务用户操作指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:108>) [MCP服务用户操作指南原文，第 167 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:167>) | EXTRACTED |
| 凭证与安全 | [MCP服务用户操作指南原文，第 171 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:171>) [MCP服务用户操作指南原文，第 174 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:174>) [MCP服务用户操作指南原文，第 175 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:175>) | EXTRACTED |
| 客户端细节 | [MCP服务用户操作指南原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:199>) [MCP服务用户操作指南原文，第 200 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:200>) [MCP服务用户操作指南原文，第 235 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:235>) [MCP服务用户操作指南原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:255>) [MCP服务用户操作指南原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:285>) | EXTRACTED |

## 相关

- [[纷享销客MCP服务开通、授权与调用边界机制]]：查看服务授权、连接器和CRM数据权限边界。
- [[纷享销客MCP多客户端授权接入与个人令牌管理方法]]：按客户端完成所选授权配置与验证。
- [[纷享销客-MCP服务用户操作指南-20261109]]：回查帮助页的选择条件与客户端差异。
- [[纷享销客-AI开放平台核心术语-20261027]]：查看PKCE/用户令牌与MCP、Device Flow与CLI的术语归属边界。
- [[纷享销客MCP服务]]：查看本选择页涉及的具名服务对象。
- [[纷享销客]]：从品牌索引进入帮助页和相关机制。
