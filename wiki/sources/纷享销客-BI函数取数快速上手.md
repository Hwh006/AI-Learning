---
type: source
title: 纷享销客-BI函数取数快速上手
source_path: raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md
sha256: 00b6127dba023ea5d81f94c4ef88c0575bb7ce8987ba18b88fa50d7d43dfdb05
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11
status: draft
tags: [纷享销客, BI函数, Fx.BI, loadViewData, ViewId, APL]
---
# 纷享销客-BI函数取数快速上手

## 核心观点

该指南面向需要调用BI接入函数的开发者：先准备BI图表、交叉表或拼表的ViewId并了解APL基础，再用`Fx.BI.loadViewData(viewId)`读取示例第一页数据。返回数据按`displayFields`表头与`dataSet`二维数据集分开提供、成对映射；完整函数细节另见报表统计图、交叉表和拼表参考页。

## 证据摘录

- 「页面标注日期：2026-09-18」[快速上手原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:4>)
  可用于支持：本页按帮助材料标注日期记录，不代表当前租户功能状态。
- 「本指南帮助开发者快速上手调用BI接入函数获取数据。」[快速上手原文，第 7 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:7>)
  可用于支持：指南目标为演示BI接入函数取数。
- 「拥有BI图表/交叉表/拼表的ViewId」[快速上手原文，第 11 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:11>)
  可用于支持：调用前已有对应的ViewId。
- 「了解APL语言基础」[快速上手原文，第 12 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:12>)
  可用于支持：本指南将APL基础列为开发前提。
- 「def(isError,data,errorMsg) = Fx.BI.loadViewData("BI_62174baf180c0b000183a7a6")」[快速上手原文，第 17 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:17>)
  可用于支持：示例以ViewId调用loadViewData；此ViewId是样例值。
- 「返回数据为统一的二维表结构，表头（displayFields）和数据集（dataSet）分开返回，成对映射。」[快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:26>)
  可用于支持：指南对响应结构的简要说明。

- 「if(!isError){」[快速上手原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:18>)
  可用于支持：示例在处理返回数据前检查isError标记。
- 「def page = data["page"]」[快速上手原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:19>)
  可用于支持：无错误时读取分页对象。
- 「log.info("第1页数据集："+data["dataSet"])」[快速上手原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:20>)
  可用于支持：示例读取并输出第一页的dataSet。
- 「更多函数详情请参见：」[快速上手原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:28>)
  可用于支持：本指南明确把完整函数细节引向后续参考文档。
- 「报表统计图函数参考」[快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:30>)
  可用于支持：报表统计图API细节的参考入口。

## 最小取数示例

示例将ViewId传入`Fx.BI.loadViewData`，在`isError`为假时读取`page`和`dataSet`：

```text
def(isError,data,errorMsg) = Fx.BI.loadViewData("BI_62174baf180c0b000183a7a6")
if(!isError){
  def page = data["page"]
  log.info("第1页数据集："+data["dataSet"])
}
```

这段代码读取响应中的第一页数据集；示例不表示ViewId在当前租户有效或当前读者有权限。[快速上手原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:18>) [快速上手原文，第 19 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:19>) [快速上手原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:20>)

## 返回结构

帮助页将返回数据描述为统一二维表：表头`displayFields`与数据集`dataSet`分开返回，二者成对映射。本页未进一步说明列定义的完整字段、具体函数参数或分页规则。[快速上手原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:26>)

## 延伸参考

- 报表统计图函数参考：[[纷享销客-报表统计图函数]] [快速上手原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:30>)
- 交叉表函数参考：[[纷享销客-交叉表函数]] [快速上手原文，第 31 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:31>)
- 拼表函数参考：[[纷享销客-拼表函数]] [快速上手原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/2361/52c3/2e14/1d1e/1745-快速上手/article.md:32>)

## 素材的可用边界

本页只示范以给定ViewId调用loadViewData并读取返回的page和dataSet，不说明ViewId如何创建或授权，也不展开其他函数的完整参数、分页、筛选和错误处理。需要完整函数定义时，回到上述三份参考页。示例ViewId不能当作当前租户可用标识。来源页面标注日期为2026-09-18，不能据此判断当前产品或租户状态。

## 相关

- [[纷享销客BI报表统计图函数的分页查询与响应结构]]：了解`loadViewData`、分页函数与统计图响应对象的详细机制。
- [[纷享销客]]：查看品牌实体已登记的纷享销客帮助页和产品入口。
