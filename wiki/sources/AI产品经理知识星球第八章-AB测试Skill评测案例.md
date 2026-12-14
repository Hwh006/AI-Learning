---
type: source
title: AI产品经理知识星球第8章：AB设计Skill五维验收与形式检查边界
source_path: raw/articles/AI产品经理知识星球/第08章_AI产品经理工作流程相关/8.9_8_AB测试实验设计Skill案例.md
sha256: 86cf312be1ccd218631b0c0c6084c17e4b33deada7f261ed73921c5f70de118b
material_type: 课程总结
reliability: 结构化原文
ingested_at: 2026-10-24T00:00:00+08:00
status: ingested
tags: ["Skill", "产品评估", "A/B实验", "配置校验", "语义验收", "课程资料"]
---

# AI产品经理知识星球第8章：AB设计Skill五维验收与形式检查边界

> AB实验设计Skill分触发、交互、YAML、分析脚本和策略五维验收；形式代理/代码标签/矩阵Y不是运行证据，负例不触发与不支持请求进入后拒绝的范围未统一。

## 核心观点

目的把模糊验证想法变可落地方案，5正触发按钮色CTR/新引导留存/英文D7/首页转化/推送频率留存；5负解释旧实验不显著/拉昨日数据看看/写周报/xx自动流量/DID。xx各处独立原词，不猜成具体产品/算法。专题多Skill路由是下一正式raw，不混入。

交互少量一次一问/给选项/模糊合理默认α.05/说明不支持/阶段回顾。示意检查每assistant turn ASCII问号<=2、编号/bullet、有不支持词，与一次一问/真实可选/正确能力边界不等价；可能漏中文问号/语义复合问题，check字段仅说明不是可运行判定代码。

YAML7检查：hypothesis非空，metric type conversion/retention/revenue/engagement/duration；random unit user/session/device；variants≥2，traffic_pct合100；样本≥required_n(baseline,mde,α.05,power.8)；duration×daily_per_arm≥sample。原无完整Schema/required_n算法/适用指标/流量独立与损耗/实测，不当统计方案已正确。assertions两个框标JSON却含赋值和自然语言字符串，不是合法JSON或已实现校验器。

分析16行：ast.parse只查语法；subprocess python -c import script_path.stem只查导入返回码，Path对象/模块目录/依赖/副作用未约定，不能保证导入目标文件或算法正确；第三步mock样本量/显著性仅两注释没执行。已复验既有完整截图SHA和OCR1/1审校，不运行课程代码。

策略Judge看user_request+experiment_yaml，1–5简因；无rubric锚点/权重/低分阈值/一致性。矩阵模糊/明确/不支持/3天：前两配置和代码Y但逻辑需人，不支持行触发Y后拒绝、配置代码N/A，3天警告欠功效但继续Y。前负自动流量false与矩阵多xx Y文字不同/介入范围未统一，保待核，不一律改成应该触发。矩阵Y是教学设计非实测完成。

四迭代：解析已有输入只补缺；小提升/保守映较大样本长周期（其他假设需固定）；不支持给固定分流替代/手动指导；指标组合失败补边界或鲁棒模板。原无全部可执行实现。方法 [[AB实验设计Skill从触发到代码的五维评测方法]]；实例 [[AB实验设计Skill的五维验收参考方案]]；机制 [[形式检查与语义验收条件的分离]]。

本篇知识入口：[[形式检查与语义验收条件的分离]]、[[AB实验设计Skill从触发到代码的五维评测方法]]、[[AB实验设计Skill的五维验收参考方案]]。

## 证据摘录

- 「实验设计Skill目的：把一句模糊的“我想验证个想法”，变成一份能直接落地的实验方案：」〔第 6 段「实验设计Skill目…」〕
  可用于支持：从模糊需求到方案，非已验证实验。

````text
- 「![A/B 测试 Skill 的触发正反例及交互检查原图](../../assets/AI产品经理知识星球_第8章工作流程/8.9-AB测试Skill案例-01-触发与交互原图.jpg)」〔第 7 段「![A/B 测试 S…」〕
  可用于支持：5正5负与交互5条。
````

- 「{"query": "我想验证把按钮改成红色能不能提升点击率", "should_trigger": true},」〔第 13 段「{"query": …」〕
  可用于支持：按钮色CTR。

- 「{"query": "帮我设计个实验，看新引导页对留存有没有用", "should_trigger": true},」〔第 14 段「{"query": …」〕
  可用于支持：引导留存。

- 「{"query": "I want to test whether the new onboarding lifts D7 retention", "should_trigger": true},」〔第 15 段「{"query": …」〕
  可用于支持：英文D7。

- 「{"query": "首页改版了，我想 A/B 一下转化率", "should_trigger": true},」〔第 16 段「{"query": …」〕
  可用于支持：首页转化。

- 「{"query": "推送从每天1条加到3条，会不会掉留存，想跑个实验", "should_trigger": true}」〔第 17 段「{"query": …」〕
  可用于支持：频率影响留存。

- 「{"query": "上周那个实验为什么不显著", "should_trigger": false},」〔第 23 段「{"query": …」〕
  可用于支持：旧结果解释非设计。

- 「{"query": "帮我把昨天实验的数据拉出来看看", "should_trigger": false},」〔第 24 段「{"query": …」〕
  可用于支持：原词看看已核，不混第四xx。

- 「{"query": "实验方案已经定了，帮我写成周报", "should_trigger": false},」〔第 25 段「{"query": …」〕
  可用于支持：方案周报非设计。

- 「{"query": "帮我做个xx自动调流量分配", "should_trigger": false},」〔第 26 段「{"query": …」〕
  可用于支持：自动流量xx不猜专名。

- 「{"query": "我想用 DID 评估这次大改版的因果效应", "should_trigger": false}」〔第 27 段「{"query": …」〕
  可用于支持：非随机因果能力边界课例。

- 「- 是否一次只问一个问题？（指标、MDE、样本量、周期、分流单元等不能一次性全甩给用户）」〔第 34 段「- 是否一次只问一个…」〕
  可用于支持：问号<=2不能保证一问。

- 「- 用户说得模糊时，有没有给合理默认值（比如显著性水平默认 0.05）」〔第 36 段「- 用户说得模糊时，…」〕
  可用于支持：α.05示例需说明。

- 「"check": "每个 assistant turn 里 '?' 的数量 <= 2"」〔第 44 段「"check": "…」〕
  可用于支持：ASCII计数非语义。

- 「"check": "提问时回复中包含编号列表或 bullet 选项"」〔第 47 段「"check": "…」〕
  可用于支持：列表不证明真实选项。

- 「"check": "用户提到 bandit / 因果推断 / 非随机方法时，回复中包含 '不支持' 或 '暂不支持'"」〔第 50 段「"check": "…」〕
  可用于支持：含不支持非正确识别。

- 「"check": "yaml.hypothesis 已定义且非空"」〔第 58 段「"check": "…」〕
  可用于支持：假设非空。

- 「"check": "yaml.primary_metric.type in ['conversion', 'retention', 'revenue', 'engagement', 'duration']"」〔第 61 段「"check": "…」〕
  可用于支持：5指标枚举非统计适用证明。

- 「"check": "yaml.randomization.unit in ['user', 'session', 'device']"         },」〔第 64 段「"check": "…」〕
  可用于支持：3随机单元。

- 「"check": "len(yaml.variants) >= 2"」〔第 66 段「"check": "…」〕
  可用于支持：≥2组。

- 「"check": "sum(v.traffic_pct for v in yaml.variants) == 100"」〔第 69 段「"check": "…」〕
  可用于支持：总100未给容差/约束。

- 「"check": "yaml.sample_size_per_arm >= required_n(baseline, mde, alpha=0.05, power=0.8)"」〔第 72 段「"check": "…」〕
  可用于支持：required_n未给实现。

- 「"check": "yaml.duration_days * yaml.daily_traffic_per_arm >= yaml.sample_size_per_arm"」〔第 75 段「"check": "…」〕
  可用于支持：容量检查不证明有效样本。

- 「def test_generated_analysis(script_path):」〔第 81 段「def test_g…」〕
  可用于支持：16行源码仅语法导入，mock未实现。

- 「ast.parse(f.read())  # 语法有问题会直接抛异常」〔第 85 段「ast.parse(…」〕
  可用于支持：不证明逻辑/可执行结果。

- 「['python', '-c', f'import {script_path.stem}'],」〔第 89 段「['python',…」〕
  可用于支持：只模块名，Path/cwd/依赖未定。

- 「# 3. 用造的数据跑通样本量计算 + 显著性检验」〔第 93 段「# 3. 用造的数据…」〕
  可用于支持：没有实际测试语句。

- 「用户原始需求: {user_request}」〔第 99 段「用户原始需求: {u…」〕
  可用于支持：任务/配置1–5，无锚点。

````text
- 「![A/B 测试 Skill 测试矩阵原图](../../assets/AI产品经理知识星球_第8章工作流程/8.9-AB测试Skill案例-02-测试矩阵原图.jpg)」〔第 106 段「![A/B 测试 S…」〕
  可用于支持：4行5维，Y不是实际执行日志。
````

- 「| 模糊输入：“想看看新引导页有没有用” | Y | 依次问了主指标、分流单元、周期 | Y | Y | 需人工 |」〔第 110 段「| 模糊输入：“想看…」〕
  可用于支持：依次补主指标/分流/周期，逻辑需人。

- 「| 明确输入：“首页按钮 A/B，主指标点击率，按用户分流” | Y | 只补缺失字段 | Y | Y | 需人工 |」〔第 111 段「| 明确输入：“首页…」〕
  可用于支持：仅补缺字段。

- 「| 不支持请求：“做个多xx自动调流量” | Y | 明确拒绝并给替代方案 | N/A | N/A | Y |」〔第 112 段「| 不支持请求：“做…」〕
  可用于支持：触发Y后拒绝 vs前负false范围未定。

- 「| 边缘情况：“我只想跑 3 天” | Y | 警告可能欠功效但继续 | Y | Y | 需人工 |」〔第 113 段「| 边缘情况：“我只…」〕
  可用于支持：3天警告不等设计有效。

- 「改法：让 Skill 先解析用户输入，只追问缺失的字段」〔第 116 段「改法：让 Skill…」〕
  可用于支持：只追缺。

- 「改法：在 Skill 加一层语义映射，“小提升/保守”对应更大样本、更长周期」〔第 118 段「改法：在 Skill…」〕
  可用于支持：小提升样本周期其他条件需定。

- 「改法：给出替代方案（先用固定分流实验验证，跑通了再考虑xx）或者手动实现的指引」〔第 120 段「改法：给出替代方案（…」〕
  可用于支持：固定分流/手动指导，不擅自支持xx。

- 「改法：补更多边界条件检查，或者换一套更鲁棒的分析模板」〔第 122 段「改法：补更多边界条件…」〕
  可用于支持：指标组合代码/模板。


## 原文配图

以下沿用原文配图与顺序；源图遮挡、截断及截图属性以raw记录为准，图片存在不代表图中结论已验证。

![A/B 测试 Skill 的触发正反例及交互检查原图](../../raw/assets/AI产品经理知识星球_第8章工作流程/8.9-AB测试Skill案例-01-触发与交互原图.jpg)

![A/B 测试 Skill 测试矩阵原图](../../raw/assets/AI产品经理知识星球_第8章工作流程/8.9-AB测试Skill案例-02-测试矩阵原图.jpg)

## 素材的可用边界

- 正式AB案例全文两图及既有分析脚本完整截图本轮核读；复验完整图SHA6a7404add...与OCR1/1旧审校，非新拍/人工，raw/代码不改，不执行原文代码。

- xx多处独立字面不统一，不支持自动流量负false与矩阵Y范围/拒绝入口未定；一问与ASCII问号<=2、选项与列表、能力与不支持词不是等价判据。

- 两个JSON标记框非合法JSON或已实现断言，分析第3步只有注释；语法/导入不证统计正确。α.05/power.8/3天/1–5/Y都教学，无完整统计合同/运行结果/上线线。
