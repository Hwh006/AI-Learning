---
type: source
title: DeepSeek Harness 架构拆解二：Cordis 插件微内核与能力组合
source_path: raw/Audio_transcript/2026-08-17-DeepSeek-Harness架构拆解02-BV1sBbe6jEnd.md
sha256: e3cb02cb73aeb6021379dc0c40cb233cee05d19be74930c81cc21ce7a6a4cafb
material_type: 课堂转写
reliability: 口语转写
ingested_at: 2026-10-11T02:52:21+08:00
status: ingested
tags: ["课堂转写", "Harness", "DeepSeek Harness", "Cordis", "插件生命周期", "Session"]
---

# DeepSeek Harness 架构拆解二：Cordis 插件微内核与能力组合

> AI架构师Leo的视频机器转写，由用户通过 vCaptions 提供。以下记录作者说法，未运行原项目。

## 核心观点

- Cordis职责：提供挂载、服务、依赖、生命周期、事件、配置加载，不承担Agent业务。
- Agent领域边界：模型消息、工具参数、Session保存是Harness领域能力。
- Loop也是插件：Loop适用同一组合与生命周期机制。
- 模块关系显式化：模块关系从隐含约定变成运行时管理事实。
- Package与Plugin：一个包可提供多个插件，打包分发与运行挂载不同。
- 插件形态：函数、带apply的对象、Service子类均可挂载。
- Context作用域：共享入口还记录贡献者、作用域与生命周期，不是全局字典。
- Service与Provider：名称契约与真实实现分离，可在契约兼容时替换。
- 持续依赖跟踪：必需服务就绪激活，消失卸载清理，恢复可再激活。
- 依赖不靠配置顺序：injection持续跟踪而非仅传递对象；声明服务就绪条件。
- 六步挂载与撤销：provider挂载发布service，consumer声明依赖激活注册，provider卸载consumer撤销。
- 资源所有权与撤销：服务监听定时器子插件链接与生命周期绑定，注册必须可反向撤销。
- Service与Event：直接能力返回用service；通知协作策略用typed event。
- 事件分发模式：广播、并行、顺序、首个有效结果退出、Waterfall包装，不是同一种广播。
- Waterfall控制权：next委派下一监听器，不调用可短路。
- 执行前策略：审批权限观测参与真实执行路径，拒绝阻止副作用。
- 能力三角色：Definition规定稳定名称类型调用，Provider真实实现，Consumer接Agent工具APIUI。
- Shell替换例：shell service由不同环境provider实现，tool consumer接模型；准确工具名和沙箱名待核。
- BundleProfile分层：Bundle有序Patch，Profile选择Bundle并附加插件覆盖，Loader挂载；不把产品分支塞进Loop。
- 扩展归属判断：新运行模块用plugin、新实现provider、接入consumer、拦截event、水合配置bundle/profile。

## 证据摘录

- 「他负责六类的基础工作，包括挂载party in，发布service，跟踪injection，管理整个生命周期分发事件，以及把配置能够加载成一个插件数」〔第 4 段「好大家好，这一节我们…」〕
  可用于支持：提供挂载、服务、依赖、生命周期、事件、配置加载，不承担Agent业务。

- 「他并不负责去理解什么是模型的消息，他也不负责去定义工具的参数，也不会去做一些session的持久化的保存」〔第 4 段「好大家好，这一节我们…」〕
  可用于支持：模型消息、工具参数、Session保存是Harness领域能力。

- 「agent loop，自己本身也是一个插件，它并不是绕开CODIS的一个特殊的模块」〔第 5 段「所以从这张图上面我们…」〕
  可用于支持：Loop适用同一组合与生命周期机制。

- 「把模块的关系，从饮食含的约定变成一个可运行时，可管理的一个事实能力」〔第 6 段「或者说同一套组合的生…」〕
  可用于支持：模块关系从隐含约定变成运行时管理事实。

- 「package是代码怎么去打包和分发，park in是代码在运行时怎么被装进系统，那一个package里面可以提供一个或者多个插件」〔第 7 段「接下来我们从一个最基…」〕
  可用于支持：一个包可提供多个插件，打包分发与运行挂载不同。

- 「第一种是function party in，也就是一个函数，第二种是带有apply方法的对象，第三种是继承service的类」〔第 7 段「接下来我们从一个最基…」〕
  可用于支持：函数、带apply的对象、Service子类均可挂载。

- 「contest还会记录当前插件是谁，它当前的作用域是什么，以及某个贡献属于哪个生命周期」〔第 8 段「也不需要在包之间固定…」〕
  可用于支持：共享入口还记录贡献者、作用域与生命周期，不是全局字典。

- 「service它解决的是能力用什么名称被访问，而provider解释的是这个能力，具体怎么样才能完成」〔第 8 段「也不需要在包之间固定…」〕
  可用于支持：名称契约与真实实现分离，可在契约兼容时替换。

- 「如果运行中某个必需的服务，它不存在或者消失了，那CODIS会先卸载这个consumer，清理它的，你等服务恢复以后再重新进行激活」〔第 9 段「因为使用方还有明确告…」〕
  可用于支持：必需服务就绪激活，消失卸载清理，恢复可再激活。

- 「它不只是把一个对象传进来，还会持续跟踪服务的存在状态，所以插件的激活和退出，都是由真实的依赖去决定的」〔第 9 段「因为使用方还有明确告…」〕
  可用于支持：injection持续跟踪而非仅传递对象；声明服务就绪条件。

- 「所有依赖都满足以后，consumer才执行apply去注册工具，监听器或者其他性能力」〔第 9 段「因为使用方还有明确告…」〕
  可用于支持：provider挂载发布service，consumer声明依赖激活注册，provider卸载consumer撤销。

- 「注册必须可以反向撤销，CTS点，Effect effects，S点EFFEX会返回清理逻辑，context点or on，注册的是监听器，也属于是当前的插件」〔第 10 段「因为它本身是一个生产…」〕
  可用于支持：服务监听定时器子插件链接与生命周期绑定，注册必须可反向撤销。

- 「如果调用方明确是需要一个能力或者返回值，通常使用service，如果多个插件需要接收通知，补充处理或者参与决策」〔第 11 段「那插件之间还有两种主…」〕
  可用于支持：直接能力返回用service；通知协作策略用typed event。

- 「在得到第一个有效结果时，可以选择去退出，waterfall是这里面最重要的一个，它会把精听器组成一个可包装的调用链」〔第 11 段「那插件之间还有两种主…」〕
  可用于支持：广播、并行、顺序、首个有效结果退出、Waterfall包装，不是同一种广播。

- 「每个监听器都会收到一个nest函数，要用next表示把控制权交给下一个插件，不调用就表示在这里结束，也就是短路了」〔第 11 段「那插件之间还有两种主…」〕
  可用于支持：next委派下一监听器，不调用可短路。

- 「如果审批是拒绝的，他会直接返回真实的副作用，在这里就不会发生」〔第 12 段「如果审批是拒绝的，他…」〕
  可用于支持：审批权限观测参与真实执行路径，拒绝阻止副作用。

- 「第一个是definition，它定义稳定的服务名称，公共的类型和调用方式，第二个是provider，他负责提供真实的实现实现，可以是本地远程沙箱，也可以来自第三方服务，第三个是consumer」〔第 12 段「如果审批是拒绝的，他…」〕
  可用于支持：Definition规定稳定名称类型调用，Provider真实实现，Consumer接Agent工具APIUI。

- 「当local换成3boss时，工具名称，consumer和edge的loop都不需要跟着去修改」〔第 13 段「它定义的解析，执行和…」〕
  可用于支持：shell service由不同环境provider实现，tool consumer接模型；准确工具名和沙箱名待核。

- 「web和headless的差异不需要写成agent的rap，里面大量的条件分支，他们只是选择了不同的插件数」〔第 14 段「然后再由connec…」〕
  可用于支持：Bundle有序Patch，Profile选择Bundle并附加插件覆盖，Loader挂载；不把产品分支塞进Loop。

- 「如果它是某项能力的新实现，我们可以用provider，他把已有的能力接到工具API和UI上面去，我们用consumer」〔第 14 段「然后再由connec…」〕
  可用于支持：新运行模块用plugin、新实现provider、接入consumer、拦截event、水合配置bundle/profile。

- 「ACCORDERS用fiber表示一个插件当前的运行状态，插件可以从pending进入到early active的状态」〔第 10 段「因为它本身是一个生产…」〕
  可用于支持：fiber、early active、display、3boss、batch等不确定；只采用明确语义不当作可运行API。

## 关键概念

- [[Cordis插件框架]]
- [[DeepSeek Harness]]
- [[插件服务依赖与可撤销生命周期]]
- [[直接服务调用与类型化事件的协作边界]]
- [[Agent能力扩展的插件拆分与卸载验证方法]]
- [[插件化智能体运行设计方案]]

## 素材的可用边界

- EXTRACTED 指可回读的作者说法，不代表源码行为已运行验证。两个视频同作者、同系列，不能算两份独立交叉验证。
- 无逐句时间戳，采用脚本定位的非空行段号；所有引文保留错词。Context、Loop、Tool、Persistence、Projection 的中文说明按上下文还原，正式 API 拼写须核文档。
- 不能支持效率提升、成功率、生产可靠性或任意插件互换的结论；未给测试集、分母、协议兼容保证及并发恢复语义。
- 01中“host浏览器保存的”跨段断句与随后的浏览器投影说明混乱，Host所有权按后文“从host去恢复状态”解释，原句保留待核。02中fiber/EVA/3boss等错词不能直接作为真实类名或服务名。

## 原文

- [2026-08-17-DeepSeek-Harness架构拆解02-BV1sBbe6jEnd.md](../../raw/Audio_transcript/2026-08-17-DeepSeek-Harness架构拆解02-BV1sBbe6jEnd.md)
- [原视频](https://www.bilibili.com/video/BV1sBbe6jEnd/)
