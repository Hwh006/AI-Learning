---
type: source
title: Anthropic 多智能体研究系统的构建经验
source_path: raw/articles/2025-06-13-How-we-built-our-multi-agent-research-system.md
sha256: fccb45fb857d9cb6a4904ef3a06cdaecce78a79f8b80131293b3a1ea705628ae
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-09-29T03:28:22+08:00
status: ingested
tags: [外部文章, 多智能体, Claude Research, 任务委派, 并行搜索, Agent评测, 故障恢复, 上下文管理]
---

# Anthropic 多智能体研究系统的构建经验

> Anthropic在2025年公开的Research工程案例：主从研究、资源分配、工具反馈、评测和长任务可靠性；图片与解释一并保留。

## 核心观点

1. 开放研究的路径随发现改变。多Agent的价值来自独立窗口、并行探索和结果压缩，适合有价值且可拆分的广度任务。
2. Opus 4主Agent与Sonnet 4子Agent在作者内部研究eval相对单Opus 4提高90.2%；没有公开绝对分数、样本量及完整控制变量，不能写成准确率。
3. 作者对BrowseComp的分析中，token用量解释80%表现方差，与调用数、模型选择合计解释95%。这是相关解释，不证明只加token必然变好。相关基准身份见 [[浏览研究基准（BrowseComp）]]。
4. 作者数据中Agent约为聊天4倍token，多Agent约15倍。工具测试的40%耗时下降与双层并行最多90%耗时下降是不同实验，不能互换。
5. 系统把计划保存到Memory，子Agent循环搜索，主Agent判断是否继续，CitationAgent定位出处再返回结果。
6. 提示迭代围绕真实工具轨迹、明确委派、复杂度分档、工具选用与描述、先宽后窄、工具反馈后的思考、两层并行；不是把所有任务写成同一固定步骤。
7. 评测看结果与合理过程。约20条是早期启动样本；五维rubric与人工复核相互补充。持久状态任务还要查终态和必要状态检查点。
8. 生产系统采用故障续接、模型对工具故障的调整、确定性重试与检查点、Trace及新旧版本并存发布。发表时仍逐批同步等待；异步是未来方向，不是已完成能力。

## 证据摘录

### How we built our multi-agent research system

- 「Claude now has [Research capabilities](https://www.anthropic.com/news/research) that allow it to search across the web, Google Workspace, and any integrations to accomplish complex tasks.」〔§开篇〕
  **可用于支持**：Research在web、Google Workspace和集成中搜索。
- 「The journey of this multi-agent system from prototype to production taught us critical lessons about system architecture, tool design, and prompt engineering. A multi-agent system consists of multiple agents (LLMs autonomously using tools in a loop) working together. Our Research feature involves an agent that plans a research process based on user queries, and then uses tools to create parallel agents that search for information simultaneously. Systems with multiple agents introduce new challenges in agent coordination, evaluation, and reliability.」〔§开篇〕
  **可用于支持**：主Agent规划研究并创建并行子Agent；协作、评测和可靠性构成新挑战。

### Benefits of a multi-agent system

- 「Research work involves open-ended problems where it’s very difficult to predict the required steps in advance. You can’t hardcode a fixed path for exploring complex topics, as the process is inherently dynamic and path-dependent. When people conduct research, they tend to continuously update their approach based on discoveries, following leads that emerge during investigation.」〔§Benefits of a multi-agent system〕
  **可用于支持**：研究步骤无法预先完整确定，依赖新发现改变方向。
- 「This unpredictability makes AI agents particularly well-suited for research tasks. Research demands the flexibility to pivot or explore tangential connections as the investigation unfolds. The model must operate autonomously for many turns, making decisions about which directions to pursue based on intermediate findings. A linear, one-shot pipeline cannot handle these tasks.」〔§Benefits of a multi-agent system〕
  **可用于支持**：一次性线性流程难以承接多轮动态研究。
- 「The essence of search is compression: distilling insights from a vast corpus. Subagents facilitate compression by operating in parallel with their own context windows, exploring different aspects of the question simultaneously before condensing the most important tokens for the lead research agent. Each subagent also provides separation of concerns—distinct tools, prompts, and exploration trajectories—which reduces path dependency and enables thorough, independent investigations.」〔§Benefits of a multi-agent system〕
  **可用于支持**：子Agent独立探索不同方面并压缩关键结果，降低路径依赖。
- 「Our internal evaluations show that multi-agent research systems excel especially for breadth-first queries that involve pursuing multiple independent directions simultaneously. We found that a multi-agent system with Claude Opus 4 as the lead agent and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval. For example, when asked to identify all the board members of the companies in the Information Technology S&P 500, the multi-agent system found the correct answers by decomposing this into tasks for subagents, while the single agent system failed to find the answer with slow, sequential searches.」〔§Benefits of a multi-agent system〕
  **可用于支持**：Opus 4主Agent配Sonnet 4子Agent在内部研究eval相对单Opus 4提升90.2%；董事名单案例适合广度分解。
- 「Multi-agent systems work mainly because they help spend enough tokens to solve the problem. In our analysis, three factors explained 95% of the performance variance in the [BrowseComp](https://openai.com/index/browsecomp/) evaluation (which tests the ability of browsing agents to locate hard-to-find information). We found that token usage by itself explains 80% of the variance, with the number of tool calls and the model choice as the two other explanatory factors.」〔§Benefits of a multi-agent system〕
  **可用于支持**：作者BrowseComp分析中token解释80%方差，连同调用数和模型选择解释95%；模型升级收益不能等同加预算。
- 「The latest Claude models act as large efficiency multipliers on token use, as upgrading to Claude Sonnet 4 is a larger performance gain than doubling the token budget on Claude Sonnet 3.7.」〔§Benefits of a multi-agent system〕
  **可用于支持**：作者BrowseComp分析中token解释80%方差，连同调用数和模型选择解释95%；模型升级收益不能等同加预算。
- 「There is a downside: in practice, these architectures burn through tokens fast. In our data, agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats.」〔§Benefits of a multi-agent system〕
  **可用于支持**：Agent约4倍聊天token，多Agent约15倍；需高价值、可并行、跨窗口信息，强依赖共享上下文不适合。

### Architecture overview for Research

- 「Our Research system uses a multi-agent architecture with an orchestrator-worker pattern, where a lead agent coordinates the process while delegating to specialized subagents that operate in parallel.」〔§Architecture overview for Research〕
  **可用于支持**：主Agent协调并委派专门子Agent并行工作。
- 「When a user submits a query, the lead agent analyzes it, develops a strategy, and spawns subagents to explore different aspects simultaneously. As shown in the diagram above, the subagents act as intelligent filters by iteratively using search tools to gather information, in this case on AI agent companies in 2025, and then returning a list of companies to the lead agent so it can compile a final answer.」〔§Architecture overview for Research〕
  **可用于支持**：主Agent定策略，子Agent循环搜索与过滤，返回公司列表供综合。
- 「Traditional approaches using Retrieval Augmented Generation (RAG) use static retrieval. That is, they fetch some set of chunks that are most similar to an input query and use these chunks to generate a response. In contrast, our architecture uses a multi-step search that dynamically finds relevant information, adapts to new findings, and analyzes results to formulate high-quality answers.」〔§Architecture overview for Research〕
  **可用于支持**：作者对比固定相似片段召回与动态多步搜索；不代表所有RAG均静态。
- 「原图注（英文）：Process diagram showing the complete workflow of our multi-agent Research system. When a user submits a query, the system creates a LeadResearcher agent that enters an iterative research process. The LeadResearcher begins by thinking through the approach and saving its plan to Memory to persist the context, since if the context window exceeds 200,000 tokens it will be truncated and it is important to retain the plan.」〔§Architecture overview for Research〕
  **可用于支持**：计划存Memory，子Agent搜索后返回，主Agent决定继续或结束，CitationAgent定位出处，带引用返回。

### Prompt engineering and evaluations for research agents

- 「Multi-agent systems have key differences from single-agent systems, including a rapid growth in coordination complexity. Early agents made errors like spawning 50 subagents for simple queries, scouring the web endlessly for nonexistent sources, and distracting each other with excessive updates. Since each agent is steered by a prompt, prompt engineering was our primary lever for improving these behaviors. Below are some principles we learned for prompting agents:」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：简单问题生成50子Agent、找不存在来源、过多更新互扰。
- 「**Think like your agents.** To iterate on prompts, you must understand their effects.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「For instance, one subagent explored the 2021 automotive chip crisis while 2 others duplicated work investigating current 2025 supply chains, without an effective division of labor.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each, and complex research might use more than 10 subagents with clearly divided responsibilities.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「We found that the Claude 4 models can be excellent prompt engineers.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「This process for improving tool ergonomics resulted in a 40% decrease in task completion time for future agents using the new description, because they were able to avoid most mistakes.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel. These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：以实际提示和工具模拟运行，发现足够证据后不停、过长查询、错工具。
- 「**Teach the orchestrator how to delegate.** In our system, the lead agent decomposes queries into subtasks and describes them to subagents. Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：目标、输出格式、工具与来源指导、边界缺一会造成重复或遗漏；芯片短缺案例混淆2021与2025。
- 「For instance, one subagent explored the 2021 automotive chip crisis while 2 others duplicated work investigating current 2025 supply chains, without an effective division of labor.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：目标、输出格式、工具与来源指导、边界缺一会造成重复或遗漏；芯片短缺案例混淆2021与2025。
- 「Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each, and complex research might use more than 10 subagents with clearly divided responsibilities.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：目标、输出格式、工具与来源指导、边界缺一会造成重复或遗漏；芯片短缺案例混淆2021与2025。
- 「We found that the Claude 4 models can be excellent prompt engineers.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：目标、输出格式、工具与来源指导、边界缺一会造成重复或遗漏；芯片短缺案例混淆2021与2025。
- 「This process for improving tool ergonomics resulted in a 40% decrease in task completion time for future agents using the new description, because they were able to avoid most mistakes.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：目标、输出格式、工具与来源指导、边界缺一会造成重复或遗漏；芯片短缺案例混淆2021与2025。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel. These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：目标、输出格式、工具与来源指导、边界缺一会造成重复或遗漏；芯片短缺案例混淆2021与2025。
- 「**Scale effort to query complexity.** Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts. Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each, and complex research might use more than 10 subagents with clearly divided responsibilities.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：作者示例：简单1Agent/3–10调用；直接比较2–4子Agent/各10–15；复杂可超10且分工明确。
- 「We found that the Claude 4 models can be excellent prompt engineers.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：作者示例：简单1Agent/3–10调用；直接比较2–4子Agent/各10–15；复杂可超10且分工明确。
- 「This process for improving tool ergonomics resulted in a 40% decrease in task completion time for future agents using the new description, because they were able to avoid most mistakes.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：作者示例：简单1Agent/3–10调用；直接比较2–4子Agent/各10–15；复杂可超10且分工明确。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel. These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：作者示例：简单1Agent/3–10调用；直接比较2–4子Agent/各10–15；复杂可超10且分工明确。
- 「**Tool design and selection are critical.** Agent-tool interfaces are as critical as human-computer interfaces.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先看可用工具，按意图选源，专用优先；Slack内事实不能只搜web。
- 「We found that the Claude 4 models can be excellent prompt engineers.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先看可用工具，按意图选源，专用优先；Slack内事实不能只搜web。
- 「This process for improving tool ergonomics resulted in a 40% decrease in task completion time for future agents using the new description, because they were able to avoid most mistakes.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先看可用工具，按意图选源，专用优先；Slack内事实不能只搜web。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先看可用工具，按意图选源，专用优先；Slack内事实不能只搜web。
- 「These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先看可用工具，按意图选源，专用优先；Slack内事实不能只搜web。
- 「**Let agents improve themselves**. We found that the Claude 4 models can be excellent prompt engineers.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：让测试Agent反复用缺陷工具并改描述，作者报告未来任务耗时下降40%。
- 「This process for improving tool ergonomics resulted in a 40% decrease in task completion time for future agents using the new description, because they were able to avoid most mistakes.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：让测试Agent反复用缺陷工具并改描述，作者报告未来任务耗时下降40%。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel. These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：让测试Agent反复用缺陷工具并改描述，作者报告未来任务耗时下降40%。
- 「**Start wide, then narrow down.** Search strategy should mirror expert human research: explore the landscape before drilling into specifics.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先短而宽的查询，再根据结果逐步收窄。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先短而宽的查询，再根据结果逐步收窄。
- 「These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：先短而宽的查询，再根据结果逐步收窄。
- 「**Guide the thinking process.** [Extended thinking mode](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking), which leads Claude to output additional tokens in a visible thinking process, can serve as a controllable scratchpad.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：主Agent先规划资源分工，子Agent在工具结果后评估质量和缺口再调整。
- 「For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：主Agent先规划资源分工，子Agent在工具结果后评估质量和缺口再调整。
- 「These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：主Agent先规划资源分工，子Agent在工具结果后评估质量和缺口再调整。
- 「**Parallel tool calling transforms speed and performance.** Complex research tasks naturally involve exploring many sources. Our early agents executed sequential searches, which was painfully slow. For speed, we introduced two kinds of parallelization: (1) the lead agent spins up 3-5 subagents in parallel rather than serially; (2) the subagents use 3+ tools in parallel. These changes cut research time by up to 90% for complex queries, allowing Research to do more work in minutes instead of hours while covering more information than other systems.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：主Agent并发3–5子Agent，子Agent并发3+工具；复杂查询研究耗时最多下降90%。
- 「Our prompting strategy focuses on instilling good heuristics rather than rigid rules. We studied how skilled humans approach research tasks and encoded these strategies in our prompts—strategies like decomposing difficult questions into smaller tasks, carefully evaluating the quality of sources, adjusting search approaches based on new information, and recognizing when to focus on depth (investigating one topic in detail) vs. breadth (exploring many topics in parallel). We also proactively mitigated unintended side effects by setting explicit guardrails to prevent the agents from spiraling out of control. Finally, we focused on a fast iteration loop with observability and test cases.」〔§Prompt engineering and evaluations for research agents〕
  **可用于支持**：用研究启发式、投入约束、可观测性和测试支持快速迭代，非僵化固定路线。

### Effective evaluation of agents

- 「Good evaluations are essential for building reliable AI applications, and agents are no different. However, evaluating multi-agent systems presents unique challenges.」〔§Effective evaluation of agents〕
  **可用于支持**：同输入可走不同有效路线，不以唯一固定轨迹为答案。
- 「**Start evaluating immediately with small samples**. In early agent development, changes tend to have dramatic impacts because there is abundant low-hanging fruit. A prompt tweak might boost success rates from 30% to 80%. With effect sizes this large, you can spot changes with just a few test cases. We started with a set of about 20 queries representing real usage patterns. Testing these queries often allowed us to clearly see the impact of changes. We often hear that AI developer teams delay creating evals because they believe that only large evals with hundreds of test cases are useful. However, it’s best to start with small-scale testing right away with a few examples, rather than delaying until you can build more thorough evals.」〔§Effective evaluation of agents〕
  **可用于支持**：约20条代表查询用于早期大效果观察；30到80%为说明性假设，不是实测结果。
- 「**LLM-as-judge evaluation scales when done well.** Research outputs are difficult to evaluate programmatically, since they are free-form text and rarely have a single correct answer. LLMs are a natural fit for grading outputs. We used an LLM judge that evaluated each output against criteria in a rubric: factual accuracy (do claims match sources?), citation accuracy (do the cited sources match the claims?), completeness (are all requested aspects covered?), source quality (did it use primary sources over lower-quality secondary sources?), and tool efficiency (did it use the right tools a reasonable number of times?). We experimented with multiple judges to evaluate each component, but found that a single LLM call with a single prompt outputting scores from 0.0-1.0 and a pass-fail grade was the most consistent and aligned with human judgements.」〔§Effective evaluation of agents〕
  **可用于支持**：事实、引用、完整性、来源质量、工具效率；单调用单提示输出0–1与pass/fail是作者试验经验。
- 「did it accurately list the pharma companies with the top 3 largest R&D budgets?).」〔§Effective evaluation of agents〕
  **可用于支持**：事实、引用、完整性、来源质量、工具效率；单调用单提示输出0–1与pass/fail是作者试验经验。
- 「**Human evaluation catches what automation misses.** People testing agents find edge cases that evals miss. These include hallucinated answers on unusual queries, system failures, or subtle source selection biases. In our case, human testers noticed that our early agents consistently chose SEO-optimized content farms over authoritative but less highly-ranked sources like academic PDFs or personal blogs. Adding source quality heuristics to our prompts helped resolve this issue. Even in a world of automated evaluations, manual testing remains essential.」〔§Effective evaluation of agents〕
  **可用于支持**：人工发现偏爱SEO内容农场，补来源质量启发式；自动评价不能替代人工。
- 「Multi-agent systems have emergent behaviors, which arise without specific programming. For instance, small changes to the lead agent can unpredictably change how subagents behave. Success requires understanding interaction patterns, not just individual agent behavior. Therefore, the best prompts for these agents are not just strict instructions, but frameworks for collaboration that define the division of labor, problem-solving approaches, and effort budgets. Getting this right relies on careful prompting and tool design, solid heuristics, observability, and tight feedback loops.See the [open-source prompts in our Cookbook](https://platform.claude.com/cookbook/patterns-agents-basic-workflows) for example prompts from our system.」〔§Effective evaluation of agents〕
  **可用于支持**：主Agent小改动会改变子Agent行为，需看分工、问题解决与预算的交互。

### Production reliability and engineering challenges

- 「In traditional software, a bug might break a feature, degrade performance, or cause outages. In agentic systems, minor changes cascade into large behavioral changes, which makes it remarkably difficult to write code for complex agents that must maintain state in a long-running process.」〔§Production reliability and engineering challenges〕
  **可用于支持**：小改动会级联成行为变化，长期状态维护增加复杂性。
- 「**Agents are stateful and errors compound.** Agents can run for long periods of time, maintaining state across many tool calls. This means we need to durably execute code and handle errors along the way.」〔§Production reliability and engineering challenges〕
  **可用于支持**：错误后从故障点恢复；告知Agent工具故障并允许调整，结合确定性重试与检查点。
- 「We combine the adaptability of AI agents built on Claude with deterministic safeguards like retry logic and regular checkpoints.」〔§Production reliability and engineering challenges〕
  **可用于支持**：错误后从故障点恢复；告知Agent工具故障并允许调整，结合确定性重试与检查点。
- 「**Debugging benefits from new approaches.** Agents make dynamic decisions and are non-deterministic between runs, even with identical prompts. This makes debugging harder.」〔§Production reliability and engineering challenges〕
  **可用于支持**：记录查询、来源、工具故障和交互结构以定位问题；原文强调不监控个人对话内容。
- 「**Deployment needs careful coordination.** Agent systems are highly stateful webs of prompts, tools, and execution logic that run almost continuously. This means that whenever we deploy updates, agents might be anywhere in their process. We therefore need to prevent our well-meaning code changes from breaking existing agents. We can’t update every agent to the new version at the same time. Instead, we use [rainbow deployments](https://brandon.dimcheff.com/2018/02/rainbow-deploys-with-kubernetes/) to avoid disrupting running agents, by gradually shifting traffic from old to new versions while keeping both running simultaneously.」〔§Production reliability and engineering challenges〕
  **可用于支持**：新旧版本同时运行，逐步移流量以保护运行中Agent。
- 「**Synchronous execution creates bottlenecks.** Currently, our lead agents execute subagents synchronously, waiting for each set of subagents to complete before proceeding. This simplifies coordination, but creates bottlenecks in the information flow between agents.」〔§Production reliability and engineering challenges〕
  **可用于支持**：当前逐批同步等完简化协调但会被慢任务阻塞；异步是预期方向，增加一致性和错误传播复杂度。
- 「But this asynchronicity adds challenges in result coordination, state consistency, and error propagation across the subagents.」〔§Production reliability and engineering challenges〕
  **可用于支持**：当前逐批同步等完简化协调但会被慢任务阻塞；异步是预期方向，增加一致性和错误传播复杂度。

### Conclusion

- 「When building AI agents, the last mile often becomes most of the journey. Codebases that work on developer machines require significant engineering to become reliable production systems. The compound nature of errors in agentic systems means that minor issues for traditional software can derail agents entirely. One step failing can cause agents to explore entirely different trajectories, leading to unpredictable outcomes. For all the reasons described in this post, the gap between prototype and production is often wider than anticipated.」〔§Conclusion〕
  **可用于支持**：错误可改变整条轨迹，生产所需工程与测试超出原型。
- 「Despite these challenges, multi-agent systems have proven valuable for open-ended research tasks. Users have said that Claude helped them find business opportunities they hadn’t considered, navigate complex healthcare options, resolve thorny technical bugs, and save up to days of work by uncovering research connections they wouldn't have found alone. Multi-agent research systems can operate reliably at scale with careful engineering, comprehensive testing, detail-oriented prompt and tool design, robust operational practices, and tight collaboration between research, product, and engineering teams who have a strong understanding of current agent capabilities. We're already seeing these systems transform how people solve complex problems.」〔§Conclusion〕
  **可用于支持**：业务机会、医疗选择和技术排障等为用户反馈，不是受控效果测量。
- 「原图注（英文）：A Clio embedding plot showing the most common ways people are using the Research feature today. The top use case categories are developing software systems across specialized domains (10%), develop and optimize professional and technical content (8%), develop business growth and revenue generation strategies (8%), assist with academic research and educational material development (7%), and research and verify information about people, places, or organizations (5%).」〔§Conclusion〕
  **可用于支持**：图注列软件10%、专业内容8%、增长8%、学术7%、信息核实5%；未披露样本量和分母。

### Acknowlegements

- 「Written by Jeremy Hadfield, Barry Zhang, Kenneth Lien, Florian Scholz, Jeremy Fox, and Daniel Ford. This work reflects the collective efforts of several teams across Anthropic who made the Research feature possible. Special thanks go to the Anthropic apps engineering team, whose dedication brought this complex multi-agent system to production. We're also grateful to our early users for their excellent feedback.」〔§Acknowlegements〕
  **可用于支持**：六名作者及跨团队贡献、早期用户反馈为来源归属，不另建人名实体。

### Appendix

- 「**End-state evaluation of agents that mutate state over many turns.** Evaluating agents that modify persistent state across multi-turn conversations presents unique challenges. Unlike read-only research tasks, each action can change the environment for subsequent steps, creating dependencies that traditional evaluation methods struggle to handle.」〔§Appendix〕
  **可用于支持**：修改持久状态的任务评估正确终态，复杂流程检查必要状态变化，不逐轮规定唯一过程。
- 「**Long-horizon conversation management.** Production agents often engage in conversations spanning hundreds of turns, requiring careful context management strategies. As conversations extend, standard context windows become insufficient, necessitating intelligent compression and memory mechanisms. We implemented patterns where agents summarize completed work phases and store essential information in external memory before proceeding to new tasks. When context limits approach, agents can spawn fresh subagents with clean contexts while maintaining continuity through careful handoffs.」〔§Appendix〕
  **可用于支持**：阶段总结写外部记忆，接近窗口上限可启动干净子Agent，通过交接与读回计划续接。
- 「**Subagent output to a filesystem to minimize the ‘game of telephone.’** Direct subagent outputs can bypass the main coordinator for certain types of results, improving both fidelity and performance. Rather than requiring subagents to communicate everything through the lead agent, implement artifact systems where specialized agents can create outputs that persist independently. Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator.」〔§Appendix〕
  **可用于支持**：子Agent持久化代码、报告、图表并回轻量引用，避免主Agent反复转述的信息损失和token开销。

## 关键概念

- 分工机制：[[多智能体任务委派与并行研究]]；完整实例：[[多智能体深度研究设计方案]]。
- 状态保障：[[长运行Agent的故障恢复与版本发布]]、[[长任务上下文压缩与持久笔记]]。
- 评测与实施：[[AI产品评测与 Badcase 闭环]]、[[多智能体研究系统构建与验证方法]]（draft方法提炼）。
- 三个独立决策：[[单智能体与多智能体研究的选型]]、[[静态检索与动态研究搜索]]、[[子智能体同步等待与异步协作]]。
- 产品对象：[[深度研究功能（Claude Research）]]。

## 素材的可用边界

- 这是作者2025年系统的工程经验与自报实验，不是用户项目成果，也不是当前产品规格。
- 内部eval的90.2%不是准确率；80%/95%是方差解释；4倍/15倍分母是聊天token。约20条不是正式验收量，30%到80%是说明性假设，0–1没有给默认通过线。
- 工具调用配额和200,000token截断背景不能当全部模型的限制。文章没有接口Schema、重试上限、检查点间隔、引用处理失败分支、彩虹发布比例或充分性阈值。
- 图中子Agent数量为示意。图3没有统计期、样本量、分类分母或每点定义，用户反馈不构成受控收益证明。
- 以下中文图解是重新查看原图后结合正文的INFERRED说明，不冒充作者原话；完整英文图注与只读正文保留在raw。

### 图1及上下文

![中央编排与并行研究](../assets/anthropic-multi-agent-research-2025-06-13/figure-1.png)

原图注（英文）：The multi-agent architecture in action: user queries flow through a lead agent that creates specialized subagents to search for different aspects in parallel.

**图解（INFERRED）**：图左侧是 Claude.ai 对话入口，示例请求要求列出至少 100 家 2025 年美国 AI Agent 公司，并补公司名、网站、产品、说明、Agent 类型及行业。右侧主 Agent 居中，连接三个 Search subagent、Memory 和 Citations subagent；搜索子 Agent 下方的回环表示局部持续检索。主 Agent 框列出 search tools、MCP tools、memory、run_subagent、complete_task，表明其既组织任务也能调用工具。用户请求进入研究系统，最终报告返回对话。结合正文，这表达中央编排、并行探索、记忆持久化和引用处理的职责关系；三个子 Agent 是图示，不是固定配置。

[原图来源](https://www-cdn.anthropic.com/images/4zrzovbb/website/1198befc0b33726c45692ac40f764022f4de1bf2-4584x2579.png)

### 图2及上下文

![持久化计划与迭代研究时序](../assets/anthropic-multi-agent-research-2025-06-13/figure-2.png)

原图注（英文）：Process diagram showing the complete workflow of our multi-agent Research system. When a user submits a query, the system creates a LeadResearcher agent that enters an iterative research process. The LeadResearcher begins by thinking through the approach and saving its plan to Memory to persist the context, since if the context window exceeds 200,000 tokens it will be truncated and it is important to retain the plan. It then creates specialized Subagents (two are shown here, but it can be any number) with specific research tasks. Each Subagent independently performs web searches, evaluates tool results using interleaved thinking , and returns findings to the LeadResearcher. The LeadResearcher synthesizes these results and decides whether more research is needed—if so, it can create additional subagents or refine its strategy. Once sufficient information is gathered, the system exits the research loop and passes all findings to a CitationAgent, which processes the documents and research report to identify specific locations for citations. This ensures all claims are properly attributed to their sources. The final research results, complete with citations, are then returned to the user.

**图解（INFERRED）**：时序图横向列出 User、System、LeadResearcher、Subagent1、Subagent2、Memory、CitationAgent。System 收到问题后创建 LeadResearcher；绿色研究循环中先规划、保存计划、取回上下文，再按 A/B 方面创建子任务。子 Agent 进行 web_search 与 think (evaluate)，用 complete_task 回传；主 Agent 综合结果并判断是否继续研究。退出循环后完成研究结果，引用 Agent 处理文档和报告、插入引用，系统持久化并返回结果。图中的两条子 Agent complete_task 箭头与各自搜索标记的垂直排列略有交错，因此按图注理解为各子 Agent 独立搜索后回传，不据此推断精确调度先后。图注所说 200,000 token 是当时实现的窗口截断背景，不是所有模型的限制。

[原图来源](https://www-cdn.anthropic.com/images/4zrzovbb/website/3bde53c9578d74f6e05c3e515e20b910c5a8c20a-4584x4584.png)

### 图3及上下文

![Research使用主题嵌入图](../assets/anthropic-multi-agent-research-2025-06-13/figure-3.png)

原图注（英文）：A Clio embedding plot showing the most common ways people are using the Research feature today. The top use case categories are developing software systems across specialized domains (10%), develop and optimize professional and technical content (8%), develop business growth and revenue generation strategies (8%), assist with academic research and educational material development (7%), and research and verify information about people, places, or organizations (5%).

**图解（INFERRED）**：黑底散点图把使用主题呈现为彩色点簇，白字标出软件系统开发、技术内容、业务增长、学术研究、法律文档、金融分析、翻译、社交媒体、音频技术及设备故障处理等主题。下部偏中是跨专业软件开发，右下是技术故障排查，中部有学术研究与内容生产，左上为翻译与语言学习。结合原图注，这是 Clio 对 Research 使用场景的嵌入可视化，用于观察主题分布；图没有数值坐标轴、颜色图例或每点定义，不能把颜色、距离和密度直接解读为精确用户比例或效果。10%、8%、8%、7%、5%来自文字图注，不是读图量算；统计期、样本量及分类分母未披露。

[原图来源](https://www-cdn.anthropic.com/images/4zrzovbb/website/09a90e0aca54859553e93c18683e7fd33ff16d4c-2654x2148.png)
