---
type: source
title: AI产品经理知识星球第6章：规划执行分离、任务规范与分层评测
source_path: raw/articles/AI产品经理知识星球/第06章_实操案例/6.7_Top_Agent与Tool_Agent协同架构.md
sha256: c4c41cec601c471d1397fa60a6c0ef831dde09a0df2f94fd79e4e4bc61bcdd31
material_type: 课程总结
reliability: 结构化原文
ingested_at: 2026-10-24T00:00:00+08:00
status: ingested
tags: ["Agent", "任务调度", "Task Spec", "分层评测", "课程资料"]
---

# AI产品经理知识星球第6章：规划执行分离、任务规范与分层评测

> Top Agent负责规划调度、Tool Agent负责动作执行和反馈；股票示例与电商地址修改评测是两个案例，声明的并行/重试/监控须与代码实现及真实业务终态分别核验。

## 核心观点

原文指出冗余查询、可并行却串行、错参、固定调度和黑盒，提出Top分解/DAG/调度/控制与Tool参数校验/执行/反馈。记忆/缓存、验证与反馈是需求动机，不能因架构名就认为示例已实现。AutoGPT快速简单原型vsLangGraph复杂/显式状态是课程定性建议，未核当前产品。

股票流程查询价格、新闻、情感后生成建议。代码价格固定245.6/5.3%/7800亿，新闻搜索异常返回固定Tesla财报文本；这是正常字符串返回被包装成COMPLETED，没有标注模拟来源。情感依赖news，不能把文案“三任务并行”套成独立同时执行；无真实市场数据与投资结论。

TaskNode保存id/tool/type/params/dependencies/priority/max_retries/timeout/is_critical/status/result；ToolExecutionResult保存工具名/状态/结果/PerformanceMetrics/错误/优化建议/retry_count。SystemState保存DAG/队列/完成失败字典/系统负载/可用工具/历史/业务数据/控制流。枚举定义不等状态迁移已接通。

源码dynamic_dispatch只从PENDING选依赖均在completed_tasks的任务，按(priority,-timeout)排序、load>.8优先critical；一次返回一个，execute_next_task同步调用一个，无并行执行器。依赖注入只处理整个字符串{{news_data}}/{{stock_data}}，未知key空串，不是递归模板或通用任务输出绑定。

失败分支置RETRYING但调度仅收PENDING，pending检测却计RETRYING，可出现未重试就all_tasks_completed。retry_count在结果对象递增，若重新执行返回新结果默认0，也无跨尝试累加。TaskNode.timeout存了但没有超时执行约束；Source写“重试/并行”不证明代码具备。

每个工作流节点新建TopAgent和MonitoringDashboard，任务面板/工具execution_history未跨节点持久化，history未append而默认成功率1。成本.01/内存10/模拟延迟.5/5秒100MB建议、load.3、error_count>3均示例，非测量；报表新建看板可能空，按完成任务数给完整性等级也不是证据质量。

电商地址修改图：User→Router→SlotMgr补订单/地址→规范Task Spec→Sub-agent二次确认→校验订单前置条件→Tool API→订单系统写入→成功回执。拒绝已发货走解释/人工，超时限流走稍后/可接人工。图只给操作顺序，不含真实鉴权、重复写/事务/回滚合同；预计24小时生效为图示话术，不是接口SLA。

Task Spec含intent/tool/required_slots/optional_slots/preconditions/confirm_required/risk_level。金标由人工/日志回放/LLM辅助生成而仍须核验；槽位缺失与需确认不同，不能以字段齐就跳过二次确认。正文PAID/PACKING与图未发货/回退校验/格式校验描述不等一套完整状态机。

E1原始Query→Task Spec看路由/槽位/歧义与误路由；E2固定金标规范→工具名参数/前置业务规则/闭环与拒绝原因/P95；E3同任务多说法→成功/拒绝/兜底一致并归因。≥95/90/93/90%为课程目标，未给分母/样本实测，不拿全链路失败直接归给Sub-agent。

调度依赖见 [[任务DAG的依赖就绪调度与并行汇总]]，现有 [[多Agent工具任务调度与降级方法]] 补源码反例；任务规范机制见 [[路由与执行之间的任务规范契约]]；按层构造测试见 [[路由执行与端到端回放的分层评测方法]]。两种具体参考案例各在股票和地址修改方案，互不拼成同一上线系统。

整体业务任务拆解入口见 [[AI产品实操案例中的Agent方案拆解方法]]；本节的股票演示、地址修改与E1/E2/E3各自保留证据边界。

本篇知识入口：[[路由与执行之间的任务规范契约]]、[[任务DAG的依赖就绪调度与并行汇总]]、[[Agent评测的任务、轨迹与结果]]、[[多Agent工具任务调度与降级方法]]、[[路由执行与端到端回放的分层评测方法]]、[[AutoGPT与LangGraph的编排选型]]、[[股票信息采集与情感分析的规划执行方案]]、[[订单地址修改的槽位确认与规则分流方案]]。

## 证据摘录

- 「1、经常出现的问题：决策和执行混在了一起：」〔第 7 段「1、经常出现的问题：…」〕
  可用于支持：调用频繁/错序/延迟与不可定位。

- 「Top Agent 负责战略层工作，包括任务分解、调度决策和流程控制；Tool Agent 负责具体工具调用、参数校验和结果反馈。」〔第 18 段「Top Agent …」〕
  可用于支持：规划调度与工具执行反馈分开。

- 「- AutoGPT：适合快速原型和简单任务，上手快、可控性差。」〔第 29 段「- AutoGPT：…」〕
  可用于支持：仅课程定性未核当前。

- 「- LangGraph：适合复杂任务和生产环境；决策与执行节点显式分离，支持状态传递、反馈、条件分支、并行、重试和可视化流程。」〔第 30 段「- LangGrap…」〕
  可用于支持：列出的能力不能证明样例已接通。

- 「用户问：“特斯拉最近表现如何，值得买入吗？”」〔第 32 段「用户问：“特斯拉最近…」〕
  可用于支持：价格新闻情感的教学分析，不做投资判断。

- 「class TaskStatus(Enum):」〔第 73 段「class Task…」〕
  可用于支持：定义6种枚举不等都可调度。

- 「class ToolExecutionResult:」〔第 91 段「class Tool…」〕
  可用于支持：状态结果性能错误和重试计数。

- 「class TaskNode:」〔第 101 段「class Task…」〕
  可用于支持：依赖优先级超时等字段非实际执行保证。

- 「class SystemState(TypedDict):」〔第 113 段「class Syst…」〕
  可用于支持：DAG/完成失败/负载/数据/控制流。

- 「return 0.01  # 基础成本估算」〔第 174 段「return 0.0…」〕
  可用于支持：常量非账单。

- 「return 10.0  # MB」〔第 176 段「return 10.…」〕
  可用于支持：常量非测量。

- 「if not self.execution_history:」〔第 178 段「if not sel…」〕
  可用于支持：空历史默认1，未见append，非真实成功率。

- 「return f"{ticker} 过去7天平均价格为 245.6 美元，上涨 5.3%。市值约7800亿美元。"」〔第 196 段「return f"{…」〕
  可用于支持：所有ticker复用硬编码价格。

- 「# 降级到模拟数据」〔第 207 段「# 降级到模拟数据…」〕
  可用于支持：固定文本未携来源标记，被返回成功。

- 「def plan_tasks(self, user_question: str) -> List[TaskNode]:」〔第 238 段「def plan_t…」〕
  可用于支持：LLM生成DAG失败退固定TSLA计划，无schema/环验证。

- 「def dynamic_dispatch(self, state: SystemState) -> Optional[TaskNode]:」〔第 317 段「def dynami…」〕
  可用于支持：单个任务选择不是真并行执行器。

- 「if task.status == TaskStatus.PENDING:」〔第 322 段「if task.st…」〕
  可用于支持：不接RETRYING，需保源码边界。

- 「ready_tasks.sort(key=lambda t: (t.priority, -t.timeout))」〔第 333 段「ready_task…」〕
  可用于支持：priority升序timeout降序，无实际超时取消。

- 「def _process_task_params(self, params: Dict[str, Any], state: SystemState) -> Dict[str, Any]:」〔第 362 段「def _proce…」〕
  可用于支持：只识别整串双花括号的两业务key。

- 「def should_retry_task(self, task: TaskNode, result: ToolExecutionResult) -> bool:」〔第 380 段「def should…」〕
  可用于支持：限制判断与真正重入状态未接通。

- 「if state["error_count"] > 3:」〔第 400 段「if state["…」〕
  可用于支持：计数阈值不是错误率。

- 「self.task_metrics[task_id] = result」〔第 435 段「self.task_…」〕
  可用于支持：attempt总计与latest结果混合，跨节点新建不持久。

- 「def execute_next_task(state: SystemState):」〔第 480 段「def execut…」〕
  可用于支持：每轮newTopAgent，执行单任务后写状态。

- 「next_task.status = TaskStatus.RETRYING」〔第 517 段「next_task.…」〕
  可用于支持：调度只Pending，不保证retry真正发生。

- 「pending_tasks = [t for t in state["task_dag"] if t.status in [TaskStatus.PENDING, TaskStatus.RETRYING]]」〔第 528 段「pending_ta…」〕
  可用于支持：Retrying计未完但下一轮无可选，可能提前完成。

- 「def generate_final_report(state: SystemState):」〔第 531 段「def genera…」〕
  可用于支持：新看板无历史，不认源码展示为真实统计。

````text
- 「![地址修改 Sub-agent 时序图（source preview capture，完整图片边界）](../../assets/AI产品经理知识星球_实操案例/6.7-地址修改Sub-agent时序图-source-preview-capture.png)」〔第 632 段「![地址修改 Sub…」〕
  可用于支持：补槽/确认/前置检查/写入/拒绝异常。
````

- 「Router 出错属于调度错误；Sub-agent 出错属于执行错误」〔第 642 段「Router 出错属…」〕
  可用于支持：路由错误与执行错误分层。

- 「目标：验证 Router 能否把原始 query 转换成标准任务规范（Task Spec）」〔第 644 段「目标：验证 Rout…」〕
  可用于支持：原Query到规范，非工具实际调用。

- 「槽位及槽位状态、形式（JSON）、来源（人工标注/线上日志回放/半自动生成（LLM辅助））」〔第 660 段「槽位及槽位状态、形式…」〕
  可用于支持：人工日志半自动规范需审核，不把LLM生成当金标。

- 「评测指标：路由准确率 ≥95%，槽位补全率 ≥90%（还有其他比如：歧义澄清触发率、误路由率等）」〔第 676 段「评测指标：路由准确率…」〕
  可用于支持：95/90为目标非测量。

- 「评测维度：（1）工具调用正确率（接口名、参数是否匹配）；业务规则通过率（订单是否还在可修改状态，比如已发货→不允许改）；闭环率（调用完成后是否返回成功）；可解释拒绝率（拒绝时能否返回明确原因）……」〔第 679 段「评测维度：（1）工具…」〕
  可用于支持：固定任务评动作/业务规则/闭环/拒绝。

- 「失败样本样例：理想：该订单状态=已发货，此时必须返回“已发货订单不可修改”」〔第 681 段「失败样本样例：理想：…」〕
  可用于支持：业务拒绝不等系统执行失败。

- 「目标：验证Router改写不会破坏Sub-agent结果」〔第 686 段「目标：验证Route…」〕
  可用于支持：同规范多表达对齐成功拒绝兜底。

- 「评测指标：多表述一致性 ≥93%，端到端成功率 ≥90%。」〔第 689 段「评测指标：多表述一致…」〕
  可用于支持：93/90为课程目标。

- 「| E1：Router 层 | 原始 query 是否被正确路由并产出规范化任务 | 用户原始 Query（含多说法/错别字/上下文） | Task Spec：intent、tool、required_slots（值或缺失）、confirm_required | 路由准确率；必填槽位一次补全率；歧义澄清触发率；误路由率 | “订单123改地址到望京SOHO”→产出：intent=ModifyAddress、tool=modify_address、slots={order_id:123, new_address:...}。问政策类问题应不调用工具 |」〔第 693 段「| E1：Route…」〕
  可用于支持：金标槽位值或缺失，问政策不调用。

- 「| E2：Sub-agent 层 | 在稳定契约下是否正确调用工具并闭环 | Task Spec（金标或来自 Router） | 工具调用结果：函数名/参数完全匹配；业务规则校验通过/拒绝原因清晰；最终闭环状态 | 工具调用正确率；业务规则通过率；闭环率；可解释拒绝率；P95 时延 | 成功样本：可改状态→正确调用并成功；拒绝样本：已发货→明确拒绝；异常样本：三方API超时→重试/兜底 |」〔第 694 段「| E2：Sub-a…」〕
  可用于支持：P95、超时重试兜底需实际合同。

- 「| E3：端到端层 | Router 改写是否影响最终结果；多表述一致性 | 原始 Query（多种表述/噪声） | 与同一 Task Spec 的 E2 结果一致（成功/拒绝/兜底） | 多表述一致性；端到端成功率；错因归因（路由错/调用错） | 同一任务的 N 种表述均应走到同一工具与相同结果 |」〔第 695 段「| E3：端到端层 …」〕
  可用于支持：同任务多说法到相同结果并分错因。


## 原文配图

以下沿用原文配图与顺序；源图遮挡、截断及截图属性以raw记录为准，图片存在不代表图中结论已验证。

![地址修改 Sub-agent 时序图（source preview capture，完整图片边界）](../../raw/assets/AI产品经理知识星球_实操案例/6.7-地址修改Sub-agent时序图-source-preview-capture.png)

## 素材的可用边界

- 旧raw无门禁frontmatter，哈希c4c41cec601c471d1397fa60a6c0ef831dde09a0df2f94fd79e4e4bc61bcdd31与既有source一致，只有路径迁移；正文865行一图全读，复用已有OCR和语法审校，不冒充本轮全屏或运行。

- 未运行课程Python、加载env或调用模型/搜索/股票接口；样例第三方服务、模型与API变量仅源文字，不读取秘密。源码语法通过不证明并行/超时/重试/监控正确。

- 价格和新闻降级硬编码、性能占位与阈值无实测，任何Tesla新闻/收益/买卖判断均非当前事实；框架选型未核版本或当前能力。

- 源码PENDING/RETRYING不闭合、每节点重建TopAgent看板、无并行执行器/timeout约束/通用参数绑定；静态对读结论为INFERRED，不补改raw代码或声称跑出错误。

- 地址图是另一电商案例，未与股票代码共享同一数据或接口；二次确认、订单规则/异常可见，真实鉴权/幂等/更新生效和补偿合同未给。目标指标非实测、人工复核LLM辅助金标未说明程序。
