---
type: concept
title: 纷享销客客户声音Agent客户反馈归纳与报告机制
concept_type: 机制
status: draft
sources: [sources/纷享销客-客户声音Agent帮助页.md]
tags: [纷享销客, 客户声音Agent, 客户反馈归纳, 销售记录, 会议记录, 满意度报告]
---
# 纷享销客客户声音Agent客户反馈归纳与报告机制

> 将CRM销售记录与会议记录中的反馈归纳为管理报告和下一步建议；结论受源记录完整度约束。

## 是什么

这是帮助页描述的一种客户反馈分析机制：从销售记录和会议记录收集反馈，归纳共性问题与趋势，再为管理者生成客户声音报告和下一步建议。它表达的是CRM记录的归纳判断，不是客户原始证据，也不等同于会话中识别关键词后人工分类的质检流程。[客户声音Agent原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:11>) [客户声音Agent原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:12>) [客户声音Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:13>) [客户声音Agent原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:38>) [客户声音Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:39>) [客户声音Agent原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:40>)

## 有什么用

管理者可用报告浏览客户投诉、需求、意见及趋势，并进一步查看提及率、情感、风险和趋势维度，获得下一步处理方向。帮助页给出“最近一个月”以及“华东区销售团队”等请求示例，但这些示例不构成任意时间筛选、组织权限或数据范围均可用的保证。[客户声音Agent原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:12>) [客户声音Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:13>) [客户声音Agent原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:45>) [客户声音Agent原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:78>) [客户声音Agent原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:81>)

## 怎么运作

1. 输入：系统从销售记录/跟进动态读取最近互动、原话、情绪和竞品信号；会议记录可提供会议内容、讨论结论和行动建议。原文给出的对象标识为 `ActiveRecordObj` 与 `AIMeetingObj`。[客户声音Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:67>) [客户声音Agent原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:68>) [客户声音Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:72>) [客户声音Agent原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:74>)
2. 归纳：把零散记录汇总，提炼共性问题和趋势。原文没有披露具体分类模型、计算公式或证据抽取算法。[客户声音Agent原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:38>) [客户声音Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:39>)
3. 输出：形成客户声音、满意度或投诉报告，并给出下一步建议；报告文字说明包含整体分布，之后展开提及率、情感、风险和趋势。[客户声音Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:13>) [客户声音Agent原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:30>) [客户声音Agent原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:40>) [客户声音Agent原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:44>) [客户声音Agent原文，第 45 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:45>)
4. 配置：帮助页列出技能挂载、意图路由、Markdown正文、HTML展示版和数据覆盖摘要。数据覆盖摘要用于说明销售记录与会议记录的读取状态；页面没有提供具体界面入口和按钮顺序。[客户声音Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:51>) [客户声音Agent原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:53>) [客户声音Agent原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:54>) [客户声音Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:55>) [客户声音Agent原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:56>) [客户声音Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:57>) [客户声音Agent原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:91>) [客户声音Agent原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:92>) [客户声音Agent原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:93>)

### 截图中的单次报告示例

截图可见一份“最近30天全量销售记录”的演示报告，日期为2026-05-07至2026-06-06，示例数据列出50条销售记录、会议记录0条并标注对象不可用。报告呈现CEO/管理层视角、VOC五步闭环模板、六个声音维度和数据覆盖摘要；画面把置信度标为中等，并说明缺少会议数据、缺少客户原话交叉验证。截图展示的是单个示例报告，不能把其中的日期、计数、置信度或维度数量推广为产品固定指标。[客户声音Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:47>)

![报告演示截图可见日期、销售和会议记录覆盖状态、六类声音维度及置信度说明；这些数值属于截图示例。](../assets/fxiaoke-help/客户声音Agent/c556-image-01.png)

## 怎么用

若要了解帮助页所描述的机制，可从配置表确认文档列出的技能和意图路由，再核对正文输出、HTML展示及覆盖摘要设置；生成结果时同时检查覆盖摘要，确认销售记录与会议记录各自是否读取。若会议对象不可用或CRM记录不完整，报告范围和置信度应按实际覆盖情况解读。原文没有给出操作入口和按钮路径，不能据此补写具体配置步骤。[客户声音Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:51>) [客户声音Agent原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:53>) [客户声音Agent原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:54>) [客户声音Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:55>) [客户声音Agent原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:56>) [客户声音Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:57>) [客户声音Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:67>) [客户声音Agent原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:68>) [客户声音Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:72>) [客户声音Agent原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:74>) [客户声音Agent原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:91>) [客户声音Agent原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:92>) [客户声音Agent原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:93>)

## 适用场景

适用于管理者希望从CRM销售跟进和会议记录中查看近期反馈、共性问题、趋势及后续建议的场景。原文示例包括询问最近一个月、特定销售区域团队的客户声音；它未定义底层查询条件、组织数据权限和可用范围。[客户声音Agent原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:11>) [客户声音Agent原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:12>) [客户声音Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:13>) [客户声音Agent原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:78>) [客户声音Agent原文，第 81 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:81>)

## 容易混的点

“客户声音报告”是从CRM销售和会议材料归纳管理视图；[[商品词触发客户之声候选与人工分类]]讨论的是会话商品词触发候选后由人工分类，数据入口和处理目的不同。[[微伴客户之声分类识别质检与统计方案]]也属于另一产品的会话质检和统计场景，不能把其规则或步骤移作纷享销客客户声音Agent的功能。[客户声音Agent原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:38>) [客户声音Agent原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:40>) [客户声音Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:67>) [客户声音Agent原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:68>)

## 失效边界

- 结果质量依赖CRM销售记录和会议记录完整度；若会议对象不可用，报告覆盖会偏向销售记录。帮助页截图中的样例为销售50条、会议0条，但这是单次演示数据，不是统一的数据充足阈值。[客户声音Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:47>) [客户声音Agent原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:91>)
- 归纳结果属于推断，不能替代客户证据。截图说明样例缺少客户原话交叉验证，置信度为中等；原文未给置信度算法、最低样本数或提及率/风险计算口径。[客户声音Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:47>) [客户声音Agent原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:92>)
- 原始资料未提供具体入口和按钮；实际配置路径、权限和租户启用状态需另行核实。[客户声音Agent原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:53>) [客户声音Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:57>) [客户声音Agent原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:93>)

## 来源与证据

| 来源与位置 | 该来源提供的说法 | 置信度 |
|---|---|---|
| [客户声音Agent原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:11>) [客户声音Agent原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:12>) [客户声音Agent原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:13>) [客户声音Agent原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:38>) [客户声音Agent原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:39>) [客户声音Agent原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:40>) | 目标读者、输入归纳过程、报告和下一步建议 | EXTRACTED |
| [客户声音Agent原文，第 51 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:51>) [客户声音Agent原文，第 53 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:53>) [客户声音Agent原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:54>) [客户声音Agent原文，第 55 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:55>) [客户声音Agent原文，第 56 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:56>) [客户声音Agent原文，第 57 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:57>) [客户声音Agent原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:67>) [客户声音Agent原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:68>) [客户声音Agent原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:72>) [客户声音Agent原文，第 74 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:74>) | 帮助页配置项与数据对象 | EXTRACTED |
| [客户声音Agent原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/c556-客户声音-Agent/article.md:47>) | 报告界面及覆盖面板的视觉观察，数值仅作单例截图记录 | OBSERVED |

## 相关

- [[纷享销客-客户声音Agent帮助页]]：回查原文摘录和完整截图。
- [[纷享销客客户声音Agent]]：查看具名产品身份和来源时点。
- [[商品词触发客户之声候选与人工分类]]：区分会话关键词候选与CRM反馈归纳。
- [[微伴客户之声分类识别质检与统计方案]]：区分另一产品的会话质检与统计流程。
