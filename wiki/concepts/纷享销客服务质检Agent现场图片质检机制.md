---
type: concept
title: 纷享销客服务质检Agent现场图片质检机制
concept_type: 机制
sources: [sources/纷享销客-服务质检Agent-20261014.md]
status: draft
tags: [纷享销客, 服务通, 现场工单, 检查组, 图片质检, 对比图库, 质检复核]
---
# 纷享销客服务质检Agent现场图片质检机制

> 在服务通现场工单检查组中，对工程师上传的图片按企业标准质检，并在图片旁反馈状态和原因；结果用于提示，不拦截作业。

## 是什么

这是服务质检Agent中的现场图片路径：管理员在检查组的图片检查项打开AI质检，配置企业参考图和文字要求；工程师提交检查组后，结果显示在上传图片旁。它不使用智能服务质检批量规则页。[服务质检Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:64>) [服务质检Agent原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:70>) [服务质检Agent原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:198>)

## 有什么用

该路径把图片规范检查嵌入现场工单检查组，支持在工程师提交现场材料后提示待质检、合格、不合格或异常；不合格/异常可显示原因供整改和管理人员复核。帮助页明确结果不阻断现场作业。[服务质检Agent原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:199>) [服务质检Agent原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:201>)

## 怎么运作

1. 管理员选择现场工单所用检查组及工程师上传照片的检查项，将字段类型设为图片并开启AI质检。未开启时仍可上传图片，但系统不自动质检。[服务质检Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:67>) [服务质检Agent原文，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:77>) [服务质检Agent原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:81>)
2. 管理员按企业服务规范配置对比图库，并用文字说明设备外观、屏幕状态、关键部位、拍摄完整度和不合格条件。帮助页建议参考图完整清晰，避免模糊、遮挡或差异过大。[服务质检Agent原文，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:88>) [服务质检Agent原文，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:98>) [服务质检Agent原文，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:100>)
3. 配置保存后，以测试工单提交检查组，确认图片旁能显示状态。工程师实际提交照片后查看系统结果；页面列出的状态为待质检、合格、不合格或异常。[服务质检Agent原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:102>) [服务质检Agent原文，第 194 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:194>) [服务质检Agent原文，第 199 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:199>)
4. 不合格或异常时，工程师查看原因，按企业规范重拍或补充检查项后重提；说明不清或与现场不符时保留记录，交服务管理人员复核。[服务质检Agent原文，第 207 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:207>) [服务质检Agent原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:211>) [服务质检Agent原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:212>)

## 怎么用

上线前确认服务质检能力已开通、管理员有检查组配置权限、检查组已有图片项，并准备符合企业规范的参考图和清晰的合格/不合格要求。先用测试工单验证状态和说明；没有结果时依次核对图片字段、质检开关、对比图库和文字要求是否保存。[服务质检Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:39>) [服务质检Agent原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:46>) [服务质检Agent原文，第 251 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:251>)

## 适用场景

适用于工程师在服务现场通过工单检查组提交设备或现场照片，需要按企业规范即时给出质检提示的场景。批量检查工单或客服会话字段、在业务节点触发并回写到对象字段时，应走 [[纷享销客服务质检Agent单据批量规则机制]]，两种配置入口各自维护。[服务质检Agent原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:31>) [服务质检Agent原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:109>)

## 容易混的点

现场图片质检与批量单据规则都叫服务质检，但入口、操作对象、触发和结果呈现不同：现场路径在检查组图片项启用，工程师提交后看图片旁状态；批量路径在系统设置中按对象和业务节点配规则，结果可回写到对象字段。帮助页要求同时检查文本和图片时分别配置规则。[服务质检Agent原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:65>) [服务质检Agent原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:109>) [服务质检Agent原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:138>)

## 失效边界

结果依赖企业提供的对比图和文字标准。标准不完整或图片不可识别时，可能返回不合格或异常，不能仅凭自动结果代替现场复核；质检提示也不阻断工程师继续完成作业。帮助页未提供准确率、误报率、测量样本、抽检比例或模型实现，因此不能据此判断自动判定质量。[服务质检Agent原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:56>) [服务质检Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:57>) [服务质检Agent原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:201>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-服务质检Agent-20261014]]：[服务质检Agent原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:64>)、[服务质检Agent原文，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:77>)、[服务质检Agent原文，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:88>)、[服务质检Agent原文，第 198 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:198>) | 检查组图片项配置、参考资料、工程师提交与状态、人工整改边界。 | EXTRACTED |
| [[纷享销客-服务质检Agent-20261014]]：[服务质检Agent原文，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:84>)、[服务质检Agent原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:94>)、[服务质检Agent原文，第 105 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:105>)、[服务质检Agent原文，第 203 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d089/1396-服务质检Agent/article.md:203>) | 截图中的图片项开关、图库、文字要求和移动端提交界面。 | OBSERVED |

## 相关

- [[纷享销客-服务质检Agent-20261014]]：回查原始帮助页、所有截图与配置步骤。
- [[纷享销客服务质检Agent单据批量规则机制]]：查看独立的批量规则路径。
- [[纷享销客服务质检Agent现场图片质检与单据批量质检]]：核对现场和批量机制的边界。
- [[纷享销客服务质检配置与结果核验方法]]：查看现场配置与测试步骤。
- [[纷享销客服务质检Agent]]：查看具名服务质检组件身份。
- [[纷享销客服务通]]：查看服务工单模块上下文。
