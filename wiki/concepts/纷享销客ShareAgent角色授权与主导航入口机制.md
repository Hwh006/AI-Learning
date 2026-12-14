---
type: concept
concept_type: 机制
title: 纷享销客ShareAgent角色授权与主导航入口机制
sources: [wiki/sources/纷享销客-ShareAgent管理员配置指南-20260810.md, wiki/sources/纷享销客-ShareAgent常见问题-20260810.md]
status: draft
tags: [纷享销客, ShareAgent, 业务功能权限, 角色授权, Web主导航, App主导航, Agent入口]
---
# 纷享销客ShareAgent角色授权与主导航入口机制

> ShareAgent角色人员配置与主导航入口配置分别控制用户授权和入口呈现；帮助页未给出完整许可矩阵或租户状态。

## 是什么

这是帮助页标注日期为2026-08-10所描述的ShareAgent访问配置：管理员在业务功能权限中找到ShareAgent角色并添加人员；帮助页称有权限的人员可在Web端主导航“更多”看到Agent入口。截图还展示管理后台的Web主导航模板和App主导航配置界面。页面没有说明完整授权条件、导航模板发布和生效关系。[ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>) [ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>)

## 有什么用

该区分用于排查“用户没有权限”与“用户找不到入口”这两类问题：先确认目标用户是否属于ShareAgent角色，再看Web端主导航的Agent入口位置；二者是本页分别记录的权限配置和页面入口信息，帮助页没有证明这构成所有租户都适用的完整授权链路。[ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>) [ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>)

## 怎么运作

### 角色授权

帮助页将第一步写为在业务功能权限中找到ShareAgent角色并添加人员，同时括注该角色的原名为“销售助理Agent”。角色截图可见角色名称、描述、功能许可字段和员工列表，箭头指向ShareAgent角色；画面没有说明许可字段的开通条件或实际人员名单，因此不将其解读为账号许可规则。[ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>)

![业务功能权限中ShareAgent角色的描述和员工管理列表](../assets/fxiaoke-help/3fea/image-01.png)

### Web主导航入口

另一篇页面标注日期为2026-08-10的常见问题页补充：有权限用户可在Web端主导航“更多”看到Agent入口；如果看不到，帮助页建议联系企业管理员在业务功能权限中分配ShareAgent角色。该FAQ给出入口不可见时的处理动作，但没有完整许可矩阵，也不证明当前租户已分配角色。[ShareAgent常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:9>)

帮助页正文称有权限的人员可以在Web端主导航“更多”中看到Agent入口。截图观察到管理后台存在Web主导航模板列表，包含适用范围、主导航应用、模板优先级等字段；新建模板界面把“更多应用”和“主导航应用”分栏，可将Agent列在主导航应用中。截图能说明管理界面控件与示例列表，不足以推出模板优先级、适用范围匹配或保存发布规则。[ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>) [ShareAgent管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:25>) [ShareAgent管理员配置指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:27>)

![Web主导航模板列表及适用范围、优先级字段](../assets/fxiaoke-help/3fea/image-04.png)

![Web主导航配置中的Agent应用项](../assets/fxiaoke-help/3fea/image-05.png)

同一组图片还显示用户个人设置中的纵向/横向导航布局和“更多应用”/“主导航应用”选择区。该设置界面与管理后台模板页面是不同截图；帮助页未解释两者的管理关系或各自生效范围，不应合并描述为单一配置步骤。[ShareAgent管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:23>)

### App主导航截图观察

App配置截图中，主导航应用列表列有企信、待办、CRM和Agent；界面文字提示主导航最多展示8个应用，其他应用可在移动端“应用”中查看。这里仅记录该张截图中的菜单与提示，不推断用户当前App布局或普遍配置规则。[ShareAgent管理员配置指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:29>)

![App主导航配置中Agent的位置及最多展示8个应用提示](../assets/fxiaoke-help/3fea/image-06.png)

## 怎么用

当用户反馈Agent入口不可见时，按两个核对点分开查：

1. 在业务功能权限中定位ShareAgent角色并确认目标人员是否被添加；不要把截图里的示例员工当作当前租户配置。[ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>)
2. 若检查Web端，按帮助页说明从主导航“更多”寻找Agent；如需核对管理后台模板，检查Web主导航模板列表和应用配置截图中的控件，但该帮助页未给出保存、发布或适用范围匹配步骤。[ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>) [ShareAgent管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:25>) [ShareAgent管理员配置指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:27>)
3. App端只按当前帮助页截图观察主导航Agent项和显示数量提示；若要确认具体用户当前App配置，需核对该租户实际界面。[ShareAgent管理员配置指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:29>)

具体管理员检查步骤见[[纷享销客ShareAgent访问入口与Skill绑定配置方法]]；Skill绑定和用户输入框中查看绑定列表另见[[纷享销客ShareAgent的意图驱动CRM对象操作机制]]。

## 适用场景

用于了解ShareAgent角色授权与Web/App主导航入口的产品帮助页口径，或形成排查入口可见性时的核对顺序。该页不回答用户的Agent执行权限、数据权限或具体租户License状态。

## 容易混的点

- 角色授权与入口呈现是分别出现的配置内容；“有权限”是Web入口描述中的条件，但帮助页没有给出完整充分条件或角色—License映射表。
- 用户个人设置的导航布局截图与管理后台的Web主导航模板截图不是同一个界面；文档未说明模板是否覆盖个人设置或如何优先匹配。
- “原销售助理Agent”是帮助页对角色名称的括注；不能仅凭名称将所有销售助理Agent能力视为与ShareAgent完全同一对象。
- 管理员绑定Skill及用户按“/”查看列表属于另一类配置入口，不等同于角色授权或主导航显示，也不支持推断Skill执行协议。[ShareAgent管理员配置指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:33>) [ShareAgent管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:35>)

## 失效边界

页面标注日期为2026-08-10，不能证明当前租户的角色分配、Web/App主导航状态或功能可用性。原文未提供角色许可条件、导航配置完整点击路径、保存/发布和生效时机、模板范围优先级算法、App端操作步骤或权限异常处理。截图中的“最多展示8个应用”只作为App界面的观察记录。[ShareAgent管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:4>) [ShareAgent管理员配置指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:29>)

## 来源与证据

| 来源与位置 | 支持的说法 | 置信度 |
|---|---|---|
| [[纷享销客-ShareAgent管理员配置指南-20260810]]；[ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>) | 在业务功能权限中的ShareAgent角色下添加人员；帮助页括注原角色名为销售助理Agent。 | EXTRACTED；页面标注日期为2026-08-10。 |
| [[纷享销客-ShareAgent管理员配置指南-20260810]]；[ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>) | 帮助页称有权限用户可在Web端主导航“更多”看到Agent入口。 | EXTRACTED；不代表租户当前权限。 |
| [[纷享销客-ShareAgent常见问题-20260810]]；[ShareAgent常见问题原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:9>) | FAQ建议入口不可见时联系企业管理员，在业务功能权限中分配ShareAgent角色。 | EXTRACTED；页面日期2026-08-10，不代表当前租户角色状态。 |
| [[纷享销客-ShareAgent管理员配置指南-20260810]]；[ShareAgent管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:25>) [ShareAgent管理员配置指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:27>) [ShareAgent管理员配置指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:29>) | Web/App导航配置界面与示例菜单观察，不推导租户当前配置或完整发布流程。 | OBSERVED；图片按原文顺序逐张核读。 |

## 相关

- [[纷享销客ShareAgent访问入口与Skill绑定配置方法]]：按管理员角色、主导航和Skill列表核对入口。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：阅读ShareAgent Skill与CRM对象操作分工；本页帮助只增加绑定列表入口证据。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：区分ShareAgent的角色/入口权限与Agent Studio的SubAgent发现描述。
- [[纷享销客ShareAgent]]：查看具名产品对象及已核读资料。
- [[纷享销客]]：查看纷享销客产品和帮助来源索引。
- [[纷享销客-ShareAgent管理员配置指南-20260810]]：回查原文和实际截图。
- [[纷享销客-ShareAgent常见问题-20260810]]：回查入口不可见时建议的管理员处理动作。
