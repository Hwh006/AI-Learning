---
type: note
note_type: methodology
title: 纷享销客对象详情页AI产物组件配置、关联与验收方法
tags: [纷享销客, AI产物组件, 对象详情页, 布局配置, 对象关联, 团队角色权限, 发布验收, 故障排查]
sources: [sources/纷享销客-如何配置使用AI产物组件-20260916.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客对象详情页AI产物组件配置、关联与验收方法

> 在企业已具备相应AI能力、操作者具有详情布局配置权限的前提下，配置对象详情页AI产物组件、选择合适关联入口并核对数据可见性和操作结果。

## 适用场景与问题

适用于管理员要在CRM对象详情页开放Agent产物展示，或使用者要把已有Agent产物关联到客户、商机等业务对象，并确认不同角色能按权限查看的场景。该方法依据帮助页标注的2026-09-16内容；实际租户是否购买能力、启用组件、发布布局和授予权限需要在当前环境核对。

配置前先确认四项：企业已购买并启用对应AI能力；操作者有目标对象详情页布局配置和发布权限；目标对象已开放AI产物组件且当前用户有AI产物相关对象数据查看权；Agent产物已生成，如从前台挑选则产物库中有可关联内容。[AI产物组件帮助页source，第 22 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:22>)

## 配置布局与展示位置

1. 从后台管理进入对象管理，选择目标业务对象并打开要配置的详情页布局。
2. 在布局设计器的AI组件中找到AI产物，拖入主区域、右侧栏或页签容器。配置组件名称和标题显隐、最大高度、是否展示生成人/生成时间/文件名/类型/Agent、各操作按钮的显隐与顺序、组件显示条件。
3. 按页面空间和使用目标选择位置：右侧栏以紧凑列表呈现，方便快速查看名称和操作；主区域平铺产物内容，适合直接阅读报告或图表；页签容器可按产物类型分组，页签默认使用组件名称。主区域和右侧栏的视图切换仅在组件支持时使用，偏好按组件记录。
4. 保存并发布布局。组件显示条件只决定入口何时出现；不能把入口显示当成用户具有产物数据读取权的证明。[AI产物组件帮助页source，第 23 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:23>) [AI产物组件帮助页source，第 25 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:25>)

图中的最大高度为210px，只是设计界面所见配置值；帮助正文没有声明统一最大高度或组件数量上限。实际需要的高度和布局应在目标对象页面验证。[AI产物组件帮助页source，第 87 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:87>) [AI产物组件帮助页原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:43>)

## 从对象详情页关联已有产物

在目标客户、商机或其他对象详情页打开AI产物组件，点击关联AI产物。即使组件已有内容也可继续关联。选择窗口出现后，先核对产物名称、类型、生成人、生成时间和Agent，再勾选目标产物并确定；关联成功后组件刷新显示新关系。[AI产物组件帮助页原文，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:86>) [AI产物组件帮助页原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:90>) [AI产物组件帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:94>)

如果没有已关联产物，组件处于空状态并隐藏下载、取消关联、转发和全屏查看等产物操作。应先检查是否存在可关联产物，再判断入口和权限问题；空状态本身不证明组件未配置。[AI产物组件帮助页原文，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:94>)

## 从Agent侧关联对象记录

Agent侧有两个可选入口，按操作者当前所在位置使用，不要求先后都执行：

- 产物库入口：进入Agent的产出物页面，在目标产物右侧打开关联对象数据；选择对象类型，搜索并勾选业务记录后确认。
- 对话卡片入口：Agent生成产物后，可从产物卡片点击关联入口，也可用自然语言说明目标对象。截图展示了用户提出关联客户对象后，Agent澄清需要上传文件并找到客户记录的对话过程；这是帮助画面中的流程示例，不代表关联已成功。

成功关联后，可进入对应对象详情页查看。帮助页没有说明自然语言识别目标对象的内部规则或错误处理，出现对象歧义时应在当前界面确认目标记录，不把截图中一次对话推成系统保证。[AI产物组件帮助页原文，第 128 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:128>) [AI产物组件帮助页原文，第 132 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:132>)

## 权限配置与发布验收

在目标对象的相关团队数据权限中选择团队角色，为AI产物设只读、读写或禁用。可见性由三层共同约束：角色适用的详情页布局、组件显示条件、相关团队数据权限。截图中“禁用”被选中仅是帮助页界面状态，不应当作当前角色授权结果。[AI产物组件帮助页source，第 24 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:24>) [AI产物组件帮助页source，第 102 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:102>)

发布后用目标用户和目标对象实际核验：组件是否在指定区域显示；名称、高度和显示条件是否符合布局；对象侧和Agent侧的关联入口是否能选到正确记录；溯源字段是否按配置显示；按钮显隐、顺序和操作结果是否符合角色权限；解除关联后该组件移除当前关系而产物库原件仍存在。[AI产物组件帮助页原文，第 158 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:158>) [AI产物组件帮助页原文，第 160 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:160>) [AI产物组件帮助页原文，第 162 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:162>) [AI产物组件帮助页原文，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:163>)

## 按表现排查

- 找不到组件：检查企业AI能力是否启用、目标对象是否开放组件、操作者是否能配置布局。
- 前台不显示：确认布局已经发布、当前用户命中该布局、组件显示条件满足。
- 关联时没有候选产物：确认产物库存在产物，再检查用户对产物和目标对象数据的权限。
- 已关联但不可见：分别核对相关团队数据权限、组件所在布局、显示条件和产物状态，不要只凭“关联成功”推断所有用户可见。
- 没有下载/取消关联按钮：查看按钮配置；横向空间不足时再检查“更多”菜单。
- 不能在线预览：文件类型可能暂不支持，按帮助页建议先下载；在线预览和下载取决于文件类型和企业当前版本。[AI产物组件帮助页原文，第 172 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:172>) [AI产物组件帮助页原文，第 175 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:175>)

## 失效边界

本方法按帮助页描述配置，不证明当前租户已启用功能或某角色已获得访问权。对于文件存储、版本替换、权限继承、审计日志和自然语言关联的内部实现，原文没有说明，应在实际租户或产品文档中核实。210px是截图示例值，不作为统一限制。当前文件格式能否预览或下载还受企业版本影响。[AI产物组件帮助页source，第 115 行](</Users/heng/Documents/AI_Learning/wiki/sources/纷享销客-如何配置使用AI产物组件-20260916.md:115>) [AI产物组件帮助页原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:43>) [AI产物组件帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/630a-如何配置使用-AI-产物组件/article.md:150>)

## 相关

- [[纷享销客对象详情页AI产物关联组件机制]]：解释对象关系、布局、权限和操作边界。
- [[纷享销客-如何配置使用AI产物组件-20260916]]：回查帮助页内容和界面图证。
- [[纷享销客]]：查看产品来源索引。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 首版：配置、对象/Agent关联、角色权限与发布验收 | 按2026-09-16帮助页整理 |
