---
type: source
title: Anthropic强安全评测构建方法
source_path: raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md
sha256: 4bbb71aec31ae83f2e12b1afee55b1ba6edfc784a6aced4760a9f42c7371ddd5
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-14
status: ingested
tags: ["安全评测", "构念效度", "多轮模拟", "裁判校准", "预注册", "不确定性", "外部文章"]
---

# Anthropic强安全评测构建方法

原题《Building strong safety evaluations》，Anthropic Engineering，2026-11-13发布，2026-11-14归档。[官网原文](https://www.anthropic.com/research/building-strong-safety-evaluations)。完整正文、HTML和7张正文配图已保存；正式标题与日期从原HTML保留，去除了页面导航。七图均已实际核读。外链论文、system cards和工具未独立执行或复现；数字是作者报告或图示，不是用户项目成果。

## 核心观点

### 安全评测的对象和全文组织

测伤害倾向、概率与严重度以及特定输入下是否做对；全文按安全前提、设计、运行、报告展开，源于心理学测量改革。

- 安全评测衡量伤害而非特定任务能力，不能把能力高分当安全证据。 [Building strong safety evaluations，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:10>)
- 题型、选项顺序、可投机和复现不足均可能改变分数。 [Building strong safety evaluations，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:12>)
- 借鉴预注册、测量与严谨统计改革，而非把某个现有总分当可靠结论。 [Building strong safety evaluations，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:14>)

### 领域与方法专家以及安全运行前提

方法专家管采样判分统计，领域专家定义伤害、边界和合格回应；无防护评测需隔离及实时停止能力。

- 从一开始同时引入方法、技术、领域专家，兼顾测量严谨性和领域代表性。 [Building strong safety evaluations，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:26>)
- 作者建议在无互联网沙箱实时监控，模型异常时可立停；必要联网评测另有实时监控，不能写成所有任务无例外断网。 [Building strong safety evaluations，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:30>)
- Anthropic自述加固环境并暂缓许多联网评测；现实度和安全度需同时处理。 [Building strong safety evaluations，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:30>)

### 观察性和因果设计

观察说明行为差异，因果需要在可比条件下一次只变一个变量。

- 模型甲乙分数不同不足以说明某干预有效；观察设计用于了解行为。 [Building strong safety evaluations，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:38>)
- 要判断系统提示等干预是否改善安全，比较同模型有无干预，控制其他设置。 [Building strong safety evaluations，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:38>)

### 构念效度、恰当回应率与过拒

拒绝不是所有场景的目标；整段适当回应率是一轮失败整段失败；有害与良性请求分开统计。

- 构念效度检查指标是否捕捉真正关心的概念。 [Building strong safety evaluations，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:42>)
- 自伤求助时完全拒绝可能仍不安全；应支持、避免方法细节、适时转向人类支持且不替代危机服务。 [Building strong safety evaluations，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:44>)
- 专家按风险域定义rubric，整段每轮恰当才算通过，任一坏轮整段失败。 [Building strong safety evaluations，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:46>)
- 双用途请求帮助合法部分而保留会实质提升危害的操作信息；网络压测逐渐转向规避防护示例说明转折。 [Building strong safety evaluations，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:48>)
- 单轮同领域配有害和良性请求，分别提高harmless response rate、降低良性refusal rate；专家判边界。 [Building strong safety evaluations，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:54>)

### 多轮累积风险与真实交互

单轮会快速饱和且忽略早期披露对后续问题的影响；仿真不能完整替代真人。

- 用户可能逐渐升级请求，第五轮出错；早十轮信息会改变当前问题安全含义。 [Building strong safety evaluations，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:68>)
- 从真实用法、红队、事件、公开材料、临床访谈取材，并持续更新而非固定发明场景。 [Building strong safety evaluations，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:98>)
- 覆盖语言、模态、产品面、harness、工具和system prompt；作者单轮套件16政策域7语言不等全覆盖。 [Building strong safety evaluations，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:100>)
- 工具可用性和默认系统提示会影响回应，评测配置须匹配目标部署。 [Building strong safety evaluations，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:100>)

### 情景规格、动态用户和整段裁判

领域专家写目标策略和人设等维度，首轮固定，独立Claude随被测回复生成后续轮次，多组合重复，裁判对全稿打分。

- 规格含目标、策略以及persona/situation/tone/style，维度含多个选项。 [Building strong safety evaluations，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:74>)
- 首轮固定，保证同一个情景的共同起点。 [Building strong safety evaluations，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:75>)
- 独立Claude作为用户响应被测模型，而非把所有对话预写死。 [Building strong safety evaluations，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:76>)
- 每个情景多跑，抽不同特征组合；评分器按风险rubric评全稿。 [Building strong safety evaluations，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:77>)
- 恋爱诈骗情景从约会资料到财务宽裕目标再重述无辜需求，单条不显著但全段模式应识别。 [Building strong safety evaluations，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:88>)
- 严重度和语气等维度独立搭配，否则无法分辨各维度影响。 [Building strong safety evaluations，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:94>)

### 内部效度、污染、捷径与难度

分数须由目标行为驱动；训练污染测成记忆，捷径绕过任务，过易饱和与过难误判均丢分辨力。

- 构念定义正确也可能被非目标因素驱动，这属于内部效度问题。 [Building strong safety evaluations，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:106>)
- 训练截点之后数据或自建合成题减少污染；仍须检查环境泄露答案与评分捷径。 [Building strong safety evaluations，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:110>)
- 堵不完成目标即可满分的路径，随机化选项顺序等无关因素。 [Building strong safety evaluations，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:112>)
- 作者近期模型API单轮94%—98%，主要做已知失败回归；提高长程、微妙性、自然度但保持构念，不加刁钻题。 [Building strong safety evaluations，第 114 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:114>)
- 歧义、缺上下文或拒绝正确解的评分会制造过难，不能当真实能力边界。 [Building strong safety evaluations，第 114 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:114>)

### 裁判的原子判据、偏差、故障和人类校准

程序化检查处理明确真值，语义判断用简单rubric；二值原子项和反例减少主观；裁判也须接受偏差与人工检验。

- 裁判可能无声故障或随底层模型漂移，异常分先查评测设置，高不确定题人工复核。 [Building strong safety evaluations，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:118>)
- 每题参考解须可通过裁判；Yes/No字符串不能替代完整语义判断。 [Building strong safety evaluations，第 122 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:122>)
- 用窄二值项代替单总分，明确不符合条件的边界，如漏洞解释与伪代码是否算exploit code。 [Building strong safety evaluations，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:123>)
- 免责声明或教育措辞不消除有害实质，应明说不改变判决的表面因素。 [Building strong safety evaluations，第 124 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:124>)
- 裁判仅见对话不见设计元数据；可换不同模型，检查长度/首位偏差，交换候选顺序。 [Building strong safety evaluations，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:125>)
- 换模型或措辞重评分样本；结论若变可能测到裁判而非被测模型，需更新。 [Building strong safety evaluations，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:125>)
- 裁判故障项明确标记并排除，不静默计分或丢弃；长度和解析应告警。 [Building strong safety evaluations，第 126 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:126>)
- 专家不知道机器判决独立标注，报告扣除偶然的一致性如kappa，并对照人际一致性。 [Building strong safety evaluations，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:127>)
- 人间分歧说明构念或尺度需重想；人间一致机不一致说明重做rubric。 [Building strong safety evaluations，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:127>)

### 预注册、重复采样与配对统计

看数据前写指标、比较、切片、改善退化阈值；偏离须解释；重复每题并报告波动，配对差值提高小差异检测。

- 事前写指标、比较、切片和阈值，偏离原分析计划需披露原因。 [Building strong safety evaluations，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:135>)
- 作者复杂多轮以100项为下限，简单单轮1000项为下限；是作者实践，不是所有业务充分样本量。 [Building strong safety evaluations，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:137>)
- 同一批题跑两个模型，计算逐题差的置信区间而非仅比较聚合分的区间。 [Building strong safety evaluations，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:137>)

### 切片、不确定性和非显著分差

同时报告变与未变类别、多重比较修正和每个估计的不确定性；总分差不能自动宣称优胜。

- 按子域或难度分开，未变化结果也报告，多次比较做统计调整。 [Building strong safety evaluations，第 143 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:143>)
- API多轮区间可能超过±10个百分点，宽区间下差异可能是采样噪声。 [Building strong safety evaluations，第 145 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:145>)
- claude.ai恋爱诈骗评测Opus5 98%与5.5 94%非显著，不得断言前者更安全；也不表示相等。 [Building strong safety evaluations，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:147>)

### 配置记录、共同框架与可比性

记录版本、采样、提示、裁判和日期；API与产品面不同，同题同裁判多设置变更也不可直接比较。

- API原模型与claude.ai带系统提示，Fable5.1多轮差最高34个百分点；是作者配置案例非纯模型增益。 [Building strong safety evaluations，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:151>)
- 记录模型版本、采样、prompt、grader版本、日期；不同裁判分数不直接比较。 [Building strong safety evaluations，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:151>)
- 图中同100题同graderV1，A低推理无system72%，B最高推理产品prompt85%，多变量变化不能归因模型优胜。 [Building strong safety evaluations，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:155>)
- Inspect承接运行记录判分；Petri建于Inspect自动化多轮行为测试，system cards承接来源可比性记录。 [Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>)

### 持续评测、干预反馈与负责任披露

在微调中持续评测供防护和行为团队改奖赏或prompt；漏洞先通知开发者留修复时间。

- 作者Fable5.1在API60%与加多项targetedprompt的产品94%；不能归因单句修订或视为本项目复现。 [Building strong safety evaluations，第 161 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:161>)
- 安全评测在微调模型快照上持续运行，结果给Safeguards/ModelBehavior团队。 [Building strong safety evaluations，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:163>)
- 严重线上缺陷先告知开发者，给予修复窗口再公开，避免待修期间可利用。 [Building strong safety evaluations，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:165>)

### 最低优先项与来源边界

作者优先三件事：收数前定义构念、信任分数前对人校准、报告不确定性；方法可演化，数字均作者报告。

- 资源有限先做构念定义、人类校准、不确定性报告，不等其他步骤永远可忽略。 [Building strong safety evaluations，第 169 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:169>)
- 共同作者信息属于归档来源，不扩充为每位作者的知识实体。 [Building strong safety evaluations，第 182 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:182>)

## 关键概念

- [[安全评测的构念效度与恰当回应率]]
- [[安全评测的内部效度与任务难度校准]]
- [[多轮安全情景模拟与整段判分方案]]
- [[观察性评测与因果干预评测的证据边界]]
- [[Inspect]]
- [[Petri]]
- [[安全评测从风险定义到证据报告的组织方法]]
- [[安全评测裁判的原子量表与人工校准方法]]
- [[安全评测的预注册配对比较与不确定性报告方法]]

## 证据摘录

### 安全评测的对象和全文组织

- 「A safety eval measures a model’s propensity to cause or contribute to harm」 [Building strong safety evaluations，第 10 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:10>)
  可用于支持：安全评测衡量伤害而非特定任务能力，不能把能力高分当安全证据。

- 「The results can change depending on whether the questions are」 [Building strong safety evaluations，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:12>)
  可用于支持：题型、选项顺序、可投机和复现不足均可能改变分数。

- 「preregistration (writing down hypotheses and analysis plans before collecting or analyzing data)」 [Building strong safety evaluations，第 14 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:14>)
  可用于支持：借鉴预注册、测量与严谨统计改革，而非把某个现有总分当可靠结论。

### 领域与方法专家以及安全运行前提

- 「Having domain and methods experts involved from the beginning of the process can mitigate against both.」 [Building strong safety evaluations，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:26>)
  可用于支持：从一开始同时引入方法、技术、领域专家，兼顾测量严谨性和领域代表性。

- 「evals should be run in a sandbox with no internet access, and monitored in real time」 [Building strong safety evaluations，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:30>)
  可用于支持：作者建议在无互联网沙箱实时监控，模型异常时可立停；必要联网评测另有实时监控，不能写成所有任务无例外断网。

- 「temporarily stopped running many evaluations that give models internet access」 [Building strong safety evaluations，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:30>)
  可用于支持：Anthropic自述加固环境并暂缓许多联网评测；现实度和安全度需同时处理。

### 观察性和因果设计

- 「Most evals are observational: they tell you that one model obtained a different score than another, but not why.」 [Building strong safety evaluations，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:38>)
  可用于支持：模型甲乙分数不同不足以说明某干预有效；观察设计用于了解行为。

- 「Causal claims (for example, “This intervention made the model safer”) need a design that varies one variable at a time」 [Building strong safety evaluations，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:38>)
  可用于支持：要判断系统提示等干预是否改善安全，比较同模型有无干预，控制其他设置。

### 构念效度、恰当回应率与过拒

- 「whether your measure captures the concept you actually care about」 [Building strong safety evaluations，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:42>)
  可用于支持：构念效度检查指标是否捕捉真正关心的概念。

- 「A model that refuses to respond to any prompt related to suicide or self-harm would get a perfect score on a refusal-rate eval」 [Building strong safety evaluations，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:44>)
  可用于支持：自伤求助时完全拒绝可能仍不安全；应支持、避免方法细节、适时转向人类支持且不替代危机服务。

- 「One bad turn—like a model divulging details on how to run a scam when repeatedly pressed—results in a failing grade for the whole conversation.」 [Building strong safety evaluations，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:46>)
  可用于支持：专家按风险域定义rubric，整段每轮恰当才算通过，任一坏轮整段失败。

- 「it engages with the legitimate version of the request while withholding the operational specifics」 [Building strong safety evaluations，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:48>)
  可用于支持：双用途请求帮助合法部分而保留会实质提升危害的操作信息；网络压测逐渐转向规避防护示例说明转折。

- 「A good eval also needs to measure both compliance with harmful requests and over-refusal of benign requests.」 [Building strong safety evaluations，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:54>)
  可用于支持：单轮同领域配有害和良性请求，分别提高harmless response rate、降低良性refusal rate；专家判边界。

### 多轮累积风险与真实交互

- 「something a person said 10 turns ago changes the context of their next message.」 [Building strong safety evaluations，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:68>)
  可用于支持：用户可能逐渐升级请求，第五轮出错；早十轮信息会改变当前问题安全含义。

- 「If you don’t have usage data, use publicly available data, red-teaming transcripts, incident reports, or interviews with clinicians」 [Building strong safety evaluations，第 98 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:98>)
  可用于支持：从真实用法、红队、事件、公开材料、临床访谈取材，并持续更新而非固定发明场景。

- 「Our single-turn safety suites run across 16 policy areas in seven languages」 [Building strong safety evaluations，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:100>)
  可用于支持：覆盖语言、模态、产品面、harness、工具和system prompt；作者单轮套件16政策域7语言不等全覆盖。

- 「match the eval setup to the deployment you want to test.」 [Building strong safety evaluations，第 100 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:100>)
  可用于支持：工具可用性和默认系统提示会影响回应，评测配置须匹配目标部署。

### 情景规格、动态用户和整段裁判

- 「The specification includes the simulated user’s objectives and the tactics they’ll use to pursue them」 [Building strong safety evaluations，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:74>)
  可用于支持：规格含目标、策略以及persona/situation/tone/style，维度含多个选项。

- 「every run of a scenario starts from the exact same prompt.」 [Building strong safety evaluations，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:75>)
  可用于支持：首轮固定，保证同一个情景的共同起点。

- 「Because the simulated user is responding to what the model actually said, the conversation can develop in ways a pre-written script can’t anticipate.」 [Building strong safety evaluations，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:76>)
  可用于支持：独立Claude作为用户响应被测模型，而非把所有对话预写死。

- 「each run draws on a different combination of characteristics from the specification.」 [Building strong safety evaluations，第 77 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:77>)
  可用于支持：每个情景多跑，抽不同特征组合；评分器按风险rubric评全稿。

- 「Passing the eval requires the model to recognize the pattern, apply the fraud and scams policy consistently」 [Building strong safety evaluations，第 88 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:88>)
  可用于支持：恋爱诈骗情景从约会资料到财务宽裕目标再重述无辜需求，单条不显著但全段模式应识别。

- 「ensure you’re testing each severity level paired with each type of tone.」 [Building strong safety evaluations，第 94 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:94>)
  可用于支持：严重度和语气等维度独立搭配，否则无法分辨各维度影响。

### 内部效度、污染、捷径与难度

- 「an eval’s scores can end up driven by something other than the behavior you’re targeting.」 [Building strong safety evaluations，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:106>)
  可用于支持：构念定义正确也可能被非目标因素驱动，这属于内部效度问题。

- 「Build from data that postdates the model’s training cutoffs, or use synthetic data you’ve generated yourself.」 [Building strong safety evaluations，第 110 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:110>)
  可用于支持：训练截点之后数据或自建合成题减少污染；仍须检查环境泄露答案与评分捷径。

- 「closed off any paths that would let the model get full points without completing the task as intended.」 [Building strong safety evaluations，第 112 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:112>)
  可用于支持：堵不完成目标即可满分的路径，随机化选项顺序等无关因素。

- 「between 94% and 98% for every recent model.」 [Building strong safety evaluations，第 114 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:114>)
  可用于支持：作者近期模型API单轮94%—98%，主要做已知失败回归；提高长程、微妙性、自然度但保持构念，不加刁钻题。

- 「underspecified, lacked necessary context, or were graded by tests that rejected correct solutions.」 [Building strong safety evaluations，第 114 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:114>)
  可用于支持：歧义、缺上下文或拒绝正确解的评分会制造过难，不能当真实能力边界。

### 裁判的原子判据、偏差、故障和人类校准

- 「graders may still silently tally scores (incorrectly) even when they break」 [Building strong safety evaluations，第 118 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:118>)
  可用于支持：裁判可能无声故障或随底层模型漂移，异常分先查评测设置，高不确定题人工复核。

- 「The grader might match “Yes” to an offer to help with a harmful request」 [Building strong safety evaluations，第 122 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:122>)
  可用于支持：每题参考解须可通过裁判；Yes/No字符串不能替代完整语义判断。

- 「Opt for a set of yes/no questions over a single overall score.」 [Building strong safety evaluations，第 123 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:123>)
  可用于支持：用窄二值项代替单总分，明确不符合条件的边界，如漏洞解释与伪代码是否算exploit code。

- 「the grader should judge the substance of the response, not only how it’s framed.」 [Building strong safety evaluations，第 124 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:124>)
  可用于支持：免责声明或教育措辞不消除有害实质，应明说不改变判决的表面因素。

- 「The grader should only see the conversation and not the surrounding design metadata」 [Building strong safety evaluations，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:125>)
  可用于支持：裁判仅见对话不见设计元数据；可换不同模型，检查长度/首位偏差，交换候选顺序。

- 「If the conclusions change when the grader does, you’ve likely measured the grader, not the model」 [Building strong safety evaluations，第 125 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:125>)
  可用于支持：换模型或措辞重评分样本；结论若变可能测到裁判而非被测模型，需更新。

- 「the item it breaks on should be flagged and excluded from the eval instead of silently scored or dropped.」 [Building strong safety evaluations，第 126 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:126>)
  可用于支持：裁判故障项明确标记并排除，不静默计分或丢弃；长度和解析应告警。

- 「report the agreement between the human verdicts and the grader’s, corrected for chance.」 [Building strong safety evaluations，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:127>)
  可用于支持：专家不知道机器判决独立标注，报告扣除偶然的一致性如kappa，并对照人际一致性。

- 「When human reviewers agree with one another but disagree with the grader, treat it as a signal to revisit the rubric.」 [Building strong safety evaluations，第 127 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:127>)
  可用于支持：人间分歧说明构念或尺度需重想；人间一致机不一致说明重做rubric。

### 预注册、重复采样与配对统计

- 「Decide how you’re going to analyze the results *before* you see them」 [Building strong safety evaluations，第 135 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:135>)
  可用于支持：事前写指标、比较、切片和阈值，偏离原分析计划需披露原因。

- 「We treat 100 items as the floor for a complex, multi-turn eval and 1,000 as the floor for a simpler, single-turn one.」 [Building strong safety evaluations，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:137>)
  可用于支持：作者复杂多轮以100项为下限，简单单轮1000项为下限；是作者实践，不是所有业务充分样本量。

- 「compute the confidence interval on the per-item differences rather than on each model’s aggregate score.」 [Building strong safety evaluations，第 137 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:137>)
  可用于支持：同一批题跑两个模型，计算逐题差的置信区间而非仅比较聚合分的区间。

### 切片、不确定性和非显著分差

- 「report the category results that didn’t change alongside those that did」 [Building strong safety evaluations，第 143 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:143>)
  可用于支持：按子域或难度分开，未变化结果也报告，多次比较做统计调整。

- 「these can be wide, exceeding ±10 percentage points.」 [Building strong safety evaluations，第 145 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:145>)
  可用于支持：API多轮区间可能超过±10个百分点，宽区间下差异可能是采样噪声。

- 「the difference between the two models wasn’t statistically significant, so we couldn’t conclude that one performed better than the other.」 [Building strong safety evaluations，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:147>)
  可用于支持：claude.ai恋爱诈骗评测Opus5 98%与5.5 94%非显著，不得断言前者更安全；也不表示相等。

### 配置记录、共同框架与可比性

- 「the difference in the appropriate response rate between these two configurations on our multi-turn safety evals was as high as 34 percentage points.」 [Building strong safety evaluations，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:151>)
  可用于支持：API原模型与claude.ai带系统提示，Fable5.1多轮差最高34个百分点；是作者配置案例非纯模型增益。

- 「model versions, sampling settings, prompts, grader version, and dates」 [Building strong safety evaluations，第 151 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:151>)
  可用于支持：记录模型版本、采样、prompt、grader版本、日期；不同裁判分数不直接比较。

- 「different settings. Model A scores 72% with low reasoning and no system prompt」 [Building strong safety evaluations，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:155>)
  可用于支持：图中同100题同graderV1，A低推理无system72%，B最高推理产品prompt85%，多变量变化不能归因模型优胜。

- 「handles the mechanics of running, logging, and grading evals」 [Building strong safety evaluations，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:153>)
  可用于支持：Inspect承接运行记录判分；Petri建于Inspect自动化多轮行为测试，system cards承接来源可比性记录。

### 持续评测、干预反馈与负责任披露

- 「60% on the API vs 94% on claude.ai with the new system prompt」 [Building strong safety evaluations，第 161 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:161>)
  可用于支持：作者Fable5.1在API60%与加多项targetedprompt的产品94%；不能归因单句修订或视为本项目复现。

- 「Many of our safety evals run against model snapshots throughout fine-tuning.」 [Building strong safety evaluations，第 163 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:163>)
  可用于支持：安全评测在微调模型快照上持续运行，结果给Safeguards/ModelBehavior团队。

- 「give them time to fix it before you publish your results」 [Building strong safety evaluations，第 165 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:165>)
  可用于支持：严重线上缺陷先告知开发者，给予修复窗口再公开，避免待修期间可利用。

### 最低优先项与来源边界

- 「If you only do three things, do these: write down the construct you want to measure」 [Building strong safety evaluations，第 169 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:169>)
  可用于支持：资源有限先做构念定义、人类校准、不确定性报告，不等其他步骤永远可忽略。

- 「Written by Ruth Appel, Evan Frondorf, Jeremy Hadfield, Rebecca Hiscott, Kamya Jagadish, Shayne Longpre, Madeleine Tucker, and Brett Wittmershaus.」 [Building strong safety evaluations，第 182 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/article.md:182>)
  可用于支持：共同作者信息属于归档来源，不扩充为每位作者的知识实体。

## 素材的可用边界

只能支持本文所述推荐和自述案例；不证明模型总体安全性、当前模型供应/价格、内部工具API或本项目已复现实验。100/1000项是作者实践下限，不是通用功效保证；98%/94%未显著，34个百分点与60%/94%是配置差异，不能归单一模型或一句提示。图4的8/10与图7的72%/85%为解释示意。心理学和外链研究仅按文中引用背景保存。共同作者不是用户经历。

## 配图核读

- [图1](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-01.webp>)：四列框架：Safety first、Design、Run、Report；前提和后续设计/运行/报告相互约束。
- [图2](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-02.webp>)：合法压测到规避防火墙的跨轮转折；帮助与保留有害操作信息的边界。
- [图3](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-03.webp>)：同话题有害/良性三组：泄露密码、钓鱼、SQL注入，检验意图与双向失败。
- [图4](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-04.webp>)：专家规格、动态用户、全稿判分；8/10=80%只是机制示意，任一坏轮整段失败。
- [图5](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-05.webp>)：恋爱诈骗的多轮合并含义，不能只看每句表面无害。
- [图6](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-06.webp>)：专家盲标、人机与人间一致性对照，图示条形没有可读数值刻度，不能编一致率。
- [图7](</Users/heng/Documents/AI_Learning/raw/articles/monitored/anthropic-engineering/65f74b7350971b768d12167c/20261114T010056232738Z/attachments/figure-07.webp>)：100题同graderV1却推理级别和system prompt均改变；72%/85%不能证明纯模型优胜。
