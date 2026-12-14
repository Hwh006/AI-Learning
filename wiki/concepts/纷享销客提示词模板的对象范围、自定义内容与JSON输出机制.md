---
type: concept
title: 纷享销客提示词模板的对象范围、自定义内容与JSON输出机制
concept_type: 机制
sources: [sources/纷享销客-提示词模板常见问题-20260810.md, sources/纷享销客-提示词模板概述-20260810.md, sources/纷享销客-提示词模板管理员配置指南-20260811.md, sources/纷享销客-提示词模板快速上手-20260810.md]
status: draft
tags: [纷享销客, 提示词模板, 主对象, 对象变量, 自定义设置, JSON输出]
---
# 纷享销客提示词模板的对象范围、自定义内容与JSON输出机制

> 提示词模板的主对象限定模板适用对象并可作为数据变量；自定义设置把属性和输出控制交给提示词文本，JSON模式则由输出设置定义变量格式。

## 是什么

该帮助页描述三个相互关联但作用不同的模板设置：主对象用于限定模板在哪类对象使用并可引用对象数据；自定义设置改变属性与输出的控制方式；JSON输出设置为生成文本指定结构格式。页面标注日期为2026-08-10，未说明当前租户是否已经配置这些能力。[提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>) [提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>) [提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)

## 有什么用

设置主对象可限定提示词模板的使用对象，并在模板中引用该对象的数据变量。自定义设置适合由提示词正文决定风格、长度和输出格式的场景；需要JSON输出时，帮助页提供在输出设置中选择类型、定义变量格式的配置路径。[提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>) [提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>) [提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)

## 怎么运作

### 创建场景与可选输入

快速上手页把场景分类作为模板用途选择项；页面文字说明按业务使用场景选择，配图进一步列出自定义场景、营销邮件、对象字段与对象组件及其示例用途。该类别表属于截图观察，说明帮助页展示的分类，不代表租户当前开通状态。除自定义场景外主对象必填；图片输入和自定义变量是可选设置，自定义提示词变量仅针对自定义场景类型。图片来源可选 NPath 或图片 URL，原文未给出图片格式、大小与数量限制。[提示词模板快速上手，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:18>) [提示词模板快速上手，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:22>) [提示词模板快速上手，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:24>) [提示词模板快速上手，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:26>)

![提示词模板场景分类及说明](../assets/fxiaoke-help/纷享销客提示词模板快速上手/image-02.png)

截图表格把场景分类与用途说明并列，展示自定义场景可由ShareAgent、函数和Flow调用，以及营销邮件、对象字段和对象组件的示例用途；它支持类别说明，不证明当前租户均已启用。

### 主对象范围与变量

主对象决定模板能在哪个对象使用，也可以作为主对象数据变量在模板中引用。除“自定义场景”类型外，主对象为必填项；帮助页没有给出变量的语法或命名示例。[提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>)

### 自定义设置

开启自定义设置后，模板隐藏属性设置和输出设置；指南说明提示词风格、长度限制和输出格式等由提示词正文决定。未启用该设置时，属性与输出设置会自动生成内容，并与用户编写的提示词组成整体后发送给模型。这补充了控制权转移之前的标准组装路径。[提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>) [提示词模板管理员配置指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/8486-提示词模板管理员配置指南/article.md:70>) [提示词模板管理员配置指南原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/8486-提示词模板管理员配置指南/article.md:72>)

### JSON输出

在输出设置中选择JSON类型并定义输出变量格式；帮助页称提示词生成文本会严格按照该格式生成。原文没有提供结构示例或格式验证步骤，不能据此推断生成结果必定通过解析器校验。[提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)

## 怎么用

确定模板处理的对象后设置主对象；若希望界面属性和输出选项参与整体提示词组装，按标准设置配置；若希望完全自行编写提示词并控制风格、长度和输出格式，可开启自定义设置。FAQ还给出JSON输出设置路径，但两份帮助页没有说明它与自定义设置同时使用的组合规则，配置时应在实际界面核验。[提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>) [提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>) [提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)

变量未生效时，按[[纷享销客提示词模板变量未生效的预览排查方法]]核对占位变量、预览测试值和替换结果。[提示词模板常见问题，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:17>)

## 适用场景

适用于提示词模板的对象范围选择、主对象变量引用、自定义提示词内容设置，以及按格式要求输出JSON的配置说明。主对象必填例外仅适用于页面所称的自定义场景类型。[提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>) [提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>) [提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)

## 容易混的点

- 主对象数据变量与预览调试时手动设置的测试值是两类说明：FAQ分别给出主对象可作为数据变量，以及预览中为每个变量设置测试值；未说明二者的命名或绑定关系。[提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>) [提示词模板常见问题，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:17>)
- 自定义设置把输出格式交由提示词内容决定；JSON FAQ则介绍输出设置中的类型与变量格式。原文没有明确二者同时配置的组合规则。[提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>) [提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)
- 本FAQ没有说明其模板是否就是业务洞察Agents的企业子模板，相关配置见[[纷享销客业务洞察Agents提示词子模板配置机制]]；统计图或驾驶舱AI洞察提示词有单独的资源配置机制，见[[纷享销客分析Agent自定义洞察提示词模板机制]]。不要把不同页面所述模板直接合并为同一作用范围。

## 失效边界

帮助页未说明具体变量语法、变量数据来源、输出变量格式示例、JSON校验行为，以及自定义设置与JSON设置的组合关系。生成文本“严格按格式生成”是页面的功能描述，不是本页独立验证结果。页面标注日期为2026-08-10，不能据此推断当前租户的配置状态。[提示词模板常见问题，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:4>) [提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[纷享销客-提示词模板快速上手-20260810]] [提示词模板快速上手，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:18>)；[提示词模板快速上手，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:22>)；[提示词模板快速上手，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:24>)；[提示词模板快速上手，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/a97d-提示词模板快速上手/article.md:26>) | 补充创建场景分类及主对象、图片输入、自定义变量的条件；类别具体说明见截图观察。 | EXTRACTED（帮助页标注日期2026-08-10） |
| [[纷享销客-提示词模板管理员配置指南-20260811]] [提示词模板管理员配置指南原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/8486-提示词模板管理员配置指南/article.md:19>)；[提示词模板管理员配置指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/8486-提示词模板管理员配置指南/article.md:70>)；[提示词模板管理员配置指南原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/8486-提示词模板管理员配置指南/article.md:72>) | 补充主对象设置及标准提示词组装、自定义设置的控制边界。 | EXTRACTED（帮助页标注日期2026-08-11） |
| [[纷享销客-提示词模板概述-20260810]] [提示词模板概述原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/77c0-提示词模板概述/article.md:9>) | 模板的可复用定义、客户/产品占位变量及填入真实相关CRM数据后的个性化描述；没有变量语法或绑定配置。 | EXTRACTED（帮助页标注日期2026-08-10） |
| [[纷享销客-提示词模板常见问题-20260810]] [提示词模板常见问题，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:9>)；[提示词模板常见问题，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:13>)；[提示词模板常见问题，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/489d/3fec-提示词模板常见问题/article.md:21>) | 主对象的适用范围、提示词自定义设置影响和JSON输出配置。 | EXTRACTED（帮助页标注日期2026-08-10） |

![提示词模板自定义设置编辑界面](../assets/fxiaoke-help/纷享销客提示词模板管理员配置指南/image-03.png)

图中自定义设置开关已打开，属性/输出控制区在该截图状态下不显示；帮助页正文进一步说明切换后的控制范围。此图只记录截图中的界面观察。

## 相关

- [[纷享销客提示词模板创建前提与字段配置方法]]：按权限前提、场景和字段完成模板创建。
- [[纷享销客-提示词模板快速上手-20260810]]：回查创建前提与表单场景示例。
- [[纷享销客提示词模板变量来源与运行时替换机制]]：查看模板变量的七类来源及运行时替换与预览边界。
- [[纷享销客提示词模板标准设置与自定义设置的选择]]：按属性、输出控制权选择两种设置路径。
- [[纷享销客提示词模板变量未生效的预览排查方法]]：核对模板变量占位与生成预览替换结果。
- [[纷享销客-提示词模板常见问题-20260810]]：回查原文问答及日期口径。
- [[纷享销客-提示词模板概述-20260810]]：查看模板复用及CRM数据填充定义。
- [[提示词组成要素与指示设计机制]]：查看通用提示词内容结构与指示设计，不把它误当作纷享产品字段或配置规则。
- [[纷享销客业务洞察Agents提示词子模板配置机制]]：查看业务洞察Agents的企业子模板配置范围。
- [[纷享销客分析Agent自定义洞察提示词模板机制]]：查看统计图或驾驶舱资源级AI洞察提示词配置。
- [[纷享销客]]：查看产品来源索引。
