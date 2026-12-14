---
type: concept
title: 纷享销客商机赢单教练企业Know-How条目组织机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-商机赢单教练Agent.md]
tags: [纷享销客, 商机赢单教练, 企业Know-How, 场景目录, 核心主题, 评分标准, 诊断规则]
---
# 纷享销客商机赢单教练企业Know-How条目组织机制

> 企业可按行业与业务场景组织商机评分、诊断和专项分析Know-How，并用场景与核心主题说明每条规则的用途。

## 是什么

这是管理员在业务洞察Agent的Know-How库维护企业评分标准、诊断规则和输出模板的内容组织方式。它说明条目放在哪里、由哪些字段组成，以及系统如何借核心主题判断何时读取；运行时匹配与兜底规则见[[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]。[商机赢单教练Agent原文，第 252 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:252>) [商机赢单教练Agent原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:277>)

## 有什么用

该组织方式用于把企业的评分口径、诊断flow、专题规则和输出模板分别维护，便于不同业务场景调用。帮助页举例列出商机评分、商机诊断、需求洞察、竞争情报、决策链诊断等目录及可维护主题；这些是文档建议，不代表所有租户已预置或当前启用。[商机赢单教练Agent原文，第 275 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:275>) [商机赢单教练Agent原文，第 284 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:284>) [商机赢单教练Agent原文，第 288 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:288>)

## 怎么运作

- 目录按“全部 > 卖方（我方）> 企业所属行业 > 场景目录”展开；企业行业目录不存在时先创建，并与公司服务形态中填写的行业名称保持一致。[商机赢单教练Agent原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:263>) [商机赢单教练Agent原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:264>)
- 新建条目需填写名称、所属目录、场景、核心主题和正文。帮助页规定场景固定为“业务洞察”，核心主题用一句话说明用途，供Skill判断何时读取，正文承载评分流程、诊断规则和输出要求。[商机赢单教练Agent原文，第 266 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:266>) [商机赢单教练Agent原文，第 274 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:274>) [商机赢单教练Agent原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:276>) [商机赢单教练Agent原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:277>) [商机赢单教练Agent原文，第 278 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:278>)

![Know-How目录库中显示的卖方/买方目录树、商机评分与诊断目录及场景、核心主题、路径等表格列](../assets/fxiaoke-help/商机赢单教练Agent/image-13.png)

![新建条目表单的名称、所属目录、场景、核心主题和文档正文字段，以及提交、保存草稿和取消操作](../assets/fxiaoke-help/商机赢单教练Agent/image-14.png)

## 怎么用

在Knowhow页签进入目标行业和场景目录后新建文档，填写规定字段与Markdown正文；如果目标行业目录不存在，先创建并校对名称。配置后发起一次评分或诊断，核对规则命中、详情页最新报告及企业模板结构。[商机赢单教练Agent原文，第 262 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:262>) [商机赢单教练Agent原文，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:265>) [商机赢单教练Agent原文，第 294 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:294>) [商机赢单教练Agent原文，第 298 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:298>)

## 适用场景

适用于预设Know-How不能满足企业要求，或企业需要维护自己的评分标准、诊断标准和输出模板的情况。配置所需后台权限见[[纷享销客商机赢单教练商机诊断参考方案]]。[商机赢单教练Agent原文，第 252 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:252>)

## 容易混的点

- “目录建议”是帮助页给管理员的组织参考，不代表各目录已由系统预置或企业已创建。[商机赢单教练Agent原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:282>)
- 文档中的完整评分、诊断标准及输出模板样例属于内容参考；条目组织页不把这些示例提升为租户默认规则。[商机赢单教练Agent原文，第 305 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:305>)

## 失效边界

行业目录与公司服务形态名称不一致会影响按行业读取规则。原文没有给出条目版本管理、同主题冲突处理、发布审批、权限角色矩阵或回滚步骤；不得凭表单截图推断这些机制。[商机赢单教练Agent原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:264>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-商机赢单教练Agent]]：目录层级、字段用途和验证步骤见[商机赢单教练Agent原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:263>)、[商机赢单教练Agent原文，第 274 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:274>)、[商机赢单教练Agent原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:277>)、[商机赢单教练Agent原文，第 294 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/43f8/23c9-商机赢单教练-Agent/article.md:294>)。图片13展示目录与条目字段，图片14展示新建表单字段及操作按钮。 | 标注日期2026-08-11的帮助页说明；目录字段按文档表述记录。 |

## 相关

- [[纷享销客商机赢单教练Agent]]
- [[纷享销客商机赢单教练的行业Know-How匹配与通用标准兜底机制]]
- [[纷享销客商机赢单教练的商机评分与推进建议机制]]
- [[纷享销客商机赢单教练商机诊断参考方案]]
