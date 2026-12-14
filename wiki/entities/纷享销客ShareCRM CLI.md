---
type: entity
title: 纷享销客ShareCRM CLI
aliases: [ShareCRM CLI, sharecrm sales]
entity_type: 工具
sources: [sources/纷享销客-CLI工具管理员配置指南-20261102.md, sources/纷享销客-使用ShareAgent对客户和联系人进行业务操作.md, sources/纷享销客-Agent-Studio管理员配置指南-20260811.md, sources/纷享销客-CLI工具用户操作指南-20261027.md, sources/纷享销客-CLI工具快速上手-20261102.md, sources/纷享销客-CLI工具概述-20261027.md, sources/纷享销客-CLI工具常见问题-20261102.md]
status: draft
lifecycle: unknown
corroboration: 多源
tags: [纷享销客, ShareCRM CLI, sharecrm sales, CRM命令, 客户数据, 联系人数据]
---
# 纷享销客ShareCRM CLI

> 帮助页具名的客户/联系人操作CLI；版本与租户状态未说明。

2026-10-27帮助页另将sharecrm CLI定位为面向员工的官方命令行工具，并列出CRM及营销、服务、审批、BI、文件、日程等能力范围；这只是帮助页的产品说明，不证明某个租户当前已开放全部模块命令。[CLI工具概述原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:14>) [CLI工具概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:22>)

## 是什么

ShareCRM CLI是2026-07-13标注的帮助页中，由Skill调用以完成客户与联系人相关操作并返回执行结果的命令行接口。该页示例命令以`sharecrm sales`开头，覆盖查询、新建、编辑相关能力说明和客户/线索/联系人CLI清单；页面没有给出安装、版本、调用参数或协议定义。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>) [使用ShareAgent对客户和联系人进行业务操作原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:25>)

## 关键事实

| 属性 | 已核实内容 | 来源 |
|---|---|---|
| 文档中的角色 | Skill经ShareCRM CLI执行相关操作并返回结果 | [使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>) |
| 2026-10-27帮助页定位 | 面向企业员工的官方命令行工具；页面列出CRM、营销、服务、审批、BI、文件、日程等模块 | [CLI工具概述原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:14>) [CLI工具概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:22>) |
| CLI命名示例 | 客户、线索和联系人命令以`sharecrm sales`为前缀 | [使用ShareAgent对客户和联系人进行业务操作原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:25>) [使用ShareAgent对客户和联系人进行业务操作原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:39>) |
| 客户与线索动作 | 包含退回、领取、移除、转移、收回、分配及若干查询/辅助命令 | [使用ShareAgent对客户和联系人进行业务操作原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:25>) [使用ShareAgent对客户和联系人进行业务操作原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:33>) |
| 联系人动作 | 列出线索转联系人前的预数据读取命令 | [使用ShareAgent对客户和联系人进行业务操作原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:39>) |
| 生命周期 | 当前产品版本、安装方式、租户可用情况与授权状态均未知 | 本页单一帮助来源未提供这些信息。 |
| Agent Studio操作库映射 | 2026-08-11帮助页称Agent操作库统一收口sharecrm命令，并列出操作类型/元数据、分类、Method及输入输出参数配置；此为页面功能说明，不代表具体租户操作已启用。 | [Agent Studio管理员配置指南原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:208>) [Agent Studio管理员配置指南原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:212>) [Agent Studio管理员配置指南原文，第 222 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:222>) [Agent Studio管理员配置指南原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:242>) [Agent Studio管理员配置指南原文，第 250 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:250>) |

## 素材中的定位

- 帮助页以ShareCRM CLI作为Skill执行客户和联系人操作并返回结果的接口名称。[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)
- 客户与线索操作清单按退回、领取、移除、转移、收回、分配等用途列出对应命令；移除并非删除记录。[使用ShareAgent对客户和联系人进行业务操作原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:25>) [使用ShareAgent对客户和联系人进行业务操作原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:28>)
- 联系人相关清单只列出线索转联系人前获取预数据的命令及用途。[使用ShareAgent对客户和联系人进行业务操作原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:39>)

## 出现记录

| [[纷享销客-CLI工具常见问题-20261102]] | 页面标注日期为2026-11-02；帮助页说明Skill安装失败的网络原因与离线包建议、授权应用不可选时检查自建应用和账号范围、`DISABLED_0BJECT`/`write_db=false`所代表的对象不支持状态，以及`sudo`与钥匙串导致登录失败的排查建议；未开通时联系纷享客服。截图是帮助页示例，不代表当前账号、环境或租户状态。 | [CLI工具常见问题原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:11>) [CLI工具常见问题原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:18>) [CLI工具常见问题原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:27>) [CLI工具常见问题原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:36>) [CLI工具常见问题原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/e83d-CLI-工具常见问题/article.md:48>) |
| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-CLI工具概述-20261027]] | 页面标注日期为2026-10-27；帮助页将sharecrm CLI称为面向员工的官方命令行工具，并列出CRM及营销、服务、审批、BI、文件、日程模块；这是能力范围描述，不表示当前租户命令开放状态。 | [CLI工具概述原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:4>) [CLI工具概述原文，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:14>) [CLI工具概述原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/8d4c-CLI-工具概述/article.md:22>) |
| [[纷享销客-CLI工具快速上手-20261102]] | 页面标注日期为2026-11-02；帮助页将ShareCRM CLI首次使用组织为Node环境与CLI安装、环境初始化、浏览器应用授权、Skill安装和Agent查询验证，并将员工账号、管理员预配应用与API权限及资源包列作前置。截图和预期调用结果不证明当前设备或租户状态。 | [CLI工具快速上手原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:4>) [CLI工具快速上手原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:17>) [CLI工具快速上手原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:19>) [CLI工具快速上手原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:36>) [CLI工具快速上手原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:60>) [CLI工具快速上手原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:82>) [CLI工具快速上手原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/066d-CLI-工具快速上手/article.md:98>) |
| [[纷享销客-使用ShareAgent对客户和联系人进行业务操作]] | 2026-07-13标注的帮助页将ShareCRM CLI置于Skill执行层，并列出客户/线索与联系人命令目录。 | [使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>) [使用ShareAgent对客户和联系人进行业务操作原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:39>) |

| 素材 | 记录内容 | 位置 |
|---|---|---|
| [[纷享销客-Agent-Studio管理员配置指南-20260811]] | 页面标注日期2026-08-11；管理员指南称操作库把企业能力映射到sharecrm CLI，并展示操作类型、Method与输入输出参数配置；限页面描述，不推当前租户操作清单或CLI版本。 | [Agent Studio管理员配置指南原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:208>) [Agent Studio管理员配置指南原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:212>) [Agent Studio管理员配置指南原文，第 222 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:222>) [Agent Studio管理员配置指南原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:242>) [Agent Studio管理员配置指南原文，第 250 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:250>) |
| [[纷享销客-CLI工具用户操作指南-20261027]] | 页面标注日期2026-10-27；帮助页列出sharecrm CLI前置、命令帮助、本地授权管理、Claude Code/openclaw中的Agent使用及Agent操作库的开放列表查看入口。CLI版本、当前租户授权和实际返回效果未由该页证明。 | [CLI工具用户操作指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:4>) [CLI工具用户操作指南原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:16>) [CLI工具用户操作指南原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:17>) [CLI工具用户操作指南原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:18>) [CLI工具用户操作指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:22>) [CLI工具用户操作指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:23>) [CLI工具用户操作指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:27>) [CLI工具用户操作指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:28>) [CLI工具用户操作指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:36>) [CLI工具用户操作指南原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:38>) [CLI工具用户操作指南原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:47>) [CLI工具用户操作指南原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:48>) [CLI工具用户操作指南原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:49>) [CLI工具用户操作指南原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:55>) [CLI工具用户操作指南原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:56>) [CLI工具用户操作指南原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:60>) [CLI工具用户操作指南原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:64>) [CLI工具用户操作指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:74>) [CLI工具用户操作指南原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:78>) [CLI工具用户操作指南原文，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:86>) [CLI工具用户操作指南原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:90>) [CLI工具用户操作指南原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/054b-CLI-工具用户操作指南/article.md:92>) |

| [[纷享销客-CLI工具管理员配置指南-20261102]] | 页面标注日期为2026-11-02；帮助页说明CLI通过企业自建应用完成身份授权，管理员配置开发者模式、Device Flow、IP允许清单及API权限；页面称授权模式和API权限变更对接入员工立即生效。图中IP、授权范围和权限勾选是样例，不代表当前租户配置。 | [CLI工具管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:4>) [CLI工具管理员配置指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:11>) [CLI工具管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:19>) [CLI工具管理员配置指南原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:42>) [CLI工具管理员配置指南原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:47>) [CLI工具管理员配置指南原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d413/ea89/f2a4-CLI-工具管理员配置指南/article.md:58>) |

## 生命周期

当前状态未知。两份已核读帮助页分别说明接口命令目录和Agent操作库映射，没有提供CLI版本、安装状态、当前租户授权或可用性；不能由命令清单推断其仍在运行或已在特定租户启用。其他队列素材尚未核验，不能判断是否提及该接口。

## 相关
- [[纷享销客-CLI工具常见问题-20261102]]：回查CLI安装、应用授权、对象支持与钥匙串故障的2026-11-02帮助页说明。
- [[纷享销客ShareCRM CLI首次安装授权与Agent首跑方法]]：查看与首次授权流程对应的故障核验方法。
- [[纷享销客-CLI工具概述-20261027]]：回查该帮助页的CLI定位、面向对象与能力范围。
- [[本地CLI与远程MCP的接入选择]]：查看CLI与MCP的客户端适用判据。
- [[纷享销客]]：查看品牌实体及其已登记的产品能力来源。
- [[纷享销客ShareAgent]]：记录该CLI在ShareAgent操作链中的入口关系。
- [[纷享销客公海角色权限与未领取客户数据范围机制]]：补充领取权限与公海角色访问范围的业务背景。

- [[纷享销客-使用ShareAgent对客户和联系人进行业务操作]]：回查CLI命令清单与调用方式。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：说明Agent与通用Skill如何把操作交给CLI。
- [[纷享销客客户与线索的公海及线索池操作边界机制]]：解释部分客户/线索命令的语义边界。
- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：回查操作库映射与条目字段的管理员帮助页证据。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：查看操作库条目如何映射和配置CLI。
- [[纷享销客-CLI工具用户操作指南-20261027]]：查看CLI前置核对、命令帮助、授权与Agent使用说明；限该帮助页标注日期2026-10-27。
- [[纷享销客ShareCRM CLI常用命令与Agent调用方法]]：按帮助页完成常用命令查询与Agent调用前检查。
- [[纷享销客ShareCRM CLI首次安装授权与Agent首跑方法]]：按2026-11-02帮助页核对首次安装、授权、Skill安装和调用步骤。
- [[纷享销客ShareCRM CLI企业自建应用授权与数据边界机制]]：查看CLI企业应用、授权模式、IP访问与API权限的边界机制。
- [[纷享销客ShareCRM CLI管理员配置企业应用的方法]]：按管理员指南配置企业应用和CLI权限。
- [[纷享销客-CLI工具管理员配置指南-20261102]]：回查2026-11-02帮助页对管理员配置步骤的原文。
