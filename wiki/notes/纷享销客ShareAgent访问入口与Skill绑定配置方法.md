---
type: note
note_type: methodology
title: 纷享销客ShareAgent访问入口与Skill绑定配置方法
tags: [纷享销客, ShareAgent, 角色配置, Agent入口, 主导航, Skill绑定, 权限核验]
sources: [wiki/sources/纷享销客-ShareAgent管理员配置指南-20260810.md, wiki/sources/纷享销客-ShareAgent常见问题-20260810.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客ShareAgent访问入口与Skill绑定配置方法

> 面向需要配置或排查ShareAgent访问的管理员：按角色授权、端侧入口和Skill列表三处证据分别核对；具体租户结果仍以实际界面为准。

## 适用场景与问题

当用户反馈找不到ShareAgent或看不到预期Skill时，可按帮助页提供的配置对象分层核对：业务功能权限中的ShareAgent角色、主导航入口，以及后台绑定Skill后用户输入框中的列表。该帮助页标注日期为2026-08-10，没有给出所有租户通用的许可条件、导航发布流程或Skill执行协议。[ShareAgent管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:4>)

## 先核ShareAgent角色人员

1. 在管理后台的业务功能权限中找到ShareAgent角色，确认目标使用人员是否已添加。帮助页称该角色原名为销售助理Agent；截图可见角色描述、功能许可字段及人员列表。列表里的姓名只属于截图画面，不据此确认任何租户当前成员。[ShareAgent管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:13>)

![ShareAgent角色信息和员工列表](../assets/fxiaoke-help/3fea/image-01.png)

该图中角色名、描述、所属分组和功能许可字段用于定位角色配置区域；员工列表用于核查被添加的对象。页面没有解释功能许可字段是否需额外开通或如何判定许可状态，遇到权限问题应以管理员实际配置和企业许可信息核实。

## 分开核对Web主导航设置和入口展示

1. 帮助页给出的用户侧入口是Web主导航“更多”中的Agent；先在用户端按该位置查找。[ShareAgent管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:19>)
2. 若需核对管理后台Web主导航模板，可在模板列表确认表格中的主导航应用、模板优先级和适用范围字段；截图提供这些字段的位置，但没有解释优先级算法或适用范围的匹配规则。[ShareAgent管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:25>)

![Web主导航模板列表字段](../assets/fxiaoke-help/3fea/image-04.png)

新建模板的截图把“更多应用”和“主导航应用”分列，示例中Agent位于主导航应用列。它可用来核对布局界面中的Agent位置；页面没有展示完整保存按钮或发布结果，不要把“截图中选择了Agent”当成配置已保存。[ShareAgent管理员配置指南原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:27>)

![Web主导航配置中Agent的示例位置](../assets/fxiaoke-help/3fea/image-05.png)

帮助页另展示用户个人设置中的纵向/横向导航布局和主导航应用选择界面。该个人设置界面与管理后台模板列表不同，材料没有说明两者如何覆盖或同步；排查时按当前用户实际看到的页面记录，不将两者当作同一配置入口。[ShareAgent管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:23>)

## 按界面观察App导航

App主导航配置截图中可见企信、待办、CRM和Agent项目，并标注最多展示8个应用；更多应用可在移动端“应用”中查看。可以据此核对截图所示菜单位置与提示，但帮助页没有用正文说明App端具体配置步骤，也没有证明当前用户的导航状态。[ShareAgent管理员配置指南原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:29>)

![App主导航中的Agent入口和最多展示8个应用提示](../assets/fxiaoke-help/3fea/image-06.png)

## 核对Skill绑定列表

常见问题页还说明，斜杠列表同时展示用户自己创建的Skill和系统管理员在后台绑定到ShareAgent的Skill。选择列表项后即可使用；这只说明列表的两类来源和选择动作，不代表Skill执行一定成功。[ShareAgent常见问题原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/8089-ShareAgent-常见问题/article.md:13>)

管理员可在后台绑定ShareAgent Skill，帮助页称用户可在指定Skill模式下调用。用户在ShareAgent输入框输入“/”后，可以核对管理员绑定的Skill列表是否出现。此步骤只能验证列表可见性，原文没有说明绑定入口位置、列表筛选条件或输入斜杠后自动执行Skill。[ShareAgent管理员配置指南原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:33>) [ShareAgent管理员配置指南原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/ccd1/3fea-ShareAgent-管理员配置指南/article.md:35>)

## 结果判断与失效边界

- 角色已添加但Web入口仍不可见：分别记录用户角色、查看端、主导航入口位置和当前管理后台模板。不要仅凭角色名单推断导航模板已生效。
- App入口问题：参考App截图说明当前帮助页展示的控件和菜单，另外核实租户当前设置；图中的“最多8个应用”不证明每个账号或版本均适用。
- Skill列表未出现：可将“管理员绑定后用户输入/可看到列表”作为帮助页检查点；具体绑定菜单、技能发布状态、调用失败原因及授权规则均未提供，需另查当前界面或产品说明。
- 以上操作口径来自页面标注日期为2026-08-10的帮助页，不证明当前租户状态。页面也没有说明主导航模板保存、生效、适用范围优先级或权限变更后的刷新时机。

## 相关

- [[纷享销客ShareAgent角色授权与主导航入口机制]]：理解角色人员和入口显示的帮助页机制。
- [[纷享销客ShareAgent的意图驱动CRM对象操作机制]]：查看Skill如何被ShareAgent用于CRM对象操作；本篇只补后台绑定与列表可见入口。
- [[纷享销客ShareAgent]]：查看ShareAgent其他已核实入口与帮助页事实。
- [[纷享销客]]：回查纷享销客产品和帮助资料索引。
- [[纷享销客-ShareAgent管理员配置指南-20260810]]：回查原文、图注和截图观察。
- [[纷享销客-ShareAgent常见问题-20260810]]：核对用户自建与管理员绑定Skill的列表范围。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 整理角色人员、Web/App入口与Skill列表核对方法 | 首次整理；只按帮助页实际给出的操作和截图界面描述 |
