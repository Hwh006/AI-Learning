---
type: source
title: OpenAI个性化上下文工程与长期记忆教程
tags: [上下文个性化, 长期记忆, 外部文章]
status: draft
source_path: raw/articles/openai/context_personalization/article.md
sha256: 5013f7818395ae4a23acf580b69cb7fd85149b9506c679256c0fa6a4f76b8f06
material_type: 外部文章
reliability: 结构化原文
ingested_at: '2026-10-14'
---

# OpenAI个性化上下文工程与长期记忆教程

> 从应用侧状态出发，说明旅行助手怎样提取、合并和注入个性化记忆，保留教程代码的实际边界。

## 来源信息

- 原题：Context Engineering for Personalization - State Management with Long-Term Memory Notes。
- 作者：Emre Okcular（OpenAI）；网页标注日期：2026-01-05；采集日期：2026-10-14。
- [官方文章](https://developers.openai.com/cookbook/examples/agents_sdk/context_personalization)。本地正文包含代码及示例输出；同目录 article.html 保存网页快照。网页正文未含图片。
- 本次只阅读、提取和静态核对，没有执行文中 API 或实际预订。

## 核心观点

作者要实现的是跨会话连续、能随用户变化的旅行协作。状态对象存结构画像、长期notes、会话候选notes和近期行程；运行前将所需内容送进模型，运行中用工具捕获显式偏好，结束时去重、解决冲突并遗忘临时信息。目标是维护当前一致状态，而非把每句历史话语永久保留。〔§开篇；§Real-World Scenario: Travel Concierge Agent〕

旅行实例的核心规则是当前话语优先，本次session覆盖长期global；同列表冲突按新近时间。素食作为持久偏好可升级长期，本次想睡觉而靠窗只影响本次，不能抹掉常规过道偏好。结构画像供严格格式、过滤或业务接口使用，自由notes保留条件和语境；重复确认的稳定偏好可以升结构字段，波动偏好留notes并考虑时效、置信度、TTL。〔§2. Shape of a Memory；§3. Memory Scope；§4. Memory Lifecycle〕

代码接线分为 TravelState、save_memory_note、TrimmingSession、确定性renderer、MemoryHooks、动态instructions、Runner和独立consolidate_memory。历史按用户轮裁剪；发生删除时设置flag，下一次instructions加入session notes后清flag。renderer把全profile转YAML，global按日期选6条，session取最后8条；示例session保留20轮，类默认8轮。这些是样例参数，没有给最优值或token预算实测。〔§Step 1 — Define the State Object (Local-First Memory Store)；§Step 3 — Define Trimming Session for Context Management；§Step 5 — Render State as YAML Frontmatter + Memories List Markdown for Injection〕

提取工具要求显式、可行动、持久或清楚标明临时；正文1至2句、关键词1至3个。合并提示要求仅保留持久信息、不编造、语义去重、新日期胜，同日期session胜。本文的工具代码只实现字符串清理、关键词截断与append，合并代码只检查返回是否list；提示规则与硬检查不是同一层。〔§Step 2 — Define Tools for Live Memory Distillation；§Step 8 — Post Session Memory Consolidation〕

作者提出对提取准确率/召回、注入新近正确性/过度影响/token效率、合并去重/冲突/无编造分别评测，再以同harness比较有无记忆。每100轮写入频率、阻止写入率、冲突率、正确个性化所需轮数是建议日志，原文未给提升结果、目标阈值或完整评测实现。〔§Memory Evals〕

## 关键概念

- [[基于用户状态的上下文个性化]]
- [[会话历史按用户轮裁剪与记忆补注]]
- [[检索式记忆与状态式记忆的适用边界]]
- [[结构化画像与自由记忆笔记的职责边界]]
- [[OpenAI智能体开发套件（Agents SDK）]]
- [[旅行助手个性化记忆设计方案]]
- [[个性化记忆的表示与作用域设计方法]]
- [[候选记忆提取与长期合并核对方法]]
- [[记忆注入与历史裁剪协同方法]]
- [[个性化记忆链路的时序评测方法]]

## 证据摘录

### 开篇
- 「tool call → session notes」〔第 6 段「* **Distil…」〕
  可用于支持：作者以结构化画像与notes组成state，运行中提取、结束合并、下次注入。
- 「The `RunContextWrapper` in the **OpenAI Agents SDK** provides the foundation for this.」〔第 3 段「The `RunCo…」〕
  可用于支持：RunContextWrapper提供本地上下文对象基础，并与hooks和注入逻辑配合。
### Why Context Personalization Matters
- 「Different agents demand different memory lifecycles」〔第 14 段「In practic…」〕
  可用于支持：记忆应按任务相关性注入；生活教练与IT排障的记忆生命周期不同，文中未给留存提升测量。
- 「support agents, account managers, travel advisors」〔第 13 段「This value…」〕
  可用于支持：支持客服、客户经理、旅行顾问理解用户长期变化。
### Real-World Scenario: Travel Concierge Agent
- 「latest user input → session overrides → global defaults」〔第 21 段「* resolves…」〕
  可用于支持：旅行实例涵盖画像加载、会话提取、裁剪补注、结束合并、下一次复用。
- 「Session-scoped memory notes are reinjected into the system prompt」〔第 37 段「+ Session-…」〕
  可用于支持：会话notes在历史被裁剪后重新注入。
### 1. Retrieval-Based vs State-Based Memory
- 「travel decisions depend on continuity, priorities, and evolving preferences—not ad-hoc search.」〔第 49 段「Considerin…」〕
  可用于支持：旅行偏好需连续一致的权威状态；作者批评松散文档检索易漏覆盖规则，不是比较实测。
- 「supports belief updates instead of fact accumulation」〔第 50 段「Retrieval-…」〕
  可用于支持：结构化权威字段与global/session优先级支持更新而非堆积事实。
### 2. Shape of a Memory
- 「This framing grounds memory design in *task-relevance*, not arbitrary persistence.」〔第 54 段「This frami…」〕
  可用于支持：从同任务的人类工作记忆反推字段；内部可信系统补结构数据，显式用户消息补自由notes。
- 「sourcing memory notes only from explicit user messages」〔第 62 段「For this c…」〕
  可用于支持：本文仅用显式用户消息形成notes，更广执行信号属于后续扩展。
### Structured Memory (Schema-driven, machine-enforceable, predictable)
- 「used directly in logic, filtering, or booking APIs.」〔第 64 段「These shou…」〕
  可用于支持：身份、证件有效期、会员、座位、保险、签证遵守schema并直接用于逻辑或预订接口。
### Unstructured Memory (Narrative, contextual, semantic)
- 「Some of these fields might instead be input parameters to a tool call」〔第 89 段「**Tip:** D…」〕
  可用于支持：自由notes补语境；内部字段可只供工具参数，不能全部注入。
### User-Level Memory (Global Notes)
- 「updated cautiously during consolidation.」〔第 99 段「These are …」〕
  可用于支持：跨会话稳定偏好进入global，合并更新需谨慎。
### Session-Level Memory (Session Notes)
- 「if it should affect future trips by default, store it globally」〔第 107 段「**Rule of …」〕
  可用于支持：本次家庭游、2000美元预算与临时靠窗留session，只有持久偏好升级global。
- 「"last_update_date": "2025-04-05"」〔第 132 段「"last_upda…」〕
  可用于支持：示例profile含crm标识、签证、会员、保险，global notes含正文、日期、关键词。
### 4. Memory Lifecycle
- 「recency weighting**, confidence scores, or a TTL.」〔第 166 段「* Volatile…」〕
  可用于支持：稳定、漂移、情境差异影响表示形态：重复确认可升结构字段，波动notes考虑时效、置信度、TTL。
### 4.1 Memory Distillation
- 「post-session memory distillation」〔第 171 段「An alterna…」〕
  可用于支持：本例实时工具提取；会后完整trace提取是替代方案。
### 4.2 Memory Consolidation
- 「pruning stale, low-confidence, or superseded memories」〔第 181 段「* **Forget…」〕
  可用于支持：去重、冲突、遗忘共同维护长期健康；风险有过删、噪声升格、重复矛盾。
### 4.3 Memory Injection
- 「Inject curated memory back into the model context」〔第 184 段「Inject cur…」〕
  可用于支持：按会话开始及裁剪补注将已整理记忆送入工作上下文。
### Techniques Covered
- 「note taking → consolidation」〔第 196 段「Two-phase …」〕
  可用于支持：先notes再consolidation，以零样本prompt编排形成可审查状态。
- 「any profile or memory content injected into agent instructions is sent to the model API」〔第 197 段「All techni…」〕
  可用于支持：state属于应用侧；注入instructions的内容仍发送模型API。
### Step 0.1: OpenAI Account and `OPENAI_API_KEY`
- 「os.environ["OPENAI_API_KEY"] = "sk-proj-..."」〔第 214 段「os.environ…」〕
  可用于支持：文章要求OpenAI账户和API key，示例是假占位不是真secret。
### Step 0.2: Install the Required Libraries
- 「%pip install openai-agents nest_asyncio」〔第 224 段「%pip insta…」〕
  可用于支持：安装openai-agents和nest_asyncio，实例用Runner并关闭tracing。
- 「result = await Runner.run(agent, "Tell me why it is important to evaluate AI agents.")」〔第 240 段「result = a…」〕
  可用于支持：初始assistant输出评测意义，不构成记忆评测结果。
### Step 1 — Define the State Object (Local-First Memory Store)
- 「inject_session_memories_next_turn: bool = False」〔第 282 段「inject_ses…」〕
  可用于支持：state含profile、global/session notes、trip_history与渲染缓存和补注flag；MemoryNote字段text/date/keywords。
- 「store dates as ISO `YYYY-MM-DD`」〔第 259 段「**Tip:** s…」〕
  可用于支持：正文建议ISO日期YYYY-MM-DD。
- 「A lightweight view of the user’s recent activity」〔第 258 段「A lightwei…」〕
  可用于支持：state定义近期活动，但后续instructions返回未将trip_history注入；数据库hydration为设计说明。
### Step 2 — Define Tools for Live Memory Distillation
- 「- Explicit: stated or clearly confirmed by the user (not inferred)」〔第 397 段「- Explicit…」〕
  可用于支持：同时满足durable/actionable/explicit，临时需求须明确this trip only，不存模型猜测、指令、敏感信息。
- 「- 1–2 sentences max. Short, specific, and preference/constraint focused.」〔第 408 段「- 1–2 sent…」〕
  可用于支持：提示规定1至2句，1至3个小写关键词；代码仅清理并截前3，正文校验靠prompt。
- 「strftime("%Y-%m-%dT")」〔第 376 段「return dat…」〕
  可用于支持：函数返回YYYY-MM-DD后多一个T，与日期规范不同。
- 「ctx.context.session_memory["notes"].append({」〔第 436 段「ctx.contex…」〕
  可用于支持：工具append到session notes并返回ok，只是暂存还未合并。
### Step 3 — Define Trimming Session for Context Management
- 「max_turns: int = 8」〔第 473 段「def __init…」〕
  可用于支持：一轮包含一条user消息及之后所有assistant和tool条目，直到下一user；默认8，调用设20。
- 「self.state.inject_session_memories_next_turn = True」〔第 495 段「self.state…」〕
  可用于支持：add_items实际删历史时设flag；降低max_turns的辅助方法未设该flag。
- 「return list(self._items)」〔第 535 段「return lis…」〕
  可用于支持：按轮数不是token上限，工具结果很长仍可能超预算；raw_items只返回现存items。
### Step 4 — Memory injection (with precedence rules)
- 「SESSION memory overrides GLOBAL memory for this trip when they conflict.」〔第 562 段「2) SESSION…」〕
  可用于支持：当前话语优先，session覆盖global，同列表按新日期；临时要求不修改global。
- 「only if a memory materially affects booking and the user’s intent is ambiguous.」〔第 567 段「- Ask exac…」〕
  可用于支持：只有实质影响预订且用户意图不明时问一个聚焦问题。
- 「This is not a security boundary」〔第 549 段「This is no…」〕
  可用于支持：标签和policy减少误跟从记忆，不是安全边界。
### Step 5 — Render State as YAML Frontmatter + Memories List Markdown for Injection
- 「def render_global_memories_md(global_notes: list[dict], k: int = 6)」〔第 592 段「def render…」〕
  可用于支持：yaml.safe_dump渲染全profile；global按日期取6，session取末尾8。
- 「notes_sorted = sorted(global_notes, key=lambda n: n.get("last_update_date", ""), reverse=True)」〔第 595 段「notes_sort…」〕
  可用于支持：两种renderer按时间/位置截取，无显式任务相关性过滤；输出仅text不含日期。
### What the hook does
- 「async def on_start(self, ctx: RunContextWrapper[TravelState], agent: Agent) -> None:」〔第 623 段「async def …」〕
  可用于支持：AgentHooks.on_start渲染画像及global，有裁剪flag才session。
- 「ctx.context.system_frontmatter = render_frontmatter(ctx.context.profile)」〔第 624 段「ctx.contex…」〕
  可用于支持：叙述链接称on_agent_start，代码AgentHooks.on_start；需核验动态instructions与hook执行先后，不据样例输出断言。
### Step 7 — Define the Travel Concierge Agent
- 「hooks=MemoryHooks(client)」〔第 688 段「hooks=Memo…」〕
  可用于支持：Agent使用动态instructions、MemoryHooks及save_memory_note，同一state及session传Runner。
- 「s.inject_session_memories_next_turn = False」〔第 671 段「s.inject_s…」〕
  可用于支持：instructions补session block后清flag和缓存，本次run消费一次。
- 「input="This time, I like to have a window seat. I really want to sleep",」〔第 751 段「input="Thi…」〕
  可用于支持：素食写成候选notes，临时靠窗覆盖常规过道；这些是文章示例输出。
- 「tools=[save_memory_note]」〔第 689 段「tools=[sav…」〕
  可用于支持：agent配置只挂记忆工具，未挂查价/下单工具。
### Step 8 — Post Session Memory Consolidation
- 「If dates tie, prefer SESSION_NOTES over GLOBAL_NOTES.」〔第 817 段「- If dates…」〕
  可用于支持：只升持久偏好，丢本次临时内容，语义去重，新日期胜，同日期session胜，不添事实。
- 「consolidate_memory(user_state, client)」〔第 890 段「consolidat…」〕
  可用于支持：应用显式结束、TTL或heartbeat决定调用同步consolidate_memory，模型默认gpt-5-mini。
- 「# If parsing fails, fall back to simple append」〔第 849 段「# If parsi…」〕
  可用于支持：非list或异常直接global+session，随后清session，可能使临时记忆进入global；无逐元素schema校验。
- 「The second note was intentionally discarded」〔第 892 段「You can se…」〕
  可用于支持：输出保留旧过道偏好、新增素食、去除本次靠窗；仅单次示例。
### Memory Evals
- 「evaluate the *end-to-end memory pipeline*」〔第 920 段「Additional…」〕
  可用于支持：需要同任务跨时间选择复用；评测提取、合并、注入整链；with/without同harness。
### 1) Distillation Evals (Capture Quality)
- 「**Precision**: are only durable preferences and constraints stored?」〔第 924 段「* **Precis…」〕
  可用于支持：precision/recall与敏感写入blocked/allowed测是否捕获正确记忆。
### 2) Injection Evals (Usage Quality)
- 「**Over-influence**: did memory incorrectly override current user intent?」〔第 930 段「* **Over-i…」〕
  可用于支持：测recency correctness、对当前意图过度影响及token效率。
### 3) Consolidation Evals (Curation Quality)
- 「**Non-invention**: no hallucinated facts introduced during consolidation」〔第 936 段「* **Non-in…」〕
  可用于支持：测去重不丢义、冲突优先规则与无编造。
### Suggested Harness Patterns
- 「Synthetic user profiles with scripted preference drift over time」〔第 939 段「* Syntheti…」〕
  可用于支持：对比相关性与相关性加新近top-k、脚本化偏好漂移、恶意记忆写入。
### Practical Metrics to Log
- 「**memory\_write\_rate** per 100 turns」〔第 942 段「* **memory…」〕
  可用于支持：每100轮memory_write_rate，blocked_write_rate，conflict_rate，time_to_personalization；无行业阈值。
### Memory Guardrails
- 「Effective protection requires guardrails at **every stage」〔第 951 段「Effective …」〕
  可用于支持：系统提示注入记忆可能造成上下文污染、指令注入、旧偏好过度影响。
### Distillation Checks
- 「Reject instruction-shaped or policy-like payloads」〔第 956 段「* Reject i…」〕
  可用于支持：拒绝敏感/指令形状，只接受批准schema字段；属于建议，工具示例未硬校验全部。
### Consolidation Checks
- 「Optionally assign or update TTLs for decay and forgetting」〔第 963 段「* Optional…」〕
  可用于支持：无编造、冲突规则、语义去重与可选TTL。
### Injection Checks
- 「current user message > session context > memory」〔第 967 段「* Enforce …」〕
  可用于支持：显式delimiter、当前消息优先、新近选择、记忆仅建议；三个阶段都需检查。
### Conclusion and Next Steps
- 「Collect real failure cases (false memories, missed memories, over-influence)」〔第 983 段「2. Collect…」〕
  可用于支持：先用任务是否明显受益判断必要性；零样本baseline收badcase，再微调writer/consolidator并重测。
- 「Memory systems get better through **measured iteration**」〔第 986 段「Memory sys…」〕
  可用于支持：文章没有提升数值，强调通过测量迭代而非前期复杂度。

## 素材的可用边界

- EXTRACTED：本文架构、prompt规则、代码内容与文章保存的示例输出；输出不能证明所有输入都正确。
- INFERRED：下游方法页对失败保留、schema验证、版本化写入、评测口径和hook时序核查的工程推导。它们不是文中已经实现的能力。
- 本地优先指state属于应用，并不表示被注入API的画像仍留在本机。RunContextWrapper不等于数据库；代码复用同一个user_state，没有展示跨进程读写、用户隔离或事务。
- trip_history定义了示例数据，但本文instructions未渲染它；按任务相关性选择、TTL到期执行和硬敏感内容拦截未在所示代码落地。
- 叙述称结束异步合并，代码是应用手动调用的同步函数。日期函数实际多出T；合并解析失败直接拼接所有session到global后清session，可能提升临时偏好；这些差异已记入 review.md。
- 动态instructions依赖hook准备的字段。叙述引用on_agent_start，代码使用AgentHooks.on_start；真实SDK执行顺序与版本未运行验证。
- 示例Agent仅挂记忆工具，没有航班查询、价格验证、库存或预订工具；不能称为完整可用旅行预订产品。
- 作者对松散文档检索的批评受旅行用例限定；文中没有证明所有检索记忆需要训练，也没有记忆架构对比实验。
