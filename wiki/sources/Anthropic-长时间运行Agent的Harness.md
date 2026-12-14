---
type: source
title: "Effective harnesses for long-running agents"
source_path: raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md
sha256: e1d2f47451640c847872fe6e85bc6e4d58380775c82975c4c624acd7a39c45dc
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-12-04
status: draft
tags: ["Agent Harness", "长任务", "跨上下文", "进度文件", "测试"]
---

# Effective harnesses for long-running agents

## 核心观点

### 问题和双阶段设计

长任务跨多个上下文窗口，压缩可能不足以保留清楚交接。实验观察到一次做太多、遗留半成品和过早宣布完成。首次 initializer agent 建环境，后续 coding agent 每次增量推进并留下记录。两个 agent 的区别是初始用户提示，系统提示、工具和 Harness 相同。 [原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:41>)

### 功能清单与增量

初始化生成包含端到端步骤和 passes 状态的功能清单。文章案例超过 200 个功能，初始标记失败，约束后续仅修改通过状态。作者在该实验中选 JSON，原因是观察到模型较少不当覆盖。后续会话每次做一个功能。 [原文，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:87>)

### 记录、启动和测试

init.sh 方便启动服务，claude-progress.txt 与 git 历史记录已完成的工作。会话开始检查目录、日志和清单，启动服务并运行基础端到端测试，再处理新功能。结束时写进度并提交。 [原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:116>)

### 验证与限制

作者发现仅做单元测试或 curl 仍可能漏掉端到端问题，提示使用浏览器自动化后验证改善。Puppeteer MCP 看不到浏览器原生 alert，仍可能漏错。该演示针对全栈 Web 应用，其他领域和多 Agent 优势有待研究。 [原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:109>)

## 证据摘录

- 「an **initializer agent** that sets up the environment」 [原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:41>)
  可用于支持：问题和双阶段设计。
- 「we landed on using JSON for this」 [原文，第 87 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:87>)
  可用于支持：功能清单与增量。
- 「Read the git logs and progress files」 [原文，第 116 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:116>)
  可用于支持：记录、启动和测试。
- 「Claude can’t see browser-native alert modals」 [原文，第 109 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/effective-harnesses-for-long-running-agents.md:109>)
  可用于支持：验证与限制。

## 素材的可用边界

本页记录指定原文的观点与示例。性能与行为限于文章描述的实验或产品，未在本项目复现；SDK 文档为采集时的版本，后续使用时需重新核对。
