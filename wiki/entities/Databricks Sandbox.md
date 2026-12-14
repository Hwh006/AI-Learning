---
type: entity
title: Databricks Sandbox
aliases: [Databricks沙箱]
entity_type: 产品
sources: [sources/2026-10-24-OpenAI智能体接入DatabricksSandbox.md]
status: draft
lifecycle: unknown
corroboration: 单源
tags: [Databricks Sandbox, serverless, OpenAI Agents API, 自托管沙箱]
---
# Databricks Sandbox

> 承担智能体代码与文件工具执行的无服务器沙箱。

## 是什么

本文中的 Databricks Sandbox 是按需提供隔离计算环境的产品，OpenAI 负责智能体编排，沙箱承担代码、文件及工具执行。这里的 self-hosted 指执行环境接入方式，并不表示本机部署计算资源。以下仅依据 2026-10-23 的单篇官网文章，不扩展为当前全部产品能力。〔OpenAI智能体接入DatabricksSandbox §开篇〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 管理入口 | 应用通过 Databricks SDK 创建、查询、执行命令、停止、启动及删除沙箱 | 〔OpenAI智能体接入DatabricksSandbox §How it works〕 |
| 预置执行能力 | 已内置 codex 二进制；仍需应用启动 `codex exec-server` | 〔OpenAI智能体接入DatabricksSandbox §How it works〕 |
| 可保留文件 | `/home/sandbox-agent` 在 stop/start 之间持久，不能推成删除沙箱后仍保留 | 〔OpenAI智能体接入DatabricksSandbox §Stopping and restarting the sandbox between turns〕 |
| 进程 | 沙箱停止会杀死执行器，重启后须重新启动并接回会话 | 〔OpenAI智能体接入DatabricksSandbox §Stopping and restarting the sandbox between turns〕 |
| 自动停止 | 由 `ComputeSpec.inactivity_timeout` 配置；示例是 900 秒，0 或不设置时禁用自动停止 | 〔OpenAI智能体接入DatabricksSandbox §Usage example with Databricks SDK；§Stopping and restarting the sandbox between turns〕 |
| 网络边界 | 文章当时为出站不受限、入站关闭，两者均不可配置 | 〔OpenAI智能体接入DatabricksSandbox §Networking〕 |
| 出口 IP | 同一次运行中稳定；stop/start 后可能变化 | 〔OpenAI智能体接入DatabricksSandbox §Networking〕 |
| 状态查询 | `w.sandbox.get_sandbox(name).status.state` | 〔OpenAI智能体接入DatabricksSandbox §Monitoring〕 |

## 素材中的定位

- 用于希望由自己应用掌握计算资源生命周期、同时保留 OpenAI 智能体编排的场景。应用创建自托管会话后，创建沙箱并确认运行，再启动执行器向 OpenAI 建立出站连接；不需要给应用开放入站服务。接入实例见下方方案。〔OpenAI智能体接入DatabricksSandbox §How it works〕

- 文章开头提到 networking/governance controls，但具体 Networking 节又明确入站和出站当时不可配置。因此不能据开篇概述声明本示例已实现自定义网络白名单或任意出站策略。〔OpenAI智能体接入DatabricksSandbox §Networking〕

## 出现记录

单源，其余已检索材料未提供本产品的独立说明。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-10-24-OpenAI智能体接入DatabricksSandbox]] | 官方应用管理接入示例中的执行环境；包含停止重启、网络及排障说明 | 原文 §How it works、§Stopping and restarting the sandbox between turns、§Networking |

## 生命周期

当前状态为 `unknown`：文章在 2026-10-23 称其支持 OpenAI Agents API，但未说明正式发布阶段、版本、维护周期或停用计划。此页不以文章发布证明当前可用性；也未实际创建云端沙箱。资源运行生命周期与产品是否仍维护是不同问题。

## 相关

- [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]
- [[OpenAI智能体的Databricks应用管理沙箱接入方案]]
- [[Agent会话与执行环境生命周期的分离]]
- [[应用Key与执行器Key的职责划分]]
- [[自托管Agent沙箱的连接与权限排障方法]]
