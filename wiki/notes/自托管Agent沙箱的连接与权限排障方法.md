---
type: note
note_type: methodology
title: 自托管Agent沙箱的连接与权限排障方法
tags: [自托管沙箱, 连接排障, 执行器权限, 工作目录]
sources: [sources/2026-10-24-OpenAI智能体接入DatabricksSandbox.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-10-24
---
# 自托管Agent沙箱的连接与权限排障方法

> 根据错误发生在哪一层，分别检查计算运行、执行器回连、凭证、网络和工作目录。

## 适用场景与问题

应用已创建 self-hosted 会话，但执行器被拒绝、启动即退出，或智能体无法使用 shell/file 工具时使用。本文取自 OpenAI 接入 Databricks Sandbox 的单源示例；具体命令和目录需保留供应商边界。整体接入看 [[OpenAI智能体的Databricks应用管理沙箱接入方案]]，状态差异看 [[Agent会话与执行环境生命周期的分离]]。

作者要解决的是“编排端有会话，但执行端尚不能工作”。计算、连接和文件访问是不同检查维度；下列症状是诊断分支，不是四项必经的重试步骤。

## 先区分计算和连接证据

EXTRACTED：用 `w.sandbox.get_sandbox(name).status.state` 查看计算状态；通过 `execute_command_sync` 读沙箱中 exec-server 日志，查看注册、连接或错误。若沙箱刚 stop/start，执行器已被杀死，需要重新启动连接。不能因为计算恢复 running 就判断工具链已恢复。〔原文 §Monitoring；§Stopping and restarting the sandbox between turns〕

INFERRED：诊断记录保留沙箱标识、计算状态、具体错误类别和发生阶段，避免把一次命令提交成功当作执行器注册成功。本文不规定原文未给出的自动重试次数、超时或告警阈值。

## 401：核对实际出口 IP 与允许列表

EXTRACTED：若执行器报 `401 ... IP is not authorized`，且组织启用了 IP allowlist，检查沙箱实际出口 IP 是否已被允许。加入后再确认连接；stop/start 后 IP 可能改变，需要重新核对。此故障不能只靠沿用上次的已授权记录判断已解决。〔原文 §Networking；§Troubleshooting〕

该 [[Databricks Sandbox]] 在文章当时出站开放、入站关闭且不可配置；“出站可访问”与“对方组织接受这个出口 IP”是两项条件。

## 403：核对执行器的凭证种类与归属

EXTRACTED：报 `403 missing required scope api.agents.environments.connect` 时，原文指向执行器误用一般 API key。使用专门 environment key，以 `CODEX_API_KEY` 传给沙箱执行器；并核对它与会话属于同一组织、项目及用户或服务账号。变量流转和职责见 [[应用Key与执行器Key的职责划分]]。〔原文 §Prerequisites and limits；§Troubleshooting〕

INFERRED：修复后看执行器注册、连接状态及原错误是否消失；不把已更换变量本身作为恢复证明。

## 启动即退出：回读日志与连接目标

EXTRACTED：`codex exec-server` 启动后立即退出，先读执行器日志，再核对 environment ID、remote URL、Key ownership 和出站网络。需要常驻执行器时，原文用 `execute_command_sync` 启动 detached 进程，使命令请求返回后进程仍继续运行。〔原文 §Usage example with Databricks SDK；§Troubleshooting〕

INFERRED：若发生在重启之后，先确定是否已经重新启动执行器，再排查旧连接参数；原文没有保证进程会自动随沙箱重启。

## 工具不可用：检查工作目录存在且可写

EXTRACTED：智能体报告 shell/filesystem 不可用时，核对 session 的 `workspace_directory` 是否存在且可写；原文要求在回合前创建，建议位于 `/home/sandbox-agent`。这项检查处理文件执行前提，不能用“会话创建成功”替代。〔原文 §Usage example with Databricks SDK；§Troubleshooting〕

INFERRED：修复目录后，再按同一任务的实际 shell/file 操作确认访问恢复；不要通过更改模型或重新提交大量任务掩盖目录错误。

## 失效边界

本方法没有覆盖模型拒绝、业务工具权限、配额、账单和所有网络故障；未出现的错误不能强归入上述四类。具体 scope、接口和默认网络行为依据 2026-10-23 文章，未在本地云环境复现。是否保存结果、停止计算或最终清理，仍按原文回合终态和资源生命周期处理。

## 来源与边界

[[2026-10-24-OpenAI智能体接入DatabricksSandbox]]保留完整原文、四种症状的逐字表格及位置。明确标注的 INFERRED 是为形成检查闭环增加的工程判断，不是作者已经验证的自动化实现。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-10-24 | 首版；按计算、401、403、进程和目录故障组织 | 官方示例提供可复用的诊断分支 |

## 相关

- [[OpenAI智能体的Databricks应用管理沙箱接入方案]]
- [[Agent会话与执行环境生命周期的分离]]
- [[应用Key与执行器Key的职责划分]]
- [[Databricks Sandbox]]
- [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]
