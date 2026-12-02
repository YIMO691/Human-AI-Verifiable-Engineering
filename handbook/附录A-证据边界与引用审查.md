# 附录A｜证据边界与引用审查

本附录说明参考文献能够支持的范围，防止把案例、观察性研究、实验、标准和本研究推导混为一谈。

## 证据类型

- **标准/规范**：可支持其明确规定的范围、版本和条款，不自动适用于所有项目。
- **学术研究**：可支持研究设计和样本范围内的发现，需区分相关性、因果性和外推边界。
- **企业实践**：可证明该企业公开描述过某种做法，不自动证明普遍有效。
- **工具文档**：可说明特定版本工具的功能与限制，不代表完整工程方法。
- **本研究综合**：由多个来源和工程分析形成的框架，不冒充外部标准。

## 来源边界表

| 正文编号 | 内部 ID | 主要支持范围 | 关键限制 |
|---:|---|---|---|
| [1] | SRC-001 | 一手企业实践；直接支持文中所述该团队的“人人对齐→人机对齐”、专家定向+AI排查、规范/SOP/评测与渐进式技术债治理。 只能证明该团队在该案例中的实践，不能证明对所有组织普遍有效；所有数字须带原文语境。 | 保留；正文引用具体段落和日期。 |
| [2] | SRC-002 | ACM/Crossref 元数据与摘要相符：CACM 15(12), 1053–1058, 1972。支持模块划分标准影响灵活性、可理解性和开发效率。 不要简化为“多拆模块/文件就是模块化”；核心是按变化与信息隐藏选择分解标准。 | 保留；在首次论述模块化处加引用。 |
| [3] | SRC-003 | UNC 1986 技术报告 PDF 可读，作者、题名、年份和摘要均吻合。 它讨论软件本质复杂性与偶然复杂性，不是 AI Coding 不能提高效率的直接证据。 | 保留；统一完整书目，必要时补充 1987 IEEE Computer 发表版本。 |
| [4] | SRC-004 | ACM 元数据确认作者 C. A. R. Hoare，CACM 12(10), 576–580, 1969，DOI 正确。 支持程序正确性公理化/形式推理基础；不能单独证明本手册提出的所有契约模板。 | 保留；补齐卷期页码和正文具体引用。 |
| [5] | SRC-005 | NASA 官方软件工程手册页面可读，列出不同软件等级的双向追溯要求，涉及需求、设计、代码、验证和非符合项。 要求按 NASA 软件等级区分（Class A/B/C/D/F）；不可将 NASA 约束直接宣称为所有游戏项目的强制标准。 | 保留；正文注明 NASA 项目适用等级与借鉴边界。 |
| [6] | SRC-007 | OpenAI 官方文章，2026-02-11；描述团队以 Codex 作为主要执行者、工程师重定义角色、提高应用可读性、仓库知识作为事实来源、约束架构和反馈循环。 属于 OpenAI 团队案例和经验，不是行业标准；“零人工编写代码”和效率估算应注明是该团队的实验口径。 | 保留；每个案例性主张加限定语。 |
| [7] | SRC-008 | 原 /engineering/ URL 重定向至 /research/effective-context-engineering-for-ai-agents；页面发布日期 2025-09-29，明确讨论 context engineering、上下文效用、检索和上下文配置。 原 URL 已重定向；文章为方法性工程观点，不是对所有上下文策略的对照实验。 | 替换为当前 canonical URL：https://www.anthropic.com/research/effective-context-engineering-for-ai-agents |
| [8] | SRC-009 | 官方指南明确用于开发前澄清验收标准；用 Story、Rule、Example、Question 卡片组织讨论。 这是轻量需求发现方法，不要求所有需求都使用 Gherkin，也不保证消除全部歧义。 | 保留；引用到需求澄清方法处。 |
| [9] | SRC-010 | Stanford 托管 PDF 可读，章节题名、作者、共同知识/common ground 与互动协调内容匹配。 这是人类沟通研究章节，不是专门针对人与 AI 的实验；应用到人机沟通属于本研究迁移推论。 | 保留；补齐书名、编者、出版社和页码。 |
| [10] | SRC-011 | Google Research 元数据和原始技术报告 PDF 均可找到；作者、2010 年、采样、Trace/Span、低开销和分布式请求关联等内容吻合。 原 Google Research 页面主要是出版入口；应优先引用原始 PDF。Dapper 是 Google 内部系统论文，不等于 OpenTelemetry 标准。 | 保留；将 PDF 作为主链接：https://research.google.com/archive/papers/dapper-2010-1.pdf |
| [11] | SRC-012 | 官方文档说明 BDD 通过跨角色协作建立共同理解、快速小迭代、以具体示例连接概念和实现。 不能把 BDD 等同于只写 Given/When/Then，也不是所有团队必须采用的流程。 | 保留。 |
| [12] | SRC-013 | 官方语法文档可读，说明关键字、Scenario/Rule/Example、Given/When/Then 等结构。 仅支持 Gherkin 语法和可执行规格表达，不证明需求质量或业务规则正确。 | 保留；明确其为语法参考。 |
| [13] | SRC-014 | ISO 官方标准页确认题名、版本、2018-11 发布；页面说明 2024 年复审确认该版本仍有效，并提示 DIS 版本预计替代。 正式引用必须写版本与核验日期；当前页面已提示新版本进程，出版时需再次检查。 | 保留并注明 2018 版、2024 确认及待替代状态。 |
| [14] | SRC-016 | Eiffel 官方教程页面可读，介绍 Design by Contract、前置条件、后置条件和不变量。 这是 Eiffel 语言生态的教程资料，不是跨语言规范；应用到 C#/Unity 属于概念借鉴。 | 保留；将其标注为方法示例，并补充通用契约理论来源。 |
| [15] | SRC-017 | Lamport 官方页面说明 TLA+ 用数学方式描述程序/系统，尤其适合并发和分布式系统；TLA+ 已交由 TLA+ Foundation。 该页面是作者个人旧主页，不应作为当前规范/工具的唯一入口。 | 保留为理论入口；增加 TLA+ Foundation 当前入口。 |
| [16] | SRC-018 | 官方仓库可访问，项目定位为 TLA+ Toolbox/TLC 等工具。 仓库用于工具实现，不替代 TLA+ 语言规范和建模教材。 | 保留。 |
| [17] | SRC-019 | 原始 URL 被截断为 https://doi.org/10.1016/0167-6423(87；完整 DOI 已确认是 10.1016/0167-6423(87)90035-9。论文发表于 Science of Computer Programming 8(3), 231–274, 1987。 原链接不可用是文档录入错误；论文支持层级、并发、通信等 Statecharts 表达能力。 | 必须修复为：https://doi.org/10.1016/0167-6423(87)90035-9 |
| [18] | SRC-020 | 官方文档可访问，当前页面为 Hypothesis 6.170.27，定位为 Python property-based testing 库，支持生成输入、边界探索和反例缩减。 它是 Python 工具，不可直接作为 Unity/C# 工具推荐；概念可迁移，具体工具需另选（如 FsCheck 等）。 | 保留但明确 Python 限定；C# 案例另补 .NET 工具。 |
| [19] | SRC-023 | arXiv 页面确认 v3（2026-02-21）、ICLR 2026 接收；研究识别 underspecification、提澄清问题、利用交互信息，摘要报告最高 74% 相对提升。 结果依赖该基准、任务、模型和交互设置；不能泛化为所有真实软件任务的成功率提升。 | 保留；引用时注明 v3/ICLR 2026 和实验范围。 |
| [20] | SRC-024 | 官方文章 2026-01-09；明确 Eval 结构、Task/Trial/Grader/Transcript、多轮评测、环境和评分器等。 企业实践，不是行业统一规范；需要结合具体评测对象。 | 保留；正文区分 Agent Harness 与 Evaluation Harness。 |
| [21] | SRC-025 | 作者原文 2011-11-15 可访问，说明架构决策记录动机、短小模块化记录和决策后果。 是实践文章，不是标准；ADR 模板可按团队调整。 | 保留；补充 ADR 的状态/历史管理是后续实践演化。 |
| [22] | SRC-026 | ADR 社区页面定义 ADR 为记录单个架构决策及其理由、权衡和后果。 社区导航不是强制标准，模板有多种。 | 保留。 |
| [23] | SRC-027 | Google 官方开源工程实践页面可访问，当前主要入口是 Code Review Guidelines（Reviewer/Author Guides）。 原文若称其覆盖所有工程领域则过宽；当前目录不等于完整 Google 内部规范。 | 保留；缩小表述为公开 Code Review 实践。 |
| [24] | SRC-028 | Abseil 官方页面确认该书 2020 年出版，提供 HTML 免费版本；主题为代码库可持续性和 Google 工程实践。 不是 Google 所有内部制度的完整披露；具体章节应引用章节页。 | 保留；对知识分享、文档、Review 等主张补具体章节链接。 |
| [25] | SRC-029 | AWS 官方指南直接要求 Runbook 说明结果、工具、权限、步骤、Owner、错误处理和升级路径，并强调版本控制与测试。 AWS 最佳实践，非普遍强制标准；应按团队规模裁剪。 | 保留。 |
| [26] | SRC-030 | 官方开放格式文档说明 Skill 为含 SKILL.md 的目录，可带 scripts/references/assets，并通过 discovery/activation/execution 渐进披露。 Skill 解决程序性知识封装，不自动成为业务规则权威来源；需标注规范版本。 | 保留。 |
| [27] | SRC-031 | Backstage 官方文档明确 Catalog 用代码旁元数据 YAML 管理软件实体、Owner 和可发现性。 它是开发者门户/目录方案，不等于通用知识库或规范治理系统。 | 保留；用途限定为软件目录和 Owner/Metadata。 |
| [28] | SRC-032 | 当前官网已转向 Agentic Delivery Engine/平台营销定位，页面包含厂商自述的 Context、Orchestration、Guardrails 等。 厂商营销页面不是独立评估，也不能直接作为“成熟度标准”的证据。 | 保留为商业产品观察案例；必须标注厂商自述，另找中立技术文档。 |
| [29] | SRC-033 | CMU 页面明确介绍 Whyline 能针对程序输出提出 Why/Why-not 问题；页面同时标注源码 unmaintained，并列出 Java 1.5+、仅支持特定文本/图形输出的限制。 只能作为历史研究原型和概念演示，不应推荐为当前生产工具。 | 保留但加醒目历史/不维护/输入输出范围限制。 |
| [30] | SRC-034 | ACM 元数据确认 ICSE 2008，301–310，DOI 正确；摘要直接支持 Why/Why-not 程序行为调试。 论文结果和工具能力有具体实验范围，不能泛化成自动根因证明。 | 保留；补齐作者、会议、页码。 |
| [31] | SRC-035 | 当前引用 DOI 10.1109/TSE.1981.234534 不正确。Weiser 的 1981 原始论文是 ICSE 会议论文（439–449），没有该 DOI；其 1984 IEEE TSE 期刊论文 DOI 为 10.1109/TSE.1984.5010248。 当前引用属于书目错误，必须修正；程序切片定义可引用 1981 会议论文或 1984 TSE 版本。 | 将 DOI 改为 https://doi.org/10.1109/TSE.1984.5010248，并在书目注明 1984；若引用 1981 版则去掉 DOI。 |
| [32] | SRC-036 | 爱丁堡大学页面确认作者、ICDT 2001、页码 316–330；摘要明确区分 why provenance 与 where provenance。 支持数据库查询结果的来源解释，不直接证明所有游戏业务都应做完整数据溯源。 | 保留；补 DOI 10.1007/3-540-44503-X_20。 |
| [33] | SRC-037 | 原始 PDF 可读，论文提出 Why-not 查询答案模型和定位数据被排除的操作。 数据库查询结果缺失解释研究，不等于业务规则或线上根因自动诊断。 | 保留；补完整会议书目信息（SIGMOD 2009）。 |
| [34] | SRC-038 | 官方文档明确包含 Traces、Metrics、Logs、Baggage、Context Propagation、Semantic Conventions 等概念。 文档总入口需配合具体概念页引用；OpenTelemetry 规范不等于业务审计完整性。 | 保留；关键主张改引 Signals、Context Propagation 和 Semantic Conventions 页面。 |
| [35] | SRC-039 | Google SRE 章节可访问，作者 Rob Ewaschuk；支持分布式系统监控和告警设计。 章节主要讨论监控原则，不直接支持所有业务可观测性字段设计。 | 保留。 |
| [36] | SRC-040 | 页面明确是 Example Game Service，包含排行榜/league tables 的数据管线和 SLI/SLO 示例。 这是 2018 年示例服务文档，不是当前商业游戏标准；可支持新鲜度、正确性等区分，但应引用具体表格条目。 | 保留并注明 2018 示例，不可将示例阈值照搬。 |
| [37] | SRC-041 | 原文可访问，定义将状态变化作为事件序列保存并可重建过去状态；页面明确声明内容仍是 draft。 是作者草稿文章，不是正式标准；事件溯源不是一般日志/审计的同义词，也不是默认方案。 | 保留但标注 Draft；最好补充成熟架构书/官方实现文档。 |
| [38] | SRC-042 | Microsoft Learn 页面说明 Economy v2 Inventory Transaction History 可查询玩家库存操作，帮助排障；并明确某些事件（如 CollectionCreated/Deleted）不会显示。 页面需要授权访问部分内容；交易历史并非完整审计事件流，不能声称覆盖全部库存状态变化。 | 保留并明确遗漏事件限制及 API 权限边界。 |
| [39] | SRC-043 | 官方主页显示当前规范版本入口为 SLSA v1.2，定位为软件供应链完整性/构建来源等安全框架。 SLSA 重点是供应链安全和构建完整性，不直接解决运行时业务版本追踪全部问题。 | 保留；引用时标注版本 v1.2。 |
| [40] | SRC-044 | 官方页面说明 TUF 是软件更新系统安全框架，保护更新系统免受仓库或签名密钥被攻陷等攻击；页面称 CNCF Graduated。 TUF 解决更新元数据和安全信任问题，不等于完整热更新业务发布系统。 | 保留；说明适用边界。 |
| [41] | SRC-045 | 官方文章 2024-12-19；明确区分预定义路径 Workflow 与模型动态控制的 Agent，并建议优先简单可组合模式。页面提示工具生态已变化。 文章对 Agent 结构的概念仍有参考价值，但工具栈建议可能过时。 | 保留作概念资料；标注 2024 文章及 tooling landscape 已变化。 |
| [42] | SRC-046 | 官方 GitHub 仓库为 Agent Skills 公共实现与示例。 仓库示例不是规范唯一实现；具体 Skill 需审查版本和许可。 | 保留。 |
| [43] | SRC-047 | 当前页面重定向至版本化规范 2026-07-28，明确 MCP 是连接 LLM 应用与外部数据/工具的开放协议，定义 Hosts/Clients/Servers、Tools/Resources 等。 引用必须标注版本；协议标准化互操作，不自动提供业务权限、安全或结果正确性。 | 保留；引用固定版本 URL：https://modelcontextprotocol.io/specification/2026-07-28 |
| [44] | SRC-048 | 旧 /specification/draft/basic/ 路径已重定向到 docs/draft/tutorials/security/security_best_practices；内容覆盖 confused deputy、SSRF、Token passthrough、scope minimization 等。 当前页面仍属于 Security Best Practices 指南，需在出版时确认其是否 Draft/稳定状态；原链接已过时。 | 替换为：https://modelcontextprotocol.io/docs/draft/tutorials/security/security_best_practices，并注明核验日期和文档状态。 |
| [45] | SRC-049 | 旧 URL 重定向至 OWASP GenAI Security Project；项目已扩展，最新 LLM Top 10 在 genai.owasp.org/llm-top-10/。 不能把旧项目页当成最新 Top 10 内容；应使用当前版本和具体风险条目。 | 替换为：https://genai.owasp.org/llm-top-10/，并标明版本年份。 |
| [46] | SRC-050 | NIST 官方 AI RMF 入口存在，适合支持 AI 风险治理、管理和测量框架。 泛入口不足以支持某个具体控制项；需引用 AI RMF 1.0、Playbook 或 Generative AI Profile 的具体文件。 | 保留总入口并补充 NIST AI RMF 1.0 与 Generative AI Profile 的具体链接/版本。 |
| [47] | SRC-052 | 官方站点显示 Full 2294 tasks/12 Python repositories，Verified 500 human-filtered subset，提供不同 benchmark 视图。 Leaderboard 随模型、Harness、环境和时间变化；不能把分数解释为目标私有项目的可靠性。 | 保留；所有引用分数需记录模型/Agent/Harness/任务版本/日期。 |
| [48] | SRC-054 | OpenAI 官方 API 文档可访问，包含评测目标、数据集、指标、grader、人工评估和持续迭代实践。 属于 OpenAI 平台指南，API 功能和路径随版本变化；不是完整的通用统计学教材。 | 保留；引用时标注访问日期与 API 文档版本。 |
| [49] | SRC-055 | arXiv 页面确认 2023-10-10 提交、v3 2024-11-11 修订；2294 个真实 GitHub Issue，12 个 Python 仓库。 该论文的初始模型结果不代表 2026 当前模型水平。 | 保留；引用时说明使用论文 v3 和任务规模。 |
| [50] | SRC-056 | OpenAI 官方文章 2024-08-13 发布，描述从 SWE-bench 筛选人工验证子集；页面更新至 2025-02-24。 是 Verified 初始发布依据；必须与 2026 后续弃用/污染审计一起引用。 | 保留为历史来源。 |
| [51] | SRC-057 | OpenAI 2026-02-23 官方文章明确称 Verified 越来越受污染，并分析测试过窄/过宽问题，建议转向 SWE-bench Pro。 这是 OpenAI 对该基准的审计结论，需标明作者立场和其后续推荐的利益关系；不能推广为所有 Benchmark 失效。 | 保留；引用具体审计章节并注明为 OpenAI 2026 观点。 |
| [52] | SRC-058 | OpenAI 2026-07-08 官方文章称对 SWE-bench Pro 审计发现约 30% 任务存在问题，并说明方法和人类监督审查。 “约 30%”必须限定在该审计样本/方法和时间，不可写成所有编码 Benchmark 的缺陷率。 | 保留；引用时完整写明审计范围和估计性质。 |
| [53] | SRC-059 | NeurIPS 2025 Datasets & Benchmarks Track 页面确认论文题名、作者和摘要；提出自动持续采集新鲜交互式任务，公开数据集 21,000+ Python 任务。 论文作者关于 contamination-free 的描述需保留其方法假设，不应视为绝对零污染保证。 | 保留；标注 NeurIPS 2025 论文和数据集限制。 |
| [54] | SRC-060 | 官方仓库可访问，是终端 Agent 任务基准。 基准任务集合和运行 Harness 需固定版本；不代表所有真实项目能力。 | 保留；引用具体 release/tag。 |
| [55] | SRC-061 | 官方仓库定位为 Agent 评测/改进框架，支持运行任务和管理评测执行。 工具功能随版本演进；不应只凭仓库介绍宣称适合所有企业内部 Eval。 | 保留；补版本、任务格式和运行隔离说明。 |
| [56] | SRC-064 | 页面定义以人类专家任务耗时估计 Agent 在给定成功率下的时间跨度；显示 TH 1.1，最后更新 2026-09-08，并明确页面不再主动更新。 属于特定任务集、模型、方法和时间点估计；不能推断任意商业项目长任务成功率。 | 保留并标注“非持续更新快照”；优先引用其方法论文。 |
| [57] | SRC-065 | Google SRE Workbook 章节可访问，作者信息和无责复盘、学习文化主张匹配。 无责复盘聚焦意外失效的学习，不取消安全、合规或恶意行为调查。 | 保留。 |
| [58] | SRC-066 | Google 官方指南可访问；说明准备、告警、3Cs（coordinate/communicate/control）、IC/CL/OL 角色、缓解、复盘和行动项。 组织角色是 Google IMAG 的实现方式，不必原样照搬到小团队。 | 保留；适当区分原则和具体角色实现。 |
| [59] | SRC-067 | 章节可访问，说明多团队紧急事件需要同时管理响应和解决问题。 与 Incident Management Guide 有重叠，应减少重复引用。 | 保留；作为补充章节，主引用优先 Guide。 |
| [60] | SRC-068 | SRE Book 第 14 章可访问，属于事故管理主题。 与 Workbook Incident Response/Guide 有重叠。 | 保留为延伸阅读，不必在每处重复列为独立依据。 |
| [61] | SRC-069 | 官方页面明确是 2018 年 Example Game Service 的示例政策，且适用于后端和客户端发布。 示例政策不等于通用阈值；页面上的审批和暂停策略不可直接照搬。 | 保留；标明 2018 示例和特定服务背景。 |
| [62] | SRC-070 | DORA 官方研究入口可访问，说明 DORA Core Model 来自历年研究，含 AI、平台、组织和交付主题。 主页/档案入口不是某项研究的完整证据；具体结论需引用报告。 | 保留为索引，具体主张补年度报告引用。 |
| [63] | SRC-071 | 官方指南确认当前五项软件交付指标：Change Lead Time、Deployment Frequency、Failed Deployment Recovery Time、Change Fail Rate、Deployment Rework Rate，并区分吞吐与不稳定性。 指标适用于团队/应用交付表现，不是个人绩效或软件质量总分。 | 保留；使用当前五项名称，不再沿用旧四指标/MTTR 简写。 |
| [64] | SRC-072 | DORA 官方能力目录可见 AI-accessible internal data、Customer Feedback、Documentation Quality、Monitoring and Observability、Learning Culture 等能力项。 目录用于能力导航，不是单个因果研究结果。 | 保留；具体因果/效果主张改引 DORA 年度研究。 |
| [65] | SRC-074 | Google SRE Book 第 33 章可访问，主题是比较高可靠性行业中的准备、灾难测试、复盘、自动化和决策。 不是单纯的“CAPA 手册”；原参考资料描述应准确写为跨行业经验比较。 | 保留；修正中文说明和引用章节标题。 |
| [66] | SRC-075 | Google Cloud 官方安全文档最后更新 2026-06，聚焦 Customer Data 数据安全事件，含协调、取证、产品工程、法务和通知。 范围是数据安全/隐私事件，不是所有普通服务事故的通用响应指南。 | 保留；缩窄适用范围，普通事故引用 SRE Incident Management。 |
| [67] | SRC-077 | Springer 页面确认 2026-11-13 发表；摘要自称 structured scoping survey，语料截止 2026-02-28，按五维度分类并单列 human oversight。 | 保留；不得称为 exhaustive systematic review，必须注明语料截止日期。 |
| [68] | SRC-078 | arXiv 2504.09691v1，2025-04-13；39 项迁移、3 名开发者、12 个月、595 次代码变更、93,574 edits；LLM 生成 74.45% 变更、69.46% edits；开发者估计节省 50% 时间。 | 保留；区分 LLM-only / LLM-then-human / Human-only；修正示例大整数为 123,000,000,000L；50% 是开发者估算。 |
| [69] | SRC-079 | Dagstuhl 记录确认 ESEM 2026、2026-10-05、LIPIcs 394；摘要为 Meta 10K+ 开发者、400K diffs，发现 AI 代码落地、Review 时间和 SEV 的关联受代码中心性等混杂影响。 | 保留；只能写相关性和混杂，不能写 AI 代码因果性降低 SEV。 |
| [70] | SRC-080 | ACL Anthology 确认 TACL 2024, 12:157–173, DOI 10.1162/tacl_a_00638；研究多文档问答和 key-value retrieval 的证据位置效应。 | 保留；明确不是代码任务研究，不推断 attention 权重或单次编码失败的直接机制。 |
| [71] | SRC-081 | Martin Fowler 页面确认 2026-04-02，Thoughtworks Distinguished Engineer；讨论 feedforward/feedback、steering loop、规则类别和人的角色。 | 保留；属于专家实践文章，不是同行评审实证研究。 |
| [72] | SRC-082 | Stripe 官方文章 2026-02-19，自述每周 1,300+ PR 由 Agent 生成、人工 Review；说明隔离 Devbox 和权限限制。 | 保留；明确是 Stripe 企业自述数据，非独立审计；建议关联 Part 1。 |
| [73] | SRC-083 | ETH/SRI 页面确认 ICLR 2026 Workshop Oral & Runner-up Best Paper；报告上下文文件在其任务设置中未提升成功率、推理成本增加 20%+。 | 保留；结论限定到其数据集、Agent、Context File 方案和任务分布。 |
| [74] | SRC-084 | Riot 官方 2018-08-07 技术博客；用 Game ID、对应 Patch Replay、Profile Build 和 Trace 分析真实比赛掉帧，定位 Rakan 粒子效果；指出 Replay 非确定性。 | 保留；注明 2018 年 League 案例、回放非确定性和版本限制。 |
| [75] | SRC-087 | arXiv 页面确认 v3 于 2026-11-23 修订；52 名参与者、AI/对照各 26 人；27 分制测验平均分相差 4.15 分（15.4%），p=0.01；任务完成时间未见统计显著改善。 | 作为数值主引用；注明 GPT-4o 聊天式助手、Python Trio 两任务、短期学习环境和样本构成。 |
| [76] | SRC-089 | 出版社页面确认作者 Michael Polanyi、2009 重印版、Amartya Sen 新序、128 页；原著为 1966。 | 保留；正式引用需区分 1966 原著与 2009 重印版，页码按实际版本。 |
| [77] | SRC-090 | OUP 页面确认 Nonaka 与 Takeuchi、1995-05-18、OUP、Print ISBN 9780195092691、DOI 10.1093/oso/9780195092691.001.0001。 | 保留；SECI 模型应作为有影响力的理论框架，不宣称为无争议普遍定律；补具体章节/页码。 |
| [78] | SRC-091 | Google Books 书目页确认 Chris Argyris、Donald A. Schön、Addison-Wesley、1978、344 页；可见 double-loop/single-loop 相关词条。 | 保留为书目元数据入口；正式出版尽量补出版方/馆藏记录和实际版本页码。 |
| [79] | SRC-092 | 作者页面确认第二版 1997、Prentice Hall，并提供作者授权的更新在线版本。 | 保留为作者提供的在线版本入口；书目应区分 1997 版与作者后续更新文本，页码不能混用。 |
| [80] | SRC-099 | 正确 DOI 对应 Weiser 1984 IEEE Transactions on Software Engineering 论文；与 1981 ICSE 会议论文为不同版本。 | 保留为修订副本中使用的正确期刊 DOI；不要把 1984 DOI 写成 1981 会议论文 DOI。 |
| [81] | SRC-100 | 当前 PagerDuty 文档入口；与旧 response.pagerduty.com 入口对应同一指南。 | 保留；供应商实践资料，不是中立标准。 |
| [82] | SRC-101 | 当前 OWASP GenAI Security Project 的 LLM Top 10 页面。 | 保留；必须注明具体版本年份，不能把旧项目页当作当前内容。 |
| [83] | SRC-102 | MCP 官方 Security Best Practices 当前文档路径，内容涉及 Token passthrough、SSRF、confused deputy 等。 | 保留；当前路径位于 Draft 文档树，出版时需标记 Draft/核验日期。 |
| [84] | SRC-103 | Anthropic 当前 canonical 页面，原 /engineering/ URL 已重定向至此；文章讨论上下文选择、检索和管理。 | 保留；企业工程观点，不是所有上下文策略的对照实证。 |

## 重要解释边界

1. 美团、OpenAI、Stripe、Google、Riot 等企业案例是企业公开实践，不是随机对照研究。
2. Meta 的 ESEM 研究报告观察性关联，不能写成 AI 代码导致事故率下降。
3. Lost in the Middle 研究的是多文档问答和键值检索，不能直接证明编码任务中某次遗漏由 attention 位置造成。
4. Ambig-SWE 的结果限于其任务、模型和交互条件，不能直接推断所有真实软件需求澄清能力。
5. Anthropic 编码技能形成研究以 arXiv v3（2026-11-23）为准，实验是 GPT-4o 聊天式助手与 Python Trio 学习任务，不等于长期 Agentic Coding 研究。
6. NASA SWE-052 的追溯要求需结合 NASA 软件等级理解，本文将其作为工程参考，不宣称所有游戏项目受其强制约束。
7. Google SRE Game Service SLO 是示例，不是游戏行业统一阈值。
8. Fowler Event Sourcing 页面标注 Draft，不作为正式标准。
9. PlayFab Transaction History 并非完整业务审计流，官方文档明确指出部分事件不显示。
10. Hypothesis 和 PIT 分别有 Python 与 Java/JVM 适用范围，不将其直接推荐为 Unity/C# 的现成方案。
11. MCP 是互操作协议，不自动提供业务授权、操作审批和执行安全。
12. DORA 受下载门槛限制的报告未获取全文时，不引用其未见的具体统计数据。

## 本研究提出的综合概念

以下概念是本研究的组织和表达方式，不是单一来源提出的行业标准：

- 人机协同的可验证工程体系（Human-AI Verifiable Engineering）；
- 工程知识能力、工程控制能力、工程证据能力三项横向能力；
- 项目可读性；
- 双向可读性；
- 需求共识到生产反馈的统一生命周期框架。

这些概念的组成部分有成熟软件工程、组织学习、SRE、测试、可追溯性和 Agent 工程资料作为依据；整体组合仍需要真实项目验证。
