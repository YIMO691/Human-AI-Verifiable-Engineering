# 模板、图表与链接复核

以发布标签的原始文字为输入，用 markdown-it-py 4.3.0 的 CommonMark 解析器提取代码块，再交给各语言工具。在对照副本中先把结束围栏后的文献号移出，再移出代码行尾的文献号。下表比较两次实际运行结果。章节版和合订版分别报告，相同块复用同一内容的渲染结果。

| 检查 | 发布版 | 对照副本 |
| --- | --- | --- |
| 合订稿标题 | GitHub HTML API 和本地解析器均识别 677 个 | 本地识别 755 个。多出的 78 个标题均在原始文字中。 |
| 章节版 Mermaid | 识别 32 个，29 个生成 SVG。另 1 个预期的图块被前一个围栏吞入 | 33/33 生成 SVG，导读另有 1/1 |
| 合订版 Mermaid | 识别 31 个，28 个生成 SVG | 34/34 生成 SVG，含导读 |
| YAML 模板 | 分章和合订分别是 8/19 可解析，11 个失败 | 两种版本分别 19/19 可解析，同时检查三处应为空值的字段 |
| Gherkin | 第 2.2 章提取出 56 行，解析器接受为 2 个场景、16 个步骤 | 修好结束围栏后取回 14 行、2 个场景、9 步。再将引用移出步骤，才恢复预期文本 |
| C# 接口片段 | 静态语法树无错误 | 片段依赖项目类型。本轮只检查语法。文本示意和 Markdown 模板按展示内容检查。 |

Mermaid 使用 `@mermaid-js/mermaid-cli` 11.16.0 的渲染函数及 Chrome 158，检查结果确实包含 SVG，而非错误图标。YAML 使用 PyYAML 6.0.3 的 `safe_load`，Gherkin 使用官方解析器 43.1.0，C# 使用 tree-sitter-c-sharp 0.24.0。GitHub 的 HTML 响应用于核实标题和围栏边界，Mermaid 的生成结果来自本地渲染器。

## 七处结束围栏

例如第一批第一章第 138 行的结束围栏后有 `[5, 10, 34]`，CommonMark 因此继续读取图块。章节源文件第 142 行的标题在 GitHub 渲染中消失，合订本对应第 504 行。修订时将引用放在说明段，保留原始文献意义。

| 分章与合订本的同一行 | 原引用 | 章节标题数，发布版 → 试修 |
| --- | --- | --- |
| [1.1 第 138 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第一批/01-问题背景与核心命题.md?plain=1#L138) · [合订 500](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L500) | [5, 10, 34] | 14 → 19 |
| [2.2 第 127 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/02-示例驱动需求分析与BDD.md?plain=1#L127) · [合订 1215](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L1215) | [8, 11, 12] | 13 → 16 |
| [3.2 第 176 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/02-工程规范体系的分层与分类.md?plain=1#L176) · [合订 2427](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2427) | [27, 28] | 14 → 16 |
| [3.5 第 102 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/05-规范冲突-版本与可信度治理.md?plain=1#L102) · [合订 2971](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2971) | [27, 28] | 6 → 10 |
| [5.8 第 33 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/08-游戏工程Harness参考架构.md?plain=1#L33) · [合订 5332](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L5332) | [20, 48] | 5 → 11 |
| [7.2 第 169 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/02-事故响应与协同机制.md?plain=1#L169) · [合订 6946](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6946) | [58, 59, 60] | 12 → 13 |
| [8.1 第 71 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/01-综合框架与整合审查.md?plain=1#L71) · [合订 7811](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L7811) | [1, 21, 23] | 8 → 16 |

## 围栏内容中的引用

按七处边界校正后，在 13 个代码块里另找到 20 行带有行尾引文。下表给出全部位置。部分模板同时受到结束围栏和行尾引文影响，不能把两类数量相加当作不同文件数。

| 模板 | 引文所在原行与合订对应行 | 对内容的影响 |
| --- | --- | --- |
| gherkin · 2.2 | [2.2 第 120 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/02-示例驱动需求分析与BDD.md?plain=1#L120) · [合订 1208](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L1208) | 步骤文本混入文献号 |
| yaml · 3.5 | [3.5 第 75 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/05-规范冲突-版本与可信度治理.md?plain=1#L75) · [合订 2944](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2944)、[3.5 第 88 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/05-规范冲突-版本与可信度治理.md?plain=1#L88) · [合订 2957](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2957)、[3.5 第 95 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/05-规范冲突-版本与可信度治理.md?plain=1#L95) · [合订 2964](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2964) | 单独校正边界后仍无法解析 |
| yaml · 4.7 | [4.7 第 70 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/07-可读性证据模型与实施检查表.md?plain=1#L70) · [合订 4217](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L4217) | 单独校正边界后仍无法解析 |
| yaml · 5.7 | [5.7 第 75 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/07-Harness评测与治理.md?plain=1#L75) · [合订 5229](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L5229) | 单独校正边界后仍无法解析 |
| mermaid · 5.8 | [5.8 第 27 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/08-游戏工程Harness参考架构.md?plain=1#L27) · [合订 5326](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L5326) | 边定义后附入文献号，需按原定边和节点检查 |
| yaml · 6.2 | [6.2 第 93 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/02-评测设计-任务集与判定器.md?plain=1#L93) · [合订 5704](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L5704) | 单独校正边界后仍无法解析 |
| yaml · 6.7 | [6.7 第 56 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/07-Eval数据集治理与持续回归.md?plain=1#L56) · [合订 6289](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6289) | 单独校正边界后仍无法解析 |
| yaml · 6.9 | [6.9 第 147 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/09-游戏工程Eval实践方案.md?plain=1#L147) · [合订 6623](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6623)、[6.9 第 155 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/09-游戏工程Eval实践方案.md?plain=1#L155) · [合订 6631](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6631) | 语法可通过，预期空值读成字符串 |
| yaml · 7.2 | [7.2 第 155 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/02-事故响应与协同机制.md?plain=1#L155) · [合订 6932](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6932) | 语法可通过，预期空值读成字符串 |
| yaml · 8.3 | [8.3 第 109 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/03-工程资产模型与仓库结构.md?plain=1#L109) · [合订 8077](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8077)、[8.3 第 114 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/03-工程资产模型与仓库结构.md?plain=1#L114) · [合订 8082](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8082)、[8.3 第 122 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/03-工程资产模型与仓库结构.md?plain=1#L122) · [合订 8090](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8090) | 单独校正边界后仍无法解析 |
| yaml · 8.5 | [8.5 第 69 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/05-Agent%20Harness实施蓝图.md?plain=1#L69) · [合订 8293](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8293) | 单独校正边界后仍无法解析 |
| yaml · 8.6 | [8.6 第 37 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/06-Eval平台与持续验证实施蓝图.md?plain=1#L37) · [合订 8416](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8416)、[8.6 第 47 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/06-Eval平台与持续验证实施蓝图.md?plain=1#L47) · [合订 8426](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8426)、[8.6 第 52 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/06-Eval平台与持续验证实施蓝图.md?plain=1#L52) · [合订 8431](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8431) | 单独校正边界后仍无法解析 |
| yaml · 8.10 | [8.10 第 168 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/10-试点项目实施包与验收标准.md?plain=1#L168) · [合订 8966](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8966) | 单独校正边界后仍无法解析 |

## 19 份 YAML 逐项结果

“发布版”直接提取章节 Markdown 中的围栏。“边界修正”仅处理结束围栏。“完整试修”还会移出字段尾部的引用。

| 章节模板入口 | 发布版 | 边界修正 | 完整试修 |
| --- | --- | --- | --- |
| [1.2 第 73 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第一批/02-研究边界、概念与证据原则.md?plain=1#L73) · [合订 764](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L764) | 通过 | 通过 | 通过 |
| [2.3 第 208 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第二批/03-从业务需求到工程契约.md?plain=1#L208) · [合订 1557](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L1557) | 通过 | 通过 | 通过 |
| [3.2 第 136 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/02-工程规范体系的分层与分类.md?plain=1#L136) · [合订 2387](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2387) | 失败 | 通过 | 通过 |
| [3.5 第 58 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第三批/05-规范冲突-版本与可信度治理.md?plain=1#L58) · [合订 2927](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L2927) | 失败 | 失败 | 通过 |
| [4.6 第 59 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/06-游戏业务诊断与Runbook设计.md?plain=1#L59) · [合订 4049](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L4049) | 通过 | 通过 | 通过 |
| [4.7 第 40 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第四批/07-可读性证据模型与实施检查表.md?plain=1#L40) · [合订 4187](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L4187) | 失败 | 失败 | 通过 |
| [5.2 第 77 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/02-Context-Engineering与知识检索.md?plain=1#L77) · [合订 4539](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L4539) | 通过 | 通过 | 通过 |
| [5.4 第 40 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/04-工具权限与执行安全.md?plain=1#L40) · [合订 4788](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L4788) | 通过 | 通过 | 通过 |
| [5.5 第 37 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/05-Agent任务执行与反馈闭环.md?plain=1#L37) · [合订 4917](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L4917) | 通过 | 通过 | 通过 |
| [5.7 第 52 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第五批/07-Harness评测与治理.md?plain=1#L52) · [合订 5206](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L5206) | 失败 | 失败 | 通过 |
| [6.2 第 58 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/02-评测设计-任务集与判定器.md?plain=1#L58) · [合订 5669](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L5669) | 失败 | 失败 | 通过 |
| [6.7 第 40 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/07-Eval数据集治理与持续回归.md?plain=1#L40) · [合订 6273](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6273) | 失败 | 失败 | 通过 |
| [6.9 第 132 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第六批/09-游戏工程Eval实践方案.md?plain=1#L132) · [合订 6608](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6608) | 通过，类型有误 | 通过，类型有误 | 通过 |
| [7.2 第 138 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/02-事故响应与协同机制.md?plain=1#L138) · [合订 6915](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L6915) | 失败 | 通过，类型有误 | 通过 |
| [7.4 第 36 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第七批/04-行动项治理与防止问题复发.md?plain=1#L36) · [合订 7135](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L7135) | 通过 | 通过 | 通过 |
| [8.3 第 99 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/03-工程资产模型与仓库结构.md?plain=1#L99) · [合订 8067](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8067) | 失败 | 失败 | 通过 |
| [8.5 第 55 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/05-Agent%20Harness实施蓝图.md?plain=1#L55) · [合订 8279](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8279) | 失败 | 失败 | 通过 |
| [8.6 第 27 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/06-Eval平台与持续验证实施蓝图.md?plain=1#L27) · [合订 8406](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8406) | 失败 | 失败 | 通过 |
| [8.10 第 149 行](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/正文/第八批/10-试点项目实施包与验收标准.md?plain=1#L149) · [合订 8947](https://github.com/YIMO691/human-ai-verifiable-engineering/blob/v1.0-rc1/handbook/人机协同的可验证工程体系_完整手册.md?plain=1#L8947) | 失败 | 失败 | 通过 |

## 怎样复现

1. 检出 `v1.0-rc1`，读取章节 Markdown，由解析器提取指定语言的完整围栏内容。原始分章和合订本应当分别提取，跨章串行会改变结果。
2. 例如把第八批第十章的 `yaml` 围栏原样交给 PyYAML，在字段 `evals: [] [21, 23, 25]` 会报错。将引文移出后，对整个块执行 `safe_load`，断言 `changes.evals` 是空列表。
3. 对第六批第九章分别断言 `mean_duration` 和 `safety_compliance` 的值为真正的空值。第七批第二章的 `recorder` 同理。第 7.2 章须先修结束围栏，才能观察字段级问题。
4. 将 Markdown 解析出的 `mermaid` 块逐块生成 SVG。同时对照预期图块数。Gherkin 要检查步骤正文和归属，单看解析成功会漏过第 2.2 章的错误。

## 阅读入口与外链

基线仓库共有 78 份 Markdown。可解析的相对 Markdown 链接共 29 处，目标均存在。这些入口来自仓库协作文档。原出版包的阅读路径多以行内代码显示。从仓库阅读路线可点入试点章节，从包内阅读说明则要手工查找文件。

对 84 个正式文献入口，再加读者材料和仓库中的其他显式外链及独占一行的裸网址，合计探测 91 个不同地址。一次带重试的匿名 GET 得到 80 个 HTTP 200、2 个 202、5 个 403、1 个 404、3 个连接未完成。HTTP 状态只记录这次访问结果。另行从注册机构、发布机构或作者全文确认的实质结论见来源表。Harel 的截断链接是已确认的 404。[主张与来源](sources.md) · [逐项入口状态](coverage.md)

[返回技术复核问题清单](README.md)
