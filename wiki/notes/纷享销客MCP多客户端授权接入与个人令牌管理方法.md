---
type: note
note_type: methodology
title: 纷享销客MCP多客户端授权接入与个人令牌管理方法
tags: [纷享销客, MCP服务, 客户端连接, PKCE, User Token, 令牌安全]
sources: [sources/纷享销客-MCP服务用户操作指南-20261109.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-14
---
# 纷享销客MCP多客户端授权接入与个人令牌管理方法

> 在企业已开通MCP服务且管理员提供服务URL和授权方式后，按客户端支持情况选连接器、PKCE或User Token，完成授权并核验工具可用性；令牌配置需按客户端说明保护凭证。

## 适用前提与路径选择

先确认自己有可用CRM员工账号、企业已开通MCP服务，管理员已给出服务URL与授权方式；帮助页建议在浏览器预先登录CRM以使授权更顺畅。[MCP服务用户操作指南原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:16>) [MCP服务用户操作指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:18>)

按以下条件选择接入分支：

- 已上架纷享CRM连接器的Agent办公平台可直接点连接并浏览器授权。页面列举Workbuddy、千问办公、豆包工作、金蝶灵基和百度搭子；此列表只代表该帮助页版本。
- 无可用连接器时，先确认客户端支持OAuth且管理员配置了PKCE服务。帮助页推荐优先PKCE，因为无需手工拼令牌。
- 客户端不支持OAuth时，才按User Token路径；管理员需要启用User Token，员工需在CRM个人中心创建公司授权MCP令牌。[MCP服务用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:22>) [MCP服务用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:68>) [MCP服务用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:22>) [MCP服务用户操作指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:70>) [MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 169 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:169>)

需比较适用条件时，先看[[纷享销客MCP的PKCE与User Token授权选择]]；服务开通、授权范围与CRM对象权限见[[纷享销客MCP服务开通、授权与调用边界机制]]。

## 使用平台连接器

1. 在连接器列表找到纷享销客CRM连接器，点击连接。
2. 在浏览器中以CRM账号登录；在确认授权页选择一个可用MCP服务并确认。
3. 返回客户端确认显示连接成功，再进入对话。若服务下拉列表为空，帮助页建议联系CRM管理员检查MCP服务配置；若管理员配置了多个服务，按业务需要选择一个。[MCP服务用户操作指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:36>) [MCP服务用户操作指南原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:62>)

![WorkBuddy连接器列表示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-01.png)
![连接器浏览器授权示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-06.png)

## 使用PKCE

管理员先确认目标MCP服务启用了PKCE。然后依据客户端配置界面添加管理员给出的服务URL，点击连接/身份验证并在浏览器确认授权。

- Cursor：设置中的MCP区域新增服务器，填URL并连接，完成浏览器授权后返回Cursor查看连接状态。
- Codex：设置中的MCP服务器添加管理员提供的URL，再点击进行身份验证并在浏览器确认。
- WorkBuddy：新增MCP Server配置、重启终端，再连接并确认浏览器授权；连接后可查看获准工具权限。[MCP服务用户操作指南原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:68>) [MCP服务用户操作指南原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:104>) [MCP服务用户操作指南原文，第 108 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:108>) [MCP服务用户操作指南原文，第 154 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:154>)

![Cursor MCP服务器连接示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-11.png)
![Codex MCP服务器身份验证入口示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-17.png)
![WorkBuddy连接后工具权限示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-22.png)

## 使用User Token与保护凭证

User Token只面向不支持OAuth的客户端，并且要求管理员已在MCP服务启用该授权方式。员工从CRM个人中心的访问令牌创建公司授权MCP令牌，再按具体客户端配置。个人令牌属于敏感凭证：不要转发给他人或写入公开脚本/代码仓库；帮助页建议有效期设为90天，安全要求更高时可设为7天；疑似泄露时立即停用并重新生成。这些时长是建议值而非系统强制配置。[MCP服务用户操作指南原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:158>) [MCP服务用户操作指南原文，第 175 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:175>)

客户端差异要逐项照对应小节核对，不复制别的客户端参数：

| 客户端 | 帮助页配置要点 |
|---|---|
| 飞书 | 工具管理中新建自定义MCP工具；URL按服务地址加`?apiKey=`和令牌填写，传输方式选HTTPStreaming。 |
| 企业微信 | 配置在企业微信管理后台完成，需要相应管理员权限；选择Service token/API key，把位置设为Query、参数名`apiKey`，传输协议为Streamable HTTP。 |
| Claude Code | 在令牌详情复制标准参数后粘贴到MCP配置并重启。 |
| Codex | 示例将服务URL与`?apikey=`和令牌拼接，通过对话添加后重启，在设置中检查并启用服务。 |
| Cursor | 可从令牌详情点击“添加至Cursor”快捷配置。参数名大小写因客户端而异，半角`?`是URL参数分隔符。 |

原文在飞书、企业微信和Codex示例中的参数大小写有所不同，不能从一个客户端推导其他客户端格式。[MCP服务用户操作指南原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:177>) [MCP服务用户操作指南原文，第 215 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:215>) [MCP服务用户操作指南原文，第 217 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:217>) [MCP服务用户操作指南原文，第 241 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:241>) [MCP服务用户操作指南原文，第 243 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:243>) [MCP服务用户操作指南原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:285>)

![飞书自定义MCP工具地址与传输方式示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-29.png)
![企业微信MCP插件配置示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-35.png)
![令牌详情中的Cursor快捷添加入口示例](../assets/fxiaoke-help/MCP服务用户操作指南-20261109/image-40.png)

## 接入后核验

按帮助页预期结果检查：客户端显示已连接；客户端能返回MCP工具列表；一次自然语言问题有返回结果。若连接器服务下拉为空，联系管理员检查服务配置；若能够连接但查不到CRM数据，需要另行检查MCP服务使用范围与CRM对象数据权限。结果显示为帮助页核验目标，不是对实际租户或业务数据的保证。[MCP服务用户操作指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:60>) [MCP服务用户操作指南原文，第 287 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:287>) [MCP服务用户操作指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:60>) [MCP服务用户操作指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/0139/25af-MCP-服务用户操作指南/article.md:291>)

## 失效边界

- 2026-11-09帮助页的支持平台清单、试用提示、截图状态及成功结果不代表当前租户许可、启用或接入情况。
- 页面未列完整客户端/版本兼容矩阵，未说明授权到期续接、权限变化的生效时间或统一错误恢复步骤。
- “90天/7天”是个人令牌安全建议，不应当作强制有效期；URL参数名大小写按客户端指南区分。
- 有连接或工具列表不代表账号拥有所有CRM数据权限；仍须按目标对象的实际授权另行核验。

## 相关

- [[纷享销客-MCP服务用户操作指南-20261109]]：回查连接器、PKCE、User Token及具体客户端步骤的帮助页来源。
- [[纷享销客MCP服务开通、授权与调用边界机制]]：查看服务开通、授权范围和CRM权限边界。
- [[纷享销客MCP的PKCE与User Token授权选择]]：按OAuth支持情况选择授权路径。
- [[纷享销客MCP服务]]：查看本方法操作的具名服务入口。
- [[纷享销客创建MCP服务并完成首次客户端调用的方法]]：查看较早帮助页中的服务创建和首次调用通用路径。
- [[纷享销客]]：从品牌帮助索引进入MCP服务记录。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-14 | 整理连接器、PKCE、User Token三种路径及多客户端配置、安全与核验步骤。 | 依据2026-11-09帮助页覆盖员工侧客户端接入细节。 |
