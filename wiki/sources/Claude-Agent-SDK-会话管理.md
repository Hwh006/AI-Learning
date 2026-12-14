---
type: source
title: "Claude Agent SDK：Work with sessions"
source_path: raw/articles/anthropic-session-20261204/agent-sdk-sessions.md
sha256: 0e00eceaf6cc6ee28f157f07f0c4ce324f674215e7a05d815bde571b7cd426cd
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-12-04
status: draft
tags: ["Claude Agent SDK", "Session", "Continue", "Resume", "Fork", "跨主机"]
---

# Claude Agent SDK：Work with sessions

## 核心观点

### 会话保存什么

SDK 会话记录用户提示、工具调用和结果、助手回复，默认写入磁盘供后续续接。会话保存对话历史，文件系统快照和回滚另由 checkpointing 处理。单次 query 内多次工具调用及权限交互已经由循环处理。 [原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:18>)

### 选择续接方式

单次任务使用一次 query。同进程 Python 可使用 ClaudeSDKClient，TypeScript 可用 continue。Continue 续接当前目录最近会话，resume 用 session ID 找指定会话；fork 从已有历史创建独立会话和 ID。 [原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:41>)

### 获取标识和错误

结果消息的 session_id 在成功或错误结果中可用；连接或进程错误若未产生结果消息则不能从结果中取得 ID。TypeScript init SystemMessage 可更早提供 ID，Python 的 SystemMessage.data 包含对应数据。 [原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:177>)

### 分支与文件

Fork 复制会话历史并独立续接；在相同目录中的文件编辑仍会相互可见。需要文件状态回退时另用 checkpointing。 [原文，第 293 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:293>)

### 本机与跨主机

会话文件默认位于 ~/.claude/projects/<encoded-cwd>/*.jsonl。跨主机可用 sessionStore/session_store、迁移会话文件，或在新会话注入所需结果。session store 查找键由工作目录决定，需匹配原 cwd。文档还提供列举、读取、重命名和标签接口。 [原文，第 397 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:397>)

### 版本及持久化

TypeScript persistSession: false 使本次会话只在内存中；Python 文档说明使用 CLAUDE_CODE_SKIP_PROMPT_HISTORY 抑制 transcript 写入。TypeScript 实验性 V2 session API 在 SDK 0.3.142 移除，页面要求使用 query 选项。 [原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:147>)

## 证据摘录

- 「Sessions persist the **conversation**, not the filesystem.」 [原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:18>)
  可用于支持：会话保存什么。
- 「**Continue** finds the most recent session in the current directory.」 [原文，第 41 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:41>)
  可用于支持：选择续接方式。
- 「connection or process failures yield no result message」 [原文，第 177 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:177>)
  可用于支持：获取标识和错误。
- 「Forking branches the conversation history, not the filesystem.」 [原文，第 293 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:293>)
  可用于支持：分支与文件。
- 「Session files are local to the machine that created them.」 [原文，第 397 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:397>)
  可用于支持：本机与跨主机。
- 「was removed in TypeScript Agent SDK 0.3.142.」 [原文，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/anthropic-session-20261204/agent-sdk-sessions.md:147>)
  可用于支持：版本及持久化。

## 素材的可用边界

本页记录指定原文的观点与示例。性能与行为限于文章描述的实验或产品，未在本项目复现；SDK 文档为采集时的版本，后续使用时需重新核对。
