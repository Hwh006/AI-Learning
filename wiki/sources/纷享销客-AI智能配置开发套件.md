---
type: source
title: 纷享销客-AI智能配置开发套件
source_path: raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md
sha256: 3f202db32905fecc9c197e49baa3ed2eb35471b452d66eef323011be7590312f
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: draft
tags: [纷享销客, ShareDev, AI智能配置开发, sharedev-auto, APL, PWC, Flow, 工程初始化]
---
# 纷享销客-AI智能配置开发套件

> 纷享销客帮助中心介绍一套基于ShareDev工程和租户元数据的智能配置、APL与PWC开发能力，包括需求编排、环境初始化、技能目录、审查及发布边界。页面标注日期：2026-10-20；采集页面：<https://help.fxiaoke.com/ee88/955b/fdb3>。

## 核心观点

- 文档把“纷享销客 AI 智能配置开发套件”描述为由ShareDev工程、租户元数据、对象字典、APL文档、PWC资源和专项开发技能构成的辅助能力；目标链路是环境准备、需求理解、技能编排、配置生成、代码开发、审查验证和发布确认。此处是厂商帮助页表述，不是对当前租户或实际项目交付的独立验证。[纷享销客AI智能配置开发套件原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:9>)
- 能力目录覆盖对象、字段、布局、规则、选项集、映射和转换配置，APL后端函数、PWC组件/插件，以及审批流、BPM、阶段推进器和OneFlow等；混合/全栈需求由编排器选择多类技能。[纷享销客AI智能配置开发套件原文，第 47 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:47>)
- `sharedev-auto`识别自然语言、文件路径或粘贴内容，按产品线和复杂度推荐技能模板；文档同时规定用户确认、审查和部署关口，不是收到需求后跳过确认直接实现。[纷享销客AI智能配置开发套件原文，第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:404>) [纷享销客AI智能配置开发套件原文，第 1043 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1043>)
- 环境准备要求安装本地AI编程助手和CLI，Node.js版本至少22.0.0，包管理器为npm 8+、pnpm 8+或Yarn 2+；初始化前确认当前工作区/项目根目录、settings.json和目标平台/执行模式/安装范围。样例settings包含凭据样式值，本source和知识页不复写该值。[纷享销客AI智能配置开发套件原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:67>) [纷享销客AI智能配置开发套件原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:148>)
- 文档要求远程CLI操作在`enterpriseRoot`下执行；初始化退出成功不等于工程完成，仍需检查对象字典、APL文档和技能目录等核心资源。[纷享销客AI智能配置开发套件原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:226>) [纷享销客AI智能配置开发套件原文，第 1041 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1041>)
- `sharedev-auto`的需求分类包括PWC、APL、Object Config、Flow Definition、混合和全栈；A-F模板按能力组合安排步骤。文档对复杂度口径及L2+文档产出另有说明，概念页保留分类和编排的机制边界。[纷享销客AI智能配置开发套件原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:429>)
- 文档生成、审查和并行有各自规则：多子代理仅在至少两个互不依赖任务时并行，最多8个；需求确认、复杂度确认和部署确认是三个硬停止点。即使L1，也不能跳过部署前确认。[纷享销客AI智能配置开发套件原文，第 503 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:503>) [纷享销客AI智能配置开发套件原文，第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>)
- 对象配置链中的对象、选项集、字段、布局和规则有顺序依赖；发布顺序为Object→Option Set→Field→Layout→Scene→Layout Rule→Validation Rule→Mapping Rule→Global Variable→Button→APL→PWC，每一步成功后再执行下一步。[纷享销客AI智能配置开发套件原文，第 474 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:474>) [纷享销客AI智能配置开发套件原文，第 570 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:570>)
- APL完整开发要求PRD和Plan，APL Lite允许跳过PRD/ARCH/TASKS；两者仍要求编译/分析、代码审查和发布授权。原文同时写有“即使最简单APL函数也必须产出PRD和Plan”的红线；本文保留文档内部两条路径表述，不推断其版本先后。[纷享销客AI智能配置开发套件原文，第 503 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:503>) [纷享销客AI智能配置开发套件原文，第 840 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:840>)
- FAQ明确新增字段后还需加入详情、编辑或列表布局；Layout Rule每布局最多10条，字段API Name需符合平台规范；Mapping Rule适用于直接字段回填，Convert Rule适用于带策略、合单或回写的完整推拉单流程。[纷享销客AI智能配置开发套件原文，第 1049 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1049>) [纷享销客AI智能配置开发套件原文，第 1069 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1069>)

## 原文证据摘录

### 产品范围与能力

- 「纷享销客 AI 智能配置开发套件，是基于 ShareDev 工程、租户元数据、对象字典、APL 文档、PWC 资源和一组专项开发技能构建的智能开发辅助能力。」[纷享销客AI智能配置开发套件原文，第 9 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:9>)
  可用于支持：帮助页对产品基础构成的介绍。
- 「环境准备 → 需求理解 → 技能编排 → 配置生成 → 代码开发 → 审查验证 → 发布确认」[纷享销客AI智能配置开发套件原文，第 13 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:13>)
  可用于支持：文档展示的端到端开发链路。
- 「这套能力适合低代码平台上的配置开发、后端函数开发和前端组件/插件开发」[纷享销客AI智能配置开发套件原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:24>)
  可用于支持：帮助页列出的适用能力类型；不证明实际项目效果。

### 安装与工程初始化

- 「\>= 22.0.0」 [纷享销客 AI 智能配置开发套件，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:92>)
  可用于支持：帮助页标注的Node.js最低版本。
- 「https://pnpm.io/zh/」[纷享销客AI智能配置开发套件原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:93>)
  可用于支持：CLI的包管理器要求。
- 「npm install -g @share-crm/sharedev-cli」 [纷享销客 AI 智能配置开发套件，第 107 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:107>)
  可用于支持：帮助页随后列出的npm、macOS/Linux/WSL及Windows安装路径。
- 「如果没有报错信息，并且返回结果是 `0.0.x-rc.x`，则证明安装成功。」[纷享销客AI智能配置开发套件原文，第 130 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:130>)
  可用于支持：文档给出的CLI版本验证结果，不证明当前发布版本仍相同。
- 「明确目标平台、执行模式、安装范围」[纷享销客AI智能配置开发套件原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:148>)
  可用于支持：初始化前需要确定的目标平台、执行模式和安装范围。
- 「/sharedev-init 初始化当前 <工作区>」[纷享销客AI智能配置开发套件原文，第 178 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:178>)
  可用于支持：文档展示的初始化命令。
- 「所有 `sharedev` 远端操作命令（如 `apl push`、`pwc deploy`、`object-dev push`）都应在此目录下执行」[纷享销客AI智能配置开发套件原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:226>)
  可用于支持：远程操作需在enterpriseRoot执行的边界。

### 需求编排与阶段控制

- 「`sharedev-auto` 是 ShareDev 技能体系的智能编排器。」[纷享销客AI智能配置开发套件原文，第 404 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:404>)
  可用于支持：帮助页对编排器的定位。
- 「Read 工具读取文件内容；不可读则提示用户」[纷享销客AI智能配置开发套件原文，第 411 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:411>)
  可用于支持：文件输入模式及不可读时的处理。
- 「L2+ 必须产出 PRD+Arch+Plan。」[纷享销客AI智能配置开发套件原文，第 429 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:429>)
  可用于支持：需求文档中L2+文档产出规则。
- 「8 个子代理同时执行。」[纷享销客AI智能配置开发套件原文，第 549 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:549>)
  可用于支持：帮助页所述的并行数上限；不视为本任务的运行限制。
- 「即使 L1 也不能跳过部署前确认」[纷享销客AI智能配置开发套件原文，第 563 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:563>)
  可用于支持：部署确认硬停止点对L1同样适用。
- 「Object → Option Set → Field → Layout → Scene → Layout Rule → Validation Rule → Mapping Rule → Global Variable → Button → APL → PWC」[纷享销客AI智能配置开发套件原文，第 568 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:568>)
  可用于支持：文档规定的资源部署顺序。

### 配置与开发技能边界

- 「新增字段后，还需要使用 `sharedev-layout` 把字段加入详情页、编辑页或列表页。」[纷享销客AI智能配置开发套件原文，第 1049 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1049>)
  可用于支持：字段定义与页面布局是不同配置，新增字段需加入布局。
- 「每个布局最多 10 条规则」[纷享销客AI智能配置开发套件原文，第 1069 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1069>)
  可用于支持：布局规则数量上限以及相邻条件约束。
- 「适用场景   | 直接字段回填、线索转客户/商机 | 完整推拉单流程」[纷享销客AI智能配置开发套件原文，第 1079 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1079>)
  可用于支持：Mapping Rule与Convert Rule的使用边界。

## 素材的可用边界

- 页面标注日期为2026-10-20；CLI版本格式、安装命令、技能行为和模板状态均按该帮助页记录，未独立验证当前版本或当前租户可用状态。
- 文档中的对象名和代码流程是产品手册中的演示输入/技能说明，不是可指认的客户实施案例；不能推导实际客户、真实角色、上线结果或效率收益。
- 原文对APL完整开发和APL Lite给出不同文档要求：完整路径要求PRD/ARCH/TASKS，Lite路径允许跳过这些文档，但仍需compile/analyze、审查与发布授权。这里保留两条路径，不解释为版本变更。
- 文档中出现的Node.js、npm、pnpm、Yarn最低版本和Layout Rule最多10条均是本页面明示限制；不扩展为整个产品或所有租户的通用状态。
- 原文的settings.json示例含有凭据样式值。为避免再次传播，source未复制该值，也不提供其有效性、权限范围或安全性判断。
- 页面无配套产品界面截图；其机制和步骤仅依据文字帮助材料。

## 与已有内容的关系

- [[纷享销客AI智能配置开发套件]]：本帮助页所述具名产品套件实体。
- [[纷享销客ShareDev需求分类与技能链编排机制]]：需求输入、产品线/复杂度分类与技能模板。
- [[纷享销客ShareDev阶段确认与部署质量门禁机制]]：确认、审查、并行和部署验证边界。
- [[纷享销客ShareDev对象配置依赖与页面字段可见性机制]]：对象、字段、布局及布局规则的配置依赖。
- [[纷享销客ShareDev映射规则与转换规则职责边界]]：两类映射/转换规则的职责边界。
- [[纷享销客ShareDev工程初始化与CLI安装方法]]：本地工具、CLI和工程初始化步骤。
- [[纷享销客]]：纷享销客品牌实体导航。

## 来源

- 原文：[/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md](/Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md)；URL：<https://help.fxiaoke.com/ee88/955b/fdb3>；页面日期：2026-10-20。
