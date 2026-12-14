---
type: solution
title: 纷享销客服务通工程师首页AI路线与备件准备方案
status: draft
case_origin: 外部
sources: [sources/纷享销客-【26年10月】AI产品更新说明.md, sources/纷享销客工程师助手Agent帮助页-20261014.md]
tags: [纷享销客, 服务通, 工程师首页, AI路线规划, 备件推荐, 现场服务]
---
# 纷享销客服务通工程师首页AI路线与备件准备方案
> 在服务通工程师首页配置路线和备件AI卡片，帮助工程师查看当天工单路线风险并处理备件申请。

## 一、这是什么方案

### 业务场景与痛点

外·[[纷享销客-【26年10月】AI产品更新说明]]。公告中的实例是服务通APP工程师首页新增路线规划与备件推荐卡片。工程师开始工作时要查看当天工单顺序、路线风险和备件准备；公告把功能标记为计划发布。 [【26年10月】AI产品更新说明原文，第 451 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:451>) [【26年10月】AI产品更新说明原文，第 458 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:458>)

提炼：首页卡片把路线判断和备件申领入口放在同一工作入口；路线卡用于安排工单顺序，备件卡可以接入标准申请流程。

### 核心角色与职责

| 角色 | 有据职责 |
|---|---|
| 工程师 | 查看当天路线、风险和备件摘要；按需申领并填写申请原因。 [【26年10月】AI产品更新说明原文，第 468 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:468>) [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>) |
| 管理员 | 在服务通APP自定义视图中配置AI卡片到工程师首页。 [【26年10月】AI产品更新说明原文，第 479 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:479>) |
| 服务通应用配置 | 提供AI路线规划和AI备件推荐组件；备件卡有插件和模式前提。 [【26年10月】AI产品更新说明原文，第 478 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:478>) [【26年10月】AI产品更新说明原文，第 480 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:480>) |

## 二、方案怎么运转

### 业务流程与状态

1. 确认具备现场服务 Agent，并在组件库初始化AI路线规划和AI备件推荐；要用备件卡还需启动备件管理插件并设为高级备件模式。 [【26年10月】AI产品更新说明原文，第 478 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:478>) [【26年10月】AI产品更新说明原文，第 480 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:480>)
2. 管理员在服务通APP自定义视图中把路线卡和符合条件的备件卡配置到工程师首页。 [【26年10月】AI产品更新说明原文，第 479 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:479>)
3. 工程师首次进入首页时卡片自动刷新，显示当日待处理工单路线缩略图、风险提示和待申领备件摘要；工单变化后自动刷新，也可点击重新检查。 [【26年10月】AI产品更新说明原文，第 468 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:468>)
4. 工程师按推荐顺序处理工单；待申领备件从卡片打开标准备件申请主从新建页，补充申请原因后提交。库存满足、已申领补足或无推荐时，卡片显示状态提醒。 [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>) [【26年10月】AI产品更新说明原文，第 472 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:472>)

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 工程师查看当天工单顺序和路线风险 | 路线卡展示路线缩略图和风险提示，支持按推荐顺序处理工单。 [【26年10月】AI产品更新说明原文，第 472 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:472>) |
| 工程师检查缺少备件 | 备件卡最多展示3条待申领摘要并提供立即申领。 [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>) |
| 工程师提交备件申请 | 卡片打开标准备件申请主从新建页，填写原因后提交。 [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>) |
| 工程师确认刷新结果 | 首次进入和待处理工单变化时刷新，也可手动重查。 [【26年10月】AI产品更新说明原文，第 468 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:468>) |
### 数据对象与字段

2026-10-14帮助页进一步说明路线范围为当前工程师今日待处理与最近一周仍待处理的延期工单；卡片变化会在首次进入、工单状态或关联信息变化时更新。备件卡展示名称、规格、个人库存和数量，并在新建页预填可申领项；原文未说明对象关系基数、申请审批或库存预留规则。[工程师助手Agent帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:61>) [工程师助手Agent帮助页原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:66>) [工程师助手Agent帮助页原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:50>) [工程师助手Agent帮助页原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:52>)

公告提到今日待处理工单、路线以及标准备件申请主从新建页；未给出对象字段、工单与备件关系基数、申请审批状态或库存预留规则。 [【26年10月】AI产品更新说明原文，第 468 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:468>) [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>)

## 三、边界与保障

### 异常与逆向流程

帮助页补充：无符合条件工单时提示无需生成路线；定位、地址或实时路况不可用时提示风险或降级。库存满足、申请已补足或无推荐时，卡片只显示状态提示。只打开标准申请新建页不创建申请单，用户补齐必填信息并提交后才形成申请。[工程师助手Agent帮助页原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:53>) [工程师助手Agent帮助页原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:55>) [工程师助手Agent帮助页原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/3199-工程师助手Agent/article.md:68>)

备件卡可能处于待申领、库存已满足、已申领补足或无推荐状态。仅有待申领内容时才按卡片入口提交申请。 [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>)

### 系统协作与边界

功能面向服务通APP首页，依赖现场服务 Agent；备件卡还要求备件管理插件启用且为高级备件模式。不满足时，组件在库可见但置灰、不可拖入首页。 [【26年10月】AI产品更新说明原文，第 478 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:478>) [【26年10月】AI产品更新说明原文，第 480 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:480>)

### AI 能力与评估

公告将工单路线建议和备件推荐标为AI能力，但未说明是否采用大模型、具体模型类型或路线规划模型承担的计算环节。工程师核对建议、按路线执行并决定是否申领。公告未描述评测指标、输入数据质量或人工反馈闭环。公告标记计划发布，不能据此推断当前所有租户均已上线。 [【26年10月】AI产品更新说明原文，第 451 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:451>) [【26年10月】AI产品更新说明原文，第 468 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:468>) [【26年10月】AI产品更新说明原文，第 470 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/9ed0-【26年10月】AI产品更新说明/article.md:470>)

![工程师首页备件推荐卡片](../assets/fxiaoke-help/engineer-assistant-3199/image-01.png)

画面可见备件推荐卡的待申领条目与申领入口；不显示最终提交回执。

![助手对话路线与备件计划结果](../assets/fxiaoke-help/engineer-assistant-3199/image-02.png)

画面展示对话返回的路线范围、地址提示和备件清单；它不是首页路线地图卡截图。

## 四、怎么落地、还缺什么

### 待确认清单

- 当前租户的发布状态和版本是什么，公告的计划发布项是否已上线？
- 路线卡的拥堵/超时风险使用什么数据、刷新频率和阈值？
- 备件推荐与库存、工单和申请单的字段映射是什么？
- 申请提交后是否需要审批，失败或库存变化时如何回退？

### 相关
- [[纷享销客工程师助手Agent]]
- [[纷享销客服务通工程师助手的工单阶段AI协同方案]]
- [[纷享销客服务通工单阶段AI洞察机制]]

- [[纷享销客工程师首页待处理路线规划机制]]
- [[纷享销客工程师首页备件推荐与申领状态机制]]
- [[纷享销客工程师助手Agent帮助页-20261014]]
- [[纷享销客服务通]]
- [[纷享销客AI会议记录明细工作流触发机制]]
- [[纷享销客]]
