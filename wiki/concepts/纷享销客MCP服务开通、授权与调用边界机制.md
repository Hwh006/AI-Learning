---
type: concept
title: 纷享销客MCP服务开通、授权与调用边界机制
concept_type: 机制
sources: [sources/纷享销客-MCP服务常见问题-20261010.md, sources/纷享销客-MCP服务快速上手-20261010.md, sources/纷享销客-MCP服务用户操作指南-20261109.md, sources/纷享销客-MCP服务管理员配置指南-20261027.md, sources/纷享销客-MCP服务概述-20261027.md, sources/纷享销客-最近更新-20261010.md]
status: draft
tags: [纷享销客, MCP服务, 连接器, 授权范围, 外部Agent, CRM规则]
---
# 纷享销客MCP服务开通、授权与调用边界机制

> 2026-10-10帮助页说明纷享MCP服务的接入前置、调用计数、授权范围与CRM写操作边界；不表示当前租户已开通或授权。

## 是什么

本页只记录帮助页对纷享MCP服务的描述。它区分连接器与底层MCP服务、纷享AI平台与MCP服务、外部Agent配额与纷享算粒，并说明授权范围、CRM数据权限及对象写操作规则。MCP客户端与服务端的一般职责解释见 [[MCP客户端服务器与底层执行的分工]]；本帮助页没有补充协议实现或认证规范。

## 有什么用

把MCP服务开通、连接器授权、CRM用户范围与对象数据权限分开核对，可避免把“能连上”“有服务许可”和“能读到CRM数据”当成同一个条件。本文只能支持帮助页范围内的这些边界，不能代替当前租户的权限检查。

## 连接器不替代服务开通

连接器被描述为让授权和接入更方便、让AI更容易识别工具，但底层仍走纷享MCP服务，因此使用前需要开通该服务。帮助页称系统/CRM管理员通过连接器连接时会遇到试用提示，选择开通后自动有15天试用；页面还说明授权范围可在MCP服务中取消或调整。15天及开通流程属于2026-10-10页面口径，不代表当前产品套餐或租户状态。[MCP服务常见问题原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:11>) [MCP服务常见问题原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:12>) [MCP服务常见问题原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:16>) [MCP服务常见问题原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:17>) [MCP服务常见问题原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:18>)

帮助页明确MCP服务可独立开通，不依赖纷享AI平台。这个依赖关系仅按页面说明记录；未说明具体License组合、不同版本或租户的可用条件。[MCP服务常见问题原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:22>)

## 外部Agent调用与计量

帮助页将MCP服务描述为由外部Agent调用，调用消耗外部Agent平台的配额，与纷享算粒无关。调用次数按工具调用计：一次查询可能包含多个工具调用，重复查询会再次累计；实际调用可在Agent工具列表查看。外部Agent平台的计费模型与配额细则不在这份帮助页范围内。[MCP服务常见问题原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:26>) [MCP服务常见问题原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:30>) [MCP服务常见问题原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:31>)

## 授权与CRM数据权限是不同检查

当界面提示 `USER_SCOPE_NOT_SUPPORT`，帮助页建议MCP管理员核对当前CRM账号是否属于MCP服务使用范围。若服务看似正常但没有查询结果，则应确认CRM中是否存在相应数据权限。前一项是MCP服务使用范围，后一项是CRM数据访问条件；不能以其中一项替代另一项。[MCP服务常见问题原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:50>) [MCP服务常见问题原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:57>)

页面还将 `NO_LICENSE_QUOTE_ERROR` 解释为企业尚未开通MCP服务；这是该帮助页的错误提示说明，不是对任何实际租户开通状态的判断。[MCP服务常见问题原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:63>)

## MCP写操作仍受CRM既有规则约束

帮助页称通过MCP新建或编辑对象时，对象已配置的函数、验证规则和UI事件同样执行。这说明MCP调用并不因入口不同而跳过这些对象侧规则；该页未描述规则失败时的具体返回结构或回滚行为。[MCP服务常见问题原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:67>)

## 怎么运作

连接器负责简化接入；调用仍经纷享MCP服务。服务可独立于纷享AI平台开通，外部Agent调用按工具次数记录并消耗外部Agent平台配额。调用账号既需落在MCP服务使用范围内，也需满足CRM数据权限；如果执行对象新建或编辑，CRM对象的函数、验证规则与UI事件仍会执行。[MCP服务常见问题原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:12>) [MCP服务常见问题原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:22>) [MCP服务常见问题原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:26>) [MCP服务常见问题原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:50>) [MCP服务常见问题原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:57>) [MCP服务常见问题原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/056d-MCP-服务常见问题/article.md:67>)

## 快速上手页中的角色、许可与连接流程

2026-10-10帮助页把配置与连接分配给不同角色：服务由CRM管理员配置，普通员工账号用于连接客户端。该页列出企业已订购调用次数包或开通15天试用、客户端支持MCP、员工本机浏览器已登录CRM等前置；这只是页面口径，不代表当前许可或租户状态。
[MCP服务快速上手原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:19>) [MCP服务快速上手原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:20>) [MCP服务快速上手原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:21>)

帮助页操作顺序为后台新建MCP服务、填写名称说明、选择业务授权工具与PKCE/User Token，保存并复制服务URL；员工再在MCP客户端添加服务器地址、连接并通过浏览器确认目标服务授权。之后可在对话中输入自然语言问题，并通过工具列表和一次CRM查询核验连接。页面提示工具约30个属近似值；未查到数据时建议核对账号的服务使用范围。
[MCP服务快速上手原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:27>) [MCP服务快速上手原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:28>) [MCP服务快速上手原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:29>) [MCP服务快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:30>) [MCP服务快速上手原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:31>) [MCP服务快速上手原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:32>) [MCP服务快速上手原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:36>) [MCP服务快速上手原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:37>) [MCP服务快速上手原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:39>) [MCP服务快速上手原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:40>) [MCP服务快速上手原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:50>) [MCP服务快速上手原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:51>) [MCP服务快速上手原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:52>) [MCP服务快速上手原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/20e1-MCP-服务快速上手/article.md:53>)

## 怎么用

遇到连接异常时先确认底层服务是否已开通，再用Agent列出MCP工具作连接检查；若工具更新后客户端目录未更新，可要求重新获取。权限不足提示检查MCP服务使用范围；能调用但没有CRM数据则核对应数据权限。可按 [[纷享销客MCP服务连接、权限与返回异常排查方法]] 分支查具体错误；此处只转述帮助页动作，不推统一的上线测试或错误恢复流程。

## 适用场景

帮助页场景是外部Agent通过纷享MCP服务调用CRM工具。来源没有列出兼容客户端清单，也没有规定MCP服务的部署方式；客户端/服务端的一般职责见 [[MCP客户端服务器与底层执行的分工]]。

## 容易混的点

连接器不是MCP服务本身；MCP服务开通不依赖纷享AI平台；MCP调用配额与纷享算粒也按帮助页归属到不同平台。MCP授权范围与CRM数据权限是分别检查的条件。

## 失效边界

- 服务开通、15天试用和授权调整按2026-10-10帮助页描述；具体当前套餐、试用资格和租户状态未知。
- “约30个工具”是连接成功检查提示中的近似值，不是固定数量或兼容承诺。
- 本来源没有协议版本、认证细节、外部平台计费公式、完整错误码表或CRM写操作失败/回滚合同。
- 页面所列切换模型和检查网络是特定排查建议，不代表一般性的原因判定。

## 2026-11-09帮助页中的员工客户端连接与授权分支

该帮助页将终端连接分为三类：有已上架连接器的平台可直接用MCP加Skills接入；支持OAuth的客户端按管理员提供的URL进行PKCE授权，页面推荐优先选择；不支持OAuth的客户端在管理员启用User Token后使用个人令牌。三者都依赖企业已开通服务、员工账号可用并取得服务URL及授权方式；连接成功不代表该员工因此获得所有CRM对象数据权限。[MCP服务用户操作指南原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:16>) [MCP服务用户操作指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:18>) [MCP服务用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:22>) [MCP服务用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:68>) [MCP服务用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:22>) [MCP服务用户操作指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:70>) [MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 161 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:161>)

平台连接器只适用于帮助页列举的已上架平台；示例工作流是连接、用CRM浏览器登录、选择可用服务并确认授权。PKCE的Cursor、Codex和WorkBuddy连接方式虽有配置界面差别，但原文共同指向管理员提供服务URL及浏览器确认。User Token面向不支持OAuth的客户端，必须先创建个人令牌；令牌是敏感凭证。帮助页建议90天或更短的7天有效期，并要求疑似泄露时停用并重新生成，这些属于页面建议，不表示系统默认值。[MCP服务用户操作指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:36>) [MCP服务用户操作指南原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:62>) [MCP服务用户操作指南原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:76>) [MCP服务用户操作指南原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:104>) [MCP服务用户操作指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:108>) [MCP服务用户操作指南原文，第 154 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:154>) [MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 175 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:175>)

不同客户端的User Token参数不可统一规范化：飞书示例以`?apiKey=`拼接并使用HTTPStreaming；企业微信管理后台示例使用Service token/API key、Query位置、`apiKey`参数和Streamable HTTP；Codex示例中参数为小写`apikey`，Cursor另有令牌详情里的快捷添加入口。按本客户端页面填写，保留参数名大小写差异。[MCP服务用户操作指南原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:199>) [MCP服务用户操作指南原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:201>) [MCP服务用户操作指南原文，第 219 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:219>) [MCP服务用户操作指南原文，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:237>) [MCP服务用户操作指南原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:255>) [MCP服务用户操作指南原文，第 279 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:279>) [MCP服务用户操作指南原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:255>) [MCP服务用户操作指南原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:285>)

本段仅记录2026-11-09帮助页。平台清单、15天试用提示和90天/7天建议均不代表当前可用性或系统默认；连接成功、工具列表及查询返回数据是帮助页给出的核验目标，不证明当前租户授权或数据权限。更细的客户端操作见[[纷享销客MCP多客户端授权接入与个人令牌管理方法]]；授权方式选择见[[纷享销客MCP的PKCE与User Token授权选择]]。

## 2026-10-27帮助页中的管理员配置与安全边界

帮助页要求配置者具有CRM管理员或系统管理员权限，并以已订购MCP调用次数包或已开通15天试用为前置。管理员在后台创建服务、选择授权工具，页面建议按部门/角色/场景拆分并遵循最小权限；不同应用可控制不同角色的工具列表。[MCP服务管理员配置指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:17>) [MCP服务管理员配置指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:18>) [MCP服务管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:23>) [MCP服务管理员配置指南原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:32>) [MCP服务管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:40>) [MCP服务管理员配置指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:42>)

授权方式按客户端OAuth能力区分：PKCE用于支持OAuth的客户端，User Token用于不支持OAuth的客户端，帮助页建议优先PKCE、User Token按需，也可同时开放后由员工选择。URL由企业标识与MCP服务API Name组成；管理员从列表复制URL并告知员工。[MCP服务管理员配置指南原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:48>) [MCP服务管理员配置指南原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:52>) [MCP服务管理员配置指南原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:53>) [MCP服务管理员配置指南原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:55>) [MCP服务管理员配置指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:60>) [MCP服务管理员配置指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:61>) [MCP服务管理员配置指南原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:63>) [MCP服务管理员配置指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:68>)

User Token属于敏感凭证。帮助页建议90天或更短的7天有效期，并要求疑似泄露时停用重建；这些期限是安全建议，不是系统默认。其调用次数包为页面时点说明：10万次/日/企业，叠加包按页面示例累加；一次业务查询可调用多个工具，调用配额属于外部Agent平台而非纷享算粒。均不代表当前套餐或租户状态。[MCP服务管理员配置指南原文，第 80 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:80>) [MCP服务管理员配置指南原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:91>) [MCP服务管理员配置指南原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:93>) [MCP服务管理员配置指南原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:96>) [MCP服务管理员配置指南原文，第 101 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:101>) [MCP服务管理员配置指南原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:106>) [MCP服务管理员配置指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:107>) [MCP服务管理员配置指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:108>) [MCP服务管理员配置指南原文，第 111 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:111>) [MCP服务管理员配置指南原文，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:112>)

客户端验收按帮助页建议依次测试URL授权、列出工具和执行一次CRM查询。服务URL、授权范围和工具配置变更对新建连接生效；页面称授权方式变更不影响已建立连接。当前租户是否完成配置、实际数据权限及客户端兼容情况仍需另行检查。[MCP服务管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:19>) [MCP服务管理员配置指南原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:116>) [MCP服务管理员配置指南原文，第 117 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:117>) [MCP服务管理员配置指南原文，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:118>) [MCP服务管理员配置指南原文，第 119 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:119>) [MCP服务管理员配置指南原文，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/9758-MCP-服务管理员配置指南/article.md:125>)

## 2026-10-27帮助页中的协议定位与工具范围

帮助页将MCP描述为面向大模型与AI客户端的标准连接协议，目标是让AI以统一方式发现和调用企业系统能力；它把工具统一开放、按场景编排与标准授权列为服务能力。该页另称纷享ShareAgent可调用的工具均支持通过MCP调用，列举对象CRUD、SQL、业务域、BI、审批工作流、知识文件、协同及开发等范围，并称“800多个”。数量没有统计口径或更新时间，按该页日期限定，不作当前工具总量或可用性承诺。[MCP服务概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:11>) [MCP服务概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:15>) [MCP服务概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:23>) [MCP服务概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:24>) [MCP服务概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:25>) [MCP服务概述原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:36>) [MCP服务概述原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:38>)

![帮助页MCP连接协议示意](../assets/fxiaoke-help/MCP服务概述-20261027/image-01.png)

图示把AI Agent经MCP调用Tool并连接系统表现为概念路径；该示意不证明实际部署拓扑或协议实现。[MCP服务概述原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:13>)

工具可见范围与已开通业务模块有关。原文只以未开通营销通时不可见营销相关工具举例，没有给出完整模块—工具映射；这项页面说明不表示具体企业的开通、授权或可见状态。[MCP服务概述原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:54>)

## 2026-08-27连接器上架记录

页面标注日期为2026-10-10的更新记录称，纷享销客CRM连接器于2026-08-27在WorkBuddy、千问办公、豆包工作上架。这里仅记录帮助页给出的历史更新日期；原文未说明上架地区、适用版本、许可条件或当前可用性，不据此判断具体租户是否接入。[最近更新原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/cdcb-最近更新/article.md:4>) [最近更新原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/cdcb-最近更新/article.md:13>)

## 来源与证据


| 来源与位置 | 支持内容 |
|---|---|
| [[纷享销客-MCP服务管理员配置指南-20261027]] | 2026-10-27帮助页补充管理员建服/工具授权、按角色与场景控制最小范围、PKCE/User Token选择、URL交付、令牌安全及调用包计量和新连接验收；期限与计量数字仅为该页时点口径。 |
| [[纷享销客-MCP服务常见问题-20261010]] | 连接器与服务开通前置、试用与AI PaaS独立性、外部配额及调用计数、授权范围/CRM数据权限检查和CRM既有规则执行。 |
| [[纷享销客-MCP服务快速上手-20261010]] | 2026-10-10帮助页补充服务/客户端角色、企业许可与登录前置、服务创建、授权方式、URL连接及首次查询的操作核验提示；页面未说明当前租户状态。 |
| [[纷享销客-MCP服务用户操作指南-20261109]] | 2026-11-09帮助页补充连接器、PKCE与User Token三条员工接入路径、不同客户端的令牌参数及令牌保护建议；页面示例不代表当前租户状态。 |
| [[纷享销客-MCP服务概述-20261027]] | 2026-10-27帮助页补充MCP协议定位、标准接入/工具编排/授权能力，以及ShareAgent可调用工具的领域概览；“800多个”为页面数量主张且未给统计口径。工具可见范围与已开通模块有关，原文仅举营销通示例。图片为概念示意，不证明实际部署或租户状态。 | [MCP服务概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:4>) [MCP服务概述原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:11>) [MCP服务概述原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:15>) [MCP服务概述原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:23>) [MCP服务概述原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:24>) [MCP服务概述原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:25>) [MCP服务概述原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:36>) [MCP服务概述原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:38>) [MCP服务概述原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/b746-MCP-服务概述/article.md:54>) |
| [[纷享销客-最近更新-20261010]] | 页面标注日期为2026-10-10的更新记录将WorkBuddy、千问办公、豆包工作上架纷享销客CRM连接器标为2026-08-27；不说明地区、平台版本、许可条件或当前可用性。 | [最近更新原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/cdcb-最近更新/article.md:4>) [最近更新原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/9341/cdcb-最近更新/article.md:13>) |

## 相关
- [[纷享销客-最近更新-20261010]]：回查帮助页记录的2026-08-27办公平台CRM连接器上架事件。

- [[纷享销客-MCP服务快速上手-20261010]]：回查帮助页中的快速上手步骤与前置。
- [[纷享销客-MCP服务用户操作指南-20261109]]：回查帮助页中的员工端连接器、PKCE、User Token和客户端配置路径。

- [[纷享销客]]：从品牌帮助索引进入MCP服务相关记录。
- [[纷享销客MCP服务]]：查看此帮助页中具名服务的索引条目。
- [[纷享销客MCP服务连接、权限与返回异常排查方法]]：按错误表现定位连接、授权或CRM数据权限检查。
- [[纷享销客创建MCP服务并完成首次客户端调用的方法]]：按2026-10-10快速上手页完成管理员配置、客户端连接和首次调用核验。
- [[纷享销客MCP的PKCE与User Token授权选择]]：按连接器、OAuth支持与令牌条件比较三种用户接入分支。
- [[纷享销客MCP多客户端授权接入与个人令牌管理方法]]：查看各客户端的连接步骤、令牌参数及安全检查。
- [[纷享销客AI PaaS]]：查看本页所述独立开通关系的另一具名产品入口。
- [[MCP客户端服务器与底层执行的分工]]：查看一般MCP客户端、服务端与底层执行的区别。

- [[纷享销客-MCP服务管理员配置指南-20261027]]：回查2026-10-27管理员配置帮助页及其日期边界。
- [[纷享销客MCP服务管理员配置与安全验收方法]]：按帮助页配置服务、授权和安全验收。
- [[纷享销客-MCP服务概述-20261027]]：回查2026-10-27帮助页对MCP协议、开放工具范围和模块可见性条件的概述。
