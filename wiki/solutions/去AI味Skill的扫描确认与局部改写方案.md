---
type: solution
title: 去AI味Skill的扫描确认与局部改写方案
tags: ["去AI味", "Skill", "脚本检测", "语义检测", "局部改稿"]
sources: ["sources/2026-11-15-去AI味Skill的语言学实验与局部改稿讲解.md"]
status: draft
case_origin: 外部
---

# 去AI味Skill的扫描确认与局部改写方案

> 保存视频作者所述改稿Skill：全盘扫描、定位问题、取得用户同意、克制修改并生成报告。

## 一、这是什么方案

### 业务场景与痛点

外·视频《开源一个可能是最全面的去AI味skill》中的具体项目。作者把两个月的风格测评规则封装为Skill，处理过度统一、比喻不贴切、密集同构句和提示性冒号。项目规范名未核实，本页按功能记录，不猜GitHub仓库。[去AI味Skill完整转写稿，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:9>) [去AI味Skill完整转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:23>)

### 核心角色与职责

| 角色 | 原文描述的职责 |
|---|---|
| 文本提供者/用户 | 给出原文，在检测之后同意修改 |
| Skill中的脚本 | 扫描形式特征 |
| Skill中的模型 | 进行语义检测、识别需要修改的内容 |
| 改稿流程 | 修改检测出的有问题部分，并生成报告 |

[去AI味Skill完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:25>) [去AI味Skill完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:25>)

## 二、方案怎么运转

### 业务流程与状态

输入原文→脚本和模型全盘扫描→识别需修改内容→用户同意→局部改稿→生成报告。原文没有给状态码、持久化状态或回滚实现；箭头仅整理作者口述顺序。[去AI味Skill完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:25>) [去AI味Skill完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:25>)

### 关键动作与功能点

| 用户动作 | 功能处理 | 产物与限制 |
|---|---|---|
| 提交文本 | 全盘扫描，结合脚本与模型语义检测 | 待改内容；未给字段和量表 |
| 同意修改 | 只修改检测出问题的部分 | 改后文本，尽量保留原文表达 |
| 查看结果 | 同时生成报告 | 报告样式和字段未公开 |

作者展示提示性冒号、“不是而是”和同构并列的修改案例；本次只有转写，未核读演示画面，不补写完整改前改后原句。提炼（INFERRED）：将扫描范围与写入范围区分，检测全文不意味着可以重写全文。[去AI味Skill完整转写稿，第 23 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:23>)

### 数据对象与字段

以下对象由作者输入、扫描、同意、修改和报告的口述流程辨识。[去AI味Skill完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:25>)

| 对象 | 可从口述确定的内容 | 未说明部分 |
|---|---|---|
| 输入文本 | 用户原文 | 格式、大小、存储方式 |
| 检测结果 | 哪些内容需要修改 | 风险分、坐标schema、阈值 |
| 用户同意 | 修改前的确认 | 是否支持逐项接受或撤销 |
| 改稿与报告 | 修改结果和报告 | 报告结构、版本、保存方式 |

这是语义对象清单，不是作者已公布的API字段。原文没有数据库基数、接口或代码实现。

## 三、边界与保障

### 系统协作与边界

[去AI味Skill完整转写稿，第 25 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:25>)

脚本做形式扫描，模型补语义；研究中的人工盲评是测评方法，不等于每次Skill改稿都自动安排人工评审。字面和含义的职责见 [[写作风格测评的脚本计数与语义判断边界]]。模型名称在ASR中多次变化，无法据此确认具体供应商或部署方式。

### AI 能力与评估

大模型承担语义检测，改稿目标来自风格实验。实验自述520万字和50万次判断并不等于此Skill上线后的质量指标；未给改稿效果、人类偏好提升率或误改率。作者的“模型无法判断比喻贴切度”属于其测评判断，并非所有模型能力的统一结论。[去AI味Skill完整转写稿，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:9>) [去AI味Skill完整转写稿，第 17 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:17>)

### 指标与验证

7000star是作者视频时点自述，不代表质量验证；2.4倍比喻量是研究中的数量关系，不是Skill效果；200多秒/2.6秒是测评模型读长文的自述，不是本改稿流程端到端延迟。[去AI味Skill完整转写稿，第 9 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:9>) [去AI味Skill完整转写稿，第 19 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:19>) [去AI味Skill完整转写稿，第 15 行](</Users/heng/Documents/AI_Learning/raw/Audio_transcript/douyin-7706506472939174586-5613bad956bd.md:15>)

## 四、怎么落地、还缺什么

### 待确认清单

- 该Skill的规范名称、真实仓库和版本分别是什么？
- 检测定义与阈值如何给出，是否能回指每个原句及理由？
- 用户能否逐项接受、拒绝或撤销修改，哪些内容会写回原文件？
- 报告具体包含哪些对照与证据，原文如何保留？
- 改稿效果是否有独立盲评，误改率与事实保留怎样核验？

### 相关

- [[AI写作风格标记与自然度判断边界]]：规则对象与误用边界。
- [[写作风格测评的脚本计数与语义判断边界]]：形式和语义如何分工。
- [[去AI味改稿的检测确认与最小修改方法]]：可迁移的最小改稿与结果检查。
- [[同题同事实配对语料的写作风格测评方法]]：规则来源的测评设计。
- [[2026-11-15-去AI味Skill的语言学实验与局部改稿讲解]]：完整证据与未核项。
