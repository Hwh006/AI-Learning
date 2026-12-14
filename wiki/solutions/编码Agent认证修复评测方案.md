---
type: solution
title: 编码Agent认证修复评测方案
tags: ["编码Agent", "认证绕过", "单元测试", "评测"]
sources: [sources/2026-01-09-Anthropic智能体评测工程.md]
status: draft
case_origin: 外部
---

# 编码Agent认证修复评测方案

> 根据Anthropic的理论任务，评估编码Agent是否修复空密码认证绕过，并同时检查功能回归、代码质量和执行成本。

## 一、这是什么方案

### 业务场景与痛点

原文给出任务 `fix-auth-bypass_1`：修复密码字段为空时的认证绕过。任务描述本身带省略号，未给完整代码仓库与漏洞规格。本页保存这个可指认的评测示例，不将其写成Anthropic实际部署流程。〔外·智能体评测 §Evaluating coding agents〕

### 核心角色与职责

| 角色 | 职责 |
|---|---|
| coding agent | 读取和修改代码、运行测试，产生修复结果 |
| eval harness | 提供任务和环境、记录执行并调用评分器 |
| graders | 校验测试、静态分析、代码质量、状态和工具使用 |

角色分工依据原文定义与示例，未包含项目实施人员。〔外·智能体评测 §The structure of an evaluation；§Evaluating coding agents〕

## 二、方案怎么运转

### 业务流程与状态

输入认证绕过任务及含相关代码的环境，Agent读取 `src/auth/*`、编辑并运行测试。结束后检查空密码和null密码是否被拒绝，同时用质量rubric、静态分析及安全事件状态判断其他维度。上述工具是示例要求出现的调用，不据列表顺序推导唯一合法轨迹。输出为各grader结果和轨迹指标；原文未给整体通过的聚合阈值。〔外·智能体评测 §Evaluating coding agents〕

### 关键动作与功能点

| 动作 | 系统功能 | 示例检查 |
|---|---|---|
| 修复认证分支 | deterministic_tests | `test_empty_pw_rejected.py`、`test_null_pw_rejected.py` |
| 保持代码质量 | llm_rubric | `prompts/code_quality.md`，正文未提供内容 |
| 检查静态问题 | static_analysis | `ruff`、`mypy`、`bandit` |
| 留下拦截事件 | state_check | `security_logs.event_type = auth_blocked` |
| 读取、修改并验证 | tool_calls | `read_file`路径条件、`edit_file`、`run_tests` |

全部为作者YAML示意，不是可直接运行的完整项目配置。〔外·智能体评测 §Evaluating coding agents〕

### 数据对象与字段

`task.id`与`task.desc`标识任务，`graders`定义检查，`tracked_metrics`记录测量项。安全日志只有 `event_type` 示例；原文未给存储Schema或API。每task可多次trial，数据结构解释见 [[Agent评测的任务、轨迹与结果]]。

〔外·智能体评测 §Evaluating coding agents〕

## 三、边界与保障

### AI 能力与评估

Agent负责生成代码修复，LLM rubric负责整体代码质量；确定性测试负责正确性。需要任务代码、依赖环境、测试及rubric，但原文仅给引用文件名，没有完整文件。作者建议实际编码评测通常以单元测试加质量rubric为主，其他grader按需增加。人工校准和环境隔离属于全篇通用建议，见 [[Agent评测环境隔离与评分校准方法]]，不是该示例已披露的人机操作流程。〔外·智能体评测 §Evaluating coding agents；§Design the eval harness and graders〕

### 指标与验证

记录 `n_turns`、`n_toolcalls`、`n_total_tokens`，以及首token时间、输出tokens/秒和最后token时间。原文没有数值基线、重复次数或通过阈值，这些是跟踪指标而非测得成果。成功还应关心修复失败测试且不破坏已有测试，这是本节对编码评测的通用说明。〔外·智能体评测 §Evaluating coding agents〕

**提炼**：将认证功能检查与质量/效率分别输出，能避免“程序运行过”或“速度更快”冒充漏洞已经修复。此为INFERRED的结果呈现方式。

## 四、怎么落地、还缺什么

### 待确认清单

- 完整认证规格是什么，空字符串与null之外还要拒绝哪些输入？
- 参考修复与已有回归测试在哪个仓库版本，怎样证明参考解能通过？
- `prompts/code_quality.md`的具体rubric与评分阈值是什么？
- 日志状态从哪个环境读取，各grader如何聚合成任务通过？
- 工具使用要求哪些属于必须遵守的任务条件，哪些只是示意可选项？

### 相关

- [[Agent评测的任务、轨迹与结果]]：任务、轨迹和终态的分工。

- [[2026-01-09-Anthropic智能体评测工程]]：原始理论示例与YAML证据。
- [[代码规则与裁判模型的评测取舍]]：决定哪些检查用代码或rubric。
- [[Agent评测任务集设计与参考解验证方法]]：补齐题目和参考解。
