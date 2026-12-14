---
type: source
title: 绑定WhatsApp Business API（2026-10-21帮助页）
source_path: raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md
sha256: 601bf3e2a372ae25bb7dba0892c8f5d53ac3a64e2f07755991ee7147bbce5afc
material_type: 外部文章
reliability: 结构化原文
ingested_at: 2026-11-11T00:00:00+08:00
status: ingested
tags: [纷享销客, 营销通, WhatsApp Business API, 牛信云, CPaaS, webhook, appKey, 插件启用, 群发]
---
# 绑定WhatsApp Business API（2026-10-21帮助页）

> 来源为纷享销客帮助中心《绑定 WhatsApp Business API》，页面标注日期：2026-10-21；[帮助页原文](https://help.fxiaoke.com/ba7e/5d0f/dc14/e304)。本文摘录该页描述的牛信云CPaaS准备、号码与模板配置、营销通API凭据绑定及插件启用流程。页面示例和当前租户状态需分别核对。

## 核心观点

- 该帮助页称营销通对接牛信云提供WhatsApp消息推送服务，账号类型为WhatsApp Business API版本。它列出多媒体和最多1024字符文本、消息按钮、送达/已读/失败状态报告、账户/模板/号码/消息API开放，以及按对话计费且各国各类型费用不同。[绑定WhatsApp Business API原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:18>) [原文第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:20>) [原文第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:22>) [原文第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:23>) [原文第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:24>)
- 帮助页将对接依赖概括为：牛信云注册、充值、创建WhatsApp账号与模板，将API信息绑定到营销通后调用CRM业务数据群发；并要求绑定注册前准备Facebook账号。[绑定WhatsApp Business API原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:28>) [原文第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:32>)
- 牛信云侧步骤包括开通CPaaS账号并认证；在WhatsApp客户应用创建启用的数据同步应用，填写指定webhook并保存appKey；通过号码页嵌入式注册创建Business API账号；创建营销/通知模板，基础配置完成后充值。[绑定WhatsApp Business API原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:36>) [原文第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:40>) [原文第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:44>) [原文第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:48>) [原文第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:54>)
- 营销通侧从系统设置的营销插件/营销通路进入WhatsApp营销插件，填写牛信云API信息并保存，再另行开启插件开关。本文没有证明任一租户实际配置、审核或成功推送。[绑定WhatsApp Business API原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:58>) [原文第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:66>)

## 证据摘录

### 服务定位与能力

- 「营销通对接[【牛信云】](https://www.nxcloud.com/whatsapp)提供 WhatsApp 消息推送服务，对接账号类型为\*\*WhatsApp Business API \*\*版本，WhatsApp API 版本有以下优势：」[绑定WhatsApp Business API原文，第 18 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:18>)
  可用于支持：帮助页所述推送服务对接方及接入账号形态；其中页面标注日期为2026-10-21。
- 「支持丰富的消息形式，包括图片、视频、文件、表情，以及最多 1024 个字符的文本」[绑定WhatsApp Business API原文，第 20 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:20>)
  可用于支持：该帮助页所述消息格式与单条文本上限；不作为当前平台能力的外部核验。
- 「实时返回消息状态报告，包括消息送达、已读、失败」[绑定WhatsApp Business API原文，第 22 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:22>)
  可用于支持：帮助页对消息状态回报能力的描述；未说明回调字段或状态更新延迟。
- 「无论是账户管理、模板管理、号码管理、收发消息，都开放 API 接口」[绑定WhatsApp Business API原文，第 23 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:23>)
  可用于支持：帮助页对API开放范围的概述；不构成接口契约或权限清单。
- 「收费模式是按照对话数进行收费，不同国家不同类型的费用不一样」[绑定WhatsApp Business API原文，第 24 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:24>)
  可用于支持：帮助页对计费口径差异的提示；没有费率或计算示例。

### 对接条件与牛信云侧操作

- 「需要前往牛信云进行注册、充值、创建 WhatsApp 账号、创建模板并绑定 API 信息到营销通后，即可在营销通调用 CRM 业务数据进行消息群发。」[绑定WhatsApp Business API原文，第 28 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:28>)
  可用于支持：帮助页给出的第三方账号、WhatsApp账号、模板、营销通绑定和CRM群发前后关系。
- 「在完成绑定注册前，需要提前注册 FaceBook 账号，后期绑定授权时需要使用。」[绑定WhatsApp Business API原文，第 32 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:32>)
  可用于支持：帮助页明确的Facebook账号准备要求；原文拼写保留，不推测授权范围。
- 「首先按操作指引进行认证。」[绑定WhatsApp Business API原文，第 36 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:36>)
  可用于支持：CPaaS账号开通后需按引导认证；认证材料、审核时长未列明。
- 「新建数据同步应用： 应用名称：」[绑定WhatsApp Business API原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:40>)
  可用于支持：帮助页给出的应用名、webhook示例与启用状态；不是租户当前配置或webhook完整契约。
- 「保存完成后，记录应用 appKey，后面绑定营销通需要使用此数据。」[绑定WhatsApp Business API原文，第 40 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:40>)
  可用于支持：appKey作为后续营销通绑定信息的说明；图中具体值被遮挡。
- 「进入列表后点击**嵌入式注册**开始新建 WhatsApp Business API 账号」[绑定WhatsApp Business API原文，第 44 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:44>)
  可用于支持：号码列表的注册入口与账号创建动作；具体授权注册过程由帮助页链接到牛信云说明。
- 「进行营销、通知模板新建」[绑定WhatsApp Business API原文，第 48 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:48>)
  可用于支持：牛信云号码页中创建营销/通知模板的入口，不表示模板已通过WhatsApp审核。
- 「牛信云基础配置完成，可以前往充值后进入营销通使用 WhatsAPP 进行消息推送」[绑定WhatsApp Business API原文，第 54 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:54>)
  可用于支持：帮助页所述配置完成后的充值与返回营销通顺序；原文的WhatsAPP大小写保留。

### 营销通插件配置与结果边界

- 「登录营销通，访问」[绑定WhatsApp Business API原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:58>)
  可用于支持：营销通插件的帮助页菜单路径。
- 「填写在牛信云获取的 API 信息，点击保存即可绑定完成」[绑定WhatsApp Business API原文，第 58 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:58>)
  可用于支持：营销通的凭据信息绑定动作。截图把输入项标为AccessKey、AccessSecret和AppKey。
- 「保存完成后，点击插件开关，开启 WhatsApp 营销插件」[绑定WhatsApp Business API原文，第 66 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:66>)
  可用于支持：保存绑定后仍需单独开启插件的步骤。
- 「完成上述操作后，在对应页面检查处理结果，并与本步骤的目标核对。」[绑定WhatsApp Business API原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:72>)
  可用于支持：帮助页仅提供通用检查要求；未给出具体成功状态、验收指标或回调检查步骤。
- 「无法继续操作时，先核对上文说明的条件和输入信息；遇到权限提示时，请管理员确认访问权限。」[绑定WhatsApp Business API原文，第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:76>)
  可用于支持：一般排障和权限提示；不是WhatsApp API的错误码或修复清单。

## 原图与界面线索

![WhatsApp版本能力对照表](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-01.png) [绑定WhatsApp Business API原文，第 26 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:26>)

图1：截图红框突出WhatsApp Business API一列，与WhatsApp Messenger和WhatsApp Business并列；表格列出商业号/企业号、API接口、发送限制、群组、多人工、模板、官方认证、费用和封号风险等帮助页对照。截图中的“无限制/低风险”等措辞只可归因于该页展示，不能视为当前平台的统一规则或账号保证。

![牛信云与CRM群发对接流程](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-02.png) [绑定WhatsApp Business API原文，第 30 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:30>)

图2：流程图从营销插件开通和查看入口进入牛信云，之后展示注册牛信云账号、充值、注册WhatsApp账号、创建集成应用获取API Key并配置插件；群发端展示选择市场活动、目标人群、WhatsApp账号和模板参数，再调用群发接口，并以回调事件更新送达/阅读状态。该图是帮助页流程示意，不构成接口实现契约或当前可用状态证明。

![牛信云首页与认证入口](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-03.png) [绑定WhatsApp Business API原文，第 38 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:38>)

图3：牛信云首页展示账号信息、AccessKey/AccessSecret查看入口、余额和API接入流程；红框标出企业认证入口。界面中的余额及凭据遮挡值为示例，不能用于当前账户核验。

![牛信云客户应用新增表单](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-04.png) [绑定WhatsApp Business API原文，第 42 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:42>)

图4：客户应用页的新增弹窗提供应用名称、webhook、启用状态字段及取消/确定按钮；背景列表还展示示例应用和状态。截图只证明字段入口可见，不证明示例应用属于当前租户或webhook联通。

![WhatsApp号码列表与嵌入式注册入口](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-05.png) [绑定WhatsApp Business API原文，第 46 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:46>)

图5：号码列表上方有号码搜索、重置和“嵌入式注册”入口；表格可见号码、连接状态、商户发起会话限制、号码质量、显示名称及审核状态，样例含已连接、质量GREEN和APPROVED/DECLINED状态。这些值不能说明本租户号码或现行规则。

![牛信云模板列表](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-06.png) [绑定WhatsApp Business API原文，第 50 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:50>)

图6：模板页显示新增入口、名称、质量、类别、内容、语言、审核状态及编辑/删除操作；样例有MARKETING、UTILITY、AUTHENTICATION类别和已批准/拒绝状态，不据此推断当前审核策略。

![牛信云模板编辑表单](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-07.png) [绑定WhatsApp Business API原文，第 52 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:52>)

图7：新增模板弹窗展示模板名、语言、模板类型、头部、内容、尾部、按钮和手机预览控件。占位符内容仅为填写示例；输入框与当前模板审批或发送结果无关。

![营销通WhatsApp营销插件设置表单](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-08.png) [绑定WhatsApp Business API原文，第 60 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:60>)

图8：营销通系统设置侧栏展示营销渠道卡片和WhatsApp营销插件；设置弹窗突出AccessKey、AccessSecret、AppKey三个必填输入项及保存/取消按钮。它是配置字段示例，不证明凭据有效或连接完成。

![牛信云账号凭据区域](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-09.png) [绑定WhatsApp Business API原文，第 62 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:62>)

图9：牛信云账号信息区域显示AccessKey和AccessSecret字段以及“点击查看”入口，具体值被遮挡。

![牛信云客户应用appKey](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-10.png) [绑定WhatsApp Business API原文，第 64 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:64>)

图10：客户应用列表展示应用名称和appKey列，红框标出示例Key，值被部分遮挡；帮助页说明该Key供营销通后续绑定，不用于推断当前租户凭据。

![营销通WhatsApp营销群发任务空列表](../assets/fxiaoke-help/ba7e-5d0f-dc14-e304/image-11.png) [绑定WhatsApp Business API原文，第 68 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:68>)

图11：WhatsApp营销任务页显示“新建群发任务”入口、任务列表字段和“没有数据”空状态。它展示页面入口，不证明插件已启用、连接正常或消息已发送。

## 素材的可用边界

- 页面标注日期为2026-10-21；文章正文、截图和页面示例不能证明当前租户的插件状态、账号绑定、模板审核或发送结果。
- 费用仅说明按对话计费且国家和类型有差异；费率、税费、退款、结算和充值最低额未列明。
- 页面没有给出CPaaS认证材料、授权责任、webhook事件字段/签名/重试、appKey权限范围、凭据轮换、模板审核规则、开通审批人或故障码。
- 页面把Facebook注册作为绑定授权前置，但未说明账号类型、授权范围或与Meta业务账号的关系。
- 截图中的号码、余额、AccessKey、AccessSecret、appKey、模板、质量/审核状态和空列表均是帮助材料示例，不代表当前租户或实际客户。
- “预期结果与验证”和“常见问题与故障排除”只有通用提示，没有该插件专属的成功状态、消息验收或排障程序。[绑定WhatsApp Business API原文，第 72 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:72>) [原文第 76 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ba7e/5d0f/dc14/e304-绑定-WhatsApp-Business-API/article.md:76>)

## 相关

- [[纷享销客营销通WhatsApp Business API与牛信云接入机制]]：机制归纳与配置依赖。
- [[纷享销客WhatsApp官方账号与个人商户号的业务边界]]：账号产品形态及不同帮助页的日期限定对照。
- [[WhatsApp Business]]：WhatsApp Business应用与平台范围的实体说明。
- [[纷享销客营销通]]：营销通产品实体及本页出现记录。
- [[纷享销客]]：产品品牌实体及本页出现记录。
- [[纷享销客WhatsApp官方账号与个人商户号的业务边界]]：账号产品形态的另一帮助页对照；不同日期的角色、接入和CRM动作各自保留。
- [[WhatsApp Business]]：查看WhatsApp Business应用与平台范围。
