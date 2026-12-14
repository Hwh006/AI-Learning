---
type: note
note_type: methodology
title: 纷享销客客户会议Agent管理员配置与验证方法
tags: [纷享销客, 客户会议Agent, 角色授权, 业务功能权限, 互动策略, 术语库配置]
sources: [sources/纷享销客-客户会议Agent帮助页.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-11
---
# 纷享销客客户会议Agent管理员配置与验证方法

> 为销售开通客户会议Agent前，先满足角色与功能权限、业务规则及会议平台条件，再用授权员工账号验证会前预约、会中入口和会后处理链路。

## 适用场景与问题

适用于管理员为员工启用客户会议Agent并维护建议话题、术语库、提示词规则、Agent快捷入口或外勤录音动作。原文要求配置人员拥有角色、业务功能权限和业务规则配置权限；录音、在线会议、实时翻译还可能依赖相应服务已采购或启用。[客户会议Agent帮助页，第 316 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:316>) [客户会议Agent帮助页，第 317 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:317>) [客户会议Agent帮助页，第 320 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:320>)

## 开通角色与会议功能

1. 在角色或权限配置页面找到目标员工，为其配置客户互动Agent角色。[客户会议Agent帮助页，第 342 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:342>) [客户会议Agent帮助页，第 346 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:346>)
2. 根据员工职责分别开放录音或在线会议权限；开放在线会议能力时，还要核对企业的平台版本或必要配置。[客户会议Agent帮助页，第 350 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:350>) [客户会议Agent帮助页，第 351 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:351>)
3. 核对线索、客户、联系人和商机对象下是否按权限显示录音/在线会议入口。角色授权和功能授权影响员工是否可见及使用相应能力。[客户会议Agent帮助页，第 321 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:321>) [客户会议Agent帮助页，第 357 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:357>)

平台前提按需要检查：腾讯会议企业版、商业版或教育版；飞书在纷享连接器完成账号绑定，取飞书妙记还需管理员已授权的飞书企业账号；ZOOM无额外要求；Teams Meeting需微软企业版。[客户会议Agent帮助页，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:87>) [客户会议Agent帮助页，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:88>) [客户会议Agent帮助页，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:89>) [客户会议Agent帮助页，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:90>)

## 配置建议话题

先开放销售话题库和互动策略功能权限。然后维护标准话题名称和内容，建立客户或商机条件策略，配置优先级和话题顺序。优先级数字越小越高；创建互动策略前已经存在的客户或商机需执行“对历史数据生效”。[客户会议Agent帮助页，第 381 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:381>) [客户会议Agent帮助页，第 395 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:395>) [客户会议Agent帮助页，第 414 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:414>) [客户会议Agent帮助页，第 419 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:419>) [客户会议Agent帮助页，第 436 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:436>)

## 配置术语库和提示词规则

术语库维护时重点填写术语名称；批量导入前准备术语名称、术语描述两列并完成字段映射。术语纠偏在会话结束后生效，不改实时录音期间看到的临时转写；系统只调用最近修改的术语库及其最近修改的前200个术语。[客户会议Agent帮助页，第 466 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:466>) [客户会议Agent帮助页，第 473 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:473>) [客户会议Agent帮助页，第 480 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:480>) [客户会议Agent帮助页，第 490 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:490>) [客户会议Agent帮助页，第 492 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:492>)

如预设洞察输出不满足业务需要，再设置提示词规则：选择洞察组件和互动场景，可增加函数条件扩大覆盖的销售记录类型，再选提示词子模板。帮助页所述当时开放组件为全文摘要和互动话题。[客户会议Agent帮助页，第 497 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:497>) [客户会议Agent帮助页，第 513 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:513>) [客户会议Agent帮助页，第 515 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:515>) [客户会议Agent帮助页，第 516 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:516>)

## 配置快捷入口

若要让员工从Agent快速发起录音或在线会议，在目标Agent中编辑快捷功能、添加客户会议入口并保存。若要从外勤窗口快捷录音，则在Web端新建外勤动作，将功能类型设为实时语音；保存后员工可在移动外勤窗口看到录音入口。[客户会议Agent帮助页，第 537 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:537>) [客户会议Agent帮助页，第 541 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:541>) [客户会议Agent帮助页，第 560 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:560>) [客户会议Agent帮助页，第 562 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:562>) [客户会议Agent帮助页，第 571 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:571>)

## 怎么验证

用已授权员工账号登录，逐项检查：

1. 员工可见客户会议Agent入口。
2. 线索、客户、联系人或商机详情页按权限展示录音/在线会议入口。
3. 选择已满足平台条件的会议平台预约测试会议，确认纷享日程和平台预定会议均生成。
4. 创建符合互动策略条件的客户或商机，确认建议话题生成。
5. 发起测试录音，确认结束处理后互动语料经术语库纠偏。
6. 在Agent或外勤窗口检查快捷入口/实时录音动作可见。

以上验证动作来自帮助页的管理员验证清单；若入口缺失，先核角色、功能权限和外勤/Agent配置，不要把菜单可见当作平台预约同步已成功。[客户会议Agent帮助页，第 575 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:575>) [客户会议Agent帮助页，第 580 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:580>) [客户会议Agent帮助页，第 581 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:581>) [客户会议Agent帮助页，第 582 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:582>)

## 失效边界

- 会中辅助与翻译服务可能依赖企业采购/启用；平台版本和授权账号要求不同。[客户会议Agent帮助页，第 320 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:320>)
- 术语库不会修正实时录音期间的临时转写；它只处理会后入库语料。[客户会议Agent帮助页，第 490 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:490>)
- 原文没有说明多策略优先级相同的结果、规则函数错误处理、平台连接失败重试或权限变更生效时延。

## 相关

- [[纷享销客会议建议话题库与互动策略机制]]：维护话题内容、条件和优先级规则。
- [[纷享销客会议术语库的转写纠偏机制]]：查看会后语料纠偏边界。
- [[纷享销客客户会议洞察提示词规则机制]]：配置洞察输出结构。
- [[纷享销客客户会议会前准备、会中辅助与会后跟进方案]]：查看管理员配置如何配合销售会议流程。
- [[纷享销客-客户会议Agent帮助页]]：回查管理员操作路径与截图。

## 图片与界面说明

![角色授权界面列出员工与客户互动Agent角色关联，用于打开员工使用资格。](../assets/fxiaoke-help/客户会议Agent/image-25.png) [客户会议Agent帮助页，第 349 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:349>)

![对象功能权限列表分别列录音和在线会议等能力，授权后对象详情页按权限展示入口。](../assets/fxiaoke-help/客户会议Agent/image-26.png) [客户会议Agent帮助页，第 354 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:354>)

![Agent快捷功能设置页用于添加客户会议操作，保存后由前端入口界面显示。](../assets/fxiaoke-help/客户会议Agent/image-39.png) [客户会议Agent帮助页，第 543 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:543>)

![Agent前端快捷功能区显示新增的会议入口，员工可从此快速发起会议操作。](../assets/fxiaoke-help/客户会议Agent/image-40.png) [客户会议Agent帮助页，第 548 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:548>)

![外勤动作编辑器的功能类型列表选择实时语音；保存后可在移动外勤窗口显示录音动作。](../assets/fxiaoke-help/客户会议Agent/image-41.png) [客户会议Agent帮助页，第 565 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/535e/72b5-客户会议-Agent/article.md:565>)

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-11 | 首版，依据客户会议Agent帮助页整理权限、规则、入口配置与验证方法 | 保存可复用的管理员操作与检查顺序 |
