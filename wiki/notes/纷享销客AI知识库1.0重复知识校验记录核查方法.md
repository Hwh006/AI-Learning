---
type: note
note_type: methodology
title: 纷享销客AI知识库1.0重复知识校验记录核查方法
tags: [纷享销客, AI知识库, 知识库1.0, 重复知识校验, 管理员核查, AI检索]
sources: [sources/纷享销客校验重复知识（2026-09-20帮助页）.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
updated: 2026-11-13
---
# 纷享销客AI知识库1.0重复知识校验记录核查方法

> 仅用于核对已经存在的知识库1.0定制化重复知识校验能力。帮助页标注日期为2026-09-20；标准知识库2.0不建议使用本页的后台步骤。无法确认版本或定制能力时，先停在核对，不按旧后台说明初始化配置。[校验重复知识原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:7>) [校验重复知识原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:12>) [校验重复知识原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:16>)

## 使用前确认版本与责任角色

确认目标是企业已有的知识库1.0定制化重复校验配置，并由知识库管理员处理。帮助页说明在知识库2.0中，知识录入、日常维护和权限管理改在前台完成；本文不作为标准2.0后台操作步骤。[校验重复知识原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:12>) [校验重复知识原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:21>)

若企业当前版本、定制配置或处理角色无法确认，先向知识库管理员核对现有配置及权限记录。该项是为避免套用历史后台流程的核查前置条件（INFERRED）；帮助页没有提供版本识别查询入口。

## 找到重复校验列表

1. 由知识库管理员进入“知识库 > 管理 > 重复知识校验”，筛选待处理记录。帮助页描述重复校验对象用于记录触发相似知识的记录。[校验重复知识原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:25>) [校验重复知识原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:43>)
2. 如果列表入口不存在，检查知识库应用的Web菜单配置，并核对重复校验对象的基础功能权限与数据权限是否分配。[校验重复知识原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:29>)
3. 先确认记录对应的来源类型。帮助页只列出知识文章和网盘同步到AI知识条目的知识；其他来源是否受支持，本文不能确认。[校验重复知识原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:41>)

![知识库重复知识校验列表](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-01.png)

图01用于定位待处理列表中的知识1/知识2、来源、重复率与两类操作；截图中的条目、比例和时间不是处理凭据。

![待处理重复知识的重复率列](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-04.png)

图04突出重复率列，但帮助页没有给出相似度阈值或自动处理界线，不能单凭百分比决定处理结果。

## 复核后选择处理结果

帮助页给出的操作是将记录标记为“重复”或“无需处理”；选择“标记重复”后，在弹窗中选择需要标记的知识条目。页面称被标记为重复的知识不会被AI检索到。[校验重复知识原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:43>) [校验重复知识原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:47>)

提炼：在提交标记前，回看记录中的两条知识及其来源，确认管理员选择的处理对象与待处理记录相符；这是防止误操作的核验建议（INFERRED），原文未规定内容比对标准、优先保留版本或人工审批规则。若证据不足以判定，选择“无需处理”是否合适也需由企业现行知识治理规则决定，不能从帮助页推断。

![标记重复知识弹窗](../assets/fxiaoke-help/ee88-d8f8-66f4-8066-41b8-校验重复知识/image-05.png)

图05显示知识、来源、作者及操作结果，帮助定位标记动作；“已标记重复”是示例行状态，不代表当前租户已有处理记录。

## 检查结果与无记录分支

处理后确认重复记录已标记或忽略，并复核相关知识条目的处理结果。[校验重复知识原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:54>)

如果没有生成待处理校验记录，帮助页建议检查企业是否启用了对应的1.0定制化校验能力。[校验重复知识原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:58>)

## 失效边界

- 原文未提供重复阈值、识别算法、记录生成时延、撤销标记或误判恢复流程；不得把截图里的80%或100%当配置阈值。
- 原文一处称系统识别并拦截AI召回，具体操作又要求管理员逐条标记。应按实际待处理记录与已标记结果核验，不扩写为所有相似内容会自动被屏蔽。[校验重复知识原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:37>) [校验重复知识原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/41b8-校验重复知识/article.md:47>)
- 页面标注日期为2026-09-20，且仅限已有1.0定制能力；当前租户版本、开通状态、记录数据及检索结果需另行核验。

## 相关页面

- [[纷享销客AI知识库2.0前后台职责与Agent知识范围机制]]：区分1.0后台机制与标准知识库2.0前台职责及资源权限。
- [[纷享销客AI PaaS]]：核对AI PaaS产品入口及各帮助页的日期限定记录。
- [[纷享销客校验重复知识（2026-09-20帮助页）]]：查看逐字来源、原图和完整证据边界。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 根据2026-09-20帮助页整理已有1.0重复知识校验记录的核查方法 | 保留旧后台配置前提、管理员角色及处理结果边界。 |
