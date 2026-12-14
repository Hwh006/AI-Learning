---
type: entity
title: Codex 智能体运行框架（Codex Harness）
aliases: ["Codex Harness"]
entity_type: 产品
lifecycle: unknown
corroboration: 单源
sources: ["sources/2026-08-25-CodexHarness全面拆解.md"]
status: draft
tags: ["Codex Harness", "Agent Loop", "Thread", "工具审批", "Rollout"]
---

# Codex 智能体运行框架（Codex Harness）

> 连接模型循环、任务状态、工具执行边界与产品接入的运行框架。

## 是什么

本素材用Codex Harness描述驱动模型、工具和状态的运行系统；[[Codex应用服务]]提供外部产品接入，Core负责当前执行，二者职责不同。EXTRACTED：〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 10 段「不再提出后续动作，t…」〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 核心运行 | 当前Turn内组装模型请求、接收工具调用和真实结果 | 〔外·Codex 第 6 段「那在它的开源代码里，…」〕 〔外·Codex 第 6 段「那在它的开源代码里，…」〕 |
| 工作身份 | Thread长期历史，Turn当前一轮执行 | 〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 5 段「于是呢codex加入…」〕 |
| 执行治理 | 工具分发与审批/沙箱职责分开 | 〔外·Codex 第 7 段「当前的循环才会停下，…」〕 |
| 接入责任 | 开发者管理界面、数据工具及业务审批规则 | 〔外·Codex 第 10 段「不再提出后续动作，t…」〕 |
| 验证状态 | 文档与源码片段核对；未安装运行 | 本轮边界 |

## 素材中的定位

- 出现于“最小Loop为何不足以进入产品”的讨论，解释长任务的控制权交接。〔外·Codex 第 4 段「codex这次终于把…」〕 〔外·Codex 第 10 段「不再提出后续动作，t…」〕
- Relay是接入示例；没有真实生产收益指标。〔外·Codex 第 10 段「不再提出后续动作，t…」〕

## 出现记录

本页正式入库依据为单源，官方文档只作补充核验；不将同一材料的多个段落当成多源。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-08-25-CodexHarness全面拆解]] | 围绕Loop之外的状态、调度、审批与恢复解释Harness | 〔外·Codex 第 10 段「不再提出后续动作，t…」〕 |

## 生命周期

当前状态：unknown。本页只有一份视频作为正式raw来源；2026-10-11补读[官方平台介绍](https://developers.openai.com/blog/codex-as-a-platform)核对开源运行层和接入边界，没有固定提交或当前维护状态审计。视频发布时的开源表述不扩大为模型或全部托管服务开源。

## 相关

- [[Codex应用服务]]
- [[智能体运行时的组装执行与记录]]
- [[智能体工具契约与受控执行]]
- [[会话事件日志与派生视图]]
- [[Codex嵌入业务产品设计方案]]
