---
type: entity
title: OpenAI智能体开发套件（Agents SDK）
tags: [OpenAI Agents SDK, RunContextWrapper]
sources: [sources/OpenAI个性化上下文工程与长期记忆教程.md]
status: draft
aliases: [OpenAI Agents SDK, Agents SDK, openai-agents]
entity_type: 工具
lifecycle: unknown
corroboration: 单源
---

# OpenAI智能体开发套件（Agents SDK）

> 用于编排智能体运行、工具、上下文和生命周期的SDK。

## 是什么

OpenAI Agents SDK是本文采用的智能体开发套件。教程使用Agent、Runner、RunContextWrapper、function_tool、SessionABC和AgentHooks构建应用侧记忆闭环；这里只记录教程可回读的用法，不是当前SDK完整API清单。〔外·个性化记忆教程 §Techniques Covered；§Step 0.2〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| Python安装名 | openai-agents；教程另安装nest_asyncio | [[OpenAI个性化上下文工程与长期记忆教程]]〔§Step 0.2〕 |
| 运行入口 | Agent配置模型、instructions、hooks和tools；Runner.run接受session和context | [[OpenAI个性化上下文工程与长期记忆教程]]〔§Step 7〕 |
| 本地上下文 | RunContextWrapper[TravelState]让工具及回调取得应用传入的state | [[OpenAI个性化上下文工程与长期记忆教程]]〔§Step 2；§Step 6〕 |
| 会话实现 | 自定义TrimmingSession继承SessionABC | [[OpenAI个性化上下文工程与长期记忆教程]]〔§Step 3〕 |
| 样例模型 | 旅行Agent为gpt-5.2，合并函数默认为gpt-5-mini；均为教程配置 | [[OpenAI个性化上下文工程与长期记忆教程]]〔§Step 7；§Step 8〕 |

## 素材中的定位

- 作者把SDK作为运行容器：模型决定何时调用save_memory_note，工具写本地state，hook和动态instructions准备模型输入，SessionABC子类控制历史。跨run记忆由应用复用user_state承担，数据库持久化未演示。具体方案见 [[旅行助手个性化记忆设计方案]]，状态机制见 [[基于用户状态的上下文个性化]]。〔外·个性化记忆教程 §Techniques Covered〕

## 出现记录

单源，本轮其余素材未作为该SDK能力证据。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[OpenAI个性化上下文工程与长期记忆教程]] | 用SDK组件接线旅行助手状态、工具、历史及注入 | 〔外·个性化记忆教程 §Techniques Covered〕 |

## 生命周期

当前状态：unknown。本文发布页面及2026-10-14采集快照仍可访问，但没有固定SDK版本，不能由本文证明当前发布版本的执行时序和兼容性。最近变动：本轮没有核对SDK发布记录；hook与动态instructions先后应在目标版本单独验证。

## 相关

- [[基于用户状态的上下文个性化]]
- [[会话历史按用户轮裁剪与记忆补注]]
- [[旅行助手个性化记忆设计方案]]
- [[记忆注入与历史裁剪协同方法]]
- [[OpenAI个性化上下文工程与长期记忆教程]]
