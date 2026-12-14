---
type: solution
title: 纷享销客PWC行业样板页面HTML组件挂载方案
status: draft
case_origin: 外部
sources: [sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, PWC, Vibe Coding, HTML组件, 行业样板间, 页面设计器]
---
# 纷享销客PWC行业样板页面HTML组件挂载方案
> 把PWC Vibe Coding形成的行业样板界面注册为HTML组件，并按目标页面类型挂载到纷享销客页面设计器。

## 一、这是什么方案

### 业务场景与痛点

外·[[纷享销客-【26年10月】AI产品更新说明]]。公告描述华东行业样板间页面基于PWC Vibe Coding，目标包括对象页面、应用页面、自定义页面和站点门户；更新让HTML组件进入这些页面设计器。 [【26年10月】AI产品更新说明原文，第 556 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:556>) [【26年10月】AI产品更新说明原文，第 560 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:560>)

提炼：把组件注册和页面挂载拆成两个配置环节，并按终端与设计器类型限制组件可用位置。

### 核心角色与职责

公告未给出具名实施角色。以下是按产品配置步骤归纳的职责建议，不是原文明示岗位：配置操作方登记HTML组件，页面配置操作方选择目标设计器并完成挂载。 [【26年10月】AI产品更新说明原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:570>) [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>)

## 二、方案怎么运转

### 业务流程与状态

1. 后台新建自定义组件时选择HTML类型，并配置支持的终端和页面设计器类型。 [【26年10月】AI产品更新说明原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:570>)
2. 打开对象页、应用页、自定义页或站点门户设计器，隐藏不需要的组件。 [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>)
3. 将HTML组件拖入目标画布并保存；在目标终端检查组件显示。 [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>)

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 配置操作方（公告未指明岗位） | 自定义组件管理提供HTML类型、终端和页面设计器类型配置。 [【26年10月】AI产品更新说明原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:570>) |
| 页面配置操作方（公告未指明岗位） | 多种页面设计器提供组件库和画布。 [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>) |
| 页面配置操作方（公告未指明岗位） | 拖动组件加入画布，可隐藏不需要的组件。 [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>) |
### 数据对象与字段

原文只说明HTML组件和终端/设计器类型，没有提供组件对象结构、代码包字段、组件版本或数据绑定契约。 [【26年10月】AI产品更新说明原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:570>)

## 三、边界与保障

### 异常与逆向流程

目标终端或设计器类型必须在组件配置范围内；公告未描述类型不匹配、挂载失败或撤销流程。 [【26年10月】AI产品更新说明原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:570>) [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>)

### 系统协作与边界

PaaS页面设计器承担组件登记与挂载；PWC Vibe Coding是公告举出的行业样板开发背景。没有依据描述PWC与纷享销客间的代码发布接口、认证或运行时协作协议。 [【26年10月】AI产品更新说明原文，第 556 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:556>) [【26年10月】AI产品更新说明原文，第 560 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:560>) [【26年10月】AI产品更新说明原文，第 574 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:574>)

## 四、怎么落地、还缺什么

### 待确认清单

- HTML组件发布前如何审核代码并隔离外部请求？
- 同一组件是否允许多个终端和页面类型，类型不兼容如何提示？
- 行业样板页面如何绑定租户数据和权限？
- PWC生成组件的交付格式、版本管理及回滚步骤是什么？

### 相关

- [[纷享销客PaaS自定义HTML组件的终端与页面挂载机制]]
- [[纷享销客AI生成PWC应用接入主导航方案]]
- [[纷享销客对象列表页AI产物组件关联与展示机制]]
- [[纷享销客]]
