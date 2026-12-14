---
type: source
title: 纷享销客-线索获取Agent
source_path: raw/articles/fxiaoke-help/线索获取Agent/article.md
sha256: a608316bcf5c6bd584cd82283b8fe5947cd9b83e3f89328c3300f239436a1954
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-10
status: draft
tags: [纷享销客, 线索获取Agent, 海外获客, 企业数据, 联系人数据, CRM销售线索]
---
# 纷享销客-线索获取Agent

## 核心观点

纷享销客帮助页将线索获取Agent用于海外目标企业和关键联系人的发现与信息补全，最后可将线索写入CRM销售线索。使用门槛包括企业管理员授权、ShareAgent角色和许可账号；查询及数据丰富依赖第三方调用。截图补充说明界面入口和操作位置，样例查询、企业名称、字段数量和结果值不作为统一产品承诺。

## 主题事实

### 适用范围与授权

帮助页标注目前仅适用于寻找海外客户。企业管理员设置使用人员权限；持有ShareAgent角色并提前购买许可账号的用户可以使用。开通后，员工可从应用菜单进入Agent；如果入口未显示，可在“更多”中打开，也可通过导航设置放到主导航。

![后台设置ShareAgent角色](../assets/fxiaoke-help/ee88-image-01.png)

分配角色对话框中左侧为管理角色，右侧为业务角色；“ShareAgent”出现在“AI角色”分组并被勾选，底部可继续选择业务主角色。

![员工侧边栏的Agent入口](../assets/fxiaoke-help/ee88-image-02.png)

员工页面左侧应用栏中“Agent”入口以橙色图标呈现，旁边可见“更多”入口。

![把Agent加入主导航](../assets/fxiaoke-help/ee88-image-03.png)

导航设置弹窗将Agent列在“更多应用”中，右侧“主导航应用”显示最多可设置8个应用；此数字是截图中的界面提示，不属于本篇正文的功能规则。

### 企业搜索

员工新建会话，可用“找潜客”作为标题并输入企业画像；国家和行业是必需信息，其他细节可补充。Agent调用第三方数据源和联网查询获取企业信息，生成企业列表，用户可以打开查看符合条件的企业。

![新建会话并填写企业画像](../assets/fxiaoke-help/ee88-image-04.png)

会话输入框中显示“找潜客”和一条示例企业画像文本。正文要求国家和行业必填；截图中的具体提问文本仅为示例。

![会话中的企业搜索结果示例](../assets/fxiaoke-help/ee88-image-05.png)

会话区显示一条“搜索已成功执行”结果、德国伤口护理企业查询条件、155家企业的示例结果数、最多返回500条提示和一张企业资产卡片。它是截图中的特定对话结果，不说明统一返回数量、行业覆盖率或企业数据准确率。

![打开后的企业列表示例](../assets/fxiaoke-help/ee88-image-06.png)

工作空间以“企业视图”展示企业数、已丰富企业、联系人等统计卡片，并列出企业名称、联系人数量、官网、成立年份、线索状态、数据丰富状态、数据来源和LinkedIn主页等列。可见的公司名称、年份、数量和APOLLO标记来自此界面示例，不能外推为固定字段清单或唯一第三方来源。

### 企业丰富与联系人筛选

查看企业列表后可补充企业基础信息，并勾选移除不需要的企业。

![丰富企业数据的选择对话框](../assets/fxiaoke-help/ee88-image-07.png)

“数据丰富”对话框展示当前选择的企业数、待丰富数据字段数、预计耗时及信息分组，字段由APOLLO标签显示。数量和预计耗时是此次界面状态，不是固定字段数或时延承诺。

![移除已选择的企业](../assets/fxiaoke-help/ee88-image-08.png)

移除操作弹出二次确认，界面显示待删除的选中企业数量；截图表现确认步骤，不表示后台自动判断哪些企业无效。

对保留企业，可按角色寻找关键联系人；角色可以手动输入，也可点选快捷角色。查询后切换联系人视图查看。

![输入关键联系人角色](../assets/fxiaoke-help/ee88-image-09.png)

联系人查找对话框内已有多个角色标签，包含供应链、采购、寻源等示例角色，也提供常见职位快捷标签和“开始查找”按钮。

![企业结果切换到联系人视图](../assets/fxiaoke-help/ee88-image-10.png)

工作空间显示“联系人视图”标签，并列出姓名、公司、职位、是否有邮箱/电话、更新时间、线索入库状态和数据丰富状态等界面列。截图字段是当前界面观察，不据此断言所有租户均有相同列。

联系人表格可按列标题排序、检查是否有邮箱；帮助页建议先移除无邮箱联系人，也可手动勾选删除其他联系人。之后可对筛选后的联系人执行数据丰富以查询邮箱等关键信息。

![按邮箱字段检查和筛选联系人](../assets/fxiaoke-help/ee88-image-11.png)

表格中“是否有邮箱”列处于排序状态，可观察到“是”和“否”等值；画面仅展示当时列表内容。

![联系人数据丰富字段选择界面](../assets/fxiaoke-help/ee88-image-12.png)

“数据丰富”对话框显示联系人字段分组、字段数、预计耗时及APOLLO来源标签。屏幕中的22字段、约1秒和待丰富数量是该次界面状态，不是统一容量、时长或供应商承诺。

### 保存到CRM

完成联系人筛选和信息丰富后，可将最终线索一键存入CRM销售线索，进入后续跟进。

![CRM销售线索列表中的结果](../assets/fxiaoke-help/ee88-image-13.png)

截图转到CRM左侧导航中的“销售线索”列表，页面筛选出一条The Coca-Cola Company记录。该企业名、邮箱和表格值是样例数据，不证明Agent对真实客户的交付。

![线索入库后的CRM列表界面](../assets/fxiaoke-help/ee88-image-14.png)

另一截图显示CRM销售线索页顶部出现“操作成功”，列表中的示例记录显示待处理；只说明截图界面出现成功提示和一条记录，不证明完整链路的成功率或后续跟进结果。

### 费用和试用边界

帮助页说明每次查询、每次企业或联系人信息丰富都涉及第三方调用费用；文章标注的产品灰度使用阶段暂时免费。试用阶段对企业数量有限制，正文称正式上线后会放开，但未写明具体限额、费率或上线日期。该页面标注日期为2026-09-14，当前状态需另行核验。

## 证据摘录

- 「目前线索获取Agent 对接第三方海外商业数据源数据，可以查询目标企业及企业下的关键联系人，并可以一键存入CRM销售线索中。」[纷享销客线索获取Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:9>)
  可用于支持：外部数据检索对象和CRM线索写入用途。
- 「目前仅适用于找海外客户的场景。」[纷享销客线索获取Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:9>)
  可用于支持：明确的使用范围。
- 「企业管理员设置使用人员权限，有ShareAgent角色的用户可以使用（需要提前购买许可账号)」[纷享销客线索获取Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:13>)
  可用于支持：企业授权、角色和许可账号门槛。
- 「后续也可以在导航设置中，设置到主导航中。」[纷享销客线索获取Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:17>)
  可用于支持：Agent导航入口可配置到主导航。
- 「必须要有国家，行业信息。」[纷享销客线索获取Agent原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:23>)
  可用于支持：企业画像必填项。
- 「Agent开始调用第三方数据源、联网查询获取企业信息，最终输出企业列表」[纷享销客线索获取Agent原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:27>)
  可用于支持：企业检索的数据协作和输出对象。
- 「如果有不需要的企业，可以勾选后，移除当前企业。」[纷享销客线索获取Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:33>)
  可用于支持：用户可手动移除企业。
- 「针对剩下的企业，可以按角色寻找关键联系人信息」[纷享销客线索获取Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:39>)
  可用于支持：按企业和角色维度查找联系人。
- 「建议无邮箱的可以先移除，也可以手动勾选删除部分联系人。」[纷享销客线索获取Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:47>)
  可用于支持：按邮箱信息人工筛选联系人。
- 「针对筛选过的联系人丰富联系人信息，勾选后点击【丰富联系人数据】」[纷享销客线索获取Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:51>)
  可用于支持：筛选后对联系人执行信息丰富。
- 「针对最后查找到的线索，可以一键存入CRM销售线索中，进行后续跟进。」[纷享销客线索获取Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:55>)
  可用于支持：把最终线索写入CRM并进入后续跟进。
- 「每一次查询，每一次丰富，均会涉及第三方调用费用，前期产品灰度使用期间，暂时免费使用。」[纷享销客线索获取Agent原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:63>)
  可用于支持：查询及丰富动作的费用触发和灰度免费状态。
- 「目前试用阶段对企业数量做了限制，后续正式上线后会放开。」[纷享销客线索获取Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md:65>)
  可用于支持：帮助页所述试用数量限制及正式上线计划。

## 可用边界

- 本页标注日期为2026-09-14；用户许可、灰度免费、企业数量限制和后续正式上线计划的当前状态未核验。
- 原始HTML内的14张截图均没有官方图注。页面中的图片文字是根据可见界面作出的描述，不等同于官方功能定义。
- 截图中的德国伤口护理查询、155家企业、500条提示、Apollo标签、字段数量、预计耗时、Coca-Cola记录及其他行数据均为界面示例状态，不当作覆盖范围、固定供应商、默认字段或业务成效。
- 帮助页未说明数据供应商合同、费率、企业/联系人字段映射、准确率、去重逻辑、失败重试和CRM后续状态流转。

## 与已有内容的关系

- [[纷享销客ShareAgent]]：在已核读材料中作为线索获取Agent的角色授权和应用入口；跨材料归纳见实体页。

- [[纷享销客线索获取Agent]]：登记该具名AI能力的身份、用途和生命周期状态。
- [[纷享销客线索获取Agent的海外企业与联系人数据获取机制]]：解释企业检索、联系人补全和CRM线索写入机制。
- [[纷享销客线索获取Agent海外线索发现与入库参考方案]]：按角色和业务对象重建具体获客流程。
- [[纷享销客]]：共享产品实体由主控维护。

## 来源

- 原文：[/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md](/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/article.md)；URL：<https://help.fxiaoke.com/ee88/d0d2/ce1f/8cde>。
- 原始HTML：[/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/source.html](/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/线索获取Agent/source.html)；14张图注均为空，截图顺序与article.md中的图片对应。
