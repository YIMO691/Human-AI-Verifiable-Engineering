# 覆盖清单

八批共 55 篇，加两篇核心文章。逐章源文本均在合订稿中找到唯一的一段对应文字，可据此换算行号。全量扫描得到 375 组数字引用，拆开组内编号共 1,001 次，覆盖 1–84。这是编号层面的计数，包含落入代码块的文献号。出处内容与结论是否相符，见[主张与原始来源](sources.md)。

## 逐章结果

“数字”和“因果／规范”列指筛查命中的行数，可以重叠。0 表示没有命中该项词形。逐章判断同时参考了章节结论、模板、相关数字引用和来源。候选行在[主张索引](claim-index.md)中可逐条点开。

| 章节与原文 | 数字 | 因果／规范 | 本章核查结果 |
| --- | ---: | ---: | --- |
| [综述 AI编码的工程信任与游戏项目的全生命周期可读性](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/核心综述与理论框架/AI编码的工程信任与游戏项目的全生命周期可读性.md?plain=1#L41) | 5 | 3 | ETH 研究数字错配。另核对 Google、Meta、Ambig-SWE 和 Shen 的数值与研究条件。 |
| [框架 03-理论定稿-核心框架](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/核心综述与理论框架/03-理论定稿-核心框架.md?plain=1#L10) | 0 | 4 | 七项机制在本节明示为综合假设。系统整体的效率与维护收益仍待项目测量。 |
| [1.1 问题背景与核心命题](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第一批/01-问题背景与核心命题.md?plain=1#L36) | 1 | 12 | 31 万行是美团披露的业务系统规模。核到团队原文，发现一处围栏吞入后续标题。 |
| [1.2 研究边界、概念与证据原则](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第一批/02-研究边界、概念与证据原则.md?plain=1#L101) | 1 | 6 | 关联与因果的区分成立。文末 Anthropic 网址和数字编号不一致。 |
| [2.1 需求共识与沟通偏差](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/01-需求共识与沟通偏差.md?plain=1#L231) | 0 | 0 | 澄清权与业务裁决是协作要求。Ambig-SWE 可解释问答任务设计，不能替本地团队决定需求。 |
| [2.2 示例驱动需求分析与BDD](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/02-示例驱动需求分析与BDD.md?plain=1#L112) | 4 | 2 | 官方 Gherkin 解析器直接读取时出现额外步骤。校正后应为两个场景九步。 |
| [2.3 从业务需求到工程契约](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/03-从业务需求到工程契约.md?plain=1#L70) | 0 | 0 | C# 接口片段语法通过，示例中的资源所有权与重试行为仍需本地契约。 |
| [2.4 契约到测试与Eval的映射](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/04-契约到测试与Eval的映射.md?plain=1#L213) | 3 | 1 | 表中的 R-001 等为示例标识。可用于对照规则、测试和流水。 |
| [2.5 游戏工程案例集](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/05-游戏工程案例集.md?plain=1#L30) | 1 | 1 | UI 会话与取消语义应标为示例。构建来源或更新协议不能裁决 UI 所有权。 |
| [3.1 从个人经验到组织知识](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/01-从个人经验到组织知识.md?plain=1#L128) | 0 | 3 | 组织知识的收益可定义为观察目标。该段没有提供项目测量。 |
| [3.2 工程规范体系的分层与分类](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/02-工程规范体系的分层与分类.md?plain=1#L136) | 0 | 4 | 标准元数据 YAML 的内容本身可解析，结束围栏上的引用使后文并入模板。 |
| [3.3 Rule-ADR-SOP-Skill与自动化检查](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/03-Rule-ADR-SOP-Skill与自动化检查.md?plain=1#L18) | 0 | 1 | ADR 的决策、理由、后果可回到 Nygard。Rule、Skill 等整套分工属于作者设计。 |
| [3.4 规范生命周期与治理机制](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/04-规范生命周期与治理机制.md?plain=1#L123) | 0 | 7 | 缺陷、误报和诊断耗时是复核指标，阈值需由实际团队决定。 |
| [3.5 规范冲突-版本与可信度治理](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/05-规范冲突-版本与可信度治理.md?plain=1#L58) | 0 | 1 | 规范版本模板同时存在坏围栏与数组、字符串字段后的文献号。 |
| [3.6 游戏工程知识沉淀案例](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/06-游戏工程知识沉淀案例.md?plain=1#L17) | 0 | 1 | 订阅者生命周期有特定机制前提。文中的游戏处理方法属于假设案例。 |
| [4.1 双向可读性与全链路追溯](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/01-双向可读性与全链路追溯.md?plain=1#L151) | 0 | 2 | 维护、诊断和交接成本下降缺少相同条件下的观测，应列为待验证效果。 |
| [4.2 从结果到代码-程序理解与因果调查](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/02-从结果到代码-程序理解与因果调查.md?plain=1#L42) | 0 | 8 | 切片术语可回到 Weiser 原文。现有 1981 书目 DOI 指向其他论文。 |
| [4.3 数据溯源与业务状态演变](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/03-数据溯源与业务状态演变.md?plain=1#L135) | 3 | 0 | 示例给出了请求、操作和交易标识。负面查询仍需要账本覆盖范围。 |
| [4.4 生产可观测性设计](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/04-生产可观测性设计.md?plain=1#L78) | 1 | 2 | 被采样的追踪可能缺失。指标、日志和资产流水应区分是否权威、是否完整。 |
| [4.5 发布配置与运行版本可读性](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/05-发布配置与运行版本可读性.md?plain=1#L139) | 0 | 0 | 记录实际生效版本可用于诊断。安装、下载和生效三个状态要分别举证。 |
| [4.6 游戏业务诊断与Runbook设计](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/06-游戏业务诊断与Runbook设计.md?plain=1#L43) | 0 | 0 | 合成样例暴露诊断图缺少“查询水位未知”的停止分支。 |
| [4.7 可读性证据模型与实施检查表](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/07-可读性证据模型与实施检查表.md?plain=1#L40) | 6 | 1 | 追溯清单的数组混入文献号。L0–L4 是手册的成熟度分级。 |
| [5.1 Harness-Engineering概念与架构](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/01-Harness-Engineering概念与架构.md?plain=1#L82) | 0 | 3 | 核对 MCP 的工具、资源能力。对可靠性的总结限定为工程判断。 |
| [5.2 Context-Engineering与知识检索](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/02-Context-Engineering与知识检索.md?plain=1#L57) | 4 | 1 | 上下文分层是作者方案。检索任务中的位置效应不能决定游戏项目的最优分层。 |
| [5.3 Agent规则-Skill与工作流设计](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/03-Agent规则-Skill与工作流设计.md?plain=1#L146) | 0 | 0 | 规则、Skill 和工作流的组合是协作约定，实际维护成本仍需衡量。 |
| [5.4 工具权限与执行安全](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/04-工具权限与执行安全.md?plain=1#L71) | 5 | 1 | MCP、OWASP、NIST 各自支持不同层面的约束。R0–R4 是本书示例。 |
| [5.5 Agent任务执行与反馈闭环](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/05-Agent任务执行与反馈闭环.md?plain=1#L167) | 0 | 1 | 任务完成标准属于作者建议。演示性检查表可供评审。 |
| [5.6 Harness可观测性与审计](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/06-Harness可观测性与审计.md?plain=1#L105) | 0 | 0 | 操作和权限记录属于审计设计。供应商文档不能直接证明某项目已有这些记录。 |
| [5.7 Harness评测与治理](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/07-Harness评测与治理.md?plain=1#L52) | 0 | 6 | 评测模板的字符串后混入文献号。实验对照组用于设计，尚无项目效果。 |
| [5.8 游戏工程Harness参考架构](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/08-游戏工程Harness参考架构.md?plain=1#L13) | 0 | 0 | 第一张架构图的边定义和结束围栏同时混入引用。 |
| [6.1 Eval的定位与评测对象](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/01-Eval的定位与评测对象.md?plain=1#L31) | 0 | 1 | 任务、运行、判定器与轨迹可查 Anthropic 原文。分数只在给定任务与环境中解释。 |
| [6.2 评测设计-任务集与判定器](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/02-评测设计-任务集与判定器.md?plain=1#L58) | 0 | 1 | YAML 判定项后有文献号。评测独立性需要用隔离与反例作证。 |
| [6.3 需求理解与工程契约Eval](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/03-需求理解与工程契约Eval.md?plain=1#L116) | 1 | 0 | 0–2 分是评分表示例，评分边界和一致性需要校准。 |
| [6.4 Agent与Harness能力Eval](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/04-Agent与Harness能力Eval.md?plain=1#L30) | 0 | 7 | 导航、Skill、执行审计的效果以研究问题提出。用例没有给出实测提升。 |
| [6.5 软件质量测试与Eval的结合](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/05-软件质量测试与Eval的结合.md?plain=1#L110) | 0 | 0 | 软件行为与判定器均需检验。须用已知错误判断测试是否会误放行。 |
| [6.6 基准测试与真实项目评测](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/06-基准测试与真实项目评测.md?plain=1#L24) | 5 | 2 | 核对 500 题出处、撤用声明和 METR 的 50% 定义。两项基准在表内缺原始出处。 |
| [6.7 Eval数据集治理与持续回归](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/07-Eval数据集治理与持续回归.md?plain=1#L40) | 1 | 5 | grader_version 后混入引用，模板解析失败。“接近 100%”是饱和情形举例。 |
| [6.8 评测指标与实验方法](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/08-评测指标与实验方法.md?plain=1#L84) | 0 | 9 | 返工、事故、排障和交接均列为待观察的收益，不应提前填入结果。 |
| [6.9 游戏工程Eval实践方案](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/09-游戏工程Eval实践方案.md?plain=1#L132) | 8 | 1 | 两个空值被解析成字符串。约 50 个样本是建议的初始集合。 |
| [7.1 生产反馈闭环与工程进化](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/01-生产反馈闭环与工程进化.md?plain=1#L7) | 0 | 3 | 生产反馈到规范更新是作者的流程设计，风险是否下降另需观测。 |
| [7.2 事故响应与协同机制](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/02-事故响应与协同机制.md?plain=1#L7) | 0 | 1 | 核对 Google 事件响应角色。修结束围栏后还要校验 recorder 的空值类型。 |
| [7.3 无责复盘与系统性原因分析](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/03-无责复盘与系统性原因分析.md?plain=1#L9) | 0 | 1 | 无责复盘和跟踪行动项有 SRE 原文。具体组织成效仍取决于实际执行。 |
| [7.4 行动项治理与防止问题复发](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/04-行动项治理与防止问题复发.md?plain=1#L5) | 0 | 5 | 闭环与验收是治理建议，行动有效性需要后续证据。 |
| [7.5 客户反馈-运营数据与工程回流](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/05-客户反馈-运营数据与工程回流.md?plain=1#L71) | 0 | 1 | 设备型号崩溃增加是演示性观察，需保留数据来源、时间窗与分母。 |
| [7.6 SLO-Error-Budget与变更风险治理](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/06-SLO-Error-Budget与变更风险治理.md?plain=1#L53) | 2 | 4 | 五项 DORA 指标已核对，99.9% 是算例。“推理成本”的含义需要限定。 |
| [7.7 知识持续进化与组织学习](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/07-知识持续进化与组织学习.md?plain=1#L113) | 0 | 3 | 检索与重复操作可节省多少成本属于待测假设，组织学习理论不能给出本地结果。 |
| [7.8 游戏工程生产反馈实践方案](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/08-游戏工程生产反馈实践方案.md?plain=1#L136) | 2 | 7 | 3–5 个问题和 5–10 个样本是起步建议。章节描述的是参考方案。 |
| [8.1 综合框架与整合审查](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/01-综合框架与整合审查.md?plain=1#L51) | 7 | 2 | 架构图结束围栏影响后续章节呈现。返工收益已被原文列作研究问题。 |
| [8.2 目标工程体系架构与职责边界](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/02-目标工程体系架构与职责边界.md?plain=1#L108) | 0 | 1 | 分层是逻辑责任模型，实际部署边界由团队通过规模和维护成本决定。 |
| [8.3 工程资产模型与仓库结构](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/03-工程资产模型与仓库结构.md?plain=1#L99) | 10 | 0 | 三个数组字段后含引文。表中工程资产 ID 属于示例命名。 |
| [8.4 端到端工作流与质量门禁](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/04-端到端工作流与质量门禁.md?plain=1#L38) | 5 | 1 | L0–L4 是此处的变更风险等级，不能与上下文层级或成熟度直接换算。 |
| [8.5 Agent Harness实施蓝图](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/05-Agent%20Harness实施蓝图.md?plain=1#L55) | 0 | 2 | 上下文模板的空数组后混入引用。拟置入的权限需由实际环境验证。 |
| [8.6 Eval平台与持续验证实施蓝图](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/06-Eval平台与持续验证实施蓝图.md?plain=1#L27) | 1 | 1 | 版本、禁止行为、人工审阅等字段后混入引文。10–20 例是起步建议。 |
| [8.7 游戏工程落地参考方案](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/07-游戏工程落地参考方案.md?plain=1#L92) | 0 | 0 | 排行榜的缺失结果调查属于落地参考。没有对应生产日志可供本次证明。 |
| [8.8 实施路线与成熟度模型](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/08-实施路线与成熟度模型.md?plain=1#L33) | 9 | 2 | 阶段资产数量与 L0–L5 成熟度是实施建议。成本和效果需要基线。 |
| [8.9 风险-成本与反模式](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/09-风险-成本与反模式.md?plain=1#L40) | 0 | 4 | 投入与收益清单用于决定是否继续建设，尚无实际收益数值。 |
| [8.10 试点项目实施包与验收标准](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/10-试点项目实施包与验收标准.md?plain=1#L149) | 4 | 0 | 原包 YAML 报错可复现。试点领域及其历史样本仍属示例。 |

## 84 个书目入口

每行连接候选稿书目原位，HTTP 栏是本次匿名请求的实际响应。200 只表明入口返回内容。202、403、连接失败时另查作者、出版机构或注册元数据。不能凭状态码把论文判为失效。以下明确列出了核到正文、书目或仅链接的范围。没有对 1,001 次编号出现逐对签发全文核验结论。

| 编号及书目原位 | HTTP | 本次核到的范围 |
| --- | ---: | --- |
| [1 · 美团技术团队. 用 Agent 评测思路管理 AI Coding——31 万行代码 AI 重构的实践](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L7) | 连接未完成 | 本机连接失败，另从官网正文核到 31 万行及案例背景 |
| [2 · Parnas D L. On the Criteria To Be Used in Decomposing Systems …](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L8) | 403 | DOI 出版入口受限。与 NASA 一并列为方法背景，成本因果仍待证 |
| [3 · Brooks F P. No Silver Bullet—Essence and Accidents of Software…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L9) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [4 · Hoare C A R. An Axiomatic Basis for Computer Programming](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L10) | 403 | DOI 出版入口受限。基本理论不能证明某游戏已存在历史样本 |
| [5 · NASA. SWE-052: Bidirectional Traceability](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L11) | 200 | Ver D、SWE-052、§3.12.1 与类别表 |
| [6 · OpenAI. Harness engineering: leveraging Codex in an agent-firs…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L12) | 200 | 已核工程案例页，作为 Harness 的团队实践依据 |
| [7 · Anthropic. Effective context engineering for AI agents](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L13) | 200 | 最终地址与 [84] 相同 |
| [8 · Cucumber. Example Mapping](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L14) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [9 · Clark H H, Brennan S E. Grounding in Communication](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L15) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [10 · Sigelman B H, Barroso L A, Burrows M, et al. Dapper, a Large-S…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L16) | 200 | Google Research 的 Dapper 报告入口。请求跟踪与权威账本分开 |
| [11 · Cucumber. Behaviour-Driven Development](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L17) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [12 · Cucumber. Gherkin Reference](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L18) | 200 | 已核官方 Gherkin 语法，并实际解析章节模板 |
| [13 · ISO/IEC/IEEE. ISO/IEC/IEEE 29148:2018 Systems and software eng…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L19) | 403 | 另经 ISO 官网核到第二版、范围和状态。详细条款待核 |
| [14 · Eiffel Software. Design by Contract and Assertions](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L20) | 连接未完成 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [15 · Lamport L. TLA+](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L21) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [16 · TLA+ Foundation. tlaplus/tlaplus: TLA+ tools](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L22) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [17 · Harel D. Statecharts: A Visual Formalism for Complex Systems](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L23) | 404 | 截断 DOI 返回 404。已从登记机构核对完整 DOI |
| [18 · Hypothesis. Hypothesis Documentation](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L24) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [19 · Ambig-SWE. Interactive Agents to Overcome Underspecification i…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L25) | 200 | 作者稿 v3 全文，核到图 2、表 2。书目题名须修正 |
| [20 · Anthropic. Demystifying evals for AI agents](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L26) | 200 | 官方评测文章的任务、trial、grader 与结果定义 |
| [21 · Nygard M. Documenting Architecture Decisions](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L27) | 200 | 核到 ADR 作者原文和文档结构 |
| [22 · ADR GitHub Community. Architecture Decision Records](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L28) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [23 · Google. Engineering Practices](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L29) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [24 · Winters T, Manshreck T, Wright H, eds. Software Engineering at…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L30) | 连接未完成 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [25 · AWS. Develop and test runbooks](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L31) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [26 · Agent Skills. Agent Skills Overview](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L32) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [27 · Spotify/Backstage. Software Catalog](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L33) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [28 · OpsLevel. Platform and Agentic Delivery product documentation](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L34) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [29 · CMU. Whyline for Java Project](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L35) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [30 · Ko A J, Myers B A. Debugging reinvented: asking and answering …](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L36) | 403 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [31 · Weiser M. Program Slicing](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L37) | 202 | 返回 202。Crossref 确认错指 Peercy，已对照 Weiser 会议原文 |
| [32 · Buneman P, Khanna S, Tan W C. Why and Where: A Characterizatio…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L38) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [33 · Chapman A, Jagadish H V. Why Not?](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L39) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [34 · OpenTelemetry. Documentation: Signals, Context Propagation and…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L40) | 200 | 核到 OpenTelemetry 的采样概念，另查具体指南 |
| [35 · Google. Monitoring Distributed Systems](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L41) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [36 · Google. Example SLO Document: Game Service](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L42) | 200 | 核到游戏示例 SLO 表及错误预算说明 |
| [37 · Fowler M. Event Sourcing](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L43) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [38 · Microsoft. PlayFab Economy v2: Transaction History](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L44) | 200 | 核到官方交易历史说明及缺失事件的限制 |
| [39 · OpenSSF. Supply-chain Levels for Software Artifacts (SLSA)](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L45) | 200 | 核到 SLSA v1.2 Build Track 及来源等级 |
| [40 · The Update Framework. TUF Specification and Documentation](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L46) | 200 | 核到 TUF v1.0.37 和 §2.1，未提供 UI 会话业务规则 |
| [41 · Anthropic. Building effective agents](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L47) | 200 | 团队实践资料，Agent/Eval 定义另与 [6]/[20] 对照 |
| [42 · Anthropic. Skills Repository](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L48) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [43 · Model Context Protocol. Specification](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L49) | 200 | 固定版本 2026-07-28，核到功能与同意、授权部分 |
| [44 · Model Context Protocol. Security Best Practices](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L50) | 200 | 与 [83] 最终到达同一草案页 |
| [45 · OWASP. Top 10 for LLM Applications](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L51) | 200 | OWASP 项目入口，具体清单另见 [82] |
| [46 · NIST. Artificial Intelligence Risk Management Framework (AI RMF)](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L52) | 200 | AI 100-1 v1.0 §5，PDF 页 25 起 |
| [47 · SWE-bench. Official Benchmark and Leaderboard](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L53) | 200 | 基准项目入口，Verified 的范围另核 [50]/[51] |
| [48 · OpenAI. Evaluation best practices](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L54) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [49 · Jimenez C E, Yang J, Wettig A, et al. SWE-bench: Can Language …](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L55) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [50 · OpenAI. Introducing SWE-bench Verified](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L56) | 200 | 核到 2024 年发布说明及 500 题 |
| [51 · OpenAI. Why SWE-bench Verified no longer measures frontier cod…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L57) | 200 | 核到 2026 年撤用声明及判定和暴露问题 |
| [52 · OpenAI. Separating signal from noise in coding evaluations](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L58) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [53 · SWE-rebench. Continuously collecting fresh software engineerin…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L59) | 200 | 核到 NeurIPS 的论文摘要与新任务采样目的 |
| [54 · Harbor/Terminal-Bench. Terminal-Bench 2.0](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L60) | 200 | 终端任务仓库。示例任务与本地商业项目分开 |
| [55 · Harbor. Agent Evaluation Framework](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L61) | 200 | Harbor 框架项目入口 |
| [56 · METR. Task-Completion Time Horizons](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L62) | 200 | Time Horizon 1.1 的 Methodological Details 与 50% 定义 |
| [57 · Google. Postmortem Culture](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L63) | 200 | SRE Workbook 第 10 章的复盘和行动项 |
| [58 · Google. Incident Management Guide](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L64) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [59 · Google. Incident Response](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L65) | 200 | SRE Workbook 第 9 章事件响应分工 |
| [60 · Google. Managing Incidents](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L66) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [61 · Google. Example Error Budget Policy: Game Service](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L67) | 200 | 核到示例游戏错误预算政策 |
| [62 · DORA. Research Publications](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L68) | 200 | 研究索引。三份具体 DORA 报告另见全文定位 |
| [63 · DORA. DORA Metrics Guide](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L69) | 200 | 当前五项指标及吞吐／不稳定性分组 |
| [64 · DORA. Capabilities Catalogue](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L70) | 200 | 能力目录及小批量专题，另与报告全文对照 |
| [65 · Google. Lessons Learned from Other Industries](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L71) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [66 · Google Cloud. Data Incident Response Process](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L72) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [67 · Wang Y, et al. From Code Completion to Agentic Development: A …](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L73) | 200 | 出版社正式版，核到 2026-02-28 截止和 11 月出版 |
| [68 · Ziftci C, et al. Migrating Code At Scale With LLMs At Google](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L74) | 200 | 作者稿 v1 第 2、6 页及表 1 |
| [69 · Mockus A, et al. A Preliminary Analysis of the Impact of AI As…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L75) | 200 | ESEM 正式版第 1、11–15 页 |
| [70 · Liu N F, et al. Lost in the Middle: How Language Models Use Lo…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L76) | 200 | TACL 论文实验及图 1、3、7 |
| [71 · Böckeler B. Harness engineering for coding agent users](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L77) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [72 · Stripe. Minions: Stripe’s one-shot, end-to-end coding agents—P…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L78) | 200 | Stripe Part 2 将固定步骤和 Agent 步骤结合 |
| [73 · Gloaguen T, et al. Evaluating AGENTS.md: Are Repository-Level …](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L79) | 200 | 工作坊发布页及后续作者稿 v3 第 6 页 |
| [74 · Riot Games. Profiling: Real World Performance in League](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L80) | 200 | 核到 Sweetheart Rakan 案例及线程剖析段 |
| [75 · Shen A, Tamkin A. How AI Impacts Skill Formation](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L81) | 200 | v3 正文、表 1、图 6。书目作者缩写须改 |
| [76 · Polanyi M. The Tacit Dimension](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L82) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [77 · Nonaka I, Takeuchi H. The Knowledge-Creating Company](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L83) | 403 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [78 · Argyris C, Schön D A. Organizational Learning: A Theory of Act…](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L84) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [79 · Meyer B. Object-Oriented Software Construction](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L85) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [80 · Weiser M. Program Slicing](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L86) | 202 | 期刊登记记录为 Weiser，第 352–357 页 |
| [81 · PagerDuty. Incident Response Guide](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L87) | 200 | 已检查入口。具体段落和适用范围仍待逐句核对 |
| [82 · OWASP. Top 10 for LLM Applications](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L88) | 200 | 核到 OWASP 2025 LLM01、LLM06 |
| [83 · Model Context Protocol. Security Best Practices](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L89) | 200 | 与 [44] 归一到同一草案 |
| [84 · Anthropic. Effective context engineering for AI agents](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L90) | 200 | 与 [7] 归一到同一团队文章 |

[返回技术复核问题清单](README.md)
