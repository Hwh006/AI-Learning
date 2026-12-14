---
type: solution
title: 合同条款Wiki与法律简报设计方案
sources: [sources/2026-11-07-Anthropic智能体记忆组件与Dreaming研究.md]
status: draft
tags: ["合同条款", "Wiki", "法律简报"]
case_origin: 外部
---

# 合同条款Wiki与法律简报设计方案

> 在LAB收购模拟中，以每合同一页、每页单Agent和逐字条款引用构建Wiki，再生成受事实标准评分的法律简报，避免共享条款表丢失关键内容。

## 一、这是什么方案

### 业务场景与痛点

外·Anthropic在LAB benchmark的公司收购模拟中提供合同集合，要求简报准确描述条款；初版多Agent并写共享provisions.md，摘要失真且后写覆盖前写，生成简报只纳入41/57事实（72%）。这是公开评测案例，不是用户项目或法律服务上线记录。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

### 核心角色与职责

| 角色 | 职责 | 产物 |
|---|---|---|
| Claude构建Agent | 按分配合同读原文，独写相应页并逐字引用 | 单合同Wiki页 |
| 反思/重建过程中的Claude | 回看失败、提出生成指令修改、重建Wiki | 改进生成指令和新Wiki |
| 生成简报的Claude | 根据Wiki生成合同简报 | brief |
| LAB评分 | 按合同事实标准检验简报 | 57项criteria覆盖结果 |

以上是外·原文角色职责，不代表四个固定模型进程，调度与模型实例部署未说明。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

## 二、方案怎么运转

### 业务流程与状态

1. 输入收购模拟合同和通用构建指令，多个Agent写共享条款表，再据Wiki生成简报；评分暴露41/57事实覆盖。
2. Claude反思遗漏与错误，识别共享摘要失真和并发覆盖，提出修改指令。
3. 重建受影响Wiki：一份合同对应一页，一名Agent负责写该合同页，关键条款逐字引用；不同页可建立共享当事方/条款项关联，图14示意未给关系schema。
4. 根据改进Wiki生成简报，再按相同任务标准评分；图14为57/57，正文称100%标准可被满足。

这是外·文章呈现的实验流程；没有发布、审批、回滚或持久任务状态名，不补成生产状态机。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

### 关键动作与功能点

| 节点 | 任务动作 | 组织/系统能力 |
|---|---|---|
| 回看失败 | 比较简报缺少哪些条款事实 | 用criteria定位Wiki遗漏和覆盖 |
| 重建指令 | 明确条款是关键，而非只求通用摘要 | 按目标调整Wiki生成要求 |
| 保存条款 | 各Agent写自己的合同页 | 隔离同页写者、保逐字条款 |
| 生成/评分 | 据Wiki写简报再核标准 | 验证下游可用事实而非只核文件 |

均为外·原文流程解析；尚无API、文件锁或事务实现。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

### 数据对象与字段

外·输入合同、单合同Wiki页、条款原话、生成指令、法律简报和57项评分标准构成主要对象；每合同一页、每页一名写者是原文组织关系，完整合同ID/版本/位置字段和页面命名规则未给。初版provisions.md是共享页实例名，不当作所有项目标准文件。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

## 三、边界与保障

### 异常与逆向流程

外·并发覆盖/摘要失真导致关键事实缺失时，原路径是反思失败、修改指令、重建再评分；没有说恢复旧文件或自动回滚。另一个LAB任务的第二次整理把六页九条缺页链接指到同文档已有页、补三页，这不是同一任务57项成绩的独立因果解释。如何核别名和实际缺页见 [[Wiki健康检查的定位修订与复核方法]]。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal / Dreaming can fill in gaps a session leaves behind；EXTRACTED，一手文章所报实验，非本项目实测〕

### AI 能力与评估

外·模型承担读合同、建Wiki、反思改指令、生成简报；知识准备是任务合同集合和关键条款，输出按57项标准覆盖计分。图14为41/57→57/57，72%是作者四舍五入口径。没有提供人类复核/专业兜底、数据脱敏或生产法律责任机制，不能补作已实现。单写者与逐字引用同时改变，无法孤立估算各自效果。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-14.png)

### 指标与验证

外·该改造只在给定模拟任务可满足全部criteria；它不是跨任务普适100%准确率。图11另一LAB任务多数标准可直接单文档搜索，Wiki无明显增益；图12另一任务68页203KB反而大于10原文115KB。不同任务结果不得混成一组前后对照。〔[[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]] §Dreaming can build new memory representations / Dreaming can focus memory on a specific goal；EXTRACTED，一手文章所报实验，非本项目实测〕

## 四、怎么落地、还缺什么

### 待确认清单

- 面向实际合同任务时，哪些事实、条件和例外必须逐字保留，采用什么可回源位置？
- 谁负责合同版本和页面所有权，单写者失败后如何确认已有写入与续接位置？
- 哪组真实问题和事实清单用于验证，评分由谁复核，错误如何回到原材料？
- 文档可更新时，怎样使引用、关联页和后续简报同时反映有效版本？

### 相关

- [[2026-11-07-Anthropic智能体记忆组件与Dreaming研究]]：外·原始案例与实验边界。
- [[智能体分层记忆与上下文装配]]：Wiki作为记忆表示而非全部常驻。
- [[目标导向Wiki的事实保真与写者隔离方法]]：从实例提炼目标事实和写者隔离方法。
- [[Wiki预编译与RAG按需取证的选择]]：跨文档值得组织、单文档可直接搜索的选择。

提炼（INFERRED）：将任务关键事实变成生成约束，再比较下游覆盖；需要精确措辞时保原文，不以更长的Wiki替代正确的Wiki。未给出的接口、权限和生产兜底保待确认。
