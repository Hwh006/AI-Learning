---
type: solution
title: 纷享销客AI生成PWC应用接入主导航方案
status: draft
case_origin: 外部
sources: [sources/纷享销客-【26年10月】AI产品更新说明.md]
tags: [纷享销客, PWC应用, VUE应用组件, 主导航, 应用发布, 租户配置]
---
# 纷享销客AI生成PWC应用接入主导航方案
> 将PWC Vibe Coding生成的界面作为VUE应用组件创建PWC应用，再配置到租户或个人主导航供前台运行。

## 一、这是什么方案

### 业务场景与痛点

外·[[纷享销客-【26年10月】AI产品更新说明]]。公告描述行业样板间需要把PWC Vibe Coding界面作为引用挂到主频道，形成代码包生成、独立管理发布、进入统一候选池、配置主导航并前台运行的接入链路。 [【26年10月】AI产品更新说明原文，第 591 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:591>)

提炼：先创建并登记VUE组件，再创建PWC应用并配置导航，能区分可运行组件和面向使用者的应用入口。

### 核心角色与职责

公告未列出具体岗位名称。按操作可区分应用创建/维护和主导航配置两个环节；企业实施时需自行明确责任人，不能把建议分工当作原文事实。

## 二、方案怎么运转

### 业务流程与状态

1. 在新建自定义组件菜单创建VUE应用类型组件。 [【26年10月】AI产品更新说明原文，第 603 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:603>)
2. 在应用列表新建PWC应用，选择VUE应用组件，填写名称、图标、功能介绍和适用范围。 [【26年10月】AI产品更新说明原文，第 607 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:607>)
3. PWC应用新建后进入主导航配置；前台通过主导航运行应用。 [【26年10月】AI产品更新说明原文，第 611 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:611>)

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 配置人员登记组件 | 自定义组件管理创建VUE应用类型组件。 [【26年10月】AI产品更新说明原文，第 603 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:603>) |
| 配置人员创建PWC应用 | 选择VUE组件并编辑名称、图标、介绍和适用范围。 [【26年10月】AI产品更新说明原文，第 607 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:607>) |
| 租户或个人配置导航 | 新建PWC应用进入主导航配置。 [【26年10月】AI产品更新说明原文，第 611 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:611>) |
| 使用者打开应用 | 前台通过主导航统一运行。 [【26年10月】AI产品更新说明原文，第 591 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:591>) [【26年10月】AI产品更新说明原文，第 611 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:611>) |
### 数据对象与字段

公告涉及VUE应用组件、PWC应用及主导航配置，并描述应用名称、图标、功能介绍和适用范围；未定义对象关系、权限字段或配置数据结构。 [【26年10月】AI产品更新说明原文，第 607 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:607>) [【26年10月】AI产品更新说明原文，第 611 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:611>)

## 三、边界与保障

### 异常与逆向流程

未创建VUE组件或PWC应用前不能配置主导航；公告未说明导航配置失败、权限不足或组件下架后如何处理。 [【26年10月】AI产品更新说明原文，第 603 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:603>) [【26年10月】AI产品更新说明原文，第 607 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:607>) [【26年10月】AI产品更新说明原文，第 611 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:611>)

### 系统协作与边界

PWC/Vibe Coding负责样板界面生成；纷享销客自定义组件和主导航承担应用登记、范围配置及前台入口。未提供代码包接口、部署或发布协议，不补写系统间契约。 [【26年10月】AI产品更新说明原文，第 591 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:591>) [【26年10月】AI产品更新说明原文，第 603 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:603>) [【26年10月】AI产品更新说明原文，第 611 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:611>)

## 四、怎么落地、还缺什么

### 待确认清单

- PWC代码包的导入格式和版本如何与VUE应用组件对应？
- “适用范围”支持哪些租户或角色粒度，导航如何受权限控制？
- 应用更新或撤销后已配置的主导航如何同步？
- 前台运行失败时由哪个系统保留错误状态和回退版本？

### 相关

- [[纷享销客PaaS自定义HTML组件的终端与页面挂载机制]]
- [[纷享销客PWC行业样板页面HTML组件挂载方案]]
- [[纷享销客]]
