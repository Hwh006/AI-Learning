---
type: source
title: 2026-11-07-Anthropic智能体记忆组件与Dreaming研究
source_path: raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/article.md
sha256: a41b823e2e98c06ae5c34845fcb8feddee6c8f4e80bf85c2b92d49dac5f7e78f
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-07
status: ingested
tags: [Agent记忆, Dreaming, 记忆显著性, Wiki, 上下文注入, 记忆评测, 官方文章]
---

# 2026-11-07-Anthropic智能体记忆组件与Dreaming研究

原题《The components of agent memory》，Lance Martin，栏目卡片发布日期2026-11-06，原文 https://www.anthropic.com/research/components-of-agent-memory 。采集2026-11-07，完整正文、HTML、15张原图及哈希清单同目录保存。本文的模型名和产品阈值均是该文章当时的表述，不据此认定当前产品版本或Codex规则。

## 核心观点

作者将经验保留到未来会话、保存为可读上下文的知识称为Agent memory；不含更新权重、单次对话in-context learning和用于继续当前工作的compaction。四层分别是可检索原始记录、显著观察笔记、Wiki等组织表示、会话预注入上下文。Dreaming是离线回看记录后纠错、重组、编译或调整注入层的计算过程，各层可读写互动，不是所有信息必须层层升级。

在线笔记是在预测未来需要什么。CL-Bench1.0数据库任务每题开新会话，仅记忆目录持续，答后获得正确解；作者观察到未测试猜测、已核未核分标、评分确认纠错、规则加验证理由和陷阱等不同成熟度。闭环为失败→假说→测试→经验证规则。图3任务分数是mean reward，图右为截至当前题的运行均值，不能改称通用准确率：

| 模型（原文名称） | 无状态基线 | 有记忆 |
|---|---:|---:|
| Opus5.5 | 0.655 | 0.838 |
| Sonnet5.5 | 0.644 | 0.833 |
| Opus5 | 0.564 | 0.828 |
| Opus4.7 | 0.383 | 0.700 |
| Sonnet5 | 0.306 | 0.610 |
| Sonnet4.6 | 0.330 | 0.364 |

Pokémon Red约10,000步骤时各取一轮：Sonnet3.7有413文件/225文件夹/977,930字符，获1徽章；Fable5有9文件/2文件夹另加global.md，图共10文件/43,406字符，获4徽章。Sonnet3.7在连续17步中新建6、删除9、无游戏动作。屏幕可重读的钱和位置持续变化，反复抄存既冗余又过时；Fable保存目标、道馆计划、路线与游戏策略。7次球失败后写“3+失败换等待时机”是该模型由单次观察形成的启发式，不证明捕获机制或普遍阈值。Opus5.5类似小笔记策略并通关，不等于文件少单独导致通关。

提示不是越细越好，也不是一概不要规则。“仅记录失败”使记忆增益变动为Opus5−0.234（3runs）、Opus4.7−0.150（3runs）、Sonnet4.6−0.020（1run）；是reward差值，不是下降百分比。Sonnet4.6基线/记忆/记忆加读文件并测试假说提示为0.330/0.364/0.641，均3runs；图左误差条跨运行标准差、右为标准误。参考线Opus4.7记忆0.700（3runs）、Opus5记忆0.828（16runs）。Sonnet5主动答前读记忆9/10，4.6不到一半。作者建议强模型可只给用途和自主判断空间，不能把这转成取消用户保存确认。

Dreaming可拿原始轨迹校验错笔记。Mt.Moon案例：PokéCenter在入口西侧，错记东侧后宣布洞穴已完成；单向落差未在工具显示，模型又用“向西走过头”解释失败。离线核对轨迹改位置后重新入洞到Cerulean；未纠正组掉回旧路3次并退Pewter，无记忆组也未抵达。图8显示纠正组在累计动作1935到达，曲线横轴至3000；这是案例对照，不是成功率统计或所有环境都可由对话确定真实状态。

Dreaming还可增量编译互链Wiki、合并重复和核主张。Stainless内文约350,000文件/420M tokens，25题，Opus5连续2→128会话、共享日志协调。Wiki单独满足评分criteria13%→48%；Wiki+搜索54%→61%，搜索单独53%，联合每题在线约省20,000 tokens。图10横轴是每会话1M token预算累加2M→128M，不是实测消耗；示例图从103页766链到222页12,893链。收益需连同离线构建/刷新成本核算。

任务依赖关系比“有Wiki”更关键。并购24题超过一半跨多个文档，需综合或算数的项目wiki87%对搜索73%，不是全部24题总体分数。图11模型分配依赖类，作者提醒看整体形状、不把每条线当权威；右LAB57标准很多可单文档检索，deal overview memo单独满足31/57，图文档数37是入边数而非唯一标准数。该任务Wiki无明显增益。另LAB10文档115KB编成68页255链203KB（1.77倍）且有孤页，抽象未产生当然不应以页数庆功。

注入让模型不必先知道要搜索什么，但每轮占token、错误每轮传播，载入不保证遵从。用小索引留链接、细节下移。原文称Claude Code auto memory只加载MEMORY.md首200行或25KB；这是产品特定说明，不作为通用容量或本项目配置。

目标导向构建在LAB收购合同简报中具体体现：初版多Agent并写provisions.md条款表，覆盖彼此、摘要丢关键事实，41/57（72%）。反思失败→改生成指令→重建，每合同单独页、单Agent写、条款逐字引用，图14为57/57，正文说100%criteria可满足。写者隔离与引用方式同时改变，不能把提升全部归某个因素，更不是生产法律结论100%正确。

第二次Dreaming跨会话找缺口：6页中9条指向不存在escrow-agreement的链接，改指已有buyer-form-escrow-agreement；新增index、instructions email、escalations三页，图15为38条目225链→41条目278链。先辨别别名缺链再补真正缺页，不为每个坏名机械建页。

在线写入可立即复用但打断主任务，后台整理可减前台注意消耗但产物不一定立即可用；何时写、怎样可靠更新仍是开放问题。作者提出聚焦易变信息或按访问频次调节Dreaming节奏，没有给每日/每周频率、事务、权限、完整成本或保证不幻觉的实现。

## 关键概念

- [[智能体分层记忆与上下文装配]]：经验性跨会话记忆的四层轴及Dreaming如何与旧分类区分？
- [[Wiki预编译与RAG按需取证的选择]]：什么任务值得预构Wiki，离线预算和在线收益怎样一起核？
- [[系统提示常驻与按需记忆检索的取舍]]：哪类笔记应常驻，载入是否等于遵从？
- [[记忆显著性与反馈闭环的校准方法]]：保存什么、如何区分猜测和已验证规则，提示强度如何校准？
- [[Dreaming记忆回查纠错与分层整理方法]]：在线错误笔记如何离线对原始轨迹纠正并调整常驻层？
- [[目标导向Wiki的事实保真与写者隔离方法]]：如何把目标事实反映到生成指令、单页写者和覆盖检查？
- [[Wiki健康检查的定位修订与复核方法]]：第二轮应怎样修复别名断链且不把链接数当质量？
- [[合同条款Wiki与法律简报设计方案]]：LAB收购模拟的单合同页、单写者、逐字引用和简报评分如何运转？

## 证据摘录

### 离线Dreaming从记录整理到跨会话分层记忆，不是权重学习。

- 「Claude can use dreaming to organize memory. This can correct mistakes, create notes, build new memory representations, or shape what’s preemptively loaded into future sessions.」〔第 10 段「Claude can…」〕
  可用于支持：Dreaming回看记录纠错并构建表示。

### 定义经验性跨会话记忆；区别权重、单次上下文与压缩。

- 「By “agent memory,” we mean knowledge that Claude gains from experience—including interactions with users and tasks it’s been assigned—and that it retains between sessions, saved as context it can read later.」〔第 12 段「By “agent …」〕
  可用于支持：经验保存为后续可读上下文，不是训练或当前对话压缩。

### 记忆预测未来需求；CL-Bench分模型比较错误、猜测、确认到完整验证闭环，图3保留六模型数值。

- 「Memory can support a learning loop here. If Claude gets a question wrong, it can record the failure, come up with theories about what went wrong, test those theories, and turn what it finds into a rule about how to answer in the future.」〔第 20 段「Memory can…」〕
  可用于支持：记录失败、提出解释、测试、保留规则及依据和陷阱。

- 「We ran the CL-Bench 1.0 task using [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview). Claude started each question in a fresh session, with one exception: it could retrieve files from a [memory directory](https://platform.claude.com/docs/en/managed-agents/memory) that persisted from one session to the next.」〔第 21 段「We ran the…」〕
  可用于支持：每题新会话仅共享记忆目录；图3奖励值不是通用准确率。

### Pokémon两次单运行对照：实时可见状态不宜反复持久化；保留目标、计划与经验证规则，不能用文件量代效果。

- 「Fable 5’s approach used memory for things the game didn’t explicitly tell it. Some of the kinds of information Sonnet 3.7 wrote to memory—such as how much money the player has or where the player is on the map—can be read off the screen every turn, so storing it is redundant.」〔第 35 段「Fable 5’s …」〕
  可用于支持：可从屏幕重读的动态钱和地点冗余；策略计划规则需要保存。

- 「Over the next 17 steps, it created six files, deleted nine others, and took no actions in the game itself.」〔第 34 段「Sonnet 3.7…」〕
  可用于支持：Sonnet3.7在17步中仅创建和删除文件，无游戏动作。

### 提示强度应按模型行为校准；仅记失败削弱部分模型增益；Sonnet4.6读记忆和测试提示后0.364到0.641。

- 「In this case, prompting Claude to read its memory files before answering—and then to explicitly test its theories—nearly doubled its benchmark score (Figure 5, left).」〔第 44 段「In this ca…」〕
  可用于支持：强模型通用用途可能足够，旧模型补明确读记忆与验证行为；不覆盖用户写入授权。

- 「For stronger models, giving them freedom to judge salience was more effective than setting fixed rules in advance, and those rules could end up weakening performance.」〔第 40 段「We also te…」〕
  可用于支持：过窄规则会削弱强模型自主显著性判断。

### 离线回查原始轨迹纠正Mt.Moon东西侧错误，纠正与无纠正/无记忆对照含1935动作、三次回落等单例边界。

- 「We ran dreaming on the memory folder that contained the wrong location for the PokéCenter: Claude checked the note against the session transcript, caught its error, and rewrote it.」〔第 55 段「We then te…」〕
  可用于支持：用原始轨迹核验而非用旧摘要解释矛盾。

- 「In the run with the uncorrected note, Claude dropped back onto that earlier route three times.」〔第 56 段「In the run…」〕
  可用于支持：未更正笔记落回旧路三次；纠正后重返洞穴到下一城。

### Dreaming构建互链Wiki；Stainless350k文件420Mtoken25题、128轮，保留预算而非实耗；跨文档收益与单文档/1.77倍膨胀反例。

- 「Over 128 sessions, we prompted Opus 5 agents to explore the files, write or correct linked wiki pages, merge duplicates, and check claims against the sources.」〔第 63 段「Representa…」〕
  可用于支持：Opus5跨128会话探索、写改、合并重复并回源核主张。

- 「When it used both search and the wiki, Claude’s aggregate score rose from 54% to 61% as that wiki grew, compared with 53% when it had access to the search tool alone.」〔第 65 段「Claude bui…」〕
  可用于支持：联合优于两者单独的本实验；不能抛弃搜索或忽略离线预算。

- 「On those items (red and orange lines), Claude scored 87% when it consulted the wiki, compared with 73% when it used search alone.」〔第 69 段「We instruc…」〕
  可用于支持：合并材料24题中跨文档/判断项87%对73%；单文档LAB无明确增益。

- 「On another LAB task, the wiki grew larger than the documents themselves (Figure 12).」〔第 72 段「In other c…」〕
  可用于支持：另一任务Wiki大过原文，无法抽象。

### 上层注入免检索但错误和token传播到所有会话；小索引下钻；ClaudeCode200行或25KB只属来源描述。

- 「Loading a note also doesn’t guarantee that Claude acts on it: our documentation on [Claude Code](https://code.claude.com/docs/en/memory) warns that longer instruction files reduce adherence.」〔第 77 段「Promoting …」〕
  可用于支持：载入不保证遵从，细节下移留链接。

- 「It loads only the first 200 lines or 25 KB of `MEMORY.md`.」〔第 78 段「[Claude Co…」〕
  可用于支持：来源产品只加载MEMORY头部200行或25KB，不能泛化Codex。

### LAB收购合同简报：共享表并发覆盖/差摘要→单Agent每合同页逐字条款，41/57到57/57为标准可满足，不为生产100%正确。

- 「Each contract got its own page in the wiki, written by a single agent, which quoted the terms word for word rather than summarizing them into a shared table.」〔第 89 段「Each contr…」〕
  可用于支持：以任务必需条款调整记忆生成指令和写者分工。

- 「When we graded the brief generated from this improved wiki, 100% of the criteria could be met, up from 72%.」〔第 89 段「Each contr…」〕
  可用于支持：反思失败修改指令重建Wiki；41/57和100%同时变两个因素，不能单归因。

### 第二次跨会话Dreaming修复9条缺页引用并补3页；图15明确38/225到41/278，六页指向错误别名。

- 「On one task (Figure 15), dreaming found nine links to a missing page in the wiki and repointed them to an existing page for the same document.」〔第 92 段「When build…」〕
  可用于支持：查已存在同文档页，重指链接并补真正缺页。

### 在线写入打断任务、后台产物延迟，更新需算力且应聚焦变动/使用频率，保留搜索基础和刷新开放问题。

- 「But logging notes in the moment inevitably draws Claude’s attention away from its main task. In contrast, dreaming can push memory creation to the background, but any outputs from dreaming may not be immediately accessible to Claude.」〔第 96 段「There are …」〕
  可用于支持：在线立即可用但占注意；后台不保证立即可用。

- 「It may be important instead to focus dreaming on information that’s likely to change or to carefully tune the cadence of dreaming (e.g., based on how often memories are accessed).」〔第 97 段「Another qu…」〕
  可用于支持：不持续检查全库，调易变信息和访问频次节奏；原文未给固定频率。

### LanceMartin作者、编辑/讨论与配图致谢，非独立工具功能证据。

- 「Figures by Monika Tuchowska.」〔第 103 段「Written by…」〕
  可用于支持：LanceMartin撰文，图由MonikaTuchowska制作。

### 补充上下文与数字口径

- 「Fable 5 organized its memory accordingly. Its `global.md` file acted as a dashboard, holding the current goal, a prewritten plan for tackling gyms (the challenges where badges are won), and the model’s own rules for using memory. A `locations` folder held plans for navigating particular routes, and a `gameplay` folder held strategies based on what it had learned about how the game works. For example, after seven Poké Balls in a row failed to catch a Magikarp (one of the easiest Pokémon to catch), Claude wrote, “If 3+ balls fail in a row, VARY the timing (insert extra ‘wait’ presses between menu steps) - the catch landed right after doing this.”」〔第 36 段「Fable 5 or…」〕
  可用于支持：global、locations、gameplay组织及7次失败后的未充分验证规则。

- 「We also tested giving the models specific rules about what they should write to memory, with one rule per test. We compared how much each model gained from memory with each rule against how much it gained without it. When we set a rule to “record only failures,” both Opus 5 and Opus 4.7 lost much of the performance boost that memory gave them (Figure 5, right). For stronger models, giving them freedom to judge salience was more effective than setting fixed rules in advance, and those rules could end up weakening performance.」〔第 40 段「We also te…」〕
  可用于支持：按模型测试规则，保留仅记失败的消融设置。

- 「Since Claude writes to memory based on what it judges to be salient in-session, a note that’s wrong from the start or that drifts as the environment changes can be read, and trusted, by Claude in a later session.」〔第 47 段「Since Clau…」〕
  可用于支持：初始错误与环境漂移均可污染未来会话。

- 「Representations like wikis can help Claude traverse its ever-growing knowledge base. We explored the benefit of wikis as a memory representation using a corpus of internal documents—about 350,000 files, roughly 420M tokens—from Stainless, a software company we acquired in May. We created an evaluation set of 25 questions about this corpus and gave Claude a search tool to explore it. We also instructed Claude to build a wiki based on these files using dreaming. Over 128 sessions, we prompted Opus 5 agents to explore the files, write or correct linked wiki pages, merge duplicates, and check claims against the sources.」〔第 63 段「Representa…」〕
  可用于支持：Stainless文件/token规模与25题/128轮设置。

- 「Claude builds its wikis incrementally. After creating an initial wiki, it uses subsequent rounds of dreaming to add to, edit, or prune it. In the early rounds of dreaming, Claude’s knowledge is like that of a new employee, and its ability to answer questions based on the wiki alone is limited. The more it dreams, the richer its knowledge map grows, like that of a seasoned employee. In our tests, we found that the wiki helped Claude the most when we also gave it access to a search tool. When it used both search and the wiki, Claude’s aggregate score rose from 54% to 61% as that wiki grew, compared with 53% when it had access to the search tool alone. Claude’s best score was 48% when it used only the wiki to answer questions. Using search and the wiki also saved about 20,000 tokens per question.」〔第 65 段「Claude bui…」〕
  可用于支持：增量构建、Wiki单独/组合搜索各分数与在线节省。

- 「Promoting memories into a new session (a form of *context injection*) must be done carefully. Injected memories use up valuable tokens, and an incorrect note can be carried into every session. Loading a note also doesn’t guarantee that Claude acts on it: our documentation on [Claude Code](https://code.claude.com/docs/en/memory) warns that longer instruction files reduce adherence. So the top layer of the memory hierarchy has to stay relatively small, and much of dreaming’s work here is keeping it that way—by moving some details down the hierarchy and leaving links behind.」〔第 77 段「Promoting …」〕
  可用于支持：注入传播错误、占token、载入不等于遵从及小层下钻。

- 「The result was a wiki that was missing key facts. When we graded a brief generated from the wiki, Claude had included only 41 of the 57 facts (72%). When we looked at what had gone wrong, we found that the shared table summarized the contract terms poorly and was missing some of them altogether, because agents had overwritten one another’s work.」〔第 87 段「The result…」〕
  可用于支持：41/57、摘要失真和并行覆盖原因。

- 「The contract terms were the most important part of the wiki, but the instructions didn’t say that. To find better instructions, we ran a loop in which Claude reflected on its failures, proposed a change to the instructions, and rebuilt the wiki. This loop allowed Claude to discover how important it was to follow the contract terms, and it rewrote the instructions for building the wiki accordingly.」〔第 88 段「The contra…」〕
  可用于支持：反思失败改生成指令重建的循环。

- 「When building the wikis for the LAB benchmark (as an example, see Figure 14), sometimes Claude would link to pages that hadn’t yet been created. A second dreaming pass closed many of these gaps. On one task (Figure 15), dreaming found nine links to a missing page in the wiki and repointed them to an existing page for the same document. It also added three new pages, including an index, to improve the wiki.」〔第 92 段「When build…」〕
  可用于支持：二次Dreaming缺页重指和新增三页。

- 「Another question is how to keep memory reliably up to date. Claude can make incorrect predictions or write rules to memory that are wrong from the start. Memory can also drift and become irrelevant as the environment changes. Dreaming is one way to fix these mistakes (Figure 8), but it requires compute. Directing Claude to continuously check *all* its memories might not be practical. It may be important instead to focus dreaming on information that’s likely to change or to carefully tune the cadence of dreaming (e.g., based on how often memories are accessed).」〔第 97 段「Another qu…」〕
  可用于支持：刷新算力、全库复核不可行性和调度开放问题。

## 原图与核读

### 图1

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-01.png)

四层横跨会话，Dreaming跨层整理而非单向固定流水线。

### 图2

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-02.png)

在线显著观察落入笔记层。

### 图3

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-03.png)

六模型无状态/有记忆奖励及30题累计均值，数值见上表。

### 图4

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-04.png)

同尺度字符面积；413文件与10文件，说明冗余维护的案例。

### 图5

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-05.png)

提示消融的reward、运行数和误差条口径，未证明所有细规则有害。

### 图6

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-06.png)

用原始记录纠正笔记的路径。

### 图7

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-07.png)

错误东侧笔记向下一城走，纠正后返回洞口；单向落差影响路径。

### 图8

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-08.png)

纠正组1935累计动作到达Cerulean，其他两组未到。

### 图9

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-09.png)

Wiki表示由记录与笔记计算，形成可导航关联。

### 图10

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-10.png)

预算2M到128M；103/766到222/12893；联合搜索优于Wiki单独。

### 图11

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-11.png)

左跨文档与判断多，右多项可单文档；模型分类不能逐线当真。

### 图12

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-12.png)

10文档115KB到68页255链203KB=1.77倍且含孤页。

### 图13

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-13.png)

上层注入预先加载，不能把载入当遵从或全部知识常驻。

### 图14

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-14.png)

共享表互相覆盖41/57，对照单合同单写者逐字引用57/57；多因素同变。

### 图15

![原文图](../../raw/articles/monitored/anthropic-engineering/d6267cfc7ec19ac7f966f465/20261107T010117729562Z/assets/figure-15.png)

38/225到41/278；六页九错链重指已有文档、补三页。

## 素材的可用边界

以上均是作者提供的实验与解释，本轮没有独立复现实验。模型能力、单轮游戏、提示消融和LAB评分需保原设置；不能比较跨任务分数，也不能把相关与多因素改动推为单一因果。原始轨迹可核代理当时看到/做过什么，不必然证明外部世界现状。未给隐私、写入授权、并发事务、刷新调度的通用方案；本文不修改本项目AGENTS或个人记忆规则。图表数字来自实际保存并核读原图，原图描述与中文解释可回图复核。
