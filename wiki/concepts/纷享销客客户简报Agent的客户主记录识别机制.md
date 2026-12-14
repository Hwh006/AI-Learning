---
type: concept
title: 纷享销客客户简报Agent的客户主记录识别机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-客户简报Agent帮助页-20260810.md]
tags: [纷享销客, 客户简报Agent, CRM客户识别, 客户ID, 名称归一, 候选确认]
---
# 纷享销客客户简报Agent的客户主记录识别机制

> 先用稳定标识确认CRM客户主记录；缺少标识时才逐级按名称查找，并把歧义候选交给用户确认。

## 是什么

这是帮助页给出的客户主记录解析顺序：`_id`精确查询优先，其次用客户编号精确查询；没有二者时才以`AccountObj.name LIKE <keyword>`模糊查找，简称未命中再用`query-by-name`名称归一。它是产品帮助页描述的处理规则，不代表后台技术实现已经核实。[客户简报Agent帮助页原文，第 437 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:437>) [客户简报Agent帮助页原文，第 438 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:438>) [客户简报Agent帮助页原文，第 439 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:439>) [客户简报Agent帮助页原文，第 440 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:440>)

## 有什么用

它把名称相似、简称和重复客户带来的误选风险显式放在客户读取之前。若查询返回多个候选，应请用户选择目标客户，而不是由Agent自行判断哪个客户“看起来最像”。[客户简报Agent帮助页原文，第 441 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:441>) [客户简报Agent帮助页原文，第 447 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:447>)

## 怎么运作

1. 已有CRM `_id`时按ID精确查询。
2. 没有ID但有编号时按编号精确查询。
3. 只有名称时按名称关键词查找；简称未命中时尝试名称归一。
4. 多候选交由用户确认；名称没命中但ID命中时采用ID结果。
5. 未命中只报告“当前条件下未查到”，不宣称CRM中不存在该客户。[客户简报Agent帮助页原文，第 437 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:437>) [客户简报Agent帮助页原文，第 443 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:443>) [客户简报Agent帮助页原文，第 449 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:449>)

## 怎么用

发起客户简报前，先检查输入里是否有客户ID或编号；若只能提供简称，确保系统把候选展示给用户确认。将客户主记录ID作为后续商机、联系人和互动查询的关联条件。[客户简报Agent帮助页原文，第 453 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:453>)

## 适用场景

适用于客户简报、交接和会前准备等需要跨多个CRM对象拼接信息的场景；这些流程都依赖先确定客户主记录。[客户简报Agent帮助页原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:48>) [客户简报Agent帮助页原文，第 435 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:435>)

## 容易混的点

- 名称未命中不等于客户不存在；也可能是名称写法不同或当前筛选条件未命中。
- ID命中而名称未命中时，文档要求以ID结果为准。
- 用户确认多个候选是消歧步骤，不是审批或客户记录修改。[客户简报Agent帮助页原文，第 441 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:441>) [客户简报Agent帮助页原文，第 442 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:442>) [客户简报Agent帮助页原文，第 443 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:443>)

## 失效边界

帮助页没有说明名称归一的算法、候选排序规则、重复记录合并策略或候选为空时的补充检索方式；这些不应由文档外推断。[客户简报Agent帮助页原文，第 440 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:440>) [客户简报Agent帮助页原文，第 448 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:448>)

## 来源与证据

| 来源与位置 | 支持内容 | 置信度 |
|---|---|---|
| [[纷享销客-客户简报Agent帮助页-20260810]]；[客户识别SOP，第 437 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:437>)、[候选确认，第 441 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:441>)、[未命中边界，第 443 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:443>) | 识别顺序、候选处理和未命中表达 | EXTRACTED |


机制和边界来自单一帮助页，未核验API在当前租户的实际行为。识别顺序见[客户简报Agent帮助页原文，第 437 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:437>)，候选与未命中处理见[客户简报Agent帮助页原文，第 441 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:441>) [客户简报Agent帮助页原文，第 443 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/f297-客户简报-Agent/article.md:443>)。

## 相关

- [[纷享销客客户简报Agent]]

- [[纷享销客-客户简报Agent帮助页-20260810]]
- [[纷享销客客户简报Agent四类客户经营简报实例]]
- [[纷享销客客户简报Agent的数据覆盖状态与权限语义]]
