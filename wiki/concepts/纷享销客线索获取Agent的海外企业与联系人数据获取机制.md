---
type: concept
title: 纷享销客线索获取Agent的海外企业与联系人数据获取机制
concept_type: 机制
sources: [wiki/sources/纷享销客-线索获取Agent.md]
status: draft
tags: [纷享销客, 线索获取Agent, 海外获客, 企业检索, 联系人检索, 数据丰富]
---
# 纷享销客线索获取Agent的海外企业与联系人数据获取机制

> 在企业画像中提供国家与行业后，Agent从第三方数据和联网查询返回企业，再按角色查找、筛选和丰富联系人，最后可将线索存入CRM。

## 是什么

纷享销客帮助页把线索获取Agent描述为海外企业和关键联系人发现工具，并提供一键存入CRM销售线索的路径。原文标注它目前适用于寻找海外客户；这是一项产品功能机制，不表示企业数据覆盖、准确率或CRM入库成功率已有独立验证。[纷享销客线索获取Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:9>)

## 有什么用

此机制把企业画像输入、第三方企业数据查询、人工选择与丰富、按角色找联系人、联系人信息筛选和CRM线索写入串起来。它将可见的外部企业/联系人结果交给使用者判断，避免把“查询结果”直接当作已确认的CRM潜客。

## 怎么运作

### 使用门槛和输入

企业管理员先设置使用人员权限。员工需要ShareAgent角色和许可账号；之后可从应用菜单进入Agent，也可在“更多”入口中打开或通过导航设置加入主导航。[纷享销客线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [纷享销客线索获取Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:17>)

新建会话后输入目标企业画像。国家和行业为必填条件，其他细节可补充；原文没有定义画像字段规范、查询语法或筛选权重。[纷享销客线索获取Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:23>)

### 企业检索、丰富与排除

Agent调用第三方数据源并进行联网查询，输出企业列表供用户查看。用户可以丰富企业基础信息，并勾选移除不需要的企业。说明了结果审阅与排除入口，但未给出命中排序、数据新鲜度或误命中处理规则。[纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>) [纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>)

![企业搜索与候选列表](../assets/fxiaoke-help/ee88-image-06.png)

截图列出企业名称、联系人数量、官网、成立年份、线索入库状态、数据丰富状态和数据来源等界面字段。该列集合来自截图，不是帮助正文声明的固定字段schema；APOLLO标记也仅是画面里的来源标签。[纷享销客线索获取Agent来源页，第 50 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-线索获取Agent.md:50>)

### 联系人检索、筛选与丰富

针对保留企业，可按职位角色查找关键联系人，手动输入角色或选择快捷角色。查询后切换联系人视图；列表可以按标题排序，并查看是否有邮箱。帮助页建议先移除无邮箱的联系人，也允许用户手动勾选删除部分联系人。筛选后可执行联系人数据丰富以查询邮箱等关键信息。[纷享销客线索获取Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:39>) [纷享销客线索获取Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:43>) [纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>) [纷享销客线索获取Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:51>)

![联系人视图与邮箱筛选](../assets/fxiaoke-help/ee88-image-11.png)

截图显示“是否有邮箱”列和是/否状态值，可观察到用户可根据邮箱信息识别联系人；实际联系人字段和状态枚举仍需按目标环境核实。[纷享销客线索获取Agent来源页，第 78 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-线索获取Agent.md:78>)

### CRM线索写入和外部调用费用

完成筛选和丰富后，用户可将最后找到的线索一键存入CRM销售线索，供后续跟进。每次查询和每次丰富均会涉及第三方调用费用；帮助页标注的灰度阶段暂时免费，试用阶段限制企业数量，并称正式上线后会放开。页面日期为2026-09-14，当前状态未核实。[纷享销客线索获取Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:55>) [纷享销客线索获取Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:63>) [纷享销客线索获取Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:65>)

## 怎么用

1. 由企业管理员为使用者配置权限；确认其ShareAgent角色和许可账号。
2. 输入目标企业画像，至少提供国家和行业；其他条件作为补充说明。
3. 查看Agent返回的企业候选，按业务目标补充基础信息并手动移除不需要的企业。
4. 对保留企业按角色查找关键联系人；检查联系人视图，利用邮箱信息筛除不需要的记录。
5. 对筛选后的联系人执行信息丰富，随后将最终线索写入CRM销售线索。
6. 对每次查询和丰富分别核对第三方费用；灰度免费和企业数量限制只以实际租户当前说明为准。

## 适用场景

- 需要使用产品帮助页所述第三方海外商业数据查找潜在企业和关键联系人时。
- 业务人员需要在写入CRM前先查看企业和联系人结果并手工筛除不需要记录时。

## 容易混的点

- 企业列表是Agent查询结果。帮助页描述用户查看、按需丰富和移除企业/联系人，并可将最后查找到的线索写入CRM；它没有声明人工筛选或信息丰富是CRM入库的技术强制门槛。查询候选也不等于已确认的CRM线索。
- 国家和行业是必填搜索条件；其他企业画像信息是可选细节。
- 企业数据丰富和联系人数据丰富是不同阶段，原文分别提到企业基础信息与联系人邮箱等信息。
- 页面截图中的APOLLO标签、155家企业、500条数据提示、字段数量和耗时是当次画面状态，不表示固定供应商、覆盖规模或性能指标。
- 本页不与 [[线索补全触达建议与人工审核的SDR方案]] 合并：后者记录不同来源中的多Agent SDR编排与触达建议，本页仅描述纷享销客产品里的海外企业及联系人查询和CRM线索写入。

## 失效边界

- 帮助页标注日期为2026-09-14；试用数量限制、灰度免费状态和具体第三方费用未提供可验证的当前状态。
- 原文没有列出第三方数据供应商全集、查询和丰富的实际价格、数据更新频率、企业/联系人schema、重复合并、准确率或结果排序逻辑。
- 原文没有定义搜索失败、数据源不可用、无匹配联系人、丰富失败、CRM字段校验失败、写入失败或撤销处理路径。
- 截图中单条德国医疗用品查询和Coca-Cola销售线索样例不证明数据真实、Agent性能或业务效果。

## 来源与证据

| 来源与位置 | 提供的机制 | 置信度 |
|---|---|---|
| [纷享销客线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>)；[纷享销客线索获取Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:23>) | 使用授权条件及企业画像输入规则 | EXTRACTED |
| [纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>)；[纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>) | 企业候选检索、查看、丰富和移除 | EXTRACTED |
| [纷享销客线索获取Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:39>)；[纷享销客线索获取Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:43>) | 按联系人角色查找并切换联系人视图 | EXTRACTED |
| [纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>)；[纷享销客线索获取Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:51>) | 检查邮箱、筛选及联系人数据丰富 | EXTRACTED |
| [纷享销客线索获取Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:55>) | 最终CRM线索写入 | EXTRACTED |
| [纷享销客线索获取Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:63>)；[纷享销客线索获取Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:65>) | 第三方费用触发、试用免费和企业数量限制 | EXTRACTED |

## 相关

- [[纷享销客ShareAgent]]：使用门槛涉及ShareAgent角色，可回查其在已核读材料中的入口和角色记录。

[[纷享销客线索获取Agent]] · [[纷享销客线索获取Agent海外线索发现与入库参考方案]] · [[纷享销客-线索获取Agent]] · [[纷享销客]]
