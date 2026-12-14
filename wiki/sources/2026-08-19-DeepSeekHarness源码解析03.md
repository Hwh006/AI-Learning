---
type: source
title: DeepSeek Harness 源码解析三：Agent、Turn/Step 与 Session 重建
source_path: raw/Audio_transcript/2026-08-19-DeepSeek-Harness源码解析03-BV1AV856dEgg.md
sha256: e5668e9d88a1bd54cdec03ae667c5a076bc50e3e95357ad2c8465414ce980837
material_type: 课堂转写
reliability: 口语转写
ingested_at: 2026-10-11T02:58:58+08:00
status: ingested
tags: ["DeepSeek Harness", "Agent Loop", "Turn", "Step", "Session", "课堂转写"]
---

# DeepSeek Harness 源码解析三：Agent、Turn/Step 与 Session 重建

> AI架构师Leo的系列视频转写；保留原话及其使用边界。

## 核心观点

- Agent提供公共控制，Loop驱动运行，Session追加事实，Persistence负责真正保存；工厂与句柄让入口不依赖具体Loop。
- followup、steer、inject使用同一Inbox，区别是领取边界与是否唤醒。
- Turn在领取输入前打开，可有零个、一个或多个Step；Step包括一次模型请求及触发的工具批次，有工具不必然继续。
- 控制/协作事件和持久事实分别用于参与当前动作、跨进程读取历史。
- Surface压缩不改原始日志；请求重建需要消息历史和有效配置，头快照不必每Step重复。
- 持久化、Resume、稳定前缀Fork及Projection读取同一事实，职责不同。

## 证据摘录

- 「agent，它本身就是负责被操作的一个对象，agent的loop，他是负责推动的一个逻辑，session本身就是负责记录的一个信息」〔第 5 段「它是其他插件可以操作…」〕
  可用于支持：Agent是公共操作对象，Loop推进，Session记录，持久化独立。

- 「真正的agent loop去实现agent factory，启动的时候再调用set factory去注册到服务中心」〔第 5 段「它是其他插件可以操作…」〕
  可用于支持：Loop实现工厂，注册服务转交创建恢复。

- 「调用方会得到一个agent的header，里面既有agent，也有dispose，方便所有者停止并释放这一套运行的资源」〔第 6 段「然后注册服务会把工作…」〕
  可用于支持：调用方获得Agent与dispose释放入口。

- 「follow up是普通的下一轮输入，它进入到next turn队列，并唤醒空前的agent」〔第 6 段「然后注册服务会把工作…」〕
  可用于支持：下一轮队列且唤醒空闲Agent。

- 「如果agent正在运行，它会在最近的下一个step边界被领取，如果A正的空闲，它会启动新的TINJECT」〔第 6 段「然后注册服务会把工作…」〕
  可用于支持：活跃时下一个Step领取，空闲时开始Turn。

- 「它不会单独唤醒空闲的agent，它更适合插件补充模型的上下文，等下一次真正的唤醒输入到来的时候，一起进入请求」〔第 6 段「然后注册服务会把工作…」〕
  可用于支持：只补充上下文，不单独唤醒。

- 「他们共享同一个impulse，只是为了告诉loop，这条内容应该从哪一个边界进入，是否需要立即去唤醒」〔第 6 段「然后注册服务会把工作…」〕
  可用于支持：三种输入共享队列与驱动，只区分边界和唤醒。

- 「一个step就是一次模型请求，以及这次模型响应触发的工具执行」〔第 7 段「下一步我们就要分清t…」〕
  可用于支持：一次模型请求及响应触发的工具执行。

- 「turn，你没有step，比如说输入是被price step拒绝的，或者消息被重启是空的」〔第 7 段「下一步我们就要分清t…」〕
  可用于支持：拒绝或改写为空仍记录Turn，不发模型请求。

- 「为什么tn要先于领取打开，因为即使这时候输入被拒绝，系统也能用一个没有step的tn记录，这次尝试是怎样去结束的」〔第 8 段「再进入到agent …」〕
  可用于支持：领取输入前打开Turn以记录拒绝尝试。

- 「有工具调用不代表一定会进入到下一个step」〔第 8 段「再进入到agent …」〕
  可用于支持：有工具调用不必然继续下一Step。

- 「因为当工具执行以后，仍然会缺少一层模型请求，或者是这期间in boss收到新的next step的输入，当前的torn才会继续」〔第 8 段「再进入到agent …」〕
  可用于支持：仍有模型请求需要完成或新增next-step输入才继续。

- 「如果插件要参与正在执行的请求，就找所属的agent或者capability event，如果这个事实在进程重启以后仍然需要读取，就应该进入到session log」〔第 10 段「用户消息模型输出工具…」〕
  可用于支持：实时协作找Agent能力事件，跨进程回读进入Session。

- 「如果需要可回放的transcript，就应该读取session event event，而不是把leave agent event当成一个历史记录」〔第 10 段「用户消息模型输出工具…」〕
  可用于支持：可回放transcript来自Session而非Live事件。

- 「即使后续我们做上下文压缩，原始事件也不会被改写」〔第 10 段「用户消息模型输出工具…」〕
  可用于支持：压缩保留原始事件，Surface选择可见历史。

- 「通过surface替换关系，决定以后哪些消息继续对模型可见」〔第 10 段「用户消息模型输出工具…」〕
  可用于支持：替换关系决定后续模型可见消息。

- 「消息历史和request header合在一起，才构成了一个完整的模型请求」〔第 11 段「不是简单的把聊天列表…」〕
  可用于支持：历史与有效请求配置一起重建完整输入。

- 「并不会在每一个step里面，无条件的重复保存」〔第 11 段「不是简单的把聊天列表…」〕
  可用于支持：不是每个Step重复请求头。

- 「这个实例的第一次请求会追加resume header」〔第 11 段「不是简单的把聊天列表…」〕
  可用于支持：作者称恢复实例首次请求追加resume header，当前文档存在差异。

- 「并在flash检查点确认已经持久保存」〔第 12 段「日志里才出现新的完整…」〕
  可用于支持：持久插件写存储并以flush检查点确认，后端术语待核。

- 「PERSENTENCE会读取存储中的session header和事件日志，准备一个新的session对象，那agent group再建立新的live agent和作用域」〔第 12 段「日志里才出现新的完整…」〕
  可用于支持：Resume从旧日志创建新Session、Live Agent和Scope。

- 「folk会从一个已经结束的，torn的稳定事件边界选择一个前缀，再创建新的子session」〔第 12 段「日志里才出现新的完整…」〕
  可用于支持：Fork选择已结束Turn稳定前缀并创建独立子会话。

- 「父子关系作为原数据保存，但子session后续可以独立运行」〔第 12 段「日志里才出现新的完整…」〕
  可用于支持：子Session后续独立运行。

- 「projection和transer put以及telemetry都会读取session event，生成各自需要的状态，所以他们不会反过来决定模型的历史」〔第 12 段「日志里才出现新的完整…」〕
  可用于支持：Projection等读取事实，不能反向决定模型历史。

- 「tn在这里负责把一次工作进行收尾，step负责一次模型的往返请求，它两者是一个同义词」〔第 7 段「下一步我们就要分清t…」〕
  可用于支持：明确讲区别后出现同义词断言，暂不接受该断言。

- 「如果响应里包含工具调用，不会把它交给to run time」〔第 8 段「再进入到agent …」〕
  可用于支持：工具调用转交句有否定噪声，结合整体流程与官方文档待核。

- 「session它的核心，首先是内存中的颈椎加热值，然后真正写入到JASON或者SCLAT，或者其他的这种数据库里面去的，是由独立的PERSENTENCE这个插件负责的」〔第 5 段「它是其他插件可以操作…」〕
  可用于支持：Session核心先是内存追加日志，实际写存储由独立Persistence负责。

- 「边界事件，比如说turn start，step start以及end，他们也说明运行结构和结束原因，但不会直接成为模型本身的消息」〔第 10 段「用户消息模型输出工具…」〕
  可用于支持：TurnStep边界说明结构和结束原因，不直接成为模型消息。

- 「最新的request header，它保存是provider model，调用配置system m promise和two schema」〔第 11 段「不是简单的把聊天列表…」〕
  可用于支持：作者将provider model调用配置提示和工具Schema归到有效头，当前文档职责细分有差异。

- 「只有provider model和system promote，工具定义或者调用配置发生变化才追加change header」〔第 11 段「不是简单的把聊天列表…」〕
  可用于支持：后续只有模型和输入配置变化才追加change header，不是每Step重复。

## 关键概念

- [[DeepSeek Harness]]
- [[智能体运行时的组装执行与记录]]
- [[智能体输入队列与唤醒边界]]
- [[会话事件日志与派生视图]]
- [[插件化智能体运行设计方案]]
- [[Agent输入调度与会话分支核对方法]]

## 素材的可用边界

素材是机器转写，EXTRACTED仅表示作者讲过。Leaf header、VERIDODO、存储后端名称与“连续的三个序号”无法唯一还原，不登记为API、字段或后端支持清单。agent group/rop按上下文理解为Agent Loop，in boss为Inbox，price step为pre-step，folk为fork。摘录不改字。作者前后区分Turn和Step，却说“它两者是一个同义词”；工具转交句出现“不会”，均保留待核，机制采用整段一致语义。

视频把流式track及resume header作当时的讲解，不能据此承诺每个实时增量持久化或恢复必追加头；[当前官方架构文档](https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/master/docs/architecture.md)有不同细节，差异在会话概念页及review.md明确保留。材料无吞吐、延迟、持久化事务、自动重试幂等和运行测试数据。

## 原文

原文件：`raw/Audio_transcript/2026-08-19-DeepSeek-Harness源码解析03-BV1AV856dEgg.md`。原文与附件逐字节相同；原文只读。视频：[原视频](https://www.bilibili.com/video/BV1AV856dEgg/)。
