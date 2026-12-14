---
type: concept
title: 纷享销客客群CRM更新订阅与推送机制
concept_type: 机制
sources: [sources/纷享销客-企信接入AI：智能协作的新时代-20250704.md]
status: draft
tags: [纷享销客, 客群助手, CRM更新订阅, 客户信息推送, 业务提醒, 感兴趣成员]
---
# 纷享销客客群CRM更新订阅与推送机制

> 说明客群中如何订阅CRM客户业务变化，以及帮助页所述的通知范围和自动客户关联边界。

## 是什么

这是2025-07-04帮助页所描述的客群消息订阅功能：成员从业务信息类型列表中选择关注内容并保存以激活订阅；帮助页以新增客户沟通记录或更新销售进度为例，说明对该客户感兴趣的成员会收到提示。截图还显示当前客群自动关联客户且不可修改，但它没有说明关联的匹配规则。[企信接入AI帮助页原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:93>) [企信接入AI帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:94>) [企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

## 有什么用

它让客群成员在选择关注的CRM业务信息类型后，通过群助手获得客户更新通知。该能力处理的是CRM变化的订阅和推送，与成员主动@助手或选择群消息生成销售记录的操作不同。[企信接入AI帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:94>) [企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

## 怎么运作

1. 客群关联一个客户；截图说明该关联由系统自动建立并不可修改。文章没有解释自动关联依据，不能据此推断群的绑定、换绑或数据权限规则。[企信接入AI帮助页原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:96>)
2. 成员进入消息订阅设置，从列表中选择关注的业务信息类型并保存；原文明确点击保存会激活订阅。[企信接入AI帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:94>)
3. 当特定客户新增沟通记录或销售进度更新时，页面举例称所有对该客户感兴趣的成员都会收到提示。页面用语是“第一时间”，但没有量化时延或服务等级。[企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

![消息订阅设置页显示关联客户和部分业务信息类型复选项，并提示客群自动关联客户不可修改。](../assets/fxiaoke-help/ee88-b00d-4af4/image-09.png)
> 截图可见更换负责人、新建销售记录、关联联系人、新建营销推广来源、新建商机2.0、新建可售客户等选项，以及自动关联客户不可修改的提示；画面未呈现完整列表。[企信接入AI帮助页原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:96>)

![群助手向客群推送新增销售记录通知，卡片中含关联业务数据和字段内容。](../assets/fxiaoke-help/ee88-b00d-4af4/image-10.png)
> 截图以一条新增销售记录通知展示CRM记录内容和关联字段；示例数据仅是画面内容。[企信接入AI帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:100>)

## 怎么用

- 成员需要关注某一客群关联客户的CRM变化时，进入消息订阅设置，选择列表中实际提供的类型后保存。确认保存成功后再判断订阅是否启用；原文未说明是否有单独的成功状态。[企信接入AI帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:94>)
- 解读接收对象时，应保留“对该客户感兴趣的成员”这一帮助页表述。材料没有解释兴趣关系如何建立、哪些成员能查看客户资料或成员是否可自行退订，不将接收范围写成全体群成员。[企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

## 适用场景

适用于客群成员关注指定CRM业务信息类型，并了解帮助页所述更新事件与通知范围。配置消息订阅的是CRM变化提醒；群与客户如何绑定、客户详情展示条件属于另一机制，见[[纷享销客企微群聊客户详情绑定与展示机制]]。[企信接入AI帮助页原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:96>) [企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

## 容易混的点

- “所有对该客户感兴趣的成员”不等于“群内所有成员”。帮助页未说明成员兴趣状态来自何处，不能将截图上的订阅设置误读为面向全群的广播规则。[企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)
- 客群自动关联客户与订阅某类客户更新是两个层次：前者描述群所关联的客户，后者由成员选择信息类型并保存。现有群客户详情概念说明群级绑定和群友绑定的区别；它不解释本篇截图中自动关联的算法。[企信接入AI帮助页原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:96>)
- 群聊中的消息卡片可见性与更新通知范围也不是一条规则：群助手@回复卡片全群可见、操作按钮仅发起人可见，见[[纷享销客企信群助手的配置与群内交互边界]]；本页通知范围以“对该客户感兴趣的成员”为准。[企信接入AI帮助页原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:50>) [企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

## 失效边界

本说明仅复述页面标注日期为2025-07-04的帮助内容，不代表当前租户设置、现行订阅类型或通知行为。帮助页没有披露自动客户关联规则、兴趣成员的判定来源、订阅撤销入口、触发去重、消息失败重试或推送延迟；“第一时间”是原文描述，不是量化时限。[企信接入AI帮助页原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:4>) [企信接入AI帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:94>) [企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-企信接入AI：智能协作的新时代-20250704]]；[企信接入AI帮助页原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:93>) [企信接入AI帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:94>) | 客群消息订阅设置中选择业务信息类型并保存激活。 | EXTRACTED |
| [企信接入AI帮助页原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:98>) | 新增沟通记录、销售进度更新及对该客户感兴趣成员接收提示的帮助页示例。 | EXTRACTED |
| [企信接入AI帮助页原文，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:96>) | 截图显示订阅类型列表及自动关联客户不可修改提示。 | OBSERVED |
| [企信接入AI帮助页原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/b00d/4af4-企信接入AI：智能协作的新时代/article.md:100>) | 更新推送卡片中显示关联业务数据和字段。 | OBSERVED |

## 相关

- [[纷享销客-企信接入AI：智能协作的新时代-20250704]]：回查订阅说明与截图。
- [[纷享销客企信群助手的配置与群内交互边界]]：查看群助手配置、@调用及卡片可见性规则。
- [[纷享销客企微群聊客户详情绑定与展示机制]]：区分群—客户详情绑定展示和订阅推送。
- [[纷享销客AI PaaS]]：回查企信群助手所引用的AI PaaS业务助手说明。
- [[纷享销客]]：回查帮助中心来源索引。
