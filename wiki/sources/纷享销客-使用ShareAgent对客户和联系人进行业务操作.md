---
type: source
title: 纷享销客-使用ShareAgent对客户和联系人进行业务操作
source_path: raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md
sha256: 564cb030e4cb4d1f4773f71c53743c06d8d7b81431becacffc339ceeb52227ae
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: draft
tags: [纷享销客, ShareAgent, ShareCRM CLI, 客户操作, 联系人操作, CRM对象操作, 公海, 线索池]
---
# 纷享销客-使用ShareAgent对客户和联系人进行业务操作

## 核心观点

帮助页标注日期为2026-07-13，介绍客户与联系人基础操作的执行方式：Agent按用户意图调用通用对象数据查询、新建或编辑Skill，Skill再经ShareCRM CLI执行并返回结果。后续CLI目录具体列出客户/线索退回、领取、移除、转移、收回、分配，以及转换前取数、客户简报、按名称查询和线索转联系人前取预数据。该页没有说明CLI安装、参数协议、错误恢复或租户当前启用状态。

## 主题事实

### Agent、Skill与CLI的执行链

客户与联系人对象操作由Agent承接用户意图，调用对应通用Skill；查询Skill识别对象、条件和返回信息，新建Skill收集并校验字段，编辑Skill定位目标记录和变更字段。帮助页称Skill通过ShareCRM CLI完成操作并返回结果。适用对象列举客户、线索、联系人、商机及其他CRM对象；没有给出字段校验规则或失败处理。

### 客户与线索CLI

命令目录包括退回至原分配人、上级、分配来源、公海或线索池；领取公海/线索池对象；移除出池；转移负责人、归属或跟进责任；组织收回所有权；分配给指定负责人。页面明确领取时会校验领取权限、数量限制和对象状态；移除是变更池归属或公海状态，不等于删除记录；收回时客户通常回公海，线索通常回线索池。这些表述仅按本帮助页的命令说明记录，不推断其他状态转换或审批。

此外，CLI目录列出线索转客户前获取预生成/预填充客户数据，供字段映射、预览和转换页面初始化；按客户名称定位和查询数据，常用于获得客户ID与信息；以及生成会前准备或跟进用客户简报。

### 联系人CLI

联系人清单列出线索转联系人前获取预生成或预填充联系人信息，用于字段映射和转换预览。帮助页没有展开联系人新建/编辑的专用命令或转换确认步骤。

## 证据摘录

- 「客户和联系人基础操作模块支持在 Agent 中直接编排客户与联系人对象的业务数据操作。Agent 根据用户意图调用对应 Skill，Skill 再通过 ShareCRM CLI 完成相关操作并返回执行结果」[使用ShareAgent对客户和联系人进行业务操作原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:9>)
  可用于支持：用户意图到Skill、CLI执行及结果返回的总体链路。
- 「理解自然语言查询意图，识别目标对象、查询条件和返回信息，并完成业务数据检索。」[使用ShareAgent对客户和联系人进行业务操作原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:15>)
  可用于支持：查询Skill的职责。
- 「理解自然语言新建意图，识别目标对象，收集并校验字段数据，完成业务对象记录的新建。」[使用ShareAgent对客户和联系人进行业务操作原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:16>)
  可用于支持：新建Skill的职责。
- 「理解自然语言编辑意图，定位目标记录和待变更字段，完成已有主对象记录的数据更新。」[使用ShareAgent对客户和联系人进行业务操作原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:17>)
  可用于支持：编辑Skill的职责。
- 「从公海或线索池领取客户或线索；系统会校验领取权限、数量限制和对象状态。」[使用ShareAgent对客户和联系人进行业务操作原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:27>)
  可用于支持：领取客户/线索的来源及页面明确列出的校验条件。
- 「将客户或线索移出公海或线索池，变更池归属或公海状态，不等同于删除记录。」[使用ShareAgent对客户和联系人进行业务操作原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:28>)
  可用于支持：移出与删除的语义边界。
- 「转移客户或线索的负责人、归属或跟进责任，适用于转交、批量换负责人等场景。」[使用ShareAgent对客户和联系人进行业务操作原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:29>)
  可用于支持：转移操作的对象及适用场景。
- 「由组织收回客户或线索所有权；客户通常回公海，线索通常回线索池。」[使用ShareAgent对客户和联系人进行业务操作原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:30>)
  可用于支持：组织收回及客户、线索通常回归的目标位置。
- 「汇总客户信息生成客户简报，适用于会前准备和客户跟进。」[使用ShareAgent对客户和联系人进行业务操作原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:32>)
  可用于支持：生成客户简报的用途。
- 「按客户名称定位并查询客户数据，常用于获取客户 ID 和客户信息。」[使用ShareAgent对客户和联系人进行业务操作原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:33>)
  可用于支持：客户名称查询的目的。
- 「在线索转换为联系人前，获取系统预生成或预填充的联系人信息，用于字段映射和转换预览。」[使用ShareAgent对客户和联系人进行业务操作原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md:39>)
  可用于支持：联系人转换前取数的用途。

## 可用边界

- 页面标注日期为2026-07-13，不据此判断当前租户的功能开通或授权状态。
- 该页提供CLI名称与业务用途，没有参数、请求/响应字段、错误处理、重试、审批或回滚说明。
- “通常回公海/线索池”保留页面的通常表述，不推导为所有租户与所有对象的强制状态规则。
- 页面没有截图或附件图，不存在本页可观察的界面状态。

## 与已有内容的关系

- [[纷享销客]]：查看产品身份及其他已登记的帮助页来源。

- [[纷享销客ShareAgent]]：登记本页所述客户/联系人数据操作入口与Agent调用Skill的说明。
- [[纷享销客ShareCRM CLI]]：登记本页提及的具名命令行接口及其证据范围。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：说明Agent、通用Skill与CLI的职责边界。
- [[纷享销客客户与线索的公海及线索池操作边界机制]]：区分领取、移出、转移、收回和分配的对象与结果。

## 来源

- 原文：[/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md](/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/d2da-使用ShareAgent对客户和联系人进行业务操作/article.md)；页面标注日期2026-07-13；URL：<https://help.fxiaoke.com/ee88/9e9f/6e07/d2da>。
