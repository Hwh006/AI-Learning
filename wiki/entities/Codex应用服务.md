---
type: entity
title: Codex 应用服务（App Server）
aliases: ["Codex应用服务", "Codex App Server", "app-server"]
entity_type: 工具
lifecycle: unknown
corroboration: 单源
sources: ["sources/2026-08-25-CodexHarness全面拆解.md"]
status: draft
tags: ["App Server", "Codex Harness", "双向通信", "工具审批"]
---

# Codex 应用服务（App Server）

> 让宿主产品在Agent运行期间发送控制并接收进度与审批请求。

## 是什么

App Server位于宿主产品与[[Codex Harness]]核心之间，承接任务控制并转发输出和状态。模型下一步判断由Core推进，实际副作用由工具执行路径处理。EXTRACTED：〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 5 段「于是呢codex加入…」〕

## 关键事实

| 属性 | 值 | 来源 |
|---|---|---|
| 产品向运行系统 | 启动、中断、新输入、审批结果 | 〔外·Codex 第 5 段「于是呢codex加入…」〕 |
| 运行系统向产品 | 模型输出、工具进度、改动与审批请求 | 〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 7 段「当前的循环才会停下，…」〕 |
| 审批关联 | 答复返回原调用，继续或拒绝 | 〔外·Codex 第 8 段「再把它转化成客户端能…」〕 〔外·Codex 第 8 段「再把它转化成客户端能…」〕 〔外·Codex 第 8 段「再把它转化成客户端能…」〕 |
| 协议补证 | 官方文档描述JSON-RPC及服务端主动请求 | [App Server文档](https://learn.chatgpt.com/docs/app-server) |

## 素材中的定位

- 一问一答无法充分承接长任务控制时，作为双向连接层。〔外·Codex 第 4 段「codex这次终于把…」〕 〔外·Codex 第 5 段「于是呢codex加入…」〕
- 审批弹窗是客户端呈现，真实工具调用在后端等待。〔外·Codex 第 8 段「再把它转化成客户端能…」〕

## 出现记录

本页正式入库依据为单源，官方文档只作补充核验；不将同一材料的多个段落当成多源。

| 素材 | 说法 | 位置 |
|---|---|---|
| [[2026-08-25-CodexHarness全面拆解]] | 产品与当前运行保持持续双向交互 | 〔外·Codex 第 5 段「于是呢codex加入…」〕 〔外·Codex 第 5 段「于是呢codex加入…」〕 |

## 生命周期

当前状态：unknown。以视频转写为正式来源，2026-10-11核对[官方App Server介绍](https://openai.com/index/unlocking-the-codex-harness/)及协议文档；未在目标产品连接或测试。共享Harness不推导所有入口在任何版本都使用相同传输。

## 相关

- [[Codex Harness]]
- [[智能体产品的双向通信与审批交接]]
- [[产品界面的审批交接与断线恢复核对方法]]
- [[Codex嵌入业务产品设计方案]]
