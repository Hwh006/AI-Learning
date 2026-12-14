---
type: note
note_type: methodology
title: 纷享销客AI Chat组件配置、使用与验收排查方法
tags: [纷享销客, AI Chat, 对象详情页布局, Agent配置, 显示条件, 发布验收, 故障排查]
sources: [sources/纷享销客-如何配置使用AI Chat组件-20260916.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客AI Chat组件配置、使用与验收排查方法

> 在对象详情页提供AI辅助时，按前置条件完成布局与Agent绑定，发布后验证显隐、权限和对话结果。

## 适用场景与问题

当用户需要在客户或其他对象详情页查看业务记录并同步向AI Agent提问时，可配置AI Chat。方法适用于有对象详情布局配置权限、企业已购买并启用AI License、目标Agent已创建并启用的场景。其回答仍受用户原有数据/知识权限和Agent配置约束；这套步骤不用于创建Agent、授予数据权限或验证模型回答正确性。[AI Chat组件帮助页原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:17>) [AI Chat组件帮助页原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:18>) [AI Chat组件帮助页原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:19>)

## 配置前核对Agent范围

开始布局前，对照目标用户检查Agent的数据范围、知识来源和动作权限是否符合其业务使用范围。若不匹配，先回到Agent配置处理，不依赖组件显示条件收紧Agent自身访问权限。[AI Chat组件帮助页原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:20>) [AI Chat组件帮助页原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:45>)

## 在对象详情布局中配置并发布

1. 进入后台管理的对象管理，选目标对象并打开待配置的详情页布局。[AI Chat组件帮助页原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:28>)
2. 在布局设计器中找到AI Chat并拖入目标位置。[AI Chat组件帮助页原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:32>)
3. 在属性面板选择该组件要调用的AI Agent；前台对话会按此Agent的场景、知识和动作配置运行。[AI Chat组件帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:38>) [AI Chat组件帮助页原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:38>)
4. 按业务需要设置组件显示/隐藏条件，可基于数据状态、业务类型或用户范围确定组件是否出现。不要把显隐条件当成数据或Agent权限授予。[AI Chat组件帮助页原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:42>)
5. 保存并发布布局；未发布时不能按此帮助页预期使配置对目标用户生效。[AI Chat组件帮助页原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:49>)

## 用目标用户验证

选一条目标对象记录进入详情页，确认AI Chat在预期位置出现。输入有明确对象和目标的问题，例如查询客户历史、生成跟进建议或推荐沟通话术；查看Agent返回后，可结合上下文继续追问。重要业务结论仍需回到原始记录核实。[AI Chat组件帮助页原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:61>) [AI Chat组件帮助页原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:65>) [AI Chat组件帮助页原文，第 70 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:70>)

![AI Chat在对象详情页中的对话示例](../assets/fxiaoke-help/254a-ai-chat-component/image-02.png)

画面左侧是客户详情字段，右侧显示一条AI Chat提问、运行完毕状态、行政信息/历史信息结果卡及后续建议入口和知识库按钮。截图说明对话与对象资料可同屏查看；其中客户和回答为界面示例，不能作为真实客户数据或回答准确性的证据。

## 发布后验收

逐项记录验证结果：

- AI Chat是否出现在正确的对象详情页位置。
- 显示条件成立时展示、不成立时隐藏。
- 实际对话是否调用预期绑定Agent。
- Agent是否只能读取当前用户有权访问的数据和知识。
- 用户是否能在不离开业务详情页的情况下完成多轮对话。[AI Chat组件帮助页原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:78>) [AI Chat组件帮助页原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:79>) [AI Chat组件帮助页原文，第 80 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:80>) [AI Chat组件帮助页原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:81>)

## 按症状排查

| 现象 | 先检查什么 | 依据 |
|---|---|---|
| 找不到组件 | AI License是否购买启用、操作者有无布局配置权限 | [AI Chat组件帮助页原文，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:88>) |
| 组件没有可绑定Agent | AI平台管理中是否已创建、配置并启用Agent | [AI Chat组件帮助页原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:89>) |
| 前台不显示 | 布局是否发布、显示条件是否满足、当前用户是否命中该布局 | [AI Chat组件帮助页原文，第 90 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:90>) |
| Agent查不到所需信息 | 检查Agent知识来源、场景、对象数据范围以及用户权限 | [AI Chat组件帮助页原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:91>) |
| 回答与当前业务不符 | 核对绑定Agent；按需调整Agent场景、提示词或知识内容 | [AI Chat组件帮助页原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:92>) |

## 失效边界

若License、布局配置权限或Agent前置条件不满足，无法按帮助页流程配置；若发布后仍不显示，应检查条件和目标用户是否命中。原文没有说明条件表达式的语法、Agent无权访问时的具体错误提示、回答准确率阈值、会话留存或撤销/审计方式；需要这些保证时应另行核实，不能把该配置方法当作权限审核或准确性验收。[AI Chat组件帮助页原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/a43d/cd5b/254a-如何配置使用-AI-Chat-组件/article.md:45>)

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 首版：整理AI Chat组件配置、用户试用、验收及排查方法 | 基于2026-09-16帮助页，保留页面时点边界 |

## 相关

- [[纷享销客对象详情页AI Chat组件嵌入与权限边界机制]]：理解组件与Agent的关系以及显隐、权限限制。
- [[纷享销客-如何配置使用AI Chat组件-20260916]]：回查帮助页原文、步骤和界面示例。
- [[纷享销客]]：查看品牌产品与帮助页索引。
