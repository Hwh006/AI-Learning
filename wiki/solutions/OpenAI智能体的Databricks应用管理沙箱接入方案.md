---
type: solution
title: OpenAI智能体的Databricks应用管理沙箱接入方案
case_origin: 外部
sources: [sources/2026-10-24-OpenAI智能体接入DatabricksSandbox.md]
status: draft
tags: [OpenAI Agents API, Databricks Sandbox, 应用管理, 自托管沙箱]
---
# OpenAI智能体的Databricks应用管理沙箱接入方案

> 由应用管理会话和沙箱，把 OpenAI 智能体编排连接到 Databricks 的代码及文件执行环境。

## 一、这是什么方案

### 业务场景与痛点

外·EXTRACTED：外部官网实例，正式标题为《Run OpenAI agents on a Databricks Sandbox》。适用于希望保留 OpenAI 智能体编排、同时由自己应用掌握执行计算生命周期的接入场景。单源、未部署实测，以下 EXTRACTED 仅还原原文的 application-managed 方案。〔原文 §开篇；§How it works〕

### 核心角色与职责

| 角色 | 职责 |
|---|---|
| Your application | 创建会话、调用 Databricks SDK 管理沙箱、启动执行器、提交任务、接收输出、回收资源 |
| OpenAI Agents API | 编排智能体回合，发出工具调用并返回流式输出 |
| Databricks Sandbox | 提供隔离计算，运行执行器及 shell/file 工具，保存工作目录文件 |
| `codex exec-server` | 在沙箱内常驻，主动向 OpenAI 建连，等待调用并回传工具结果 |

#### 原图说明

![原文：应用管理 Databricks 沙箱时序](../../raw/articles/monitored/openai-cookbook/920832100ebd788851d1aa8a/20261024T010113556206Z/assets/databricks-sandbox.png)

原图三列为 Your application、OpenAI Agents API、Databricks Sandbox。图中 1—3 由应用创建 self-hosted session、配置沙箱并启动执行器；4 为执行器对外连接并等待工具；5 为应用提交任务；6—7 为工具调用与结果返回；8 为输出流回到应用。底部还标明最终由应用拆除资源。图像是原始资产，未重绘。〔原文 §How it works 配图〕

〔外·原文 §How it works〕

## 二、方案怎么运转

### 业务流程与状态

1. 输入为应用 Key、可写工作目录和任务。应用创建 `environment.type=self_hosted` 的 session，拿到 `environment.id` 与 `remote_url`。
2. 应用通过 SDK 创建 [[Databricks Sandbox]]，轮询确认 running。沙箱内已有 codex 二进制，不能据此跳过执行器启动。
3. 应用通过 `execute_command_sync` 启动 detached `codex exec-server`，传入环境 ID、remote URL 以及独立执行器 Key。进程主动向 OpenAI 建立出站连接，并持续等待调用。
4. 应用向 session 提交 input、遍历事件流。智能体的 shell/file 调用在沙箱执行，结果回传编排端，再把输出流回应用。
5. 流报告主智能体回合 completed、failed 或 cancelled 后，这一回合结束。应用先取回需要的结果；最终结束时停止执行器、删除 session、删除沙箱。若只是两回合间释放计算，则按原文 stop/start，恢复后重启执行器，不能把停止计算视为全部清理。〔原文 §How it works；§Usage example with Databricks SDK；§Ending a turn；§Stopping and restarting the sandbox between turns〕

回合、会话、沙箱计算、执行器进程和文件不是一个状态，详见 [[Agent会话与执行环境生命周期的分离]]。示例正文没有给全套状态枚举，本页不补造数据库状态机。

### 关键动作与功能点

| 应用动作 | 对应功能或原文调用 | 继续条件/产物 |
|---|---|---|
| 建立会话 | `client.beta.agents.sessions.create` | 得到连接目标及可写 workspace 配置 |
| 配置计算 | `w.sandbox.create_sandbox`，查询状态 | 确认沙箱 running |
| 启动常驻执行器 | `execute_command_sync`；`setsid nohup codex exec-server`；原例把输出写到 log | 命令请求返回后执行器仍运行；日志可看注册/连接情况 |
| 提交并接收任务 | `client.beta.agents.sessions.stream(session.id, input=task)` | 流式事件、工具结果及回合终态 |
| 两回合之间释放计算 | `stop_sandbox(name)` / `start_sandbox(name)` | home 内文件保留；执行器要重新启动 |
| 查询及取回结果 | `get_sandbox(name).status.state`、`execute_command_sync` | 计算状态与实际所需文件结果 |
| 最终清理 | 停执行器，删除会话，删除沙箱 | 顺序来自原文；未展示完整异常清理实现 |

〔外·原文 §Usage example with Databricks SDK；§Ending a turn；§Stopping and restarting the sandbox between turns〕

### 数据对象与字段

| 对象 | 原文可核对字段 | 关系与用途 |
|---|---|---|
| Session | `session.id`、`environment.type`、`workspace_directory` | 每次创建返回环境连接目标；示例为一个会话连接一个沙箱，不能外推平台整体基数 |
| Environment | `session.environment.id`、`session.environment.remote_url` | 传给执行器 `--environment-id`、`--remote` |
| Sandbox | `sandbox.name`、`sandbox_id`、`spec.compute.inactivity_timeout` | 用 name 管理实例；代码示例闲置超时 900 秒 |
| Credential | `OPENAI_API_KEY`、`OPENAI_EXECUTOR_API_KEY`、沙箱 `CODEX_API_KEY` | 前者创建会话；后者单独回连，要求组织/项目/主体匹配 |
| Workspace | `WORK_DIR`、持久 home `/home/sandbox-agent` | 需存在且可写；home 文件跨 stop/start 保存 |
| Log/stream | 执行器 log、事件流 | 分别检查连接和任务回合；无原文统一日志 schema |

〔外·原文 §Usage example with Databricks SDK；§Prerequisites and limits；§Monitoring〕

## 三、边界与保障

### 异常与逆向流程

EXTRACTED：401 IP 未授权时核对组织允许列表及真实出口；403 缺少 connect scope 时核对是否误用一般 API key；执行器即退时查日志、环境 ID、URL、凭证归属和出站网络；shell/filesystem 不可用时检查 workspace 存在且可写。完整分支与恢复检查见 [[自托管Agent沙箱的连接与权限排障方法]]。〔原文 §Troubleshooting〕

停止再启动会杀死执行器并可能改变出口 IP；两项均需在续接时处理。文章说明失败和取消也是回合终态，但没有给出事务回滚、任务幂等、重试次数或失败时完整清理代码，不能声称本示例已解决所有逆向恢复。

### 系统协作与边界

应用及执行器均主动对外调用，不需应用接受入站连接。应用可运行在本机、Databricks job 或 notebook；这说明调用方向，不证明任意环境具备所需凭证、SDK 和网络条件。产品网络限制见实体页。

应用 Key 和执行器 Key 分工见 [[应用Key与执行器Key的职责划分]]。文章中 Networking 节明确出站开放、入站关闭，两者当时不可配置；开篇对治理能力的概述不能当成已实现任意网络策略的证据。

〔外·原文 §How it works；§Networking；§Prerequisites and limits〕

### AI 能力与评估

模型承担回合内的智能体编排并调用 shell/file 工具；示例 `agent.model` 为 `gpt-5.6-sol`，仅是原文配置。任务通过 input 提交、文件通过可写目录使用，原文未给 RAG 知识准备或任务数据集。

原文没有提供任务准确率、质量基准、评测集或人工接管流程。因此“能连接并流式返回”仅是接入结果，不能作为业务任务正确率或可靠性已经验证的结论。

〔外·原文 §Usage example with Databricks SDK；§How it works〕

### 指标与验证

文章称沙箱通常 sub-seconds 就绪，但无测量分布、环境或样本数，不当作承诺 SLA。900 秒是示例闲置超时；0 或未设置可关闭自动停止，是配置规则而非性能指标。原文可检查的证据为沙箱状态、执行器注册/连接日志及回合终态；本次仅做资料入库，未执行云端接口或核验接入性能。

〔外·原文 §Usage example with Databricks SDK；§Stopping and restarting the sandbox between turns；§Monitoring〕

提炼（INFERRED）：接入验收应分别看计算就绪、执行器连接和实际任务结果；三者由不同证据证明，原文未提供统一生产验收程序。

## 四、怎么落地、还缺什么

### 版本拆分与取舍

材料选择 application-managed，让应用负责创建到清理；未比较其他 provisioning 模式。本次不据此编造一期/二期计划。文中代码是简化片段，完整 application-managed 示例链接没有在本次展开，不能把其依赖和清理实现当作已读取事实。

〔外·原文 §开篇；§Usage example with Databricks SDK〕

### 待确认清单

- 实际部署使用的 SDK、接口版本和模型是否仍支持本文字段与调用方式？
- 应用使用哪个身份创建会话，执行器 Key 是否确实与其组织、项目及用户或服务账号匹配？
- 工作目录如何提前创建，哪些结果必须在删除沙箱前回收，哪些文件明确放在持久 home？
- 自动停止时长应如何结合真实回合间隔设置，重启后由谁重新启动执行器并检查出口 IP？
- 任务失败、取消或应用中断时，完整示例如何处理资源清理、重复提交和未回收产物？
- 业务任务的成功判据、评测数据和需要人工处理的失败范围是什么？

### 相关

- [[Databricks Sandbox]]
- [[Agent会话与执行环境生命周期的分离]]
- [[应用Key与执行器Key的职责划分]]
- [[自托管Agent沙箱的连接与权限排障方法]]
- [[2026-10-24-OpenAI智能体接入DatabricksSandbox]]
