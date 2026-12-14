---
type: comparison
title: 纷享销客客户情报Agent中国大陆与Global情报CLI适用边界
comparison_type: partition
sources: [sources/纷享销客-情报信息CLI清单与选用指南.md]
status: draft
tags: [纷享销客, 客户情报Agent, 中国大陆企业情报, Global, 海外B2B, CLI适用范围]
---
# 纷享销客客户情报Agent中国大陆与Global情报CLI适用边界

> 大陆企业按中国大陆情报目录查找命令；非中国大陆企业及相关人员（含港澳台）按Global目录查找。

## 对比表

| 维度 | 中国大陆企业情报目录 | Global海外B2B目录 | 判据 |
|---|---|---|---|
| 目标对象 | 中国大陆企业主体，覆盖工商与经营信息 | 非中国大陆企业及相关人员，包括港澳台和其他辖区 | 先确认目标企业/人员所属范围，再进入对应目录。[情报信息 CLI 清单与选用指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:50>) [情报信息 CLI 清单与选用指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:146>) |
| 顶层命令类别 | company、market、risk、listed、ip、s-organization | global | 需要查询哪类信息决定大陆目录中的子分类；海外对象使用Global命令集合。[情报信息 CLI 清单与选用指南原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:30>) [情报信息 CLI 清单与选用指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:36>) |
| 可查询主题 | 工商、股东投资、市场项目/新闻舆情、司法经营风险、上市披露、知识产权和特殊组织 | 企业发现/资料、人员、企业新闻与招聘；人员联系方式按需补全 | 对照希望获取的数据对象与目录说明，不能只按“客户情报”泛称选择。[情报信息 CLI 清单与选用指南原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:52>) [情报信息 CLI 清单与选用指南原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:148>) [情报信息 CLI 清单与选用指南原文，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:151>) |
| 明确的目录缺口 | 本手册按六类分类列出大陆情报命令 | 当前Global命令没有独立的产业链或合作历史查询接口 | Global问题若要求产业链或合作历史证据，按手册补充Web Search；不假定Global命令提供此接口。[情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>) |
| 返回依赖 | 各CLI的实际数据以具体命令与返回为准 | 匹配结果和数据覆盖会影响可返回字段；职位快照不代表新增岗位数量 | 查询场景必须与真实返回对象相符，不能把目录范围当作已命中的主体资料。[情报信息 CLI 清单与选用指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:61>) [情报信息 CLI 清单与选用指南原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:155>) |

## 中国大陆企业情报目录的适用边界

目标为中国大陆企业、且问题涉及工商、股东、投资、新闻、招投标、司法风险、上市披露、知识产权或特殊组织数据时，按相应company、market、risk、listed、ip或s-organization类别找命令。该目录是按信息类别分组的手册清单；具体字段和命令参数以对应CLI及实际返回为准。[情报信息 CLI 清单与选用指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:50>) [情报信息 CLI 清单与选用指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:61>)

## Global海外B2B目录的适用边界

目标为非中国大陆企业或相关人员（含港澳台）时，可从Global命令中选择企业搜索/补全/详情、人员搜索/详情/补全、新闻和招聘能力。按需补全邮箱或电话前，应确认场景确需联系方式；企业与人员批量补全每次最多10条。若要查产业链或合作历史，Global命令清单没有对应独立接口，手册建议改用Web Search补公开证据。[情报信息 CLI 清单与选用指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:146>) [情报信息 CLI 清单与选用指南原文，第 166 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:166>) [情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>)

## 边界规则

- 若目标企业属于中国大陆范围，先从六个大陆情报类别中按目标信息选命令；若目标企业/人员属于非中国大陆范围（包括港澳台），从Global目录找对应的组织或人员命令。该划分依据帮助页列出的服务对象范围。[情报信息 CLI 清单与选用指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:50>) [情报信息 CLI 清单与选用指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:146>)
- 若一份调研对象清单跨越两类范围，按主体分别归入对应目录；原文没有说明一个CLI可跨两类目录混合查询，因此不要把两个目录拼成单次调用。这是根据手册分列目录作出的保守操作规则。[情报信息 CLI 清单与选用指南原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:9>)
- 若Global对象的问题是产业链或合作历史，手册明确建议用Web Search检索官网、公告和合作案例补充；不要把这一补充步骤表述成Global CLI能力。[情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>)

## 判据来源

判据所依据的完整目录和CLI表见[[纷享销客-情报信息CLI清单与选用指南]]。


| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 目标对象 | [情报信息 CLI 清单与选用指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:50>) [情报信息 CLI 清单与选用指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:146>) | EXTRACTED |
| 顶层命令类别 | [情报信息 CLI 清单与选用指南原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:30>) [情报信息 CLI 清单与选用指南原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:36>) | EXTRACTED |
| 可查询主题 | [情报信息 CLI 清单与选用指南原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:52>) [情报信息 CLI 清单与选用指南原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:148>) [情报信息 CLI 清单与选用指南原文，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:151>) | EXTRACTED |
| 明确的目录缺口 | [情报信息 CLI 清单与选用指南原文，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:157>) | EXTRACTED |
| 返回依赖 | [情报信息 CLI 清单与选用指南原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:61>) [情报信息 CLI 清单与选用指南原文，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/1760-情报信息-CLI-清单与选用指南/article.md:155>) | EXTRACTED |

## 相关

- [[纷享销客客户情报Agent后台情报CLI目录与字段映射机制]]：解释两套目录与命令分类。
- [[纷享销客客户情报Agent单类型与多类型组合查询边界]]：在大陆类别范围内进一步选择单类或多类查询。
- [[纷享销客客户情报Agent在Skill设计中的CLI发现方法]]：按目标场景向Agent咨询候选CLI。
- [[纷享销客客户情报Agent]]：查看产品身份和帮助页出现记录。
- [[纷享销客-情报信息CLI清单与选用指南]]：回查完整分类清单与原始示例。


