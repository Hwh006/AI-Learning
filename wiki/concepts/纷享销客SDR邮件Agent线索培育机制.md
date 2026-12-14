---
type: concept
title: 纷享销客SDR邮件Agent线索培育机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-【25年10月】AI产品更新说明.md, sources/纷享销客SDR邮件Agent（2025-10-11帮助页）.md, sources/纷享销客-SDR智能工作台方案介绍-20260210.md]
tags: [纷享销客, SDR邮件Agent, 线索培育, 自动跟进规则, 负责人路由, 评分转池, 邮件审核]
---
# 纷享销客SDR邮件Agent线索培育机制
> SDR邮件Agent按线索跟进规则撰写培育邮件，并依据负责人字段分配机器人或员工跟进；评分达标与否可触发线索池流转。

## 是什么
SDR邮件Agent将自动跟进规则和邮件生成组合，用于沟通、培育与清洗线索。2025-10-27公告描述按时间节奏、回复风格和语言生成情境邮件，并由人工审核后发送；2025-10-11帮助页进一步说明负责人路由、跟进分值转池及可选审核列表，两份材料是不同日期的记录，不据此推断版本演进或当前启用状态。[2025年10月AI产品更新说明原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:76>) [SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)

### 2026-02-10帮助页的邮件跟进概览

另一篇页面标注2026-02-10的SDR工作台介绍称，配置跟进规则和接待规则后，进入所配置机器人跟进线索池的线索触发机器人写邮件；开启人工审核时可在邮件列表查看和优化AI输出，用户回复后页面称AI继续邮件互动直至预约销售会议。[SDR智能工作台方案介绍原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/37cf-SDR智能工作台方案介绍/article.md:99>) [SDR智能工作台方案介绍原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/37cf-SDR智能工作台方案介绍/article.md:103>) [SDR智能工作台方案介绍原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/37cf-SDR智能工作台方案介绍/article.md:109>)。该来源补充的是产品概览，不替代2025-10-11帮助页对负责人为空/员工分支、评分转池和审核路径的细节，也不证明当前租户启用或实际发送。

## 有什么用
把线索跟进中的重复邮件撰写交由规则触发的邮件生成处理，同时保留人员确认邮件内容的机会。原文没有提供转化提升或节省时间等量化验证。[SDR邮件Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:9>) [2025年10月AI产品更新说明原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:76>)

## 怎么运作
### 规则输入与触发
跟进规则可包含时间节奏、回复风格和语言；线索进入配置的机器人跟进池后，机器人按规则写邮件。2025-10-11帮助页另提及评分模型、业务规则、话题库、沟通话术案例及接待配置步骤；具体配置位置与数值按该页面给出的界面和要求核对，不外推为统一默认值。[SDR邮件Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:9>) [SDR邮件Agent原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:17>) [SDR邮件Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>)

### 负责人字段决定执行主体
线索进入设置的线索池且SDR负责人为空时，由SDR Agent公共机器人跟进并可自动写邮件；负责人为员工时改由员工跟进，机器人不再写邮件。这个边界回答谁跟进，不证明员工路径也能使用同一自动邮件生成能力。具体差异见[[纷享销客SDR Agent与员工线索跟进的责任边界]]。[SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)

### 跟进结果与邮件审核
按跟进设置与客户沟通后，分值达标可移入其他线索池，帮助页举例为销售线索池；仍不达标则移入另一线索池，举例为沉睡线索池。该页没有定义评分算法或转池阈值。若开启审核，生成邮件进入审核列表；人员点击邮件后可编辑修改并执行审核。审核与跟进主体是不同条件，材料未说明审核拒绝、退回或重生成规则。[SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) [SDR邮件Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>) [SDR邮件Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>)

## 怎么用
按组织已确定的培育目标设置节奏、风格和语言，配置跟进线索池、评分模型与达标/未达标去向，并完成帮助页要求的接待相关配置。开启人工审核时，可在审核列表查看草稿，点击邮件后再核对和修改内容。设置中应以租户实际可配置项为准；截图里的BANT、60分、工作时段、字段集合及知识空间均只是界面样例。具体核验步骤见[[纷享销客SDR邮件规则配置与线索流转核验方法]]。[SDR邮件Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:13>) [SDR邮件Agent原文，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:29>) [SDR邮件Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>)

## 适用场景
帮助页所述场景是按规则持续跟进、培育与清洗线索，直到预约销售会议等CTA。负责人字段为空的已配置线索池走公共机器人分支；负责人为员工则由员工接续跟进。[SDR邮件Agent原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:9>) [SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)

## 容易混的点
“机器人可自动写邮件”不等于邮件必然直接发出：2025-10-11帮助页明确存在可开启的审核列表与人工编辑审核动作；2025-10-27公告也称邮件支持人工审核后发送。两份材料分别记录不同日期表述，不能把公告状态扩写成当前租户配置。[SDR邮件Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>) [SDR邮件Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>) [2025年10月AI产品更新说明原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:76>)

## 失效边界
帮助页没有给出评分模型算法、分值达标规则、发送失败处置、员工接手后的自动动作或审核拒绝流程。截图中的BANT模型、60分、工作日时段、字段与知识空间名称不能作为默认值。2025-10-27公告所标“灰度”仅属于该公告时点；2025-10-11帮助页未声明发布状态，当前租户是否开通仍未知。[2025年10月AI产品更新说明原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:23>) [2025年10月AI产品更新说明原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:25>) [SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>) [2025年10月AI产品更新说明原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:64>)

## 来源与证据
| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客SDR邮件Agent（2025-10-11帮助页）]]：负责人条件与评分转池见[SDR邮件Agent原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:21>)；审核进入和动作见[SDR邮件Agent原文，第 33 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:33>) [SDR邮件Agent原文，第 37 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:37>)。 | 负责人字段为空时机器人跟进并可自动写邮件；负责人为员工时由员工跟进且机器人停止写邮件；分值结果决定转池方向；开启审核后邮件进入审核列表并可编辑审核。 | EXTRACTED，仅限该帮助页表述；截图样例不代表租户状态。 |
| [[纷享销客-【25年10月】AI产品更新说明]]：[2025年10月AI产品更新说明原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:64>) [2025年10月AI产品更新说明原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/51a7/dbd2-【25年10月】AI产品更新说明/article.md:76>)。 | 该公告以灰度状态描述SDR邮件Agent按节奏、风格和语言生成邮件并支持人工审核后发送。 | EXTRACTED，仅限页面标注日期2025-10-27的公告；不覆盖其他日期材料或当前租户。 |
| [[纷享销客-SDR智能工作台方案介绍-20260210]]：帮助页标注日期2026-02-10，规则前置/跟进池触发见[SDR智能工作台方案介绍原文，第 99 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/37cf-SDR智能工作台方案介绍/article.md:99>)；可选审核与回信后续见[SDR智能工作台方案介绍原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/37cf-SDR智能工作台方案介绍/article.md:103>) [SDR智能工作台方案介绍原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/37cf-SDR智能工作台方案介绍/article.md:109>)。 | 介绍规则设置后机器人跟进池触发写邮件；审核为条件分支；客户回信后页面描述AI继续邮件互动。该概览没有说明失败处置或当前租户状态。 | 仅限页面标注2026-02-10的帮助页口径；未证实执行结果。 |

## 图片与界面说明

![跟进动作与线索池转移规则配置](../assets/fxiaoke-help/sdr-email-agent-20251011/image-03.png)
画面展示跟进线索池、分值达标和未达标的转移去向、时间/首次动作和审核开关等设置项。截图帮助定位配置对象，字段值仅为样例，不能据此写成默认阈值。[SDR邮件Agent原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:19>)

![邮件审核列表中的字段与状态](../assets/fxiaoke-help/sdr-email-agent-20251011/image-07.png)
列表展示标题、发件/收件人、处理状态、AI创建、机器人类型、人工确认及操作等列；示例行含草稿、待确认和发送成功状态，用于说明审核列表可查看内容，不证明实际发送结果。[SDR邮件Agent原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:35>)

![邮件详情与跟进计划](../assets/fxiaoke-help/sdr-email-agent-20251011/image-08.png)
详情区展示邮件主题和正文、“审批通过”“内容优化”操作，旁侧跟进计划显示若干邮件状态示例；用于说明邮件可进入人工查看与操作。[SDR邮件Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:39>)

![邮件内容优化弹窗](../assets/fxiaoke-help/sdr-email-agent-20251011/image-09.png)
弹窗包含可编辑主题和正文、改写建议、重新生成、保存和取消控件；这些界面动作不证明建议质量或内容会自动采纳。[SDR邮件Agent原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d0d2/6031/0110-SDR邮件Agent/article.md:41>)

## 相关
- [[纷享销客]]：返回品牌能力索引。
- [[纷享销客SDR智能工作台线索画像、补全与分层机制]]：查看邮件培育之前的画像、补全和线索分层概览。
- [[纷享销客SDR Agent]]：查看具名产品及已核读能力来源。
- [[纷享销客SDR Agent与员工线索跟进的责任边界]]：查看负责人字段对应的机器人/员工职责划界。
- [[纷享销客SDR邮件规则配置与线索流转核验方法]]：按配置项和结果状态执行核验。
- [[纷享销客SDR Agent的WABA线索识别与转CRM机制]]：查看WhatsApp渠道的另一条线索识别机制。
- [[纷享销客SDR邮件Agent（2025-10-11帮助页）]]：回到本次帮助页证据。
- [[纷享销客-SDR智能工作台方案介绍-20260210]]：回到SDR工作台邮件跟进概览。
- [[纷享销客-【25年10月】AI产品更新说明]]：回到2025-10-27公告证据。
