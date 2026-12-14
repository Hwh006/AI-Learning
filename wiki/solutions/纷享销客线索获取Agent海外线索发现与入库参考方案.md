---
type: solution
title: 纷享销客线索获取Agent海外线索发现与入库参考方案
sources:
  - sources/纷享销客-线索获取Agent.md
status: draft
tags: [纷享销客, 海外获客, 企业线索, 联系人查找, CRM线索, Agent]
case_origin: 外部
---
# 纷享销客线索获取Agent海外线索发现与入库参考方案

> 参考纷享销客帮助页所描述的海外获客产品实例，由管理员授权使用者通过企业画像查找海外企业、按角色定位关键联系人，并在筛选和丰富后将线索写入CRM销售线索。

## 一、这是什么方案

### 业务场景与痛点

外部产品帮助实例面向寻找海外客户的场景。使用者需先提出国家、行业等企业画像，获得候选企业，再进一步查找企业内关键联系人，筛选后写入CRM销售线索，供后续跟进。素材未描述某个具体客户的上线实施或实际经营成效。[外·纷享销客线索获取Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:9>)

问题背景是目标企业和联系人信息需通过第三方数据查询及信息丰富获得；帮助页没有量化原有人工成本、获客转化或数据准确率，不补造业务收益数字。

### 核心角色与职责

| 角色 | 产品帮助页所述职责 |
|---|---|
| 企业管理员 | 配置使用人员权限，设置使用角色。 |
| 有ShareAgent角色且持有许可账号的员工 | 输入企业画像，查看企业结果，按需移除企业、查找和筛选联系人、执行信息丰富，并将最后查找到的线索存入CRM。 |

帮助页明确管理员授权、ShareAgent角色及许可账号条件；员工执行的人工选择步骤依照该页所述界面操作流程归纳。[外·纷享销客线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [外·纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>) [外·纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>)

## 二、方案怎么运转

### 业务流程与状态

1. 管理员为使用者配置权限；员工需有ShareAgent角色和许可账号后进入Agent应用。[外·纷享销客线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>)
2. 员工创建会话并输入企业画像。国家与行业为必需信息，其他细节可补充。[外·纷享销客线索获取Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:23>)
3. Agent调用第三方数据源和联网查询，返回企业列表；员工查看企业、按需丰富企业基础信息并移除不需要的企业。[外·纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>) [外·纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>)
4. 员工针对保留企业按职位角色查找关键联系人，切换到联系人视图；按列标题排序，查看是否有邮箱，移除无邮箱或手动删除不需要的联系人。[外·纷享销客线索获取Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:39>) [外·纷享销客线索获取Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:43>) [外·纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>)
5. 员工可对筛选后的联系人执行信息丰富，再将最后查找到的线索一键存入CRM销售线索，供后续跟进。[外·纷享销客线索获取Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:51>) [外·纷享销客线索获取Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:55>)

素材未描述流程状态机或丰富/入库失败后的异常终态；截图中的“操作成功”只记录某次画面提示，不作为普遍成功保证。

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 管理员授权员工，员工打开Agent | 管理角色设置ShareAgent；Agent可从应用菜单、更多入口进入，也可设置到主导航。[外·纷享销客线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>) [外·纷享销客线索获取Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:17>) |
| 员工描述目标企业 | 新会话输入企业画像；国家和行业必填。[外·纷享销客线索获取Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:23>) |
| 员工审阅并排除不需要的企业 | 调用第三方数据源及联网查询，输出企业列表；支持企业基础信息丰富和移除选择。[外·纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>) [外·纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>) |
| 员工按职位筛选联系人 | 提供角色输入/快捷角色，展示联系人视图；可按表格列排序、检查邮箱并手动移除联系人。[外·纷享销客线索获取Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:39>) [外·纷享销客线索获取Agent原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:43>) [外·纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>) |
| 员工补全联系人并入库 | 对筛选联系人执行丰富，将最终线索一键存入CRM销售线索。[外·纷享销客线索获取Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:51>) [外·纷享销客线索获取Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:55>) |

### 数据对象与字段

| 数据对象 | 材料明确的内容 | 关系 |
|---|---|---|
| 目标企业画像 | 国家、行业为必需条件；其他细节可补充。[外·纷享销客线索获取Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:23>) | 员工输入画像后，Agent返回候选企业 |
| 企业候选 | 目标企业及其基础信息；使用者可移除不需要的企业。[外·纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>) [外·纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>) | 一家企业可进一步查找其关键联系人；具体基数未说明 |
| 关键联系人 | 联系人按职位角色查找；可查看邮箱情况并丰富联系人信息。[外·纷享销客线索获取Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:39>) [外·纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>) [外·纷享销客线索获取Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:51>) | 搜索结果归属所查询企业；具体关系结构未定义 |
| CRM销售线索 | 将最终查找到的线索写入CRM销售线索以供后续跟进。[外·纷享销客线索获取Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:55>) | 与Agent写入记录的字段映射、去重和状态转换未说明 |

截图还展示网站、成立年份、联系人数量、邮箱/电话等列；这些是画面可见字段，不足以确认正式对象模型或所有环境字段。截图字段详情和功能位置见[[纷享销客-线索获取Agent]]。

## 三、边界与保障

### 系统协作与边界

| 系统/参与方 | 职责 | 已知数据方向 |
|---|---|---|
| 纷享销客管理员 | 配置使用人员角色和授权 | 授权结果允许符合条件的员工使用Agent |
| 线索获取Agent | 接收企业画像、调用检索、展示企业与联系人、支持筛选/丰富并发起CRM入库 | 查询结果进入Agent工作区；最终线索写入CRM销售线索 |
| 第三方海外商业数据源及联网查询 | 提供企业及联系人相关查询或丰富结果 | 查询由Agent发起；供应商全集、接口字段和更新机制未给出 |
| CRM销售线索 | 接收最终线索，供后续跟进 | Agent向CRM销售线索写入；字段映射、失败回执、去重和回滚机制未说明 |
| 使用者 | 查看结果、筛除企业/联系人、决定最终入库 | 员工查看结果、按需筛除企业或联系人，并发起线索入库 |

帮助页说明每次查询和每次丰富都会涉及第三方调用费用，灰度阶段暂时免费；试用阶段对企业数量有限制。其具体费用、当前免费状态、限制数量和正式上线状态未说明，须以实际租户当前产品信息为准。[外·纷享销客线索获取Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:63>) [外·纷享销客线索获取Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:65>)

### AI 能力与评估

- 能力承担：帮助页将该能力称为Agent，并说明它调用第三方数据源与联网查询来获取企业信息；没有说明底层模型、提示词、规划策略或哪些步骤由模型生成。
- 数据准备：材料仅指出第三方海外商业数据和联网查询；供应商清单、数据覆盖范围、来源优先级及数据更新没有披露。
- 效果评测：材料未提供准确率、召回率、联系人有效率、字段完整率或评测集，不据截图样例推算效果。
- 人机兜底：员工可审阅并移除企业、检查邮箱、删除联系人后再发起入库；素材未说明低置信度分流或自动拦截机制。[外·纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>) [外·纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>) [外·纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>)

## 四、怎么落地、还缺什么

### 待确认清单

- 当前租户是否已从灰度/试用阶段转为正式上线？现行的许可账号条件与企业数量限制分别是什么？
- 每次企业查询、联系人查询及数据丰富的当前费率如何计算，由哪个后台页面或合同确认？
- 第三方数据供应商、国家和行业覆盖范围、结果更新频率及数据质量责任如何说明？
- 企业和联系人丰富后会写入哪些CRM字段？是否有映射、去重、字段校验和权限控制规则？
- 查询无结果、第三方调用失败、联系人邮箱为空或CRM写入失败时，员工能看到什么状态并如何重试或撤销？
- 业务验收时使用什么目标企业与联系人样本，分别由谁判断企业匹配、联系人信息有效和CRM线索写入成功？

### 相关

- [[纷享销客ShareAgent]]：回查本实例使用条件涉及的会话/角色入口；不据此推断统一产品架构。

- [[纷享销客线索获取Agent的海外企业与联系人数据获取机制]]：解释本产品实例中的检索、筛选、丰富和写入机制。
- [[纷享销客线索获取Agent]]：产品实体及生命周期信息。
- [[纷享销客-线索获取Agent]]：来源原文与已查看的操作截图。
- [[纷享销客销售对象与交易链]]：区分销售线索、客户和联系人等CRM对象；该帮助页未说明Agent写入字段映射。
- [[线索补全触达建议与人工审核的SDR方案]]：不同材料中的多Agent SDR编排与触达建议方案；业务目标相近但产品机制不同。
