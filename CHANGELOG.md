# 版本记录

## v1.0.0 · 2026-12-02

首次发布正式工程实践手册。保留 57 篇正文与 87 项独立来源，新增两项来自同一创作工作台的脱敏业务试点。读者可读单文件、按章阅读或下载包含复核资料的 ZIP。图表按阅读顺序编号，核订了研究来源、发表版本和关键数据。[正式版下载](https://github.com/YIMO691/Human-AI-Verifiable-Engineering/releases/tag/v1.0.0) · [公开案例](handbook/实践案例-素材交接与生物制作.md)

技术复核与试点由 Yimo（Codex 执行）。本版将外部独立人工审稿列为发布后事项。读者反馈可从附录 C 提交。[出版核验记录](handbook/附录C-出版前最终关闭清单.md) · [从 v1.0-rc1 到 v1.0.0 的差异](https://github.com/YIMO691/Human-AI-Verifiable-Engineering/compare/v1.0-rc1...v1.0.0)

## v1.0-rc2 修订工作稿 · 2026-12-02

分章与合订本已修复代码围栏、模板字段、书目、证据归属和阅读导航。奖励诊断新增证据不足的分支。三个合成样例、原文位置和逐项验收见[修复与复测结果](docs/reviews/v1.0-rc1/fixes.md)。当前工作稿可从[阅读路线](handbook/00-出版说明与阅读路线.md)进入。

## v1.0-rc1 · 2026-12-02

首次公开收录 Phase 09-D 出版候选稿。原包内 75 个文件按原始字节保存在标签 v1.0-rc1 的手册目录。其中有八批正文 55 篇、核心文章 2 篇、84 条正文引用来源，以及单文件手册和三份审校附录。[出版文件清单](https://github.com/YIMO691/Human-AI-Verifiable-Engineering/blob/v1.0-rc1/handbook/PUBLICATION_MANIFEST.json) · [候选版下载](https://github.com/YIMO691/human-ai-verifiable-engineering/releases/tag/v1.0-rc1)

本次建库另附中文阅读路线、贡献指南与两种协作模板。正式版仍待重要主张精确定位、受限报告核验、外部独立审稿和出版校对。[出版前最终关闭清单](handbook/附录C-出版前最终关闭清单.md)

### 试点报告的 YAML 模板

第八批第 10 章第 168 行将文献编号写在数组后面，形成 `evals: [] [21, 23, 25]`，YAML 解析会在第二个左方括号处报错。单文件手册第 8966 行有同一处内容。复用模板时保留如下字段，将文献引用放在代码块外。[试点项目实施包与验收标准](https://github.com/YIMO691/Human-AI-Verifiable-Engineering/blob/v1.0-rc1/handbook/正文/第八批/10-试点项目实施包与验收标准.md?plain=1#L168)

```yaml
changes:
  evals: []
```
## 个人工程判断专题 · companion supplement · 2026-12-03

新增《AI 辅助开发中的程序员工程判断与责任实践》独立专题，整合五批研究成果，包含理论基础、个人判断与责任模型、AI 辅助工程工作方法、六类游戏工程案例、AI 协作失效与代码审查、实践模板、与主体系映射及整合审校报告。

本次以独立专题形式加入，不修改 v1.0.0 已发布正文、参考文献编号或发布包。专题当前为整合稿；外部独立人工审稿、逐项主张级引用定位和正式版本决策仍待完成。
