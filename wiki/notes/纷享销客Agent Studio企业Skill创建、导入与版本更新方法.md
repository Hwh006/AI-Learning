---
type: note
note_type: methodology
title: 纷享销客Agent Studio企业Skill创建、导入与版本更新方法
tags: [纷享销客, Agent Studio, 企业Skill, AI创建, zip导入, Skill编辑, 版本管理]
sources: [sources/纷享销客-Agent-Studio管理员配置指南-20260811.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客Agent Studio企业Skill创建、导入与版本更新方法

> 在纷享销客Agent Studio维护企业Skill时，按“决定创建/导入方式—完成技能库写入—在线编辑并查看新版本”的帮助页路径操作。

## 适用场景与问题

当管理员要为企业技能库添加新Skill、把外部Skill迁入，或修改已有Skill内容时，可按本页区分AI创建、压缩包导入和在线编辑。此方法只还原2026-08-11帮助页给出的产品路径；它未定义生成内容质量验收、权限审批或版本保留策略。[Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio管理员配置指南原文，第 144 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:144>) [Agent Studio管理员配置指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:146>)

## 进入技能库并选择创建方式

进入路径为管理后台 → AI平台管理 → Agent Studio → Agent技能库。页面给出AI创建和导入两种创建方式：如果使用AI创建，点击AI创建Skill并以自然语言描述业务功能；帮助页称AI会结合场景、调用系统Built-in工具和ShareCRM CLI中的业务方法，创建后上传到企业技能库。该描述是页面提供的产品能力说法，不保证每次生成内容均正确或可直接投入使用。[Agent Studio管理员配置指南原文，第 144 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:144>) [Agent Studio管理员配置指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:146>) [Agent Studio管理员配置指南原文，第 152 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:152>)

![企业技能库管理入口](../assets/fxiaoke-help/af31/image-10.png)

截图可见技能库列表以及AI创建Skill、导入技能的按钮，可据此定位两种创建入口。[Agent Studio管理员配置指南原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:148>)

![AI创建技能菜单](../assets/fxiaoke-help/af31/image-11.png)

菜单展示从技能库发起AI创建的操作控件；截图本身未展示具体提示词或生成结果。[Agent Studio管理员配置指南原文，第 154 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:154>)

![AI创建技能能力示意](../assets/fxiaoke-help/af31/image-12.png)

图中将SkillCreator、Built-in工具、ShareCRM CLI业务能力与Skill产出连接起来，说明帮助页描述的创建能力来源。[Agent Studio管理员配置指南原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:156>)

## 导入外部Skill压缩包

准备外部Skill的zip包后，通过导入入口上传。帮助页明确规定包内`SKILL.md`文件的YAML frontmatter必须包含`name`和`description`；页面举例此方式用于把外部平台下载的Skill迁到纷享平台。帮助页没有说明压缩包大小、文件校验、安全扫描或导入失败恢复方式。[Agent Studio管理员配置指南原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:160>) [Agent Studio管理员配置指南原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:162>)

![Skill压缩包导入界面](../assets/fxiaoke-help/af31/image-13.png)

截图显示文件上传/拖放区域和文件格式说明；前置字段要求以正文中`SKILL.md`的YAML规则为准。[Agent Studio管理员配置指南原文，第 164 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:164>)

## 在线编辑和版本更新

进入Skill编辑页面后，可以在线编辑Markdown文档，也可执行导入更新和导出。页面称每次保存自动生成一个新版本，用于版本追溯和回退；因此修改完成后可查看版本选择控件确认新增版本。文档未说明版本审批、自动发布或回滚具体步骤，不把“产生新版本”解释为对用户生效。[Agent Studio管理员配置指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:168>) [Agent Studio管理员配置指南原文，第 172 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:172>)

![Skill在线编辑器与版本列表](../assets/fxiaoke-help/af31/image-14.png)

截图展示技能文件树、编辑区和版本选择/保存/导入导出控件，帮助定位编辑和版本入口；不据截图推断编辑权限或版本状态。[Agent Studio管理员配置指南原文，第 170 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:170>)

## 失效边界

本方法不替代对Skill内容正确性、业务适用性和执行安全的独立检查；帮助页未说明统一验收判据。zip导入的明确结构前提只有`SKILL.md` YAML frontmatter中的`name`和`description`，不要把其他猜测的目录/字段要求当作产品硬规则。版本保存行为限定为帮助页描述，不代表租户当前配置。[Agent Studio管理员配置指南原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:162>) [Agent Studio管理员配置指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:168>)

## 来源与证据

本方法仅依据[[纷享销客-Agent-Studio管理员配置指南-20260811]]，页面标注日期为2026-08-11。Skill整体封装与Agent挂载机制见[[纷享销客Agent Studio企业Skill创建、挂载与版本管理机制]]。[Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio管理员配置指南原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:136>) [Agent Studio管理员配置指南原文，第 144 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:144>) [Agent Studio管理员配置指南原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:162>) [Agent Studio管理员配置指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:168>)

## 相关

- [[纷享销客Agent Studio企业Skill创建、挂载与版本管理机制]]：先理解技能库、Agent挂载和保存版本的机制边界。
- [[纷享销客新版Agent Builder配置与调试机制]]：回到Agent整体配置和调试流程。
- [[纷享销客Agent Studio]]：查看执行这些管理动作的产品后台。
- [[纷享销客-Agent-Studio管理员配置指南-20260811]]：查看该方法的原始字段、操作步骤和截图证据。
- [[纷享销客]]：回查品牌实体中Agent Studio的来源索引和日期限定能力摘要。


## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 首版整理AI创建、压缩包导入和在线版本更新路径 | 基于页面标注日期为2026-08-11的管理员指南 |
