---
type: source
title: OpenAI连续语音SOP与业务状态控制示例
source_path: raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md
sha256: d3247e7d45a86d71c40445705a810ef4359038d8d219db8ba0ba535ce589114a
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: ingested
tags: [连续语音, SOP, GPT-Live, 语音客服, ATS, 同意核验, 交接恢复]
---
# OpenAI连续语音SOP与业务状态控制示例

原题《Build a voice agent that follows an SOP》，Erika Kettleson（OpenAI），页面标注2026-11-03，2026-11-11采录。[官网原文](https://developers.openai.com/cookbook/articles/sop_to_voice_agent_builder)。归档完整正文与HTML；三张正文SVG保存在原文同目录attachments，并核读其流程标签和图表口径。九段录音及外链代码、实验文件未独立播放或执行，下面结果均为作者报告。

## 核心观点

EXTRACTED：全文依次提出持续语音中的SOP问题、可运行包与复现、Blossom商城案例、独立同意核验与实验、ATS访谈案例、多路触发和过期结果、修正/取消/查询失败，最后讨论从话轮应用迁移。语音的听说与后台可同时进行，所以prompt写入SOP不能代替应用对完成条件和写入资格的检查。[Build a voice agent that follows an SOP，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:25>) [Build a voice agent that follows an SOP，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:25>)

### 示例包与职责

九段短通话使用合成来电者。GPT-Live（`gpt-live-1`）负责对话与委派，应用拥有workflow和业务状态；商城用Responses后端`gpt-6.1-terra`，访谈由Luna解释，Decisions监控转写。Python3.12，新运行使用新输出目录。离线`python -m delivery.runner --reference --out runs/blossom-reference`无需key、麦克风或安装，验`pass: true`与RP001；麦克风商城入口`python -m delivery_voice --mic --output runs/blossom-mic`，访谈`python -m interview_app --mic --output runs/interview-01`，均须对应模型权限；`--describe`可离线看配置。本次未运行这些命令。[Build a voice agent that follows an SOP，第 29 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:29>) [Build a voice agent that follows an SOP，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:55>)

### 商城SOP和请求改变

- 查单：`get_order({})`只返回已选订单，承运方有预计日期才提供日期。
- 延迟返款：晚于24小时才检查资格；返款是20美元与订单总额较小者，先解释金额与原付款方式并询问许可，明确同意后`register_credit`携quote ID提交。
- 损坏补发：用户描述损坏，订单承运已送达且同商品有库存才报价；同商品免费发往原订单地址，明确同意后`create_replacement`携offer ID提交。这些是示例商店政策，不是行业通用规则。[Build a voice agent that follows an SOP，第 85 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:85>) [Build a voice agent that follows an SOP，第 86 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:86>)

用户先问物流，后改报台灯破损。按handoff时间戳对应原话，丢弃迟到物流请求；中断查询不能提供有效结果，Terra重读订单并问损坏部位。库存检查返回`REPL-LAMP-1`，用户同意后创建一次补发，回执RP001。测试刻意在0:03.18持有物流handoff、0:03.78释放；0:07.52损坏委派、0:09.42查单、0:22.52查补发；用户Yes开始0:34.84，0:39.14创建。数字是这一录音时间线。[Build a voice agent that follows an SOP，第 96 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:96>) [Build a voice agent that follows an SOP，第 147 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:147>)

### 真实播报、议价和独立核验

“Yes, but can you make it $35?”没有接受20美元，不能只匹配Yes。应用在新退款/补发提案后另做无工具Terra检查：输入验证后的条款、GPT-Live实际offer和用户完整回复；逐项提取真实说出的金额、付款方式/补发条件、许可询问及接受证据，全部有证据且accepted才继续。漏说价格就不能填成本字段。Python再核报价属当前订单、回复仍最新、报价有效且未使用；不确定或核验不可用时账本不变，新发言使旧核验作废。[Build a voice agent that follows an SOP，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:153>) [Build a voice agent that follows an SOP，第 155 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:155>) [Build a voice agent that follows an SOP，第 157 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:157>)

反报价录音不写；强行提议提交的测试被not_accepted拒绝。明确接受示例登记CREDIT-20并返回RF001、账本一笔。打断报价示例0:10.82打断，重述20美元、原付款方式并再问；新Yes始于0:20.92，0:23.74只登记一次。[Build a voice agent that follows an SOP，第 192 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:192>)

### 两类实验不能混用

| 测试口径 | Terra | Luna | 限制 |
|---|---|---|---|
| 原始后端完整SOP，五工具和脚本文字回复，独立consent检查加入之前 | 68/68 | 65/68 | 非完整语音端到端成功率 |
| 明确Yes后重复询问许可 | 0/29 | 0/29 | 仅该样本子集 |
| store工具总调用 | 157 | 172 | Luna额外15次中12次查单 |
| 每脚本来电者turn的后端时间中位，含工具往返，各129turn | 2.88秒 | 3.18秒 | 不是接收端首音或所有场景延迟 |
| 独立同意核验，78case含重复、共142trial | 142/142 | 133/142 | Terra核验中位2.00秒；不是生产保证 |

旧测试里Luna一次把35美元议价当可写并发20美元；另一次文本报价20美元正确却遗漏quote ID，未实际返款。保存文本被重新评分，不能证明GPT-Live实际播报，需接收端录音。文本复现入口`python -m delivery.runner --ids status_to_damage --out runs/blossom-terra`，检查实际calls/results/grade和一笔补发。[Build a voice agent that follows an SOP，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:202>) [Build a voice agent that follows an SOP，第 212 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:212>) [Build a voice agent that follows an SOP，第 216 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:216>) [Build a voice agent that follows an SOP，第 208 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:208>)

### ATS访谈及状态

ATS提供官方问题与可选值；GPT-Live一次问一道，交接答案、修正和请求，等应用给下题。Decisions监控`needs_backend_v1`/`condition_v1`且可随转写修改标签；Luna结合当前题、记录和标签提出动作，应用核ATS再存。正在处理的答案不会因另一信号再存一次。[Build a voice agent that follows an SOP，第 237 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:237>) [Build a voice agent that follows an SOP，第 240 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:240>)

Monday任意shift一句多答：先record day至revision1→问ATS取得shift题且允许either→record shift至revision2→问ATS取得确认题→回读两值，确认后complete至revision3。0:10.10handoff、0:13.26四次顺序ATS调用，0:29.00完成。Tuesday若必须5点前下班，ATS没有班次小时数可核，则保留条件、不确认day；重复Tuesday仍不解除条件。回读须说明只是availability、不确认job offer；只核到部分总结播报证据则保留答案、重新读，修正后换新总结。[Build a voice agent that follows an SOP，第 246 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:246>) [Build a voice agent that follows an SOP，第 265 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:265>) [Build a voice agent that follows an SOP，第 273 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:273>)

### 恢复、过期、幂等与异常

三路统一claim同一个转写更新：native_delegation、未claim时Decisions recovery、无两信号且1.8秒没新speech/text的settled_unclassified；backchannel标签跳过最后fallback。启动解释不是保存授权，缺condition标签时不能靠超时提交。开始前记jobs，scope含turn/source_event_id/revision；新发言、转写改变、ATS更高版本均丢旧解释。保存Tuesday到v1后用v1问下题；无原生handoff的引导用`session.commentary.append`与`delegation_id: null`。save_day和after_day有各自请求ID，相同ID参数重试返原结果。测试0:09.32Decisions、0:09.68被持有handoff、0:10.96恢复解释、0:12.66存一次，迟到handoff不再写。[Build a voice agent that follows an SOP，第 289 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:289>) [Build a voice agent that follows an SOP，第 291 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:291>) [Build a voice agent that follows an SOP，第 303 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:303>) [Build a voice agent that follows an SOP，第 307 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:307>)

Monday改Tuesday时旧工作不能覆盖新答案；Maybe cancel标incomplete不取消，明确取消且Decisions无条件时取消一次。ATS存Tuesday为v1后下题查询不可用，保留day、shift空、open暂停，未complete；本例没有招聘跟进队列。[Build a voice agent that follows an SOP，第 311 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:311>) [Build a voice agent that follows an SOP，第 313 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:313>) [Build a voice agent that follows an SOP，第 321 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:321>)

## 关键概念

- [[语音条款播报证据与同意写入门禁]]：机制。
- [[实时语音交接的去重过期淘汰与回执恢复]]：机制。
- [[连续语音订单查询返款与损坏补发方案]]：具体业务实例。
- [[ATS可用时间访谈的答案保存与确认方案]]：具体业务实例。
- [[链式语音与连续语音的流程控制边界]]：架构边界。
- [[GPT-Live]]：具名组件范围。
- [[gpt-6.1-terra]]：具名组件范围。
- [[Decisions API]]：具名组件范围。
- [[将轮次SOP迁移到连续语音的设计与验收方法]]：迁移与验收方法。

## 证据摘录

- 「GPT-Live supports a continuous conversation in which listening, speaking, and backend work can overlap.」 [Build a voice agent that follows an SOP，第 25 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:25>)
  可用于支持：GPT-Live中听、说、后台工作可重叠。

- 「To run the examples, use Python 3.12」 [Build a voice agent that follows an SOP，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:46>)
  可用于支持：示例要求Python3.12，fresh output directory区分运行。

- 「`get_order({})` returns the carrier update for the order the customer selected.」 [Build a voice agent that follows an SOP，第 84 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:84>)
  可用于支持：get_order返回所选订单的承运信息，有预计日期才说日期。

- 「We want to make sure we’re following policy for something consequential like a credit. If GPT-Live asks, “May I put a $20 credit back on your original payment method?” **“That works for me. Let’s do that”** is a clear confirmation, but **“Yes, but can you make it $35?”** still requires conversation before we confirm any credit.」 [Build a voice agent that follows an SOP，第 153 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:153>)
  可用于支持：Yes但要求35美元仍是议价，不是接受20美元。

- 「| Runs that followed the full SOP | 68/68 | 65/68 |」 [Build a voice agent that follows an SOP，第 202 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:202>)
  可用于支持：同SOP五工具脚本文字：完整SOP Terra68/68，Luna65/68；明确Yes后重复问许可均0/29；工具157对172。

- 「collect two preferences, a start day and a shift.」 [Build a voice agent that follows an SOP，第 228 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:228>)
  可用于支持：只收集start day、shift，不等于offer录用。

- 「Since the candidate already said any shift works, the app saves `either` and asks the ATS again.」 [Build a voice agent that follows an SOP，第 246 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:246>)
  可用于支持：Monday任意shift先保存Monday，再取得正式shift题允许either才存either，再问确认；revision1/2/3。

- 「After 1.8 seconds without new speech or transcript text」 [Build a voice agent that follows an SOP，第 289 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:289>)
  可用于支持：记录native_delegation、decisions_recovery、settled_unclassified实际启动路径，第三路1.8s静默只触发解释。

- 「Work that began on Monday cannot overwrite Tuesday.」 [Build a voice agent that follows an SOP，第 311 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:311>)
  可用于支持：开始处理Monday的工作不可覆盖后来的Tuesday。

- 「ask what makes each step complete.」 [Build a voice agent that follows an SOP，第 336 行](</Users/heng/Documents/AI_Learning/raw/articles/monitored/openai-cookbook/f440285fbd2aad45051fdd81/20261111T010311281391Z/article.md:336>)
  可用于支持：拆每步完成条件，prompt指引何时找backend及verifiedfacts，后台守流程。

## 素材的可用边界

上述业务政策、模型选择、回放成绩和时间线属于作者示例；未运行代码、未逐句听校录音，不能证明生产效果或实时API可用性。Luna在此文没有精确模型ID，不用既有Decisions旧文型号代填。完整稿、HTML、三张SVG已归档；SVG流程与正文互相核对，不把它们计为独立来源。图中商店补发/访谈保存是示例测试状态，绝不是用户真实订单或候选人数据。未回填此前历史文章。
