---
type: source
title: 纷享销客-Agent-Studio管理员配置指南-20260811
source_path: raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md
sha256: 29cf953e24399c7f780cd6c91b890a6f10e8d34e4af49c245b0694202f735fc8
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-13
status: draft
tags: [纷享销客, Agent Studio, 企业Skill, Agent操作库, sharecrm CLI, 上下文变量, 事件日志, SubAgent]
---
# 纷享销客-Agent-Studio管理员配置指南-20260811

## 核心观点

页面标注日期为2026-08-11，面向企业管理员与业务配置人员，讲解Agent Studio设计器、基本信息和模型/提示词配置、Skill的创建挂载与版本管理、Agent工具及操作库、知识库绑定、上下文变量、事件日志和企业内Agent发现。指南把使用中版本定义为用户端正在生效的版本，列出Agent操作库和sharecrm CLI的配置关系，并说明事件日志需先开启。以上只反映帮助页说明，不代表任何租户已开通或当前配置状态。[Agent Studio管理员配置指南原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:4>) [Agent Studio管理员配置指南原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:7>) [Agent Studio管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:22>) [Agent Studio管理员配置指南原文，第 152 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:152>) [Agent Studio管理员配置指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:168>) [Agent Studio管理员配置指南原文，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:208>) [Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>) [Agent Studio管理员配置指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:291>) [Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>)

## 材料主题与事实

| 主题 | 页面明确说明 | 原文位置 |
|---|---|---|
| 页面目标与入口 | 面向企业管理员及业务配置人员；设计器路径从管理后台的AI平台管理进入Agent Studio。 | [Agent Studio管理员配置指南原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:7>) [Agent Studio管理员配置指南原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:11>) |
| 设计器与版本 | 设计器为三栏加顶栏；使用中版本代表用户端正在生效，可将非使用中版本切为使用中、复制为新版本调试或删除非使用中版本。 | [Agent Studio管理员配置指南原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:13>) [Agent Studio管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:22>) [Agent Studio管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:23>) [Agent Studio管理员配置指南原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:24>) [Agent Studio管理员配置指南原文，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:25>) |
| 配置字段 | 详细信息包括名称、API Name、Agent设定、描述、适用范围、类型和头像；模型信息含模型厂商与模型选择；欢迎语包含标题、正文和快捷问题。 | [Agent Studio管理员配置指南原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:58>) [Agent Studio管理员配置指南原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:70>) [Agent Studio管理员配置指南原文，第 71 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:71>) [Agent Studio管理员配置指南原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:72>) [Agent Studio管理员配置指南原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:74>) [Agent Studio管理员配置指南原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:75>) [Agent Studio管理员配置指南原文，第 82 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:82>) [Agent Studio管理员配置指南原文，第 83 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:83>) [Agent Studio管理员配置指南原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:89>) [Agent Studio管理员配置指南原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:91>) |
| 系统提示词 | 页面将Agent设定描述为行为边界与执行风格，列出身份、能力、职责边界、工具偏好、安全规则。 | [Agent Studio管理员配置指南原文，第 97 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:97>) [Agent Studio管理员配置指南原文，第 101 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:101>) [Agent Studio管理员配置指南原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:102>) [Agent Studio管理员配置指南原文，第 103 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:103>) [Agent Studio管理员配置指南原文，第 104 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:104>) [Agent Studio管理员配置指南原文，第 105 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:105>) |
| Skill | 页面把Skill描述为Agent可调用的业务能力单元；企业技能库支持Agent挂载，Skill可AI创建或导入，在线编辑可导入更新/导出且每次保存新版本。 | [Agent Studio管理员配置指南原文，第 113 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:113>) [Agent Studio管理员配置指南原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:136>) [Agent Studio管理员配置指南原文，第 146 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:146>) [Agent Studio管理员配置指南原文，第 152 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:152>) [Agent Studio管理员配置指南原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:160>) [Agent Studio管理员配置指南原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:162>) [Agent Studio管理员配置指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:168>) [Agent Studio管理员配置指南原文，第 172 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:172>) |
| 工具与操作库 | ShareAgent通过工具交互；页面分列平台Built-in工具和操作库工具，并称Agent操作库把企业能力映射至sharecrm CLI。配置条目含操作类型/元数据、名称/API Name、指令、分类、Method和输入输出参数。 | [Agent Studio管理员配置指南原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:176>) [Agent Studio管理员配置指南原文，第 178 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:178>) [Agent Studio管理员配置指南原文，第 186 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:186>) [Agent Studio管理员配置指南原文，第 187 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:187>) [Agent Studio管理员配置指南原文，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:212>) [Agent Studio管理员配置指南原文，第 218 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:218>) [Agent Studio管理员配置指南原文，第 222 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:222>) [Agent Studio管理员配置指南原文，第 228 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:228>) [Agent Studio管理员配置指南原文，第 232 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:232>) [Agent Studio管理员配置指南原文，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:240>) [Agent Studio管理员配置指南原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:242>) [Agent Studio管理员配置指南原文，第 250 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:250>) [Agent Studio管理员配置指南原文，第 252 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:252>) [Agent Studio管理员配置指南原文，第 253 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:253>) |
| 知识库 | 页面列企业已有知识库空间和本地文件上传两类来源，并以产品手册、话术、PDF合同、FAQ作适用示例。 | [Agent Studio管理员配置指南原文，第 259 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:259>) [Agent Studio管理员配置指南原文，第 263 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:263>) [Agent Studio管理员配置指南原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:264>) |
| 上下文变量 | 页面列系统变量、渠道变量与自定义变量，并称通过KV方式注入Agent的System Prompt；表中举当前时间、SessionId、群聊信息和自定义查询条件等字段。 | [Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>) [Agent Studio管理员配置指南原文，第 276 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:276>) [Agent Studio管理员配置指南原文，第 277 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:277>) [Agent Studio管理员配置指南原文，第 278 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:278>) |
| 事件日志 | 每次用户Query作为事件记录；列出用户输入、模型思考、工具输入输出、最终回答、开始时间、耗时和Token消耗，并要求先在基本信息中开启事件日志。 | [Agent Studio管理员配置指南原文，第 282 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:282>) [Agent Studio管理员配置指南原文，第 284 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:284>) [Agent Studio管理员配置指南原文，第 285 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:285>) [Agent Studio管理员配置指南原文，第 286 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:286>) [Agent Studio管理员配置指南原文，第 287 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:287>) [Agent Studio管理员配置指南原文，第 288 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:288>) [Agent Studio管理员配置指南原文，第 289 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:289>) [Agent Studio管理员配置指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:291>) |
| Agent发现 | 帮助页称企业内部Agent可作为SubAgent被ShareAgent发现和调用，并将描述字段列为main Agent判断是否调用的依据。 | [Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) |

## 证据摘录

### 页面与版本

- 「本指南面向企业管理员与业务配置人员，介绍如何在 Agent Studio 中配置、管理和发布智能体（Agent）。」[Agent Studio管理员配置指南原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:7>) 〔§Agent Studio 管理员配置指南〕
  可用于支持：该指南的目标读者和内容范围。
- 「使用中版本代表在用户端正在生效的版本」[Agent Studio管理员配置指南原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:22>) 〔§顶栏：多版本管理〕
  可用于支持：帮助页对使用中版本状态的定义。
- 「非使用中版本显示此按钮，点击后当前版本切换为使用中版本」[Agent Studio管理员配置指南原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:23>) 〔§顶栏：多版本管理〕
  可用于支持：页面列出的版本生效切换动作。
- 「从企业的技能库中选择技能添加到 Agent。」[Agent Studio管理员配置指南原文，第 136 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:136>) 〔§在 Agent 中添加技能〕
  可用于支持：从企业技能库选择Skill并挂载到Agent的操作。
- 「Skill 的每次保存都会自动保存一个新版本」[Agent Studio管理员配置指南原文，第 168 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:168>) 〔§编辑技能〕
  可用于支持：帮助页描述的保存与版本记录关系。

### 操作库、知识库和运行记录

- 「从可用工具中选择最合适的工具。」[Agent Studio管理员配置指南原文，第 179 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:179>) 〔§Agent 工具〕
  可用于支持：页面列出的工具调用循环中选择工具这一步。
- 「Method | CLI 的方法名」[Agent Studio管理员配置指南原文，第 242 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:242>) 〔§Agent 工具〕
  可用于支持：页面对Method的定义及其与CLI操作接口标识的关系。
- 「本地文件上传   | 产品手册、话术、PDF 合同、FAQ」[Agent Studio管理员配置指南原文，第 264 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:264>) 〔§知识库管理〕
  可用于支持：帮助页列出的本地上传资料类型示例。
- 「上下文变量通过 KV（Key-Value）方式注入到 Agent 的 System Prompt 中。」[Agent Studio管理员配置指南原文，第 270 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:270>) 〔§上下文管理〕
  可用于支持：页面对变量注入形式和目标位置的描述。
- 「需要在 Agent 基本信息中开启事件日志后才会记录。」[Agent Studio管理员配置指南原文，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:291>) 〔§事件日志〕
  可用于支持：事件日志记录前提。
- 「所有的纷享企业内部 Agent，都可以作为 SubAgent 被 ShareAgent（main Agent）发现并调用。」[Agent Studio管理员配置指南原文，第 297 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:297>) 〔§Agent 发现〕
  可用于支持：帮助页描述的SubAgent范围与发现调用关系；不说明匹配算法或租户状态。

## 图片与界面说明

![Agent设计器三栏布局和顶栏](../assets/fxiaoke-help/af31/image-01.png)

截图展示设计器中心编辑画布、侧边菜单和右侧预览区域以及顶栏；界面分区分别承载Agent配置入口、版本操作与调试预览，说明帮助页所称三栏+顶栏布局。[Agent Studio管理员配置指南原文，第 15 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:15>)

![版本选择列表](../assets/fxiaoke-help/af31/image-02.png)

下拉列表中可见V1至V6版本项和使用状态标识，旁边有复制/切换等顶栏控件；画面用于定位版本管理入口，不证明当前租户版本数或哪一版实际生效。[Agent Studio管理员配置指南原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:28>)

![设计器侧边栏菜单](../assets/fxiaoke-help/af31/image-03.png)

截图列出基本信息、技能、知识库、上下文和事件日志等菜单，帮助管理员从一个设计器进入不同配置分区。[Agent Studio管理员配置指南原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:40>)

![草稿调试预览与工具链](../assets/fxiaoke-help/af31/image-04.png)

截图右侧预览区含对话输入与回复，旁边可见运行过程/工具调用详情；可用于定位草稿调试及查看工具链的界面作用，不视为真实运行指标。[Agent Studio管理员配置指南原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:50>)

![Agent基本信息字段界面](../assets/fxiaoke-help/af31/image-05.png)

表单截图展示Agent身份/描述等字段和模型、欢迎语相关区块，帮助定位基本信息表单中的配置对象；遮挡部分不补猜字段值。[Agent Studio管理员配置指南原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:62>)

![系统提示词配置界面](../assets/fxiaoke-help/af31/image-06.png)

截图显示系统提示词编辑区域及其身份、职责或安全约束等说明位置，支持配置者按角色和边界编辑Agent设定。[Agent Studio管理员配置指南原文，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:107>)

![Skill能力封装示意](../assets/fxiaoke-help/af31/image-07.png)

示意图连接Know-how、Skill、Agent和触发/业务动作，表达Skill在业务知识与Agent执行之间的封装关系；不据此推断平台内部运行架构。[Agent Studio管理员配置指南原文，第 115 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:115>)

![从技能库添加Skill入口](../assets/fxiaoke-help/af31/image-08.png)

截图显示Agent编辑页的技能区及“从技能库添加”动作入口，用于给当前Agent选择已有技能。[Agent Studio管理员配置指南原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:138>)

![选择企业Skill的列表弹窗](../assets/fxiaoke-help/af31/image-09.png)

弹窗列表可见名称、API名称、描述、关联Agent、创建者与创建时间等列，并提供搜索/筛选和勾选操作，支持从列表挑选Skill。[Agent Studio管理员配置指南原文，第 140 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:140>)

![企业技能库管理页面](../assets/fxiaoke-help/af31/image-10.png)

页面展示技能库表格与AI创建Skill、导入技能等操作入口，表格用于管理企业范围内可用的技能记录。[Agent Studio管理员配置指南原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:148>)

![AI创建Skill菜单](../assets/fxiaoke-help/af31/image-11.png)

截图显示AI创建Skill入口及其菜单，帮助定位从技能库发起自然语言创建的功能。[Agent Studio管理员配置指南原文，第 154 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:154>)

![Skill创建能力链路示意](../assets/fxiaoke-help/af31/image-12.png)

图示把SkillCreator、内置工具、ShareCRM CLI业务能力和Skill产出关联起来，说明帮助页表达的创建能力来源，不证明所有Skill自动生成结果均可直接使用。[Agent Studio管理员配置指南原文，第 156 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:156>)

![上传Skill压缩包界面](../assets/fxiaoke-help/af31/image-13.png)

导入界面显示zip文件拖放/选择区域及上传说明；配合正文中的SKILL.md与YAML字段条件，用于创建外部技能导入的操作入口。[Agent Studio管理员配置指南原文，第 164 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:164>)

![在线编辑Skill与版本操作](../assets/fxiaoke-help/af31/image-14.png)

截图显示文件树、Markdown编辑器和版本选择/保存/导入导出控件，支持在线编辑及版本追溯功能定位。[Agent Studio管理员配置指南原文，第 170 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:170>)

![Agent操作库目录](../assets/fxiaoke-help/af31/image-15.png)

截图列出操作库中的业务类别与操作条目，并显示名称、API标识等字段，说明管理员维护Agent可用操作的目录入口。[Agent Studio管理员配置指南原文，第 210 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:210>)

![Agent工具与CLI映射示意](../assets/fxiaoke-help/af31/image-16.png)

图示连接平台内置能力、业务API或MCP等来源、操作库、sharecrm CLI与Agent运行端，表达页面所称统一映射关系；不据图推演未写明的内部协议细节。[Agent Studio管理员配置指南原文，第 214 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:214>)

![选择操作类型弹窗](../assets/fxiaoke-help/af31/image-17.png)

弹窗展示可选操作类型卡片及其说明，作用是先决定新建操作的类型，再进入后续配置。[Agent Studio管理员配置指南原文，第 220 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:220>)

![操作设置字段面板](../assets/fxiaoke-help/af31/image-18.png)

侧边设置面板列出操作信息、分类与CLI、输入输出参数字段，包括名称/API Name、Method、参数名/类型/必填和指令等配置位置。[Agent Studio管理员配置指南原文，第 255 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:255>)

![企业知识库空间选择界面](../assets/fxiaoke-help/af31/image-19.png)

截图显示企业知识空间卡片和已关联空间示例，说明Agent知识库管理可从已有知识库空间选择；截图样例不表示当前租户绑定状态。[Agent Studio管理员配置指南原文，第 266 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:266>)

![上下文变量注入示意](../assets/fxiaoke-help/af31/image-20.png)

示意图将系统、渠道、自定义变量导入Agent上下文，再连接到Agent设定或System Prompt，帮助理解页面所述KV注入的变量来源与目标。[Agent Studio管理员配置指南原文，第 272 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:272>)

![事件日志列表与运行详情](../assets/fxiaoke-help/af31/image-21.png)

列表显示Session/Trace、起止时间、耗时和Token等运行记录字段；右侧详情显示用户输入、工具结果和最终回答，作用是查看单次Agent Query运行链路。[Agent Studio管理员配置指南原文，第 293 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:293>)

![企业内Agent发现卡片](../assets/fxiaoke-help/af31/image-22.png)

发现页面展示Agent Card名称、版本、描述与Skill卡片；它说明描述字段及能力卡片所在界面，不证明卡片示例的业务能力、发现匹配算法或租户可见范围。[Agent Studio管理员配置指南原文，第 299 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/9660/af31-Agent-Studio-管理员配置指南/article.md:299>)

## 素材的可用边界

页面为标注日期2026-08-11的帮助指南。文档未说明多版本审批/灰度/回滚、模型选择对质量的影响、权限校验方式、Skill自动生成质量门槛、企业知识库同步时效、上下文变量的完整类型/覆盖规则、事件日志留存或脱敏策略、SubAgent匹配与排序算法，也未给出租户当前状态。截图中的状态、条目名称、时间、Token数和Agent卡片均为界面观察，不作普遍数值或当前产品状态结论。

## 相关

- [[纷享销客新版Agent Builder配置与调试机制]]：查看Agent基本配置、版本和草稿调试机制。
- [[纷享销客Agent Studio企业Skill创建、挂载与版本管理机制]]：查看Skill的能力封装、挂载和版本关系。
- [[纷享销客Agent Studio企业Skill创建、导入与版本更新方法]]：按管理员方法创建、导入或更新Skill。
- [[纷享销客Agent Studio新Agent配置与首次发布方法]]：把管理员字段配置放入首次创建、调试和生效的操作路径。
- [[纷享销客Agent Studio操作库到sharecrm CLI的配置机制]]：查看操作库配置和CLI映射。
- [[纷享销客Agent上下文变量来源与KV注入机制]]：查看系统、渠道和自定义变量的注入机制。
- [[纷享销客Agent运行事件日志的开启与查看机制]]：查看运行记录前提和字段。
- [[纷享销客ShareAgent依据描述发现与调用企业内SubAgent机制]]：查看描述字段与SubAgent发现调用边界。
- [[纷享销客Agent Studio]]
- [[纷享销客ShareAgent]]
- [[纷享销客ShareCRM CLI]]
- [[纷享销客]]
