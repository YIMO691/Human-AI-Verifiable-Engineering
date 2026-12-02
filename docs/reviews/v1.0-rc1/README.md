# v1.0-rc1 技术复核问题清单

> 本页保留候选稿修订时的观察和版本状态。正式版包含两项已实施的业务试点，当前审阅状态见[正式版出版记录](../../../handbook/附录C-出版前最终关闭清单.md)。

2026-12-02 · Yimo（Codex 执行） · 基线 [v1.0-rc1](https://github.com/YIMO691/human-ai-verifiable-engineering/releases/tag/v1.0-rc1)，提交 `374f662`。

**建议维持出版候选稿状态。** 57 篇正文的编号均能在书目中找到，但一处数字引用指错研究，一条 DOI 指向另一位作者的论文。排版也影响了阅读和复用。GitHub 实际把合订稿识别为 677 个标题，修正七处代码围栏后，同一份文字可识别为 755 个标题。正文 19 个 YAML 示例中，按发布版直接提取只有 8 个能解析。

这份清单保留 rc1 的测量值。现行工作稿的修订位置、复测结果和版本边界见[十二项修复记录](fixes.md)。

## 建议怎样修

表中是本次已定位的问题和关闭办法。试修结果来自单独的验证副本。出版原文的两个入口都应在下一候选版复验，即分章文件和合订手册。

| 顺序 | 问题与原文位置 | 影响与建议改法 | 可关闭的证据 |
| --- | --- | --- | --- |
| 1 | 结束围栏后面紧跟文献号，涉及七章。例如 [1.1 第 138 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第一批/01-问题背景与核心命题.md?plain=1#L138)、[5.8 第 33 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/08-游戏工程Harness参考架构.md?plain=1#L33) | 后续标题、图或步骤并入代码块。把引用放到说明段，结束围栏单独占一行。 | 合订稿重新识别出 755 个标题。章节版 33 张 Mermaid 图、导读 1 张以及合订版的对应图都能生成 SVG。 |
| 2 | 引用进入 YAML 值、Mermaid 节点和 Gherkin 步骤。例如 [6.9 第 147 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/09-游戏工程Eval实践方案.md?plain=1#L147)、[5.8 第 27 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/08-游戏工程Harness参考架构.md?plain=1#L27)、[2.2 第 120 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/02-示例驱动需求分析与BDD.md?plain=1#L120) | 会造成解析失败、空值变成字符串，或把后文步骤混入场景。从模板中移出引文，保留原字段类型和预期步骤。 | 19 份 YAML 均可解析，3 处预期空值类型正确。Gherkin 两个场景合计 9 步，步骤文本不含文献号。[逐处复现与试修结果](examples.md) |
| 3 | ETH 仓库上下文研究的超链接正确，段末却写成 `[70, 19]`。附录 B 已声称此处修正。[综述 第 41 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/核心综述与理论框架/AI编码的工程信任与游戏项目的全生命周期可读性.md?plain=1#L41)、[附B 第 58 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/附录B-最终出版编辑与对抗式审校报告.md?plain=1#L58) | 纸面读者会找到长上下文和歧义需求研究。段末改引 `[73]`，保留前文关于 Ambig-SWE 的独立编号。第一批的 Anthropic 网址后也挂了其他编号。[1.2 第 160 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第一批/02-研究边界、概念与证据原则.md?plain=1#L160) | 从章节版和合订版的数字编号各走一遍，分别到达 ETH 的上下文研究和 Anthropic 的上下文工程文章。 |
| 4 | Weiser 1981 年切片论文的 DOI 实际登记为 Peercy 的可维护性论文。[31] 影响切片定义所在段。[文献 第 37 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L37)、[4.2 第 42 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/02-从结果到代码-程序理解与因果调查.md?plain=1#L42) | 去掉错链，引用 1981 会议原文第 439–449 页。1984 期刊版在 [80] 独立列出。 | 从 [31] 能核对 Weiser、1981 和会议页码，同时 [80] 仍指向 1984 期刊版。[书目核验](sources.md) |
| 5 | Harel 的正文书目写全了 DOI，点击地址却在 `(87` 处截断，原链接返回 404。[文献 第 23 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L23) | 用完整 DOI 替换链接，核对合订本及附录里的相同入口。 | 点击后能定位 Harel、1987、卷 8 第 3 期、第 231–274 页。允许出版商限制自动访问。 |
| 6 | 作者的工程建议和来源实际证明的结果混在一起。[4.1 第 151 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/01-双向可读性与全链路追溯.md?plain=1#L151)、[8.10 第 12 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/10-试点项目实施包与验收标准.md?plain=1#L12)、[2.5 第 30 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/05-游戏工程案例集.md?plain=1#L30)、[框架 第 8 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/核心综述与理论框架/03-理论定稿-核心框架.md?plain=1#L8) | 将“降低维护、故障调查和交接成本”列为待测效益。把游戏历史缺陷能否复现、过期 UI 会话能否恢复列为本地事实或设计决定。 | 外部来源仅附于其支持的方法。读者能区分已经测得的结果、作者建议和需要本团队提供的证据。 |
| 7 | DORA 三份报告的全文已有公开入口。第七批将小批量变更与“推理、审查和恢复成本”连写。[7.6 第 73 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/06-SLO-Error-Budget与变更风险治理.md?plain=1#L73)、[附B 第 119 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/附录B-最终出版编辑与对抗式审校报告.md?plain=1#L119) | 更新报告可获得性，将小批量带来的快速反馈、较小变更范围与本项目拟测的成本分开。 | 三份报告按版本和具体页定位。有关推理耗用或收益的定量主张若进入正文，另列数据、适用条件及测量口径。 |
| 8 | 标准、协议和指南被并列挂在同一句工程判断后。[5.4 第 78 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/04-工具权限与执行安全.md?plain=1#L78)、[框架 第 128 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/核心综述与理论框架/03-理论定稿-核心框架.md?plain=1#L128) | 为 NASA、MCP、OWASP、NIST 等补版本、具体节和适用对象。ISO 公开目录仅用于支持其明示范围。 | 每处强制性表述能找到同一版条款与适用主体。无法取得条款的判断改标作者建议。[规范定位](sources.md) |
| 9 | 两项书目元数据有误，还有两对编号走到相同终点。[文献 第 25 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L25)、[文献 第 81 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L81)、[文献 第 90 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/参考文献.md?plain=1#L90) | 更正 Ambig-SWE 的题名与作者、Shen 的作者缩写。将 [7]/[84]、[44]/[83] 作为别名处理，保留历史号到新号的对应。 | 核对书目、正文和附录中的映射。统计按“使用的编号”和“独立作品”分别表述。 |
| 10 | 评测表列出 SWE-bench Pro 与 Aider Polyglot，表内缺少各自原始出处。撤用 Verified 的引导句与段尾来源也不一致。[6.6 第 17 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/06-基准测试与真实项目评测.md?plain=1#L17)、[6.6 第 26 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/06-基准测试与真实项目评测.md?plain=1#L26) | 给两行补项目或论文出处，2026 年撤用说明在判断所在句直接引 [51]。 | 读者能分别查到基准定义、500 题子集的来源和撤用理由。[原始依据](sources.md) |
| 11 | 诊断图只有“有交易”和“无交易”两条路径。[4.6 第 43 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/06-游戏业务诊断与Runbook设计.md?plain=1#L43)、[8.10 第 111 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/10-试点项目实施包与验收标准.md?plain=1#L111) | 为“记录尚未齐、无查询权限或水位未知”增加停止条件，记录证据覆盖到何时。 | 用相同玩家症状的三个合成样例重做桌面诊断，区分已入账、截止时点未入账和证据不足。[审阅记录](role-reviews.md) |
| 12 | 原版阅读路线和包内 README 以行内代码列路径。读者在这些位置不能直接点入相应章节。[导读 第 25 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/00-出版说明与阅读路线.md?plain=1#L25)、[包说明 第 11 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/README.md?plain=1#L11) | 将优先阅读的文件名改为相对链接。现有仓库首页和中文阅读路线已提供可点击入口。 | 从发布标签中的阅读路线点到目标章节，再从章节返回证据和版本说明。 |

## 已经核到哪里

- [主张与原始来源](sources.md)记录了研究原文、可查页表、规范范围和三份 DORA 全文。
- [模板、图表与链接](examples.md)列出出错的文件行、合订本行与复测口径。
- [覆盖清单](coverage.md)列出 57 篇正文和 84 个书目入口。[主张索引](claim-index.md)可逐行回查数字、因果与规范候选表述。
- [三视角审阅与桌面演练](role-reviews.md)记录执行过的技术、测试和读者任务。

依照附录 C，证据和书目录入仍有修订项，出版格式待重新生成候选稿后复验。三视角均由同一 Codex 执行，外部独立人工审稿仍待完成。真实游戏项目的耗时、返工和交接改善尚未测量。
