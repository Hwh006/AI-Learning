---
type: source
title: 面向 AI Agent 的有效上下文工程
source_path: raw/articles/2025-09-29-Effective-context-engineering-for-AI-agents.md
sha256: 0f373201a4f7b705d6e93f74e144cb745ecc0578b10bb3eb2ff3bad99ebc71c5
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-09-28T18:38:37+08:00
status: ingested
tags: [外部文章, 上下文工程, 提示词工程, 上下文预算, 即时上下文, 自主检索, 渐进披露, 上下文压缩, 结构化笔记, 子Agent]
---

# 面向 AI Agent 的有效上下文工程

> Anthropic Applied AI 团队于 2025-09-29 发布的工程文章，作者 Prithvi Rajasekaran、Ethan Dixon、Carly Ryan、Jeremy Hadfield。[官网原文](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)。本页记录该文章的论点与实现示例，不作为产品当前状态证明。

## 核心观点

- 上下文工程处理每轮推理输入的整体状态，包括指令、工具、外部信息与消息历史；提示词工程是其中的指令设计工作。
- 上下文是有限注意力资源。目标为最小但充分的高信号信息集，不能将“更少”误解为删掉必要指导。
- 工具应职责明确、参数无歧义、输出高效；示例应典型且多样，不追求穷举所有边缘情况。
- 运行时即时检索使用轻量引用、元数据和探索反馈逐层发现信息；可与前置检索混合，按速度与自主程度取舍。
- 长任务通过压缩、外部笔记及子Agent隔离维持连贯性。压缩先确保相关信息召回，再减少冗余；原文中的5个文件、1000–2000 token均是示例规模。

## 证据摘录

以下英文摘录及作者主张为 **EXTRACTED**。正文与采集附注分别标明；标题定位对应只读 raw。

### 开篇：来源、上下文定义与目标

**上下文定义**：作者将上下文定义为模型采样时包含的 token 集合，工程目标是在模型约束下提高这些信息对期望行为的效用。
- 「**Context** refers to the set of tokens included when sampling from a large-language model (LLM).」〔§开篇〕
  **可用于支持**：作者将上下文定义为模型采样时包含的 token 集合，工程目标是在模型约束下提高这些信息对期望行为的效用。


### 提示词工程与上下文工程：范围、循环筛选及图1

**提示词与上下文职责**：提示词工程处理指令写法与组织；上下文工程还处理推理时所有其他信息的筛选与维护。
- 「At Anthropic, we view context engineering as the natural progression of prompt engineering.」〔§Context engineering vs. prompt engineering〕
  **可用于支持**：提示词工程处理指令写法与组织；上下文工程还处理推理时所有其他信息的筛选与维护。

**上下文组成**：多轮长任务需要管理系统指令、工具、MCP、外部数据和消息历史的整体状态。
- 「In the early days of engineering with LLMs, prompting was the biggest component of AI engineering work, as the majority of use cases outside of everyday chat interactions required prompts optimized for one-shot classification or text generation tasks.」〔§Context engineering vs. prompt engineering〕
  **可用于支持**：多轮长任务需要管理系统指令、工具、MCP、外部数据和消息历史的整体状态。

**循环筛选**：工具循环持续生成候选数据，下一次推理前要重新筛选进入有限窗口的信息。
- 「An agent running in a loop generates more and more data that *could* be relevant for the next turn of inference, and this information must be cyclically refined.」〔§Context engineering vs. prompt engineering〕
  **可用于支持**：工具循环持续生成候选数据，下一次推理前要重新筛选进入有限窗口的信息。

**图1图注**：上下文整理随每次模型输入发生，而非一次性撰写提示词。
- 「*In contrast to the discrete task of writing a prompt, context engineering is iterative and the curation phase happens each time we decide what to pass to the model.*」〔§Context engineering vs. prompt engineering〕
  **可用于支持**：上下文整理随每次模型输入发生，而非一次性撰写提示词。


### 上下文有限性：context rot、注意力及长序列边界

**上下文腐化**：文章援引大海捞针类研究说明输入 token 增加时回忆精度会下降；不是达到某个统一阈值后才骤降。
- 「Despite their speed and ability to manage larger and larger volumes of data, we’ve observed that LLMs, like humans, lose focus or experience confusion at a certain point.」〔§Why context engineering is important to building capable agents〕
  **可用于支持**：文章援引大海捞针类研究说明输入 token 增加时回忆精度会下降；不是达到某个统一阈值后才骤降。

**注意力预算**：作者把上下文视为边际收益递减的有限资源，不同模型退化程度不同。
- 「While some models exhibit more gentle degradation than others, this characteristic emerges across all models.」〔§Why context engineering is important to building capable agents〕
  **可用于支持**：作者把上下文视为边际收益递减的有限资源，不同模型退化程度不同。

**注意力关系**：文章用 n 个 token 的 n² 两两关系解释注意力约束；它不是本文给出的费用或延迟计算公式。
- 「This attention scarcity stems from architectural constraints of LLMs.」〔§Why context engineering is important to building capable agents〕
  **可用于支持**：文章用 n 个 token 的 n² 两两关系解释注意力约束；它不是本文给出的费用或延迟计算公式。

**长序列边界**：长序列训练分布、位置编码插值和远程依赖都影响表现；本文未提供通用长度上限。
- 「As its context length increases, a model's ability to capture these pairwise relationships gets stretched thin, creating a natural tension between context size and attention focus.」〔§Why context engineering is important to building capable agents〕
  **可用于支持**：长序列训练分布、位置编码插值和远程依赖都影响表现；本文未提供通用长度上限。

**性能梯度**：扩窗仍可能降低信息检索和长程推理精度，作者称其为性能梯度而非断崖。
- 「Techniques like [position encoding interpolation](https://arxiv.org/pdf/2306.15595) allow models to handle longer sequences by adapting them to the originally trained smaller context, though with some degradation in token position understanding.」〔§Why context engineering is important to building capable agents〕
  **可用于支持**：扩窗仍可能降低信息检索和长程推理精度，作者称其为性能梯度而非断崖。


### 有效上下文：高信号信息、提示词尺度、工具与示例

**高信号最小集**：指导原则是选能最大化期望结果的最小高信号 token 集，不以字数最短为目标。
- 「Given that LLMs are constrained by a finite attention budget, *good* context engineering means finding the *smallest* *possible* set of high-signal tokens that maximize the likelihood of some desired outcome.」〔§The anatomy of effective context〕
  **可用于支持**：指导原则是选能最大化期望结果的最小高信号 token 集，不以字数最短为目标。

**提示词尺度**：系统提示应兼顾明确性与灵活性，避免脆弱硬编码分支及模糊高层指引两个极端。
- 「**System prompts** should be extremely clear and use simple, direct language that presents ideas at the *right altitude* for the agent.」〔§The anatomy of effective context〕
  **可用于支持**：系统提示应兼顾明确性与灵活性，避免脆弱硬编码分支及模糊高层指引两个极端。

**提示词分段**：使用清晰分区及 XML 或 Markdown 划界，作者认为具体格式的重要性随模型能力提升可能下降。
- 「We recommend organizing prompts into distinct sections (like `<background_information>`, `<instructions>`, `## Tool guidance`, `## Output description`, etc) and using techniques like XML tagging or Markdown headers to delineate these sections, although the exact formatting of prompts is likely becoming less important as models become more capable.」〔§The anatomy of effective context〕
  **可用于支持**：使用清晰分区及 XML 或 Markdown 划界，作者认为具体格式的重要性随模型能力提升可能下降。

**从最小提示迭代**：用最小但充分的提示开始测试，再根据真实失败模式添加明确指令和代表性示例。
- 「Regardless of how you decide to structure your system prompt, you should be striving for the minimal set of information that fully outlines your expected behavior. (Note that minimal does not necessarily mean short; you still need to give the agent sufficient information up front to ensure it adheres to the desired behavior.) It’s best to start by testing a minimal prompt with the best model available to see how it performs on your task, and then add clear instructions and examples to improve performance based on failure modes found during initial testing.」〔§The anatomy of effective context〕
  **可用于支持**：用最小但充分的提示开始测试，再根据真实失败模式添加明确指令和代表性示例。

**工具信息效率**：工具决定信息与行动接口，应返回 token 高效的信息并引导高效行为。
- 「**Tools** allow agents to operate with their environment and pull in new, additional context as they work.」〔§The anatomy of effective context〕
  **可用于支持**：工具决定信息与行动接口，应返回 token 高效的信息并引导高效行为。

**工具契约**：工具应自包含、容错、职责清晰且少重叠，输入参数描述明确无歧义。
- 「In [Writing tools for AI agents – with AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents), we discussed building tools that are well understood by LLMs and have minimal overlap in functionality.」〔§The anatomy of effective context〕
  **可用于支持**：工具应自包含、容错、职责清晰且少重叠，输入参数描述明确无歧义。

**工具膨胀**：若人类工程师也不能明确哪个工具适用，不应期待 Agent 自动选对。
- 「One of the most common failure modes we see is bloated tool sets that cover too much functionality or lead to ambiguous decision points about which tool to use.」〔§The anatomy of effective context〕
  **可用于支持**：若人类工程师也不能明确哪个工具适用，不应期待 Agent 自动选对。

**典型示例**：few-shot 使用多样而典型的示例，不用冗长边缘案例清单覆盖一切。
- 「Providing examples, otherwise known as few-shot prompting, is a well known best practice that we continue to strongly advise.」〔§The anatomy of effective context〕
  **可用于支持**：few-shot 使用多样而典型的示例，不用冗长边缘案例清单覆盖一切。


### 检索与自主搜索：引用、元数据、渐进披露及混合策略

**Agent操作定义**：文章采用 LLM 自主循环使用工具的简化 Agent 定义。
- 「In [Building effective AI agents](https://www.anthropic.com/research/building-effective-agents), we highlighted the differences between LLM-based workflows and agents.」〔§Context retrieval and agentic search〕
  **可用于支持**：文章采用 LLM 自主循环使用工具的简化 Agent 定义。

**能力与自主性**：模型能力提高可支持更复杂环境中的独立导航与错误恢复；是文章趋势判断。
- 「Working alongside our customers, we’ve seen the field converging on this simple paradigm.」〔§Context retrieval and agentic search〕
  **可用于支持**：模型能力提高可支持更复杂环境中的独立导航与错误恢复；是文章趋势判断。

**预检索与即时上下文**：嵌入式预推理检索提供初始背景，即时策略是在运行时补充检索，不宣称全面取代。
- 「We’re now seeing a shift in how engineers think about designing context for agents.」〔§Context retrieval and agentic search〕
  **可用于支持**：嵌入式预推理检索提供初始背景，即时策略是在运行时补充检索，不宣称全面取代。

**轻量引用**：保留文件路径、已存查询、网页链接等标识，在运行时按需加载；Claude Code 可定向查询、存结果及 head/tail 查大数据。
- 「Rather than pre-processing all relevant data up front, agents built with the “just in time” approach maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools.」〔§Context retrieval and agentic search〕
  **可用于支持**：保留文件路径、已存查询、网页链接等标识，在运行时按需加载；Claude Code 可定向查询、存结果及 head/tail 查大数据。

**元数据辅助导航**：目录、名称和时间可提示用途，同名 test_utils.py 在 tests 与 src/core_logic 中语义不同。
- 「Beyond storage efficiency, the metadata of these references provides a mechanism to efficiently refine behavior, whether explicitly provided or intuitive.」〔§Context retrieval and agentic search〕
  **可用于支持**：目录、名称和时间可提示用途，同名 test_utils.py 在 tests 与 src/core_logic 中语义不同。

**渐进披露**：自主探索产生下一步决策的线索，文件大小、名称与时间可帮助逐层理解，窗口只保留必要子集并用笔记持久化。
- 「Letting agents navigate and retrieve data autonomously also enables progressive disclosure—in other words, allows agents to incrementally discover relevant context through exploration.」〔§Context retrieval and agentic search〕
  **可用于支持**：自主探索产生下一步决策的线索，文件大小、名称与时间可帮助逐层理解，窗口只保留必要子集并用笔记持久化。

**速度与探索成本**：运行时探索慢于取预计算数据；错误工具、死路和遗漏关键信息会浪费上下文，因此需要合适工具和启发式。
- 「Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data.」〔§Context retrieval and agentic search〕
  **可用于支持**：运行时探索慢于取预计算数据；错误工具、死路和遗漏关键信息会浪费上下文，因此需要合适工具和启发式。

**Claude Code混合加载**：部分信息前置以提速；Claude Code 先放入 CLAUDE.md，再用 glob/grep 即时找文件，减少过期索引与复杂语法树问题。
- 「In certain settings, the most effective agents might employ a hybrid strategy, retrieving some data up front for speed, and pursuing further autonomous exploration at its discretion.」〔§Context retrieval and agentic search〕
  **可用于支持**：部分信息前置以提速；Claude Code 先放入 CLAUDE.md，再用 glob/grep 即时找文件，减少过期索引与复杂语法树问题。

**混合策略适用域**：作者认为内容变化较少的法律或金融工作可能适合混合；自主程度依任务决定，最简单有效方案优先。
- 「The hybrid strategy might be better suited for contexts with less dynamic content, such as legal or finance work.」〔§Context retrieval and agentic search〕
  **可用于支持**：作者认为内容变化较少的法律或金融工作可能适合混合；自主程度依任务决定，最简单有效方案优先。


### 长任务：压缩、持久笔记、子Agent及取舍

**长任务条件**：文章以数十分钟到数小时、累计 token 超出窗口的迁移或研究任务为背景。
- 「Long-horizon tasks require agents to maintain coherence, context, and goal-directed behavior over sequences of actions where the token count exceeds the LLM’s context window.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：文章以数十分钟到数小时、累计 token 超出窗口的迁移或研究任务为背景。

**扩窗不消除污染**：更大窗口仍需面对污染和相关性，三类技术是压缩、结构化笔记与多Agent架构。
- 「Waiting for larger context windows might seem like an obvious tactic.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：更大窗口仍需面对污染和相关性，三类技术是压缩、结构化笔记与多Agent架构。

**上下文压缩**：接近窗口极限时总结，再用总结启动新窗口，目标是尽量保真地延续任务。
- 「Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：接近窗口极限时总结，再用总结启动新窗口，目标是尽量保真地延续任务。

**Claude Code压缩续接**：保留架构决策、未解决缺陷、实现细节，丢弃冗余输出；压缩结果加最近访问的5个文件续接，仅为文中实现。
- 「In Claude Code, for example, we implement this by passing the message history to the model to summarize and compress the most critical details.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：保留架构决策、未解决缺陷、实现细节，丢弃冗余输出；压缩结果加最近访问的5个文件续接，仅为文中实现。

**先召回后精度**：过度压缩会丢掉后续才显现重要性的细节；用复杂轨迹测试，先覆盖所有相关信息，再去除多余内容。
- 「The art of compaction lies in the selection of what to keep versus what to discard, as overly aggressive compaction can result in the loss of subtle but critical context whose importance only becomes apparent later.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：过度压缩会丢掉后续才显现重要性的细节；用复杂轨迹测试，先覆盖所有相关信息，再去除多余内容。

**清理旧工具输出**：文章将深处旧工具调用及结果的清理列为轻量压缩手段；不是授权无条件删除所有证据。
- 「An example of low-hanging superfluous content is clearing tool calls and results – once a tool has been called deep in the message history, why would the agent need to see the raw result again?」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：文章将深处旧工具调用及结果的清理列为轻量压缩手段；不是授权无条件删除所有证据。

**结构化笔记**：定期把笔记写到窗口外，再在后续时机读回。
- 「Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory outside of the context window.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：定期把笔记写到窗口外，再在后续时机读回。

**进度与依赖**：任务清单或 NOTES.md 可跨多次工具调用保留任务进展和依赖。
- 「This strategy provides persistent memory with minimal overhead.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：任务清单或 NOTES.md 可跨多次工具调用保留任务进展和依赖。

**Pokemon持久记忆**：游戏示例跟踪目标、区域地图、成就与策略；1234步、提升8级/目标10级属于示例，不是效能基准。
- 「[Claude playing Pokémon](https://www.twitch.tv/claudeplayspokemon) demonstrates how memory transforms agent capabilities in non-coding domains.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：游戏示例跟踪目标、区域地图、成就与策略；1234步、提升8级/目标10级属于示例，不是效能基准。

**重置后恢复**：重置后读取笔记继续多小时任务，说明窗口外存储对长期连贯性的用途。
- 「After context resets, the agent reads its own notes and continues multi-hour training sequences or dungeon explorations.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：重置后读取笔记继续多小时任务，说明窗口外存储对长期连贯性的用途。

**memory工具历史状态**：文章称随 Sonnet 4.5 发布文件式 memory 工具公开测试；仅登记2025年文章描述，不当作当前版本状态。
- 「As part of our [Sonnet 4.5 launch](https://www.anthropic.com/effective-context-engineering-for-ai-agents), we released [a memory tool](http://anthropic.com/news/context-management) in public beta on the Claude Developer Platform that makes it easier to store and consult information outside the context window through a file-based system.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：文章称随 Sonnet 4.5 发布文件式 memory 工具公开测试；仅登记2025年文章描述，不当作当前版本状态。

**子Agent隔离**：主Agent做高层协调，子Agent独立窗口探索，可能用数万token但返回约1000–2000token摘要；是作者例示。
- 「Sub-agent architectures provide another way around context limitations.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：主Agent做高层协调，子Agent独立窗口探索，可能用数万token但返回约1000–2000token摘要；是作者例示。

**研究效果边界**：详细搜索上下文留子Agent，主Agent综合；文章引用另一研究系统称有改善，但本文无具体提升幅度。
- 「This approach achieves a clear separation of concerns—the detailed search context remains isolated within sub-agents, while the lead agent focuses on synthesizing and analyzing the results.」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：详细搜索上下文留子Agent，主Agent综合；文章引用另一研究系统称有改善，但本文无具体提升幅度。

**三类续接适配**：频繁往返对话适用压缩；里程碑清晰的迭代适用笔记；并行探索有收益的复杂研究适用多Agent。
- 「Compaction maintains conversational flow for tasks requiring extensive back-and-forth;」〔§Context retrieval and agentic search / Context engineering for long-horizon tasks〕
  **可用于支持**：频繁往返对话适用压缩；里程碑清晰的迭代适用笔记；并行探索有收益的复杂研究适用多Agent。


### 结论：有限注意力下的信息策划与能力演进

**总原则**：每一步精选有限注意力中的信息；扩展工具、即时探索与压缩都服务于最小高信号集。
- 「Context engineering represents a fundamental shift in how we build with LLMs.」〔§Conclusion〕
  **可用于支持**：每一步精选有限注意力中的信息；扩展工具、即时探索与压缩都服务于最小高信号集。

**能力趋势不是现行保证**：更强模型可能需要更少规定性工程；上下文作为有限资源仍需管理。
- 「The techniques we've outlined will continue evolving as models improve.」〔§Conclusion〕
  **可用于支持**：更强模型可能需要更少规定性工程；上下文作为有限资源仍需管理。


### 署名与贡献者

**文章来源**：正文作者为 Anthropic Applied AI 团队的四位成员，并列出贡献与致谢人员。
- 「Written by Anthropic's Applied AI team: Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, and Jeremy Hadfield, with contributions from team members Rafi Ayub, Hannah Moran, Cal Rueb, and Connor Jennings.」〔§Acknowledgements〕
  **可用于支持**：正文作者为 Anthropic Applied AI 团队的四位成员，并列出贡献与致谢人员。

### 配图与采集边界

- 图1对照单轮提示词与多轮上下文策划：文档、工具、记忆、指令、领域知识、历史是候选池；筛选形成当前窗口，工具结果回流后继续筛选。此处是 **INFERRED（基于图示关系的视觉整理）**，图内英文标签已在 raw 附注逐项记录。
- 图2以虚构面包店客服对照三种提示尺度。过细例包含强制3次追问、5/7条件与5步流程；适中例给角色、工具/资料、四步响应框架及转人工条件；过泛例只讲品牌原则和必要时找人。数字是图内反例说明，不是推荐业务规则。中文释义为 **INFERRED（视觉整理）**，以原图为准。
- [图1原图](../../raw/assets/effective-context-engineering-2025-09-29/figure-1.png) · [图2原图](../../raw/assets/effective-context-engineering-2025-09-29/figure-2.png) · [HTML与图片来源清单](../../raw/assets/effective-context-engineering-2025-09-29/manifest.json)。图片位于原文原始位置，并保留原 alt 与 caption。

## 素材的可用边界

- 原文是官方工程经验文章。context rot、训练分布、n²注意力关系是作者解释；本次未复验其外链研究，不将其扩大为所有架构的严格退化定理或成本公式。
- “数十分钟到数小时”是任务背景，“最近5个文件”是当时 Claude Code 实现示例；子Agent消耗数万token、返回约1000–2000token是举例，没有可直接迁移的性能保证。
- Pokémon 的1234步、提升8级/目标10级属于文章示例；多Agent研究系统改善没有在本文提供效应量或评测集。
- memory工具的 public beta 与 Sonnet 4.5 发布关联只代表2025年文章陈述；未查询当前产品状态。
- 原文说混合方式“可能”适合变化较少的法律/金融内容，不表示这些领域一律不变化，也不等于推荐纯预检索。预推理是某次模型调用之前，不必理解成整段会话仅执行一次。
- 图2是示例提示词，不是作者公司客服系统或本项目已实现流程。未发现明显个人隐私；署名为公开作者和贡献者。
- 原文未给压缩触发比例、统一窗口大小、完整检索器实现、记忆冲突规则或任务效果验收阈值，不能据此补造。

## 关键概念与入库去向

- [[Agent上下文预算与信息筛选]]
- [[Agent上下文渐进披露]]
- [[长任务上下文压缩与持久笔记]]
- [[提示词工程与上下文工程的职责边界]]
- [[预推理检索与运行时自主检索的分工]]
- [[代码助手的混合检索与压缩续接方案]]
- [[长任务上下文续接验证方法]]（draft，含实施推导）
