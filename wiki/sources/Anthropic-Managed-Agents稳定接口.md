---
type: source
title: "Scaling Managed Agents：稳定接口与会话事件日志"
source_path: raw/articles/anthropic-session-20261204/managed-agents.md
sha256: 54dfbc7e7f9908d31f954168c605e586e035cace928f4d537b51e30621d1940e
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-12-04
status: draft
tags: ["Managed Agents", "Agent Harness", "Session", "Sandbox", "上下文管理"]
---

# Scaling Managed Agents：稳定接口与会话事件日志

## 核心观点

### 问题与架构

过去把会话、Harness 和沙箱放进一个容器。容器故障会丢失会话，排障和连接客户 VPC 都受到耦合限制。文章将 Session 定义为追加事件日志，Harness 运行模型调用和工具路由，Sandbox 执行代码与文件操作。 [原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:49>)

### 恢复与执行环境

Harness 故障后可通过 wake(sessionId)、getSession(id) 读取日志恢复，并以 emitEvent(id, event) 持续写入。容器故障表现为工具错误，模型决定重试时可按资源配置重建；文章未提供外部副作用精确一次执行保证。 [原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:69>)

### 会话与上下文窗口

Session 在模型上下文窗口外持久保存事件，getEvents 可按位置取事件片段。Harness 可转换读回内容再放入模型窗口，压缩或裁剪当前输入不必使已保存的历史丢失。 [原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:85>)

### 凭证和扩展

文章将凭证放在沙箱不可直接读取的位置。Git 初始化时绑定仓库认证，MCP 通过代理取 vault 凭证。Harness 可以按需创建执行环境，同一抽象支持多种工具与环境。 [原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:73>)

### 报告的性能

作者报告按需提供容器后，首 token 延迟 p50 下降约 60%，p95 下降超过 90%。这是该服务架构变化的报告值，材料未给完整负载和实验配置。 [原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:95>)

## 证据摘录

- 「a session (the append-only log of everything that happened)」 [原文，第 49 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:49>)
  可用于支持：问题与架构。
- 「use `getSession(id)` to get back the event log」 [原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:69>)
  可用于支持：恢复与执行环境。
- 「`getEvents(),` allows the brain to interrogate context」 [原文，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:85>)
  可用于支持：会话与上下文窗口。
- 「The structural fix was to make sure the tokens are never reachable」 [原文，第 73 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:73>)
  可用于支持：凭证和扩展。
- 「our p50 TTFT dropped roughly 60% and p95 dropped over 90%」 [原文，第 95 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/managed-agents.md:95>)
  可用于支持：报告的性能。

## 素材的可用边界

本页记录指定原文的观点与示例。性能与行为限于文章描述的实验或产品，未在本项目复现；SDK 文档为采集时的版本，后续使用时需重新核对。
