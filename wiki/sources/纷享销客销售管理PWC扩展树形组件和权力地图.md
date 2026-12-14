---
type: source
title: 纷享销客销售管理PWC扩展树形组件和权力地图
source_path: raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md
sha256: f2c3d55ea3406f8baaa68e3a5d52a2db8f6a1e6d6197bc71c8fd1ee3eda8c36a
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: ingested
tags: [纷享销客, PWC, 权力地图, 树形组件, 图谱布局, 节点样式, 交互事件]
---
# 纷享销客销售管理PWC扩展树形组件和权力地图

> 本页整理官方帮助中心对PWC图谱组件扩展点、适用条件、验证与回退要求的说明。页面标注日期为2026-09-18。

## 素材信息

- 页面标注日期：2026-09-18
- 来源：[纷享销客帮助中心：PWC扩展树形组件和权力地图](https://help.fxiaoke.com/94b2/2e36/3817/6890)
- 原文：[PWC扩展树形组件和权力地图，第 1 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:1>)
- 原文SHA-256：`f2c3d55ea3406f8baaa68e3a5d52a2db8f6a1e6d6197bc71c8fd1ee3eda8c36a`

## 核心观点

- 页面把范围限定为通过PWC插件定制图谱布局、节点样式和交互事件；客户联系人权力地图和树形组件用于呈现层级关系，标准组件已有预置布局和节点样式，企业有特定展示或交互要求时才由PWC接管相关配置。[PWC扩展树形组件和权力地图，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:9>) [PWC扩展树形组件和权力地图，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:13>)
- 页面面向实施和开发人员，标注适用版本为9.9.0及以上且已全网发布，适配Web、App和第三方H5，并要求先在测试环境验证当前组件版本。以上是页面标注，不证明某个租户实际购买、开通或当前可用。[PWC扩展树形组件和权力地图，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:19>) [PWC扩展树形组件和权力地图，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:20>) [PWC扩展树形组件和权力地图，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:21>) [PWC扩展树形组件和权力地图，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:22>)
- 三类扩展点分别是：`processGraphOptions`调整图谱基础布局，如方向和节点间距；`processNodeConfig`调整节点样式，如边框颜色、线宽和填充色；`processAddEvent`绑定自定义交互事件，如监听自定义区域点击。[PWC扩展树形组件和权力地图，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:28>) [PWC扩展树形组件和权力地图，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:29>) [PWC扩展树形组件和权力地图，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:30>)
- 示例中布局方向设置为`LR`，`getVGap`示例返回60；节点样式示例设置描边色、线宽2和填充色；事件示例监听`custom-shape:click`。这些是代码示例的参数值，不代表推荐默认值或当前组件配置。[PWC扩展树形组件和权力地图，第 34 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:34>) [PWC扩展树形组件和权力地图，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:40>) [PWC扩展树形组件和权力地图，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:41>) [PWC扩展树形组件和权力地图，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:45>) [PWC扩展树形组件和权力地图，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:53>)
- 验证按测试环境加载、检查布局与样式、触发事件、分别核对Web/App/H5进行；若插件影响展示或交互，页面要求停用插件或恢复上一个已验证实现，恢复后重新验证三类终端。[PWC扩展树形组件和权力地图，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:63>) [PWC扩展树形组件和权力地图，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:64>) [PWC扩展树形组件和权力地图，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:65>) [PWC扩展树形组件和权力地图，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:66>) [PWC扩展树形组件和权力地图，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:72>)
- 页面明确示例仅说明配置思路，实际接口和上下文参数以当前PWC环境为准；没有给出这些函数参数的数据结构或接口契约。[PWC扩展树形组件和权力地图，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:68>)

## 证据摘录

- 「通过 PWC 插件定制图谱布局、节点样式与交互事件。」[PWC扩展树形组件和权力地图，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:9>)〔§概述〕
  可用于支持：本篇的扩展主题。
- 「标准组件使用预置的布局和节点样式。」[PWC扩展树形组件和权力地图，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:13>)〔§能力说明〕
  可用于支持：标准组件已有默认布局和节点样式，PWC用于特定定制需求。
- 「将布局改为从左到右，调整节点间距」[PWC扩展树形组件和权力地图，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:28>)〔§可扩展内容〕
  可用于支持：processGraphOptions的布局用途示例。
- 「设置边框颜色、线宽和填充色」[PWC扩展树形组件和权力地图，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:29>)〔§可扩展内容〕
  可用于支持：processNodeConfig的节点样式用途示例。
- 「监听自定义区域的点击事件」[PWC扩展树形组件和权力地图，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:30>)〔§可扩展内容〕
  可用于支持：processAddEvent的交互事件用途示例。
- 「请先在测试环境验证当前组件版本。」[PWC扩展树形组件和权力地图，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:22>)〔§开始之前〕
  可用于支持：开始扩展验证前的环境要求。
- 「分别验证 Web、App 和 H5。」[PWC扩展树形组件和权力地图，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:66>)〔§验证方法〕
  可用于支持：跨终端验收覆盖范围。
- 「如果插件影响图谱展示或交互，请先停用对应插件，或恢复上一个已验证的实现。」[PWC扩展树形组件和权力地图，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:72>)〔§如何撤销扩展〕
  可用于支持：展示或交互受影响时的撤销路径。

## 素材的可用边界

该帮助页说明三个扩展接口的大致作用，并给出配置示例；没有定义函数参数、`context`结构、组件版本兼容矩阵、代码发布流程或租户具体开通状态。不要把示例值当默认值，也不要据此假定某租户已启用PWC。原文列出相关的组织架构组件、联系人权力地图组件和对象关系参考，但本页不据未读取的链接补写其内容。[PWC扩展树形组件和权力地图，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:68>) [PWC扩展树形组件和权力地图，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:75>) [PWC扩展树形组件和权力地图，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:76>) [PWC扩展树形组件和权力地图，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/94b2/2e36/3817/6890-PWC扩展树形组件和权力地图/article.md:77>)

## 相关知识

- [[纷享销客PWC图谱布局节点样式与交互扩展机制]]：分别解释三类扩展点职责。
- [[纷享销客PWC图谱扩展实施验证与回退方法]]：查看配置后的检查与回退方法。
- [[纷享销客PWC行业样板页面HTML组件挂载方案]]：区分图谱组件内部扩展与HTML组件注册/页面挂载。
- [[纷享销客]]：查看产品身份及已核读帮助来源。
