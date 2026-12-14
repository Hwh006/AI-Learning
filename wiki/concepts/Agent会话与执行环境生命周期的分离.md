---
type: concept
title: Agent会话与执行环境生命周期的分离
concept_type: 架构
sources: [sources/2026-10-24-OpenAI智能体接入DatabricksSandbox.md]
status: draft
tags: [Agent会话, 执行环境, 生命周期, 进程重连, 文件持久化]
---
# Agent会话与执行环境生命周期的分离

> 分别管理回合、会话、计算资源、执行器进程与文件，避免把某一层结束误认成全部结束。

## 是什么

这是一种把智能体编排状态和工具执行环境分别管理的架构。本文的 OpenAI 会话由应用创建，计算资源由 [[Databricks Sandbox]] 提供，`codex exec-server` 是连接两端的常驻执行器。回合结束、沙箱停止、执行器退出、文件保留以及会话删除，需要分别判断。〔§How it works；§Ending a turn；§Stopping and restarting the sandbox between turns〕

分层描述为依据该实例的架构提炼 `INFERRED`；下面涉及具体目录、超时与接口的内容是该文章的 `EXTRACTED`，不扩展为所有沙箱供应商的保证。

## 有什么用

当应用想在两次交互之间释放计算，又想复用任务文件时，需要知道哪些状态能续接、哪些必须重新建立。这个区分也帮助排查“沙箱是运行的，但工具不可用”：计算运行不证明执行器已连接，会话已存在也不证明工作目录可写。〔§Stopping and restarting the sandbox between turns；§Monitoring；§Troubleshooting〕

## 怎么运作

| 层 | 输入及状态变化 | 产物或下一步 |
|---|---|---|
| 会话 | 应用创建 self-hosted session，得到环境 ID 和远程 URL | 提供执行器要连接的目标 |
| 计算资源 | 创建沙箱并查询到 running | 可以启动执行器，但不代表已完成连接 |
| 执行器 | `codex exec-server` 用环境凭证主动连接 OpenAI | 等待 shell/file 工具调用并回传结果 |
| 回合 | 应用提交 input 并读取 stream | 主智能体回合 completed、failed、cancelled 表示这一回合结束 |
| 文件 | 必要结果通过沙箱命令接口读回；持久 home 内文件可跨 stop/start | 下一回合可继续使用保存的文件 |
| 资源回收 | 最终停止执行器、删除会话、删除沙箱 | 结束本次资源持有，而不只是结束流式输出 |

两回合之间若选择 stop/start：停止计算会杀死执行器；再次启动计算后，应用要重启执行器以重连会话。该实例的 `/home/sandbox-agent` 文件仍在。持久化的是这个目录，不是进程；也没有证据说任意内存状态或沙箱删除后的文件仍在。〔§How it works；§Ending a turn；§Stopping and restarting the sandbox between turns〕

## 怎么用

先确定这次停止是“等待下一回合”还是“最终结束”。前者按实例保留会话及所需持久文件、停止计算，恢复时确认沙箱运行并重新启动执行器；后者先取回结果，再按文章顺序回收执行器、会话、沙箱。具体应用接入见方案页。

把计算状态和连接状态分别检查：`get_sandbox(name).status.state` 看计算；执行器日志看注册、连接和错误。用这两个证据判断恢复到哪一层，而不以命令提交成功作为已恢复工具执行的证明。凭证错误按排障页处理。〔§Monitoring；§Troubleshooting〕

## 适用场景

适用于编排服务与执行环境分离、应用自行管理计算生命周期、任务要跨回合保存文件的设计。若供应商不提供持久目录、会话不能等待重连或环境由平台完全托管，必须重新核对恢复契约，不能直接照搬此实例。

## 容易混的点

- 主智能体回合 `completed` 只证明回合结束；还存在 `failed`、`cancelled` 终态，且都不等于应用已读回所有结果或回收资源。
- 沙箱 stop/start 与 delete 不同；原文只承诺 home 跨前者保留。
- 文件在不代表执行器在；执行器退出不代表会话已删除。
- 沙箱 running 不代表权限、出口允许列表、工作目录和执行器连接全部可用。

## 失效边界

原文示例的闲置自动停止是 900 秒；这是代码参数，不是所有任务的推荐时长。文章说设为 0 或不设置可禁用自动停止，不能据此假定所有服务都如此。自动停止后若不重启执行器，失败信号是无工具连接或执行器日志报错。〔§Usage example with Databricks SDK；§Stopping and restarting the sandbox between turns〕

出口 IP 可能在 stop/start 后改变。组织启用 IP allowlist 时，恢复可能遇到 `401 ... IP is not authorized`；恢复计算并不恢复原有网络授权。若调用的是删除而非停止，或工作文件不在承诺持久目录内，本页不保证结果可恢复。〔§Networking；§Troubleshooting〕

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]，原文 §How it works、§Ending a turn、§Stopping and restarting the sandbox between turns、§Monitoring | 分离的会话与计算管理、回合终态、home 持久、执行器重启及分层观察；分层命名是本页提炼 | EXTRACTED；架构归纳为 INFERRED，单源、未部署实测 |

## 相关

- [[Databricks Sandbox]]
- [[OpenAI智能体的Databricks应用管理沙箱接入方案]]
- [[应用Key与执行器Key的职责划分]]
- [[自托管Agent沙箱的连接与权限排障方法]]
- [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]
