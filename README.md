# Human-AI Verifiable Engineering

《人机协同的可验证工程体系》是一本面向软件交付团队的中文手册。原开发者离开后，接手的人怎样从玩家看到的结果查回业务规则、配置和代码，并验证下一次修改？手册用游戏工程场景串起需求共识、工程契约、Agent 的上下文与权限、测试与评测（Eval），以及上线后的诊断和复盘。

此分支提供 **v1.0-rc2 修订工作稿**。修订覆盖来源错配、模板解析、图表与诊断证据。已发布的版本为 [v1.0-rc1](https://github.com/YIMO691/Human-AI-Verifiable-Engineering/releases/tag/v1.0-rc1)。外部独立人工审稿待完成。

## 阅读入口

| 你想做什么 | 阅读材料 |
| --- | --- |
| 第一次了解整套方法 | [按目标选择阅读路线](docs/reading-guide.md) |
| 连续阅读全部章节 | [单文件完整手册](handbook/人机协同的可验证工程体系_完整手册.md) |
| 按主题查找具体做法 | [八批正文](handbook/正文) · [核心综述与理论框架](handbook/核心综述与理论框架) |
| 核对一个结论的依据和适用范围 | [参考文献](handbook/参考文献.md) · [证据边界与引用审查](handbook/附录A-证据边界与引用审查.md) |
| 查看问题如何修复、如何复测 | [十二项修复与复测结果](docs/reviews/v1.0-rc1/fixes.md) · [rc1 原始问题清单](docs/reviews/v1.0-rc1/README.md) |
| 查看正式出版前的待办 | [内部审校报告](handbook/附录B-最终出版编辑与对抗式审校报告.md) · [正式版关闭清单](handbook/附录C-出版前最终关闭清单.md) |

## 参与复核与试点

- 发现引用错配、术语歧义或模板运行错误时，请附上章节位置、证据和复核方法。[提交技术复核问题](https://github.com/YIMO691/human-ai-verifiable-engineering/issues/new?template=technical-review.md)
- 准备在一个真实业务上试用时，先记录现有做法和成本，再请非原作者按相同口径完成诊断。[建立项目试点记录](https://github.com/YIMO691/human-ai-verifiable-engineering/issues/new?template=project-pilot.md)

提交修订的方法和各候选稿的变更可分别查阅[贡献指南](CONTRIBUTING.md)与[版本记录](CHANGELOG.md)。
