---
type: solution
title: 纷享销客客户情报Agent在客户详情页配置客户尽调报告方案
sources: [sources/纷享销客-客户情报Agent帮助页.md]
status: draft
tags: [纷享销客, 客户情报Agent, 客户尽调报告, AI洞察组件, 客户详情页, Agent配置, HTML报告]
case_origin: 外部
---
# 纷享销客客户情报Agent在客户详情页配置客户尽调报告方案

> 在客户详情页布局中配置AI洞察组件并绑定客户情报Agent与尽调技能，使业务人员查看客户记录时能在指定页签查看嵌入式客户尽调HTML报告。

## 一、这是什么方案

### 业务场景与痛点

外·客户情报Agent帮助页以PC端客户详情页的“情报分析报告”页签为例，将客户情报Agent输出的尽调报告放入客户记录上下文，业务人员无需离开详情页即可查看报告。该页仅展示帮助文档配置示例，不代表某个租户已实施或已授权。[客户情报Agent帮助页原文，第 176 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:176>) [客户情报Agent帮助页原文，第 182 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:182>) [客户情报Agent帮助页原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:209>)

### 核心角色与职责

| 角色 | 本例职责 |
|---|---|
| 管理员 | 确认Agent已配置并发布，具备客户对象布局配置权限；在PC详情页布局添加和配置AI洞察组件。帮助页没有说明该管理员的具体组织角色名称。[客户情报Agent帮助页原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:180>) |
| 业务人员 | 进入客户详情页的情报分析报告页签查看嵌入式报告；其可见客户记录和CRM数据仍受权限范围约束。[客户情报Agent帮助页原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:67>) [客户情报Agent帮助页原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:209>) |

## 二、方案怎么运转

### 业务流程与状态

1. 前置确认：客户情报Agent已配置并发布，管理员具备客户对象布局配置权限。[客户情报Agent帮助页原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:180>)
2. 布局配置：进入客户对象PC端详情页布局，选择“情报分析报告”页签作为承载区域，添加AI洞察组件。[客户情报Agent帮助页原文，第 182 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:182>) [客户情报Agent帮助页原文，第 184 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:184>)
3. 绑定能力：将洞察方式设为AI Agent，选择客户情报Agent及客户尽调报告技能 `account-due-diligence-report`。[客户情报Agent帮助页原文，第 186 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:186>) [客户情报Agent帮助页原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:188>)
4. 配置提示与触发：通过字段插入当前客户名称，示例提示为“请输出${name}的情报分析报告”；按业务需要选择自动或手动触发及展示设置。[客户情报Agent帮助页原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:190>) [客户情报Agent帮助页原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:201>)
5. 保存并使用：保存配置；业务人员打开客户详情页指定页签查看AI洞察组件中的报告。[客户情报Agent帮助页原文，第 203 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:203>) [客户情报Agent帮助页原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:209>)

### 关键动作与功能点

| 业务动作 | 系统功能 |
|---|---|
| 管理员选择报告承载位置 | 客户对象PC详情页布局和页签配置。[客户情报Agent帮助页原文，第 182 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:182>) |
| 管理员绑定报告能力 | AI洞察组件选择AI Agent方式、客户情报Agent与尽调技能。[客户情报Agent帮助页原文，第 186 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:186>) [客户情报Agent帮助页原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:188>) |
| 管理员定义当前客户提示 | 默认对话内容支持插入当前客户名称字段 `${name}`。[客户情报Agent帮助页原文，第 190 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:190>) [客户情报Agent帮助页原文，第 193 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:193>) |
| 管理员选择何时触发并保存 | 界面提供自动触发及手动触发选项，支持保存或保存并退出。[客户情报Agent帮助页原文，第 201 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:201>) [客户情报Agent帮助页原文，第 203 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:203>) |
| 业务人员查看报告 | 在客户详情页情报分析报告页签中展示客户尽调HTML。[客户情报Agent帮助页原文，第 209 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:209>) |

### 数据对象与字段

| 对象 | 字段/内容 | 关系与作用 |
|---|---|---|
| 客户对象记录 | 当前客户名称 `name`；权限范围内的客户阶段、联系人、历史互动、商机及合同等CRM背景 | 提示词引用当前客户名称；CRM内容仅在用户权限范围内用于补充背景。 [客户情报Agent帮助页原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:67>) [客户情报Agent帮助页原文，第 193 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:193>) |
| AI洞察组件配置 | Agent、技能、默认提示、触发方式、展示区域 | 将客户记录上下文与Agent尽调报告输出连接起来。 [客户情报Agent帮助页原文，第 186 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:186>) [客户情报Agent帮助页原文，第 188 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:188>) |
| 报告 | 客户主体、日期、概览、业务与尽调章节 | HTML报告嵌在详情页组件中；查看时应核对主体与报告日期。 [客户情报Agent帮助页原文，第 211 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:211>) |

## 三、边界与保障

### 系统协作与边界

CRM客户对象提供当前客户名称和权限范围内的内部背景；Agent按客户情报查询和尽调技能生成报告；AI洞察组件负责在对象详情页展示HTML。帮助页没有说明底层接口、报告存储位置或跨权限的数据访问方式。客户尽调报告是分析参考，不替代授信、准入或投资决策。[客户情报Agent帮助页原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:67>) [客户情报Agent帮助页原文，第 69 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:69>)

### AI 能力与评估

- 模型承担：客户情报Agent执行客户尽调报告技能，按提示生成客户情报HTML；帮助页没有给出模型内部架构。
- 数据与知识准备：需要Agent已配置并发布、企业已开通相应License；CRM补充信息受用户权限范围限制。[客户情报Agent帮助页原文，第 150 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:150>) [客户情报Agent帮助页原文，第 180 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:180>)
- 效果评估：原文未给报告准确率、覆盖率或可复现评测集；不能以示例报告的呈现效果证明分析质量。
- 人机兜底：使用人员应核对企业主体、报告日期、来源和实际范围；关键决策仍由业务人员按正式证据流程完成。

### 指标与验证

帮助页没有提供量化效果指标。可按产品明示的验证步骤，使用适用范围内账号确认Agent可选择，并分别提交大陆与非大陆测试问题核对分流、结果类型和主体/范围；此为帮助页建议的功能核对，不代表效果评测。[客户情报Agent帮助页原文，第 321 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:321>) [客户情报Agent帮助页原文，第 325 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:325>)

## 四、怎么落地、还缺什么

### 待确认清单

- 当前租户是否已开通客户情报Agent及所需数据查询包License？
- 当前管理员是否同时具有Agent管理权限和客户对象布局配置权限？
- `${name}`字段在当前租户是否映射到预期客户名称，遇到同名主体时如何确认？
- 自动或手动触发的实际频率、刷新规则和报告保存位置是什么？帮助页未说明。
- 使用人员查看报告时，报告中的CRM背景是否受当前用户权限过滤？
- 当前租户的客户情报覆盖范围、来源更新时间和空结果处理如何核验？

### 相关

- [[纷享销客客户情报Agent专题报告与主报告编排机制]]
- [[纷享销客对象页面AI洞察HTML产物展示机制]]
- [[纷享销客客户情报Agent]]
- [[纷享销客-客户情报Agent帮助页]]

## 图片与界面说明

![客户详情布局中的AI洞察配置](../assets/fxiaoke-help/客户情报Agent/8b6e-image-04.png)
右侧属性区可见Agent/技能选择、提示词与触发设置；它呈现配置界面而非执行成功状态。[客户情报Agent帮助页原文，第 205 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:205>)

![客户详情页嵌入式尽调报告](../assets/fxiaoke-help/客户情报Agent/8b6e-image-05.png)
情报分析报告页签中显示HTML报告内容；客户资料与分析结果为帮助页演示示例。[客户情报Agent帮助页原文，第 213 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/9e9f/6e07/8b6e-客户情报-Agent/article.md:213>)
