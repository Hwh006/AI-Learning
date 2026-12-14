---
type: source
title: OpenAI智能体接入DatabricksSandbox
source_path: raw/articles/monitored/openai-cookbook/920832100ebd788851d1aa8a/20261024T010113556206Z/article.md
sha256: 40e1c6f9cb9c263fe20b575d2675111a97a5e274987644bbff567dfde1478f3a
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-10-24
status: ingested
tags: [OpenAI Agents API, Databricks Sandbox, 应用管理, 自托管沙箱, 执行器, 外部文章]
---
# OpenAI智能体接入DatabricksSandbox

正式标题：《Run OpenAI agents on a Databricks Sandbox》。作者 Hsing-chih Tang (Databricks)，文章日期 2026-10-23，采集日期 2026-10-24。来自 [OpenAI Cookbook](https://developers.openai.com/cookbook/examples/agents_api/sandboxes/databricks/readme)。

## 核心观点

EXTRACTED：OpenAI 负责智能体编排，Databricks Sandbox 提供按需隔离计算，执行代码、shell 和文件工具。本文是 application-managed provisioning：应用负责创建 self-hosted 会话、配置沙箱并确认运行、启动执行器、提交并流式读取任务、最终清理。应用和执行器均向外调用，不需要应用接受入站连接。沙箱内置 codex，但执行器仍由应用启动。

应用用 `WorkspaceClient(profile="my-workspace")` 管理沙箱；用 `AsyncOpenAI(api_key=app_key)` 创建会话。`workspace_directory` 指向沙箱内存在且可写的路径。执行器 `codex exec-server` 需要保持运行，示例用 `execute_command_sync` 启动 detached 进程，命令请求返回后进程仍继续执行。下方代码保留原文片段，不是完整可运行文件。

### 关键配置与生命周期

| 对象 | 原文信息与条件 |
|---|---|
| 会话配置 | `environment={"type": "self_hosted", "workspace_directory": WORK_DIR}`；返回 environment ID / remote URL |
| 示例模型 | `gpt-5.6-sol`，是文章代码配置，不是本次推荐或实测 |
| 沙箱 | 示例 `sandbox_id="openai-agent-sandbox"`；创建后轮询确认 running |
| 超时 | 示例 `ComputeSpec(inactivity_timeout=Duration(seconds=900))`；按文章设为 0 或不设置可禁用自动停止 |
| 两类 Key | `OPENAI_API_KEY` 创建会话/提交输入；独立 `OPENAI_EXECUTOR_API_KEY` 以 `CODEX_API_KEY` 传给执行器；与 session 同组织、项目及用户或服务账号 |
| 回合终态 | 主智能体 stream 报 completed、failed、cancelled 时该回合结束 |
| 结束顺序 | 用 `execute_command_sync` 取回所需结果，再停执行器、删除 session、删除 sandbox |
| 跨回合停止 | `stop_sandbox(name)` / `start_sandbox(name)` 可释放并恢复计算；持久 home `/home/sandbox-agent` 文件保留，但执行器被杀死且须重启 |
| 网络 | Networking 节明确当时 unrestricted outbound egress、closed inbound ingress，两者均不可配置 |
| IP 允许列表 | 组织启用时须加入沙箱出口 IP；运行中稳定，stop/start 后可能变化 |
| 观察 | 用执行器日志看注册、连接及错误；用 `get_sandbox(name).status.state` 看计算 |

### 原图与解读

![原文：Application-managed Databricks sandbox sequence](../../raw/articles/monitored/openai-cookbook/920832100ebd788851d1aa8a/20261024T010113556206Z/assets/databricks-sandbox.png)

图中三方为应用、OpenAI Agents API、Databricks Sandbox：1 创建自托管会话；2 配置沙箱；3 启动执行器；4 执行器对外回连等待工具；5 应用提交任务；6 发出 shell/file 调用；7 返回工具结果；8 输出流回应用。结束后由应用清理所有资源。原图已下载并实际核读，保留原始像素，不用重绘替代。〔§How it works〕

### 原文代码

以下是 Usage example with Databricks SDK 的完整展示片段，依赖导入、WORK_DIR、task 及完整清理实现未在片段中补全；链接的 runnable example 未展开读取，不能以此页证明本地可直接运行。

```
import os

w = WorkspaceClient(profile="my-workspace")
app_key = os.environ["OPENAI_API_KEY"]                    # application key
executor_api_key = os.environ["OPENAI_EXECUTOR_API_KEY"]  # environment key -> CODEX_API_KEY


async with AsyncOpenAI(api_key=app_key) as client:
    # Create the self-hosted session first; it returns the environment to connect back to.
    session = await client.beta.agents.sessions.create(
        agent={"model": "gpt-5.6-sol"},
        environment={"type": "self_hosted", "workspace_directory": WORK_DIR},
    )

    # Provision the sandbox via databricks-sdk.
    # Sandboxes typically become ready within sub-seconds.
    sandbox = w.sandbox.create_sandbox(
        Sandbox(
            spec=SandboxSpec(
                compute=ComputeSpec(inactivity_timeout=Duration(seconds=900)))
        ),
        sandbox_id="openai-agent-sandbox",
    )
    name = sandbox.name

    # Launch codex exec-server detached, using the session's environment id/URL.
    remote_url = session.environment.remote_url
    environment_id = session.environment.id
    w.sandbox.execute_command_sync(
        name, "/bin/bash",
        args=["-lc", f"CODEX_HOME=$(mktemp -d) setsid nohup codex exec-server "
              f"--remote {remote_url} --environment-id {environment_id} </dev/null >log 2>&1 & echo pid=$!"],
        envs={"CODEX_API_KEY": executor_api_key},
    )

    # Submit input and stream the turn.
    async with client.beta.agents.sessions.stream(session.id, input=task) as events:
        async for event in events:
            ...  # agent runs tools in the sandbox and streams output
```

### 故障与检查对象

| 原文症状 | 原文检查与处理 |
|---|---|
| `401 ... IP is not authorized` | 若组织启用允许列表，加入当前沙箱出口 IP，重启后重新检查 |
| `403 missing required scope api.agents.environments.connect` | 执行器误用一般 API key；从 OpenAI Agents 页创建 dedicated environment key，作为 CODEX_API_KEY 传入 |
| exec-server 启动即退出 | 读执行器日志；核对 environment id、remote URL、Key ownership 和出站网络 |
| shell/filesystem tools 不可用 | workspace_directory 不存在或不可写；在回合前创建，位于 /home/sandbox-agent 下 |

## 关键概念

- [[Databricks Sandbox]]：具体计算产品及能力边界。
- [[OpenAI智能体的Databricks应用管理沙箱接入方案]]：角色、步骤、字段及异常。
- [[Agent会话与执行环境生命周期的分离]]：会话、回合、计算、进程及文件各自的状态。
- [[应用Key与执行器Key的职责划分]]：调用与回连职责及归属。
- [[自托管Agent沙箱的连接与权限排障方法]]：按症状执行检查。

## 证据摘录

### Run OpenAI agents on a Databricks Sandbox

- 「With this integration, OpenAI handles agent orchestration while Databricks Sandbox provides on-demand compute for executing code and interacting with tools and enterprise resources. Developers can control network connectivity and file access, bringing agent execution into an environment designed for enterprise workloads.」〔§Run OpenAI agents on a Databricks Sandbox〕
  可用于支持：文章介绍Databricks Sandbox与OpenAI Agents API集成及应用管理生命周期；作者和GitHub原文链接明确，不展开外链内容。

- 「In this guide, we’ll walk through [application-managed](https://developers.openai.com/api/docs/guides/agents-api/environments/lifecycle#start-an-environment) sandbox provisioning, where your application uses the Databricks SDK to provision and manage the sandbox lifecycle, from creation and execution to cleanup.」〔§Run OpenAI agents on a Databricks Sandbox〕
  可用于支持：文章介绍Databricks Sandbox与OpenAI Agents API集成及应用管理生命周期；作者和GitHub原文链接明确，不展开外链内容。

### How it works

- 「Your application is in the driver’s seat for the whole session. It creates the agent session, provisions the sandbox, launches the executor, runs the turn, and tears everything down - all through outbound calls (to OpenAI and to the Databricks SDK). Nothing needs to accept an inbound connection, so the application can run anywhere: a laptop, a Databricks job, or a notebook.」〔§How it works〕
  可用于支持：应用管理自托管会话，创建沙箱、启动常驻执行器、对外连接、执行工具并回收；图片显示三方时序。

- 「* Create an agent session with self-hosted environment configuration.」〔§How it works〕
  可用于支持：应用管理自托管会话，创建沙箱、启动常驻执行器、对外连接、执行工具并回收；图片显示三方时序。

- 「* Launch `codex exec-server` inside the sandbox; it connects outbound to OpenAI and waits for tool calls.」〔§How it works〕
  可用于支持：应用管理自托管会话，创建沙箱、启动常驻执行器、对外连接、执行工具并回收；图片显示三方时序。

### Usage example with Databricks SDK

- 「`codex exec-server` must stay running on the sandbox for the whole agent session. Your application can launch the process detached using `execute_command_sync`, which lets the command-execution request return while the codex process keeps running on the sandbox.」〔§Usage example with Databricks SDK〕
  可用于支持：使用Databricks SDK建立沙箱并在可写工作目录连接执行器；示例固定gpt-5.6-sol、900秒闲置超时，展示进程分离和流式事件，不把简化代码当完整可运行文件。

- 「agent={"model": "gpt-5.6-sol"},」〔§Usage example with Databricks SDK〕
  可用于支持：使用Databricks SDK建立沙箱并在可写工作目录连接执行器；示例固定gpt-5.6-sol、900秒闲置超时，展示进程分离和流式事件，不把简化代码当完整可运行文件。

- 「compute=ComputeSpec(inactivity_timeout=Duration(seconds=900)))」〔§Usage example with Databricks SDK〕
  可用于支持：使用Databricks SDK建立沙箱并在可写工作目录连接执行器；示例固定gpt-5.6-sol、900秒闲置超时，展示进程分离和流式事件，不把简化代码当完整可运行文件。

- 「envs={"CODEX_API_KEY": executor_api_key},」〔§Usage example with Databricks SDK〕
  可用于支持：使用Databricks SDK建立沙箱并在可写工作目录连接执行器；示例固定gpt-5.6-sol、900秒闲置超时，展示进程分离和流式事件，不把简化代码当完整可运行文件。

### Prerequisites and limits

- 「* An OpenAI application key (`OPENAI_API_KEY`) for creating sessions and submitting input.」〔§Prerequisites and limits〕
  可用于支持：应用Key与同组织/项目/身份的执行器environment key分工，后者传CODEX_API_KEY；启用IP允许列表时需允许出口IP。

- 「* A separate OpenAI executor key (`OPENAI_EXECUTOR_API_KEY`) with the same organization, project, and user or service account as the session. It is passed to codex in the sandbox as `CODEX_API_KEY`.」〔§Prerequisites and limits〕
  可用于支持：应用Key与同组织/项目/身份的执行器environment key分工，后者传CODEX_API_KEY；启用IP允许列表时需允许出口IP。

- 「* If your OpenAI organization enforces an IP allowlist, the sandbox’s egress IP must be added to the allowlist; Managed Agents then rejects traffic from unregistered IPs. See [Databricks Outbound IPs](https://docs.databricks.com/aws/en/resources/ip-domain-region#outbound-ips) for the list of Databricks IPs that need to be allowlisted.」〔§Prerequisites and limits〕
  可用于支持：应用Key与同组织/项目/身份的执行器environment key分工，后者传CODEX_API_KEY；启用IP允许列表时需允许出口IP。

### Ending a turn

- 「A turn is finished when the session stream reports the main agent’s turn as completed, failed, or cancelled. Read back any results you need from the sandbox with `execute_command_sync`, then clean up the resources: stop the executor, delete the session, and delete the sandbox.」〔§Ending a turn〕
  可用于支持：主Agent回合completed/failed/cancelled后，先读必要结果再停止执行器和删除会话/沙箱。

### Stopping and restarting the sandbox between turns

- 「To free compute between turns, stop the sandbox after the turn with `w.sandbox.stop_sandbox(name)` and start it again before the next turn with `w.sandbox.start_sandbox(name)`.」〔§Stopping and restarting the sandbox between turns〕
  可用于支持：跨轮stop/start保留home文件但杀死执行器，重启必须重连；idle timeout可为0或不设以禁自动停止，不能当通用配置。

- 「The sandbox’s persistent home (`/home/sandbox-agent`) survives stop and start, so any files under this directory are preserved. The `codex exec-server` process is killed when a sandbox stops, and needs to be relaunched after sandbox restart to reconnect to the agent session.」〔§Stopping and restarting the sandbox between turns〕
  可用于支持：跨轮stop/start保留home文件但杀死执行器，重启必须重连；idle timeout可为0或不设以禁自动停止，不能当通用配置。

- 「A sandbox can also be configured to auto-stop after it has been idle for `ComputeSpec.inactivity_timeout`. To disable sandbox auto-stop, set `inactivity_timeout` to 0 or leave the field unset.」〔§Stopping and restarting the sandbox between turns〕
  可用于支持：跨轮stop/start保留home文件但杀死执行器，重启必须重连；idle timeout可为0或不设以禁自动停止，不能当通用配置。

### Networking

- 「A sandbox has unrestricted outbound egress and closed inbound ingress. Both are currently unconfigurable.」〔§Networking〕
  可用于支持：出站开放、入站关闭且当时不可配置；出口IP运行中稳定、重启可能变，需重核允许列表。

- 「If your OpenAI organization enforces an IP allowlist, add the sandbox’s outbound egress IP (see [Databricks Outbound IPs](https://docs.databricks.com/aws/en/resources/ip-domain-region#outbound-ips)). The egress IP is stable while a sandbox is running but can change across stop and restart cycles.」〔§Networking〕
  可用于支持：出站开放、入站关闭且当时不可配置；出口IP运行中稳定、重启可能变，需重核允许列表。

### Monitoring

- 「The executor writes a log inside the sandbox; read it with `execute_command_sync` (tail the exec-server log) to see registration and connection status or errors.」〔§Monitoring〕
  可用于支持：通过沙箱中执行器日志查注册连接，通过sandbox状态查计算资源就绪，两个信号不能互相代替。

- 「You can examine the state of a sandbox with `w.sandbox.get_sandbox(name).status.state`.」〔§Monitoring〕
  可用于支持：通过沙箱中执行器日志查注册连接，通过sandbox状态查计算资源就绪，两个信号不能互相代替。

### Troubleshooting

- 「| Executor rejected with `401 ... IP is not authorized` | The sandbox egress IP is not on your OpenAI organization allowlist (if your org enforces one). Add it, then re-check after a restart - the egress IP can change across stop/restart. |」〔§Troubleshooting〕
  可用于支持：按401出口IP、403environment key scope、执行器启动即退和workspace不可写区分错误原因。

- 「| Executor rejected with `403 missing required scope api.agents.environments.connect` | The executor is using a general API key. Create a dedicated environment key on the OpenAI Agents tab and pass it as `CODEX_API_KEY`. |」〔§Troubleshooting〕
  可用于支持：按401出口IP、403environment key scope、执行器启动即退和workspace不可写区分错误原因。

- 「| `codex exec-server` exits right after launch | Tail the executor log in the sandbox. Check the environment id, remote URL, key ownership, and outbound network access. |」〔§Troubleshooting〕
  可用于支持：按401出口IP、403environment key scope、执行器启动即退和workspace不可写区分错误原因。

- 「| Agent reports that shell or filesystem tools are unavailable | `workspace_directory` does not exist or is not writable. Create it (under `/home/sandbox-agent`) before the turn. |」〔§Troubleshooting〕
  可用于支持：按401出口IP、403environment key scope、执行器启动即退和workspace不可写区分错误原因。

### Related resources

- 「* [Databricks Sandbox documentation](https://docs.databricks.com/aws/en/compute/serverless/sandbox)」〔§Related resources〕
  可用于支持：相关文档仅为进一步阅读入口，未取得这些链接正文，不当作已读事实。

## 素材的可用边界

这是一份官网结构化原文，摘录及代码是原文证据；未在本地调用 OpenAI 或 Databricks 验证。文章日期固定为 2026-10-23，不证明接口、模型、权限或网络行为长期不变。

开篇对 networking/governance controls 的概述，不能覆盖 Networking 节当时“出站不受限、入站关闭且不可配置”的具体限制。原文称沙箱通常 sub-seconds 就绪，没有测量分布或样本数，不能升级为性能承诺。

home 仅承诺跨 stop/start 保存；没有删除后持久、任意内存恢复或执行器自动复活的证据。文章没有给任务质量评测、失败回滚、完整幂等、重试次数、默认告警或生产接入 SLA。相关文档及完整示例链接仅作导航，未读内容不算新事实来源。采集中的 Copy Page 及头像格式噪声不构成知识事实。
