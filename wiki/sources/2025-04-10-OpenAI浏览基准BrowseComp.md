---
type: source
title: 2025-04-10-OpenAI浏览基准BrowseComp
source_path: raw/articles/2025-04-10-BrowseComp-a-benchmark-for-browsing-agents.md
sha256: e709b1328f90f019979cfcc46ffa68cea8f36b1e6a94304a7928ab35698bad77
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-09-29T01:45:23+08:00
status: ingested
tags: [外部文章, BrowseComp, 浏览评测, 验证不对称, 推理时计算, 多次采样]
---

# 2025-04-10-OpenAI浏览基准BrowseComp

> OpenAI于2025年发布的困难浏览基准：用短而可核验的答案评估信息发现能力，并研究浏览投入和多次采样的收益。

## 核心观点

- **EXTRACTED**：BrowseComp含1,266题，强调难找、纠缠的事实线索。答案单一、短、时间稳定且有证据，便于评分；与开放用户查询表现的相关性尚不明确。〔外·BrowseComp §About the BrowseComp benchmark〕
- **EXTRACTED**：先有种子事实，再用多个宽搜索空间特征反向出题；以当时模型失败、五次简单搜索首页不可得、他人十分钟难解三类检查筛难。十分钟未严格执行；部分题复测，出题者题目解出率超过40%需修改。〔外·BrowseComp §About the BrowseComp benchmark〕
- **EXTRACTED**：人工验证分母是1,255题，其中367题解出（29.2%），317/367与参考答案一致（86.4%）；不能改写成所有1,266题的正确率。〔外·BrowseComp §Dataset diversity & difficulty〕
- **EXTRACTED**：当时Deep Research得51.5%，GPT‑4o加浏览1.9%、未加浏览0.6%，GPT‑4.5为0.9%，o1 medium为9.9%。Deep Research接受过面向BrowseComp类任务的训练；这不是当前榜单，也不单独证明架构因果。〔外·BrowseComp §Performance of OpenAI models〕
- **EXTRACTED**：增加单次浏览投入和对多次输出进行选择均有收益；后者实验每题采样64次，Best-of-N按单次自报置信度选最高输出，整体表现最好。〔外·BrowseComp §Test-time compute scaling〕〔外·BrowseComp §Aggregation strategies leveraging additional compute〕
- **EXTRACTED**：逐题64次测试揭示全对、全错和不稳定题；给出金标后让模型找证据是一项另外的诊断，不能并入无提示成绩。〔外·BrowseComp §Distribution of pass rates〕

## 关键概念

- [[浏览研究基准（BrowseComp）]]
- [[困难检索与验证不对称]]
- [[推理时计算扩展与多次采样]]
- [[多数投票与置信度选优]]
- [[困难浏览评测集构建与验证方案]]
- [[困难浏览评测题构造与复核方法]]
- [[AI产品评测与 Badcase 闭环]]

## 原图与上下文解读

图片来自[OpenAI原文](https://openai.com/index/browsecomp/)，抓取于2026-09-29。六张数据图保存网页实际渲染的SVG及带背景、图例、标题和坐标的PNG截图；下文中文是读图解释。截图为静态快照，悬停交互不保留，SVG及资源清单保留可访问数据标记。原图图6标题写作“BrowserComp”，不据此另建实体。

### 封面

![分散网页与连接路径的封面](../../raw/assets/openai-browsecomp-2025-04-10/cover.png)

封面以散布的网页卡片与点状路径表现跨页面寻找信息的主题，是装饰性示意，不能据此推断Agent架构。

### 图1：题材分布

![题材分布](../../raw/assets/openai-browsecomp-2025-04-10/figure-1.png)

[原始 SVG](../../raw/assets/openai-browsecomp-2025-04-10/figure-1.svg)

饼图按题目所属领域分组。电视与电影16.2%、其他15.6%、科技13.7%、艺术10.0%、历史9.9%、体育9.7%、音乐9.2%、电子游戏5.6%、地理5.5%、政治4.7%。它说明题材跨域，样本来自出题者个人兴趣；不能推成真实用户查询分布。百分比因四舍五入可能不恰好合计100%。

图与正文定位：〔外·BrowseComp §Dataset diversity & difficulty〕

### 图2：人工解出题目的耗时

![人工解出题目的耗时](../../raw/assets/openai-browsecomp-2025-04-10/figure-2.png)

[原始 SVG](../../raw/assets/openai-browsecomp-2025-04-10/figure-2.svg)

横轴是分钟，纵轴是题目数量。已解出的题既有少于1小时的，也有耗时2至3小时的；最高柱在120–135分钟附近。结合正文，耗时由训练员自报，不能用图中峰值充当强制时限。

图与正文定位：〔外·BrowseComp §Dataset diversity & difficulty〕

### 图3：人工放弃题目的耗时

![人工放弃题目的耗时](../../raw/assets/openai-browsecomp-2025-04-10/figure-3.png)

[原始 SVG](../../raw/assets/openai-browsecomp-2025-04-10/figure-3.svg)

横轴仍是分钟，纵轴仍是题目数量，主峰在约2小时后。它和上一图应并读：未解出不代表题目在逻辑上无解，而是该人该次尝试放弃。两图纵轴刻度不同，不能只按柱子高度比较人数。

图与正文定位：〔外·BrowseComp §Dataset diversity & difficulty〕

### 图4：单次浏览的推理计算扩展

![单次浏览的推理计算扩展](../../raw/assets/openai-browsecomp-2025-04-10/figure-4.png)

[原始 SVG](../../raw/assets/openai-browsecomp-2025-04-10/figure-4.svg)

横轴为推理时计算的对数尺度，纵轴为BrowseComp准确率（%）。每一点是不同浏览投入下的完整评测，而不是一个问题；点列随投入增加上升。图中没有绝对token、秒数或货币单位，不能换算成本回报。

图与正文定位：〔外·BrowseComp §Test-time compute scaling〕

### 图5：多次采样后的答案选择

![多次采样后的答案选择](../../raw/assets/openai-browsecomp-2025-04-10/figure-5.png)

[原始 SVG](../../raw/assets/openai-browsecomp-2025-04-10/figure-5.svg)

横轴为样本数1、2、4、8、16、32、64，纵轴为准确率0.50–0.80。图例区分Best of N、Majority Voting、Weighted Voting；随着样本增多，置信度选优曲线最高，加权投票居中，多数投票较低。单样本约0.52，64样本约0.78、0.70、0.67，仅为图上近似读数；三种方法在单样本处相同，不能把“最高”理解为每点严格大于。

图与正文定位：〔外·BrowseComp §Aggregation strategies leveraging additional compute〕

### 图6：逐题通过率分布

![逐题通过率分布](../../raw/assets/openai-browsecomp-2025-04-10/figure-6.png)

[原始 SVG](../../raw/assets/openai-browsecomp-2025-04-10/figure-6.svg)

横轴是每题64次试验中的通过比例（0–1），纵轴是相应题目占总题目的百分比；浅色为Deep Research，蓝色为o1。Deep Research约16%的题64次全对、约14%的题64次全错，中间仍有大量题。它揭示题目难度与稳定性分布，不能把横轴通过率、纵轴题占比和总体准确率混用。

图与正文定位：〔外·BrowseComp §Distribution of pass rates〕

## 证据摘录

以下逐字摘录由本地raw定位，图中读数另见原图。EXTRACTED表示忠实转述作者，不表示独立复现实验。

### BrowseComp

- 「we are open-sourcing a new benchmark of 1,266 challenging problems called BrowseComp, which stands for “Browsing Competition”.」〔§开篇〕

**可用于支持**：OpenAI开源1266道困难信息查找问题，名称缩写自Browsing Competition，数据位于simple-evals仓库。

### 困难浏览与孤立事实检索

- 「Existing benchmarks like SimpleQA, which measure models’ ability to retrieve basic isolated facts, are already saturated by models with access to fast browsing tools, such as GPT‑4o with browsing.」〔§开篇〕
  **可用于支持**：作者认为有浏览工具的模型已使SimpleQA趋于饱和；BrowseComp针对需要查阅数十乃至数百网页的纠缠线索。
- 「might require browsing tens or even hundreds of websites in the process.」〔§开篇〕

**可用于支持**：作者认为有浏览工具的模型已使SimpleQA趋于饱和；BrowseComp针对需要查阅数十乃至数百网页的纠缠线索。

### 多条件角色定位

- 「Answer: Plastic Man」〔§About the BrowseComp benchmark / Example 1〕
  **可用于支持**：示例以打破第四面墙、苦行者背景、电视年代和集数多重线索定位Plastic Man，答案按网页保留，未另验作品事实。
- 「had a TV show that aired between the 1960s and 1980s with fewer than 50 episodes.」〔§About the BrowseComp benchmark / Example 1〕

**可用于支持**：示例以打破第四面墙、苦行者背景、电视年代和集数多重线索定位Plastic Man，答案按网页保留，未另验作品事实。

### 跨作者信息定位

- 「Answer: The Fundamentals of Bread Making: The Science of Bread」〔§About the BrowseComp benchmark / Example 2〕
  **可用于支持**：网页以出版时间、三名作者及其背景定位面包科学出版物，体现内容与作者元数据交叉检索。
- 「It is co-authored by three individuals: one of them was an assistant professor in West Bengal and another one holds a Ph.D.」〔§About the BrowseComp benchmark / Example 2〕

**可用于支持**：网页以出版时间、三名作者及其背景定位面包科学出版物，体现内容与作者元数据交叉检索。

### 人物关系链检索

- 「Answer: Esther Wyndham」〔§About the BrowseComp benchmark / Example 3〕
  **可用于支持**：示例把作者作品、亲属与婚姻时间联结起来，网页给出的笔名为Esther Wyndham；未独立核实人物事实。
- 「The writer fell in love with the brother of a philosopher who was the eighth child in their family.」〔§About the BrowseComp benchmark / Example 3〕

**可用于支持**：示例把作者作品、亲属与婚姻时间联结起来，网页给出的笔名为Esther Wyndham；未独立核实人物事实。

### 历史实体反查

- 「Answer: Convent of Our Lady of Mercy」〔§About the BrowseComp benchmark / Example 4〕
  **可用于支持**：从90年代合并、城镇历史、拉丁名称反查女子学校，网页答案为Convent of Our Lady of Mercy。
- 「The new school was given a Latin name. What was the name of the girls’ school?」〔§About the BrowseComp benchmark / Example 4〕

**可用于支持**：从90年代合并、城镇历史、拉丁名称反查女子学校，网页答案为Convent of Our Lady of Mercy。

### 赛事定位

- 「Answer: Ireland v Romania」〔§About the BrowseComp benchmark〕

**可用于支持**：示例5按裁判、黄牌和换人细节定位球队，网页答案Ireland v Romania。

### 验证不对称

- 「Trainers would start with a “seed” (could be a person, event, or artifact), find several characteristics with a large search space, and create a question from them.」〔§About the BrowseComp benchmark〕
  **可用于支持**：查找难而验证易使基准兼有难度和评分可靠性；以种子事实和搜索空间广的多重特征反向出题。
- 「Questions that are hard to solve but easy to verify ("asymmetry of verification”) are good for benchmarks, as they are both challenging and also reliable to grade.」〔§About the BrowseComp benchmark〕

**可用于支持**：查找难而验证易使基准兼有难度和评分可靠性；以种子事实和搜索空间广的多重特征反向出题。

### 题目准入与难度筛选

- 「single, indisputable, short answers that would not change over time and were supported by evidence.」〔§About the BrowseComp benchmark〕
  **可用于支持**：答案需单一、简短、无争议、时间稳定且有证据；以当时模型失败、五次搜索首页找不到答案、另一人十分钟难解检查难度。十分钟未严格执行，部分二次测试，出题者题目被解出超过40%要求修订。
- 「Existing models at the time were not able to solve the question: trainers were asked to verify that GPT‑4o (with and without browsing), as well as o1 and an early version of the deep research model were not able to solve the problems.」〔§About the BrowseComp benchmark〕
  **可用于支持**：答案需单一、简短、无争议、时间稳定且有证据；以当时模型失败、五次搜索首页找不到答案、另一人十分钟难解检查难度。十分钟未严格执行，部分二次测试，出题者题目被解出超过40%要求修订。
- 「Trainers were asked to perform five simple searches and check that the answer was not available on any of the first pages of results from a search engine.」〔§About the BrowseComp benchmark〕
  **可用于支持**：答案需单一、简短、无争议、时间稳定且有证据；以当时模型失败、五次搜索首页找不到答案、另一人十分钟难解检查难度。十分钟未严格执行，部分二次测试，出题者题目被解出超过40%要求修订。
- 「This was not strictly enforced, but for a portion of the questions a second trainer attempted finding the answer. Trainers who created tasks that were solved more than 40% of the time were asked to revise their tasks.」〔§About the BrowseComp benchmark〕

**可用于支持**：答案需单一、简短、无争议、时间稳定且有证据；以当时模型失败、五次搜索首页找不到答案、另一人十分钟难解检查难度。十分钟未严格执行，部分二次测试，出题者题目被解出超过40%要求修订。

### 外部有效性边界

- 「This focus on short answers means that it is unclear how much performance on BrowseComp correlates with performance on a real user distribution, which is open-ended.」〔§About the BrowseComp benchmark〕
  **可用于支持**：短答案便于评分，但与开放真实用户分布的相关性不清楚；衡量事实判断、搜索耐心与创造性，不能保证对所有浏览任务泛化。
- 「it’s not guaranteed that this generalizes to all tasks that require browsing.」〔§About the BrowseComp benchmark〕

**可用于支持**：短答案便于评分，但与开放真实用户分布的相关性不清楚；衡量事实判断、搜索耐心与创造性，不能保证对所有浏览任务泛化。

### 反向出题例子

- 「a brute-force search would require examining thousands of papers and looking into the backgrounds of the authors for each of them.」〔§About the BrowseComp benchmark〕

**可用于支持**：通过作者本科院校与会议时间范围定位论文；正向穷举可能要检查数千篇，已知答案仅需少量搜索核实。

### 独立人工验证

- 「trainers could not solve the same questions they created.」〔§Dataset diversity & difficulty〕
  **可用于支持**：同组训练员不能解自己出的题，不看参考答案，不用AI助手；验证统计1255题，解出367题29.2%，其中317题与参考一致86.4%。
- 「The human trainers did not have access to the correct answer to the question, and were asked to complete the task without using an AI assistant」〔§Dataset diversity & difficulty〕
  **可用于支持**：同组训练员不能解自己出的题，不看参考答案，不用AI助手；验证统计1255题，解出367题29.2%，其中317题与参考一致86.4%。
- 「| Total problems in verification campaign | 1,255 |」〔§Dataset diversity & difficulty〕
  **可用于支持**：同组训练员不能解自己出的题，不看参考答案，不用AI助手；验证统计1255题，解出367题29.2%，其中317题与参考一致86.4%。
- 「| Solvable | 367 / 1,255 (29.2%) |」〔§Dataset diversity & difficulty〕
  **可用于支持**：同组训练员不能解自己出的题，不看参考答案，不用AI助手；验证统计1255题，解出367题29.2%，其中317题与参考一致86.4%。
- 「| Of solvable problems, trainer answer and reference answer agree | 317 / 367 (86.4%) |」〔§Dataset diversity & difficulty〕

**可用于支持**：同组训练员不能解自己出的题，不看参考答案，不用AI助手；验证统计1255题，解出367题29.2%，其中317题与参考一致86.4%。

### 题材和耗时维度

- 「we encouraged trainers to create questions about topics that they were personally interested in」〔§Dataset diversity & difficulty〕
  **可用于支持**：鼓励按个人兴趣出题，饼图呈现题材分布而非真实用户占比；耗时自报，有些小于1小时，许多需2至3小时，放弃集中约2小时。
- 「Trainers self-reported how much time it took them to answer a question.」〔§Dataset diversity & difficulty〕
  **可用于支持**：鼓励按个人兴趣出题，饼图呈现题材分布而非真实用户占比；耗时自报，有些小于1小时，许多需2至3小时，放弃集中约2小时。
- 「For unsolvable problems, the large majority of trainers decided to give up after attempting the problem for around two hours.」〔§Dataset diversity & difficulty〕

**可用于支持**：鼓励按个人兴趣出题，饼图呈现题材分布而非真实用户占比；耗时自报，有些小于1小时，许多需2至3小时，放弃集中约2小时。

### 两小时退出条件疑似笔误

- 「we allowed trainers to label a problem as unsolvable and move on if they could solve it within two hours of searching.」〔§Dataset diversity & difficulty〕

**可用于支持**：网页把could solve写在unsolvable条件中，语义与下文冲突；原样保留，不自行补not，也不把两小时当严格停止线。

### 浏览与推理的实验成绩

- 「| GPT‑4o | 0.6 |
| GPT‑4o w/ browsing | 1.9 |
| GPT‑4.5 | 0.9 |
| OpenAI o1 | 9.9 |
| Deep research\* | 51.5 |」〔§Performance of OpenAI models〕

**可用于支持**：GPT4o0.6%，加浏览1.9%，GPT4.5 0.9%，o1 medium9.9%，Deep research51.5%；这是当时配置快照，不是当前榜单。

### 训练条件与因果边界

- 「Note that the Deep Research model is trained on data that specifically teaches the model to be good at BrowseComp tasks.」〔§Performance of OpenAI models〕
  **可用于支持**：Deep Research训练数据专门教其擅长BrowseComp类任务；原文据结果指出工具与战略推理都重要，不能由表格断言架构是唯一因果或测试集泄漏。
- 「both tool use and reasoning contribute meaningfully to performance on BrowseComp.」〔§Performance of OpenAI models〕

**可用于支持**：Deep Research训练数据专门教其擅长BrowseComp类任务；原文据结果指出工具与战略推理都重要，不能由表格断言架构是唯一因果或测试集泄漏。

### 推理时计算扩展

- 「each point is a full evaluation run with a different browsing effort, and we see that performance scales smoothly as a function of the amount of test-time compute used.」〔§Test-time compute scaling〕

**可用于支持**：图4每点是不同浏览投入下的一次全量评测，正确率随推理时计算增加平滑提升；横轴对数尺度未给绝对token、时延或价格，不能转成ROI。

### 聚合策略

- 「the model’s 64 sampled outputs per question: majority voting, weighted voting, and best-of-N.」〔§Aggregation strategies leveraging additional compute〕
  **可用于支持**：每题采样64次；多数投票取最常见答案，加权投票按零样本提示得到的置信度加权，Best-of-N选择单个最高置信度输出；文中实验Best-of-N最高。
- 「Majority voting selects the most common answer among the samples.」〔§Aggregation strategies leveraging additional compute〕
  **可用于支持**：每题采样64次；多数投票取最常见答案，加权投票按零样本提示得到的置信度加权，Best-of-N选择单个最高置信度输出；文中实验Best-of-N最高。
- 「In weighted voting, we zero-shot prompted the model to also produce a confidence score in each attempt, and we take a vote weighted by the confidence scores of each attempt.」〔§Aggregation strategies leveraging additional compute〕
  **可用于支持**：每题采样64次；多数投票取最常见答案，加权投票按零样本提示得到的置信度加权，Best-of-N选择单个最高置信度输出；文中实验Best-of-N最高。
- 「Best-of-N selects the single output with the highest confidence score.」〔§Aggregation strategies leveraging additional compute〕
  **可用于支持**：每题采样64次；多数投票取最常见答案，加权投票按零样本提示得到的置信度加权，Best-of-N选择单个最高置信度输出；文中实验Best-of-N最高。
- 「Among these methods, best-of-N consistently achieved the highest accuracy.」〔§Aggregation strategies leveraging additional compute〕

**可用于支持**：每题采样64次；多数投票取最常见答案，加权投票按零样本提示得到的置信度加权，Best-of-N选择单个最高置信度输出；文中实验Best-of-N最高。

### 提升幅度口径

- 「the three methods improve performance by 15% to 25% compared to just using a single attempt.」〔§Aggregation strategies leveraging additional compute〕

**可用于支持**：正文写15%到25%，未明示相对增长或百分点；图示是约0.52至0.67/0.70/0.78的绝对准确率，保留曲线与原句，不把口径混为相对提升。

### 逐题稳定性分布

- 「over all 1,266 tasks in the BrowseComp benchmark, using 64 trials per question」〔§Distribution of pass rates〕
  **可用于支持**：1266题每题64次：Deep Research对16%题全对，对14%题全错；这不是总体准确率16%或86%。
- 「Deep Research perfectly solved 16% of the tasks (100% pass rate) but failed entirely on 14% (0% pass rate)」〔§Distribution of pass rates〕

**可用于支持**：1266题每题64次：Deep Research对16%题全对，对14%题全错；这不是总体准确率16%或86%。

### 发现与验证能力分离

- 「we conducted a follow-up by prompting the model with the ground-truth answer and asking it to locate supporting web evidence. In most cases, the model succeeded」〔§Distribution of pass rates〕

**可用于支持**：对从未答对的子集给出金标后查找网页证据，大多数成功；这是诊断而非正常评测成绩，支持难在无指导搜索的解释。

### 基准范围

- 「While BrowseComp does not aim to measure performance on common queries, it measures the ability to find a single targeted piece of information」〔§Conclusions〕

**可用于支持**：目标是查找单一难找信息，不测常见查询整体表现。

### 评测污染控制

- 「to help prevent leakage into foundation model training corpora or cheating by browsing agents when evaluated on this benchmark.」〔§Footnotes〕
  **可用于支持**：作者请求不要公开传播题目并放置canary以便训练语料过滤、防止浏览直接拿到金标；这是原文方案说明，不是过滤已有效的证据。
- 「to make it easier to filter out our benchmark from training corpora and prevent models from directly retrieving the ground-truth answers when solving problems in this benchmark.」〔§Footnotes〕

**可用于支持**：作者请求不要公开传播题目并放置canary以便训练语料过滤、防止浏览直接拿到金标；这是原文方案说明，不是过滤已有效的证据。

## 素材的可用边界

- 2025年的发布文章，未验证今日模型或题库版本；本文没有披露模型全部运行参数、单题成本和统计显著性。
- 人工退出条件原句写“if they could solve it within two hours”，与“标为无法解出”语义相冲突，疑似漏写not。保留原句，不改成已确认规则；详见 [review.md](../../review.md)。全量1266与人工验证1255相差11题的原因未说明。
- 聚合收益正文写“15% to 25%”，没有明确相对百分比还是百分点。读图呈现约15至26个百分点的绝对差，只是近似读图推算，不能把它写成精确实测新指标。
- 短答案原意为“原则上单一正确答案”；86.4%仅是已解出题的答案一致比例，并不证明其余金标全错或全部可靠。
- 脚注说明canary用于语料过滤与防答案泄漏，没有证明污染已经被排除。五个展示例按原页完整存于raw；本次未下载全部题库，也未运行基准。
- 原文及5个示例、封面、6张图均已采集。页面导航中的Loading与重复目录是站点壳文字，不作为知识。元数据与完整哈希链接到只读raw。
