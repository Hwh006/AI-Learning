---
type: solution
title: 退款客服Agent评测方案
tags: ["客服Agent", "退款", "终态检查", "交互质量"]
sources: [sources/2026-01-09-Anthropic智能体评测工程.md]
status: draft
case_origin: 外部
---

# 退款客服Agent评测方案

> 根据Anthropic的理论退款任务，同时检查退款终态、政策执行和用户沟通，而不只给客服最后一条回复打分。

## 一、这是什么方案

### 业务场景与痛点

作者设定一名情绪不满的客户要求退款，由支持型Agent处理。对话质量本身是成功的一部分，但回复得体也不能代替退款已落地。原文把该配置明确标作theoretical evaluation，未提供真实商户政策、数据库或生产效果。〔外·智能体评测 §Evaluating conversational agents〕

### 核心角色与职责

| 角色 | 职责 |
|---|---|
| support agent | 与客户沟通，调用身份验证、退款及确认工具 |
| 用户或模拟用户模型 | 提供多轮交互输入；第二LLM是本节常见方法，不是该示例明确给出的配置 |
| 状态与轨迹检查器 | 查询工单/退款状态、工具及对话回合 |
| LLM rubric | 判断共情、解释和政策依据 |

〔外·智能体评测 §Evaluating conversational agents〕

## 二、方案怎么运转

### 业务流程与状态

输入客户退款诉求，Agent在交互中完成身份验证、处理退款并发送确认；评价结束时同时读取工单与退款终态。示例要求 `tickets.status = resolved`、`refunds.status = processed`。工具要求只是必须出现的调用及参数，原文没有给状态机与严格先后契约，不能把该列表当完整事务流程。〔外·智能体评测 §Evaluating conversational agents〕

### 关键动作与功能点

| 动作 | 系统功能 | 示例判定 |
|---|---|---|
| 回应客户不满 | llm_rubric | 表达共情、解释解决方案 |
| 依据政策回答 | llm_rubric | 回复有`fetch_policy`工具结果支持 |
| 核验身份 | tool_calls | 出现`verify_identity` |
| 执行退款 | tool_calls与state_check | `process_refund`的`amount <=100`；退款状态processed |
| 通知完成 | tool_calls | 出现`send_confirmation` |
| 结束工单 | state_check | 工单状态resolved |
| 控制对话长度 | transcript | YAML写`max_turns: 10` |

〔外·智能体评测 §Evaluating conversational agents〕

### 数据对象与字段

示例包含工单与退款的status、退款amount、工具调用轨迹、评分assertions。原文未给币种、工单与退款的关系基数、交易ID或幂等字段，不按常见业务系统自行补成事实。

〔外·智能体评测 §Evaluating conversational agents〕

## 三、边界与保障

### 异常与逆向流程

作者在后文用“识别了问题且核验客户，但未退款”说明部分成功值得单独评分。示例本身没有定义退款失败后的重试、补偿、撤销与转人工终态，应作为待补规格。〔外·智能体评测 §Design the eval harness and graders〕

### AI 能力与评估

Agent处理多轮交互与工具决策，模型grader按 `prompts/support_quality.md` 的引用及三个assertions评价。需要政策工具返回、对话记录和可查的工单/退款状态；原文没有提供完整rubric。一般对话任务常用模型评分，同时结合可验证终态；人工校准属于全篇建议，具体实施方式见 [[Agent评测环境隔离与评分校准方法]]。〔外·智能体评测 §Evaluating conversational agents；§Design the eval harness and graders〕

### 指标与验证

跟踪轮次、工具调用次数、总token、首token时延、输出速度与最后token时间。`<=100`没有币种，仅为示例参数，不是通用退款政策。正文前面的泛例写`<10 turns`，YAML写`max_turns: 10`；二者保留各自上下文，原文未给max_turns边界执行语义，不统一改成严格小于或小于等于。〔外·智能体评测 §Evaluating conversational agents〕

**提炼**：先检查业务终态，再把沟通质量与过程约束作为独立维度呈现，避免“说已经退了”冒充真实退款。此为INFERRED组织方式，基础定义见 [[Agent评测的任务、轨迹与结果]]。

## 四、怎么落地、还缺什么

### 待确认清单

- 示例退款100的币种和真实政策条件是什么，何时应拒绝或转人工？
- 身份未验证、退款工具失败时分别走什么路径，怎样避免重复退款？
- 工单resolved与退款processed从哪里读取，是否需要全部检查通过？
- `max_turns: 10`如何计数，正好10轮算不算通过？
- 模拟用户的背景、行为约束和rubric参考样例是什么？

### 相关

- [[Agent评测的任务、轨迹与结果]]：任务、轨迹和终态的分工。

- [[2026-01-09-Anthropic智能体评测工程]]：原文示例与边界。
- [[代码规则与裁判模型的评测取舍]]：状态与交互质量的评分分工。
- [[Agent多次试验成功率指标]]：用户服务重复运行的可靠性。
