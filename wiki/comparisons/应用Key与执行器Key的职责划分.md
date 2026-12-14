---
type: comparison
title: 应用Key与执行器Key的职责划分
comparison_type: partition
sources: [sources/2026-10-24-OpenAI智能体接入DatabricksSandbox.md]
status: draft
tags: [应用Key, 执行器Key, OpenAI Agents API, 权限]
---
# 应用Key与执行器Key的职责划分

> 应用 Key 用于创建会话和提交输入；独立的执行器 Key 用于沙箱回连，两者要匹配同一组织、项目及用户或服务账号。

## 对比表

| 对比维度 | 应用 Key | 执行器 Key | 判据 |
|---|---|---|---|
| 调用职责 | 创建 session、提交 input | 让沙箱执行器连接对应 environment | 当前调用是编排入口，还是执行器回连 |
| 环境变量 | 应用读取 `OPENAI_API_KEY` | 应用读取 `OPENAI_EXECUTOR_API_KEY`，作为 `CODEX_API_KEY` 传给执行器 | 凭证实际被哪个进程读取 |
| 权限与凭证种类 | 应用侧会话调用所需凭证 | 专门的 environment key；一般 API key 不能替代 | 日志是否报缺少 `api.agents.environments.connect` 的 403 |
| 主体一致性 | 确定会话所属组织、项目、用户或服务账号 | 要与会话的上述归属匹配 | 执行器 Key 归属是否匹配目标会话 |

## 应用 Key 的适用边界

用在创建 OpenAI client、建立 self-hosted 会话和提交输入的一侧。应用拿到 `session.environment.id` 与 `remote_url` 后，再安排执行器连接。原文没有提供“同一应用 Key 自动具备执行器连接权限”的保证。〔OpenAI智能体接入DatabricksSandbox §Usage example with Databricks SDK；§Prerequisites and limits〕

## 执行器 Key 的适用边界

用在沙箱内常驻执行器回连的一侧；原文要求单独的环境凭证，并作为 `CODEX_API_KEY` 传入。它不能仅因名称含 API key 就与一般应用 Key 混用。该职责划分只依据本示例，不补充未说明的授权生命周期、轮换方案或所有可用 scope。〔OpenAI智能体接入DatabricksSandbox §Prerequisites and limits；§Troubleshooting〕

## 边界规则

1. 如果当前要创建 session 或提交 input，则 使用应用侧 `OPENAI_API_KEY`。
2. 如果当前要启动沙箱 `codex exec-server` 回连，则 使用单独 `OPENAI_EXECUTOR_API_KEY`，映射为沙箱进程的 `CODEX_API_KEY`。
3. 如果执行器报 `403 missing required scope api.agents.environments.connect` → 核对是否误用一般 Key，按原文从 OpenAI Agents 页创建专门 environment key。
4. 如果两类 Key 同时存在，则核对组织、项目和用户或服务账号归属一致；共存接口是 session 返回的 environment ID / remote URL，并非把应用 Key 复制给执行器。

401 IP 未授权属于出口允许列表问题，不由替换 Key 的职责解决。针对具体错误继续看下方排障方法。

## 判据来源

| 对比维度 | 出处 | 置信度 |
|---|---|---|
| 调用职责 | [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]，原文 §Prerequisites and limits | EXTRACTED |
| 环境变量 | 同源 §Usage example with Databricks SDK，`app_key`、`executor_api_key` 及 `envs` 三处 | EXTRACTED |
| 权限与凭证种类 | 同源 §Troubleshooting，403 行 | EXTRACTED |
| 主体一致性 | 同源 §Prerequisites and limits，same organization, project, and user or service account | EXTRACTED |

## 相关

- [[OpenAI智能体的Databricks应用管理沙箱接入方案]]
- [[Agent会话与执行环境生命周期的分离]]
- [[Databricks Sandbox]]
- [[自托管Agent沙箱的连接与权限排障方法]]
- [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]
