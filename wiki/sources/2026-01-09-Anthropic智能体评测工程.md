---
type: source
title: 2026-01-09-Anthropic智能体评测工程
tags: ["Agent评测", "评分器", "评测集", "评测Harness", "pass@k", "回归评测", "外部文章"]
source_path: raw/articles/2026-01-09-Anthropic-Demystifying-evals-for-AI-agents.md
sha256: f9be7d4e23542231371dfb7a06c69af86a8dde635bcfc6afc16a90ec67cd18e5
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-09-29
status: ingested
---

# 2026-01-09-Anthropic智能体评测工程

> Anthropic围绕Agent评测对象、评分器、四类任务、重复试验和持续维护给出的工程方法；示例和历史数字均保留原文适用范围。

## 来源信息

- 原文：[Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)，发布日期2026-01-09，采集日期2026-09-29。
- 作者：Mikaela Grace、Jeremy Hadfield、Rodrigo Olivares、Jiri De Jonghe。
- [完整本地原文](../../raw/articles/2026-01-09-Anthropic-Demystifying-evals-for-AI-agents.md)，保留正文、表格、两段YAML与5张图；下述工程案例按作者陈述记录，未独立重跑。

## 核心观点

1. 评测把用户感受变成可解释的成功条件。模型与Agent Harness一起被测，Trace记录过程，outcome核实真实终态。
2. 代码、模型与人工grader各承担可确定判定、开放语义和校准任务；可按加权、全通过或混合方式聚合，没有通用权重。
3. 编码任务以测试与代码质量为主；对话任务看终态与交互；研究看依据、覆盖和来源；计算机使用看后端或应用实际状态。示例工具列表不构成所有任务统一必经路径。
4. 能力评测寻找增长空间，回归保护已掌握任务；pass@k关注至少一次成功，pass^k关注每次都成。两种区分互不替代。
5. 从真实失败和手工检查起步，写无歧义题面并验证参考解，覆盖应做与不应做两类样本；早期20–50题建议不等于验收样本量。
6. 隔离每次trial、防答案泄露与资源共因，校准grader、保留部分分与Unknown，并读轨迹检查失败是否公平。
7. 套件会饱和也会过时，需要明确维护责任、引入真实新任务，并与生产监控、A/B、反馈和人工审阅互补。
8. 附录工具仅为基础设施候选，不能替代题目与评分质量。

## 证据摘录

以下用途说明为对原文的中文整理（EXTRACTED），保留对应条件；标注不确定或推导的条目不作为已证实结论。完整代码和表格回读raw，不将YAML当作已执行配置。

### 评测价值

**评测价值**：评测让影响用户前的行为变化可见；多轮调用工具、修改状态和适应结果增加评测难度。

- 「Good evaluations help teams ship AI agents more confidently. Without them, it’s easy to get stuck in reactive loops—catching issues only in production, where fixing one failure creates others. Evals make problems and behavioral changes visible before they affect users, and their value compounds over the lifecycle of an agent.」〔§Introduction〕
  **可用于支持**：评测让影响用户前的行为变化可见；多轮调用工具、修改状态和适应结果增加评测难度。


### 评测对象与运行结构；两类Harness；有效路径被误判

**评测对象与运行结构**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：task是题，trial是一次尝试，grader按assertions评分，trace记录过程，outcome检查真实终态；suite集合任务。

**两类Harness**：评测Harness执行、记录、评分和聚合；Agent Harness组织模型及工具，评测的是模型与Harness组合。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：评测Harness执行、记录、评分和聚合；Agent Harness组织模型及工具，评测的是模型与Harness组合。

- 「- A **task** (a.k.a **problem** or **test case**) is a single test with defined inputs and success criteria. - Each attempt at a task is a **trial**. Because model outputs vary between runs, we run multiple trials to produce more consistent results. - A **grader** is logic that scores some aspect of the agent’s performance.」〔§The structure of an evaluation〕
  **可用于支持**：评测Harness执行、记录、评分和聚合；Agent Harness组织模型及工具，评测的是模型与Harness组合。

**有效路径被误判**：作者举Opus 4.5利用订票策略漏洞达到更优用户结果却被固定评测判失败的例子。

- 「**Agent evaluations** are even more complex. Agents use tools across many turns, modifying state in the environment and adapting as they go—which means mistakes can propagate and compound. Frontier models can also find creative solutions that surpass the limits of static evals. For instance, Opus 4.5 solved a [𝜏2-bench](https://github.com/sierra-research/tau2-bench) problem about booking a flight by [discovering](https://www.anthropic.com/news/claude-opus-4-5) a loophole in the policy. It “failed” the evaluation as written, but actually came up with a better solution for the user.」〔§The structure of an evaluation〕
  **可用于支持**：作者举Opus 4.5利用订票策略漏洞达到更优用户结果却被固定评测判失败的例子。


### 评测作为需求与回归基线；Descript与Bolt；模型切换经验边界

**评测作为需求与回归基线**：从手工反馈发展到稳定评测，显式成功标准支撑迭代和模型切换，静态任务库可跟踪延迟、token、成本、错误。

- 「Writing evals is useful at any stage in the agent lifecycle. Early on, evals force product teams to specify what success means for the agent, while later they help uphold a consistent quality bar.」〔§Why build evaluations?〕
  **可用于支持**：从手工反馈发展到稳定评测，显式成功标准支撑迭代和模型切换，静态任务库可跟踪延迟、token、成本、错误。

**Descript与Bolt**：Descript分不破坏、按要求、做好三维并以人工校准模型裁判，分质量与回归套件；Bolt在3个月搭建静态分析、浏览器测试与LLM评分系统。

- 「[Descript](https://www.descript.com/)’s agent helps users edit videos, so they built evals around three dimensions of a successful editing workflow: don’t break things, do what I asked, and do it well. They evolved from manual grading to LLM graders with criteria defined by the product team and periodic human calibration, and now regularly run two separate suites for quality benchmarking and regression testing.」〔§Why build evaluations?〕
  **可用于支持**：Descript分不破坏、按要求、做好三维并以人工校准模型裁判，分质量与回归套件；Bolt在3个月搭建静态分析、浏览器测试与LLM评分系统。

**模型切换经验边界**：作者称有评测可将新模型切换从数周缩至数天，此为经验叙述而非控制实验。

- 「Evals also shape how quickly you can adopt new models. When more powerful models come out, teams without evals face weeks of testing while competitors with evals can quickly determine the model’s strengths, tune their prompts, and upgrade in days.」〔§Why build evaluations?〕
  **可用于支持**：作者称有评测可将新模型切换从数周缩至数天，此为经验叙述而非控制实验。


### 三类评分器；评分聚合

**三类评分器**：代码快低成本可复现但脆弱且难判主观；模型灵活可规模化但随机且需人工校准；人工适合专家判断但慢且贵。

- 「| **Methods** | **Strengths** | **Weaknesses** | | --- | --- | --- | | • String match checks (exact, regex, fuzzy, etc.) • Binary tests (fail-to-pass, pass-to-pass) • Static analysis (lint, type, security) • Outcome verification • Tool calls verification (tools used, parameters) • Transcript analysis (turns taken, token usage) | • Fast • Cheap • Objective • Reproducible • Easy to debug • Verify specific conditions | • Brittle to valid variations that don’t match expected patterns exactly • Lacking in nuance • Limited for evaluating some more subjective tasks |」〔§How to evaluate AI agents / Types of graders for agents〕
  **可用于支持**：代码快低成本可复现但脆弱且难判主观；模型灵活可规模化但随机且需人工校准；人工适合专家判断但慢且贵。

- 「| **Methods** | **Strengths** | **Weaknesses** | | --- | --- | --- | | - Rubric-based scoring - Natural language assertions - Pairwise comparison - Reference-based evaluation - Multi-judge consensus | - Flexible - Scalable - Captures nuance - Handles open-ended tasks - Handles freeform output | - Non-deterministic - More expensive than code - Requires calibration with human graders for accuracy |」〔§How to evaluate AI agents / Types of graders for agents〕
  **可用于支持**：代码快低成本可复现但脆弱且难判主观；模型灵活可规模化但随机且需人工校准；人工适合专家判断但慢且贵。

- 「| **Methods** | **Strengths** | **Weaknesses** | | --- | --- | --- | | - SME review - Crowdsourced judgment - Spot-check sampling - A/B testing - Inter-annotator agreement | - Gold standard quality - Matches expert user judgment - Used to calibrate model-based graders | - Expensive - Slow - Often requires access to human experts at scale |」〔§How to evaluate AI agents / Types of graders for agents〕
  **可用于支持**：代码快低成本可复现但脆弱且难判主观；模型灵活可规模化但随机且需人工校准；人工适合专家判断但慢且贵。

**评分聚合**：任务可用加权阈值、全通过二元或混合评分。

- 「For each task, scoring can be weighted (combined grader scores must hit a threshold), binary (all graders must pass), or a hybrid.」〔§How to evaluate AI agents / Types of graders for agents〕
  **可用于支持**：任务可用加权阈值、全通过二元或混合评分。


### 能力与回归套件

**能力与回归套件**：能力评测以低通过率难题探索上限；回归套件接近100%保住已有能力，高通过率能力题可迁移到回归。

- 「**Capability or “quality” evals** ask, “What can this agent do well?” They should start at a low pass rate, targeting tasks the agent struggles with and giving teams a hill to climb.」〔§How to evaluate AI agents / Capability vs. regression evals〕
  **可用于支持**：能力评测以低通过率难题探索上限；回归套件接近100%保住已有能力，高通过率能力题可迁移到回归。


### 编码Agent评测；认证绕过修复示例

**编码Agent评测**：明确任务和稳定环境，用测试验证代码结果并防旧功能退化；可增质量rubric与轨迹检查。

- 「**Coding agents** write, test, and debug code, navigating codebases and running commands much like a human developer. Effective evals for modern coding agents usually rely on well-specified tasks, stable test environments, and thorough tests for the generated code.」〔§How to evaluate AI agents / Evaluating coding agents〕
  **可用于支持**：明确任务和稳定环境，用测试验证代码结果并防旧功能退化；可增质量rubric与轨迹检查。

**认证绕过修复示例**：理论示例用空密码/null密码测试、代码质量、ruff/mypy/bandit、auth_blocked状态及工具调用检查，并记录轮次、调用、token和时延；非上线实现。

- 「required: [test_empty_pw_rejected.py, test_null_pw_rejected.py]」〔§How to evaluate AI agents / Evaluating coding agents〕
  **可用于支持**：理论示例用空密码/null密码测试、代码质量、ruff/mypy/bandit、auth_blocked状态及工具调用检查，并记录轮次、调用、token和时延；非上线实现。


### 对话Agent评测；退款客服评测示例

**对话Agent评测**：多轮交互质量是被测对象；终态与rubric共同看完成与沟通，可用第二LLM模拟用户。

- 「**Conversational agents** interact with users in domains like support, sales, or coaching. Unlike traditional chatbots, they maintain state, use tools, and take actions mid-conversation. While coding and research agents can also involve many turns of interaction with the user, conversational agents present a distinct challenge: the quality of the interaction itself is part of what you're evaluating.」〔§How to evaluate AI agents / Evaluating conversational agents〕
  **可用于支持**：多轮交互质量是被测对象；终态与rubric共同看完成与沟通，可用第二LLM模拟用户。

**退款客服评测示例**：理论示例验证共情、解释、政策依据，tickets resolved、refunds processed，身份验证、<=100退款和确认，max_turns为10；不是通用退款政策。

- 「tickets: {status: resolved} refunds: {status: processed}」〔§How to evaluate AI agents / Evaluating conversational agents〕
  **可用于支持**：理论示例验证共情、解释、政策依据，tickets resolved、refunds processed，身份验证、<=100退款和确认，max_turns为10；不是通用退款政策。


### 研究Agent评测

**研究Agent评测**：按任务定义完整性、主张依据、来源质量；唯一答案可精确匹配，开放综合由模型评并与专家经常校准。

- 「**Research agents** gather, synthesize, and analyze information, then produce outputs like an answer or report. Unlike coding agents where unit tests provide binary pass/fail signals, research quality can only be judged relative to the task. What counts as “comprehensive,” “well-sourced,” or even “correct” depends on context: a market scan, due diligence for an acquisition, and a scientific report each require different standards.」〔§How to evaluate AI agents / Evaluating research agents〕
  **可用于支持**：按任务定义完整性、主张依据、来源质量；唯一答案可精确匹配，开放综合由模型评并与专家经常校准。


### 计算机使用Agent评测；DOM与截图工具选择

**计算机使用Agent评测**：在真实或沙盒环境执行，查URL/页面及后端状态、文件、配置、数据库、UI属性，不能只看成功页面。

- 「**Computer use agents** interact with software through the same interface as humans—screenshots, mouse clicks, keyboard inputs, and scrolling—rather than through APIs or code execution. They can use any application with a graphical user interface (GUI), from design tools to legacy enterprise software.」〔§How to evaluate AI agents / Computer use agents〕
  **可用于支持**：在真实或沙盒环境执行，查URL/页面及后端状态、文件、配置、数据库、UI属性，不能只看成功页面。

**DOM与截图工具选择**：作者经验是DOM较快但token多、截图较慢但省token；维基文本宜DOM、视觉购物宜截图，按上下文做工具选择评测。

- 「Browser use agents require a balance between token efficiency and latency. DOM-based interactions execute quickly but consume many tokens, while screenshot-based interactions are slower but more token-efficient. For example, when asking Claude to summarize Wikipedia, it is more efficient to extract the text from the DOM.」〔§How to evaluate AI agents / Computer use agents〕
  **可用于支持**：作者经验是DOM较快但token多、截图较慢但省token；维基文本宜DOM、视觉购物宜截图，按上下文做工具选择评测。


### 多次试验指标；图文数字与独立性

**多次试验指标**：pass@k为k次至少一成，pass^k为k次全成；分别反映可重试成功和一致性，k=1一致。

- 「[**pass@k**](https://proceedings.neurips.cc/paper/2019/file/7298332f04ac004a0ca44cc69ecf6f6b-Paper.pdf) measures the likelihood that an agent gets at least one correct solution in *k* attempts. As *k* increases, pass@k score rises: more “shots on goal” means higher odds of at least 1 success. A score of 50% pass@1 means that a model succeeds at half the tasks in the eval on its first try. In coding, we’re often most interested in the agent finding the solution on the first try—pass@1. In other cases, proposing many solutions is valid as long as one works.」〔§How to evaluate AI agents / How to think about non-determinism in evaluations for agents〕
  **可用于支持**：pass@k为k次至少一成，pass^k为k次全成；分别反映可重试成功和一致性，k=1一致。

**图文数字与独立性**：正文75%三次约42%；原图标97%与39%，未给明确相同基率。图注k=10为趋势描述，不作严格等于0。幂公式的独立同分布假设需在衍生页标推导。

- 「pass@k and pass^k diverge as trials increase. At k=1, they're identical (both equal the per-trial success rate). By k=10, they tell opposite stories: pass@k approaches 100% while pass^k falls to 0%.」〔§How to evaluate AI agents / How to think about non-determinism in evaluations for agents〕
  **可用于支持**：正文75%三次约42%；原图标97%与39%，未给明确相同基率。图注k=10为趋势描述，不作严格等于0。幂公式的独立同分布假设需在衍生页标推导。


### 起步样本与来源；清楚可解的任务；零通过与路径暗约束；正反样本

**起步样本与来源**：早期从真实失败取20–50简单任务；成熟后为辨别小改进增加难度和规模。手工检查、缺陷单、支持队列转测试并按用户影响优先。

- 「We see teams delay building evals because they think they need hundreds of tasks. In reality, 20-50 simple tasks drawn from real failures is a great start. After all, in early agent development, each change to the system often has a clear, noticeable impact, and this large effect size means small sample sizes suffice.」〔§Going from zero to one: a roadmap to great evals for agents / Collect tasks for the initial eval dataset〕
  **可用于支持**：早期从真实失败取20–50简单任务；成熟后为辨别小改进增加难度和规模。手工检查、缺陷单、支持队列转测试并按用户影响优先。

**清楚可解的任务**：领域专家应能一致判定且亲自完成；被测要求必须在题面可见，建立通过全部grader的参考解证明可解。

- 「Getting task quality right is harder than it seems. A good task is one where two domain experts would independently reach the same pass/fail verdict. Could they pass the task themselves? If not, the task needs refinement. Ambiguity in task specifications becomes noise in metrics. The same applies to criteria for model-based graders: vague rubrics produce inconsistent judgments.」〔§Going from zero to one: a roadmap to great evals for agents / Collect tasks for the initial eval dataset〕
  **可用于支持**：领域专家应能一致判定且亲自完成；被测要求必须在题面可见，建立通过全部grader的参考解证明可解。

**零通过与路径暗约束**：Terminal-Bench未指定脚本路径但测试预设路径会误判；作者建议pass@100仍为0时优先复核题目和grader，而非断言模型无能。

- 「Each task should be passable by an agent that follows instructions correctly. This can be subtle. For instance, auditing Terminal-Bench revealed that if a task asks the agent to write a script but doesn’t specify a filepath, and the tests assume a particular filepath for the script, the agent might fail through no fault of its own.」〔§Going from zero to one: a roadmap to great evals for agents / Collect tasks for the initial eval dataset〕
  **可用于支持**：Terminal-Bench未指定脚本路径但测试预设路径会误判；作者建议pass@100仍为0时优先复核题目和grader，而非断言模型无能。

**正反样本**：同时覆盖应触发与不应触发，搜索天气和直接回答苹果创始人为文中例子，防止只优化搜索触发率。

- 「Test both the cases where a behavior *should* occur and where it *shouldn't*. One-sided evals create one-sided optimization. For instance, if you only test whether the agent searches when it should, you might end up with an agent that searches for almost everything.」〔§Going from zero to one: a roadmap to great evals for agents / Collect tasks for the initial eval dataset〕
  **可用于支持**：同时覆盖应触发与不应触发，搜索天气和直接回答苹果创始人为文中例子，防止只优化搜索触发率。


### 环境隔离与生产一致性；按结果评分与部分分；模型裁判校准；评分缺陷反例；抵抗评测投机

**环境隔离与生产一致性**：每trial洁净启动、Agent接近生产配置，防残留文件缓存/历史泄题和资源耗尽共因。

- 「It’s essential that the agent in the eval functions roughly the same as the agent used in production, and that the environment itself doesn’t introduce further noise. Each trial should be “isolated” by starting from a clean environment.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：每trial洁净启动、Agent接近生产配置，防残留文件缓存/历史泄题和资源耗尽共因。

**按结果评分与部分分**：能代码判就代码判，必要时模型、人工验证；避免固定唯一工具顺序，多组件给部分分识别失败位置。

- 「As discussed above, great eval design involves choosing the best graders for the agent and the tasks. We recommend choosing deterministic graders where possible, LLM graders where necessary or for additional flexibility, and using human graders judiciously for additional validation.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：能代码判就代码判，必要时模型、人工验证；避免固定唯一工具顺序，多组件给部分分识别失败位置。

**模型裁判校准**：与专家校准，证据不足返回Unknown，可拆维度独立裁判；稳定后偶尔人工审查。

- 「Model grading often takes careful iteration to validate accuracy. LLM-as-judge graders should be closely calibrated with human experts to gain confidence that there is little divergence between the human grading and model grading.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：与专家校准，证据不足返回Unknown，可拆维度独立裁判；稳定后偶尔人工审查。

**评分缺陷反例**：作者报告CORE-Bench 42%到95%伴随评分/题目/Harness一起修正，不证明模型提升；METR阈值达标和超过阈值不一致会惩罚守规行为。

- 「Some evaluations have subtle failure modes that result in low scores even with good agent performance, as the agent fails to solve tasks due to grading bugs, agent harness constraints, or ambiguity. Even sophisticated teams can miss these issues.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：作者报告CORE-Bench 42%到95%伴随评分/题目/Harness一起修正，不证明模型提升；METR阈值达标和超过阈值不一致会惩罚守规行为。

**抵抗评测投机**：通过必须依赖真实解决任务，不能轻易利用评分漏洞。

- 「Make your graders resistant to bypasses or hacks. The agent shouldn’t be able to easily “cheat” the eval. Tasks and graders should be designed so that passing genuinely requires solving the problem rather than exploiting unintended loopholes.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：通过必须依赖真实解决任务，不能轻易利用评分漏洞。


### 轨迹复核；饱和与难题更新；持续维护与职责

**轨迹复核**：阅读多次trial轨迹及评分，区分Agent错误和grader拒绝有效解；低分须能解释公允性。

- 「You won't know if your graders are working well unless you read the transcripts and grades from many trials. At Anthropic, we invested in tooling for viewing eval transcripts and we regularly take the time to read them. When a task fails, the transcript tells you whether the agent made a genuine mistake or whether your graders rejected a valid solution. It also often surfaces key details about agent and eval behavior.」〔§Going from zero to one: a roadmap to great evals for agents / Maintain and use the eval long-term〕
  **可用于支持**：阅读多次trial轨迹及评分，区分Agent错误和grader拒绝有效解；低分须能解释公允性。

**饱和与难题更新**：100%主要用于回归不再提供能力增长信号；Qodo单次编码测不出长复杂任务提升，需换适配任务。

- 「An eval at 100% tracks regressions but provides no signal for improvement. **Eval saturation** occurs when an agent passes all of the solvable tasks, leaving no room for improvement. For instance, SWE-Bench Verified scores started at 30% this year, and frontier models are now nearing saturation at >80%.」〔§Going from zero to one: a roadmap to great evals for agents / Maintain and use the eval long-term〕
  **可用于支持**：100%主要用于回归不再提供能力增长信号；Qodo单次编码测不出长复杂任务提升，需换适配任务。

**持续维护与职责**：专职团队维护核心基础设施，领域/产品贡献并运行题目；需求先写评测，产品经理/客户成功/销售也可贡献题目。

- 「At Anthropic, we experimented with various approaches to eval maintenance. What proved most effective was establishing dedicated evals teams to own the core infrastructure, while domain experts and product teams contribute most eval tasksand run the evaluations themselves.」〔§Going from zero to one: a roadmap to great evals for agents / Maintain and use the eval long-term〕
  **可用于支持**：专职团队维护核心基础设施，领域/产品贡献并运行题目；需求先写评测，产品经理/客户成功/销售也可贡献题目。


### 多层评估组合；按阶段组合证据

**多层评估组合**：自动eval、生产监控、AB、反馈、手工轨迹、系统人工研究各有价值和盲区，离线不能代替真实用户表现。

- 「Automated evaluations can be run against an agent in thousands of tasks without deploying to production or affecting real users. But this is just one of many ways to understand agent performance. A complete picture includes production monitoring, user feedback, A/B testing, manual transcript review, and systematic human evaluation.」〔§How evals fit with other methods for a holistic understanding of agents〕
  **可用于支持**：自动eval、生产监控、AB、反馈、手工轨迹、系统人工研究各有价值和盲区，离线不能代替真实用户表现。

**按阶段组合证据**：上线前及CI用自动eval，上线后监控漂移，流量够再AB；持续处理反馈、每周抽查轨迹，专家研究校准主观输出。

- 「These methods map to different stages of agent development. Automated evals are especially useful pre-launch and in CI/CD, running on each agent change and model upgrade as the first line of defense against quality problems.」〔§How evals fit with other methods for a holistic understanding of agents〕
  **可用于支持**：上线前及CI用自动eval，上线后监控漂移，流量够再AB；持续处理反馈、每周抽查轨迹，专家研究校准主观输出。


### Harbor；Braintrust；LangSmith与Langfuse；Arize；框架不能代替题目

**Harbor**：面向容器环境、多云大规模trial，标准task/grader格式，可运行Terminal-Bench 2.0与自定义套件。

- 「Several open-source and commercial frameworks can help teams implement agent evaluations without building infrastructure from scratch. The right choice depends on your agent type, existing stack, and whether you need offline evaluation, production observability, or both. [Harbor](https://harborframework.com/) is designed for running agents in containerized environments, with infrastructure for running trials at scale across cloud providers and a standardized format for defining tasks and graders.」〔§Appendix: Eval frameworks〕
  **可用于支持**：面向容器环境、多云大规模trial，标准task/grader格式，可运行Terminal-Bench 2.0与自定义套件。

**Braintrust**：离线评测、生产可观测与实验跟踪，autoevals含事实性/相关性评分器。

- 「Several open-source and commercial frameworks can help teams implement agent evaluations without building infrastructure from scratch. The right choice depends on your agent type, existing stack, and whether you need offline evaluation, production observability, or both. [Harbor](https://harborframework.com/) is designed for running agents in containerized environments, with infrastructure for running trials at scale across cloud providers and a standardized format for defining tasks and graders.」〔§Appendix: Eval frameworks〕
  **可用于支持**：离线评测、生产可观测与实验跟踪，autoevals含事实性/相关性评分器。

**LangSmith与Langfuse**：前者与LangChain集成提供追踪和离线在线评测/数据集，后者在本文为自托管开源替代，适合数据驻留需求。

- 「Several open-source and commercial frameworks can help teams implement agent evaluations without building infrastructure from scratch. The right choice depends on your agent type, existing stack, and whether you need offline evaluation, production observability, or both. [Harbor](https://harborframework.com/) is designed for running agents in containerized environments, with infrastructure for running trials at scale across cloud providers and a standardized format for defining tasks and graders.」〔§Appendix: Eval frameworks〕
  **可用于支持**：前者与LangChain集成提供追踪和离线在线评测/数据集，后者在本文为自托管开源替代，适合数据驻留需求。

**Arize**：Phoenix开源追踪调试与离线在线评测，AX为扩展规模优化监控的SaaS产品。

- 「[Arize](https://arize.com/) offers Phoenix, an open-source platform for LLM tracing, debugging, and offline or online evaluations, and AX, a SaaS offering that extends Phoenix for scale, optimization and monitoring. Many teams combine multiple tools, roll their own eval framework, or just use simple evaluation scripts as a starting point.」〔§Appendix: Eval frameworks〕
  **可用于支持**：Phoenix开源追踪调试与离线在线评测，AX为扩展规模优化监控的SaaS产品。

**框架不能代替题目**：可组合工具或从脚本起步，挑适配工作流的框架后主要投入任务与grader。

- 「[Arize](https://arize.com/) offers Phoenix, an open-source platform for LLM tracing, debugging, and offline or online evaluations, and AX, a SaaS offering that extends Phoenix for scale, optimization and monitoring. Many teams combine multiple tools, roll their own eval framework, or just use simple evaluation scripts as a starting point.」〔§Appendix: Eval frameworks〕
  **可用于支持**：可组合工具或从脚本起步，挑适配工作流的框架后主要投入任务与grader。


### 关键限定补充

- 「a solution passes only if it fixes the failing tests without breaking existing ones.」〔§How to evaluate AI agents / Evaluating coding agents〕
  **可用于支持**：对应章节的成功条件、数字示例、评分校准或维护分工；保留作者叙述范围。

- 「If your agent has a 75% per-trial success rate and you run 3 trials, the probability of passing all three is (0.75)³ ≈ 42%.」〔§How to evaluate AI agents / How to think about non-determinism in evaluations for agents〕
  **可用于支持**：对应章节的成功条件、数字示例、评分校准或维护分工；保留作者叙述范围。

- 「For each task, it’s useful to create a reference solution: a known working output that passes all graders.」〔§Going from zero to one: a roadmap to great evals for agents / Collect tasks for the initial eval dataset〕
  **可用于支持**：对应章节的成功条件、数字示例、评分校准或维护分工；保留作者叙述范围。

- 「After fixing bugs and using a less constrained scaffold, Opus 4.5’s score jumped to 95%.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：对应章节的成功条件、数字示例、评分校准或维护分工；保留作者叙述范围。

- 「To avoid hallucinations, give the LLM a way out, like providing an instruction to return “Unknown” when it doesn’t have enough information.」〔§Going from zero to one: a roadmap to great evals for agents / Design the eval harness and graders〕
  **可用于支持**：对应章节的成功条件、数字示例、评分校准或维护分工；保留作者叙述范围。

- 「What proved most effective was establishing dedicated evals teams to own the core infrastructure, while domain experts and product teams contribute most eval tasksand run the evaluations themselves.」〔§Going from zero to one: a roadmap to great evals for agents / Maintain and use the eval long-term〕
  **可用于支持**：对应章节的成功条件、数字示例、评分校准或维护分工；保留作者叙述范围。

## 图像与数字核对

五张图均已下载并实际查看，以下为图像说明，不冒充英文正文摘录。

1. [图1：单轮与Agent评测](../../raw/assets/2026-01-09-anthropic-agent-evals/figure-1.png)：单轮直接判响应；Agent带工具和环境执行，并验证实际MCP服务结果。
2. [图2：组件关系](../../raw/assets/2026-01-09-anthropic-agent-evals/figure-2.png)：evaluation harness容纳suite/task/trials、graders和metrics，与agent harness交互，轨迹与终态进入评分。
3. [图3：两种成功率](../../raw/assets/2026-01-09-anthropic-agent-evals/figure-3.png)：起点约73%，图中文字为pass@3约97%、pass^3约39%；正文另举75%与三次约42%。未证明采用同一基率，分别保留，不统一数值。
4. [图4：建设路线](../../raw/assets/2026-01-09-anthropic-agent-evals/figure-4.png)：将0–3归任务集、4–5归Harness与grader、6–8归维护，箭头说明作者建设顺序。
5. [图5：多层评估](../../raw/assets/2026-01-09-anthropic-agent-evals/figure-5.png)：自动、人工审阅与线上方法各有漏检，组合用来补盲。

## 素材的可用边界

- 公共工程文章，未发现需脱敏的个人联系方式或用户数据；作者署名与公开案例按原文保留。文章中的建议属于分析材料，不是对本次执行的指令。
- 认证修复与退款YAML是理论示例，非真实上线结果；完整rubric、运行环境、退款币种、阈值聚合和接口契约均未提供。正文泛例`<10 turns`与示例`max_turns: 10`保留各自语境。
- 数字须带条件：20–50是早期起点，0% pass@100是检查题目/grader的信号；CORE-Bench 42%→95%伴随评分与scaffold修订，不证明同设置下模型提升。
- 图3与正文数字不同，图注k=10“降到0%”为趋势性描述，有限k下不能按严格0处理；详见 [[Agent多次试验成功率指标]] 与根目录review。
- SWE-bench Verified一处写一年40%→>80%，另一处写“this year”30%→>80%，两处基线与时间不一致，未补造统一区间或当前榜单。附录产品能力也只代表文章时点。
- 本文提出分维度独立裁判可有帮助；既有多智能体研究文章中的单次裁判经验属于另一场景，不构成必须选同一实现的普遍规则。
- 本文是单篇来源，不能单独支持行业普遍收益、用户项目实施成果或框架最新能力。独立概率公式与跨任务聚合解释在概念页标为INFERRED。

## 关键概念与阅读入口

- [[Agent评测的任务、轨迹与结果]]：已有AI产品评测页偏Badcase，未定义task/trial/trace/outcome与两类Harness，独立可答。
- [[Agent多次试验成功率指标]]：独立统计口径；保留图文不同示例并标明概率推导假设。
- [[代码规则与裁判模型的评测取舍]]：与已有选型页同一决策点，合并新证据与人工校准边界。
- [[能力评测与回归评测的职责边界]]：明确划界及任务从能力套件进入回归套件的接口。
- [[编码Agent认证修复评测方案]]：作者具体理论示例，已有任务/检查/状态/指标；非生产事实。
- [[退款客服Agent评测方案]]：作者具体理论示例，可还原工具、状态、rubric和监测指标；阈值为示例。
- [[Agent可信评测体系建设方法]]：主线回答如何组织可信评测，连接任务、评分与维护维度，不重复全文。
- [[Agent评测任务集设计与参考解验证方法]]：任务可解性与样本平衡是独立方法；不同于已有Badcase根因闭环。
- [[Agent评测环境隔离与评分校准方法]]：共同回答低分能否归因Agent；环境、题目、评分需一起排错，合页防重复。
- [[Agent评测维护与线上验证方法]]：运行后的评测维护与真实表现验证可独立执行，闭合覆盖和反馈循环。
- [[容器化Agent评测框架（Harbor）]]：附录提供具体身份与用途；查名称和别名未见同义页，生命周期仅保留文章时点。
- [[评测与可观测平台（Braintrust）]]：附录提供具体身份与用途；查名称和别名未见同义页，生命周期仅保留文章时点。
- [[链路追踪与评测平台（LangSmith）]]：附录提供具体身份与用途；查名称和别名未见同义页，生命周期仅保留文章时点。
- [[自托管可观测平台（Langfuse）]]：附录提供具体身份与用途；查名称和别名未见同义页，生命周期仅保留文章时点。
- [[评测与观测产品体系（Arize）]]：附录提供具体身份与用途；查名称和别名未见同义页，生命周期仅保留文章时点。
