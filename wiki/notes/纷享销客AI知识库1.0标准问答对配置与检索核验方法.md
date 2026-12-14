---
type: note
note_type: methodology
title: 纷享销客AI知识库1.0标准问答对配置与检索核验方法
tags: [纷享销客, AI知识库1.0, 标准问答对, AI生成问答, 知识空间, Agent检索, 发布状态核验]
sources: [sources/纷享销客维护标准问答对（2026-09-20帮助页）.md]
author: human
status: draft
version: 1
searchable: true
created: 2026-11-13
---
# 纷享销客AI知识库1.0标准问答对配置与检索核验方法

> 面向需要核对企业已有知识库1.0定制化问答配置的管理员，检查问答内容、发布状态、知识空间分类范围及Agent检索可见边界；不作为标准知识库2.0的后台操作指南。

## 适用场景与问题

## 适用场景与问题

仅在目标环境确有1.0定制化标准问答对配置，且管理员能够确认其仍需使用时，参考本方法。帮助页标注日期为2026-09-20，并明确标准知识库2.0应在前台维护问答对；若无法确认版本或定制条件，先核对当前产品环境，不要照搬以下旧后台步骤。[维护标准问答对原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:7>) [维护标准问答对原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:12>) [维护标准问答对原文，第 16 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:16>)

机制背景见[[纷享销客AI知识库2.0前后台职责与Agent知识范围机制]]；该concept合并了同日帮助页对标准问答匹配和1.0/2.0后台前台职责的描述。当前note只展开1.0既有配置的核验动作，不推断目标租户状态。 逐项原文和帮助页画面见[[纷享销客维护标准问答对（2026-09-20帮助页）]]。 产品范围与同日其他知识库帮助页见[[纷享销客AI PaaS]]。

## 配置前先确认对象与责任

由知识库管理员确认环境和配置前提。帮助页称系统预设“标准问答对”对象，问答数据可在对象中维护；原文要求不要继续分配知识录入员后台角色。若该环境走的是标准2.0前台路径，应转到适用的前台操作说明，而不是继续处理1.0后台对象。[维护标准问答对原文，第 21 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:21>) [维护标准问答对原文，第 27 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:27>) [维护标准问答对原文，第 35 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:35>)

## 整理手动维护的数据

先检查问答分类，再检查每条数据是否能表达用户常见问法。帮助页把字段分为标准问题、可能问法（相似问题）和答案；已有数据可导入对象。分类可按企业常见问题组织层级，页面还描述了默认企业内外公开的数据权限，但截图和帮助页都不能证明目标租户采用了该权限设置，应到实际环境核对数据权限。[维护标准问答对原文，第 39 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:39>) [维护标准问答对原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:42>) [维护标准问答对原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:48>) [维护标准问答对原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:50>) [维护标准问答对原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:52>)

帮助页称手动维护的数据默认“已发布”，且只有已发布数据能用于检索回答。实际核验时应查看记录的当前发布状态，并用测试问题验证是否能命中；不要因帮助页所述默认值就假定已有记录均处于该状态。[维护标准问答对原文，第 43 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:43>) [维护标准问答对原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:102>)

## 处理AI生成的问答草稿

帮助页描述的生成路径是：选择AI知识条目中的知识，进入生成设置，按需调整提示词模板，并指定问答对写入分类。它还展示了正文和附件等AI学习字段；这些是帮助页中的可选界面值，不是目标环境已采用的设置。生成数据默认未发布，需批量流入工单，经校对后再发布。将“生成完成”与“可供Agent检索”分开核验，至少分别确认后台生成结果、校对记录和发布状态。[维护标准问答对原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:58>) [维护标准问答对原文，第 61 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:61>) [维护标准问答对原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:62>) [维护标准问答对原文，第 63 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:63>)

## 把分类加入知识空间并验证Agent范围

在目标知识空间配置中检查是否纳入所需的问答分类；再确认相关Agent绑定了该知识空间。帮助页称目录下新增的问答会自动同步，具备对应分类的空间也可预览新增知识，但没有提供同步延迟或成功回执，因此应以当前页面可见状态与实际测试结果核验，不把帮助页能力描述当执行证据。[维护标准问答对原文，第 75 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:75>) [维护标准问答对原文，第 78 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:78>) [维护标准问答对原文，第 79 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:79>)

使用业务测试账号提问，确认账号可访问相应前台知识空间与文件夹资源。帮助页描述Agent先进行关键词精确与语义模糊匹配；达到未披露的相似度阈值时直接返回标准答案，未匹配再进一步解析并从AI知识条目生成回答。未命中时，可依原文检查标准问题、相似问法、发布状态及匹配阈值；权限异常时检查前台资源权限。原文未给阈值数值、算法、候选排序或完整日志字段，不能据此规定数值门槛或断言某次测试命中的内部原因。[维护标准问答对原文，第 89 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:89>) [维护标准问答对原文，第 91 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:91>) [维护标准问答对原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:93>) [维护标准问答对原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:102>) [维护标准问答对原文，第 106 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/d8f8/66f4/8066/702e-维护标准问答对/article.md:106>)

## 失效边界

- 本方法只针对帮助页所述知识库1.0已有定制化配置；标准知识库2.0应在前台维护问答对。
- 帮助页中的示例问题、分类、发布值、空间卡片、生成配置、Agent回复和数量均不是当前租户配置或运行回执。
- 自动同步的延迟、失败重试和完成信号未说明；匹配阈值、算法、候选排序、发布审批细节及检索日志字段也未说明。
- 用户最终能否使用某条知识，需结合Agent绑定范围和该用户的前台资源权限核验；Agent配置范围不能替代用户授权。

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-13 | 根据2026-09-20帮助页整理1.0标准问答配置与检索核验方法 | 首次起草 |
