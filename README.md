# Human-AI Verifiable Engineering

《人机协同的可验证工程体系》是一本面向软件交付团队的中文手册。原开发者离开后，接手的人怎样从玩家看到的结果查回业务规则、配置和代码，并验证下一次修改？手册用游戏工程场景串起需求共识、工程契约、Agent 的上下文与权限、测试与评测（Eval），以及上线后的诊断和复盘。

当前版本为 **v1.0-rc1 出版候选稿**。内部编辑与第二轮对抗式审校已完成。本轮技术复核补充了重要主张的原文位置，并列出需要修订的引用和模板。外部独立人工审稿待完成。[下载候选稿](https://github.com/YIMO691/human-ai-verifiable-engineering/releases/tag/v1.0-rc1)

## 阅读入口

| 你想做什么 | 阅读材料 |
| --- | --- |
| 第一次了解整套方法 | [按目标选择阅读路线](docs/reading-guide.md) |
| 连续阅读全部章节 | [单文件完整手册](handbook/人机协同的可验证工程体系_完整手册.md) |
| 按主题查找具体做法 | [八批正文](handbook/正文) · [核心综述与理论框架](handbook/核心综述与理论框架) |
| 核对一个结论的依据和适用范围 | [参考文献](handbook/参考文献.md) · [证据边界与引用审查](handbook/附录A-证据边界与引用审查.md) |
| 查看候选稿已定位的问题和修订建议 | [v1.0-rc1 技术复核与三视角审阅](docs/reviews/v1.0-rc1/README.md) |
| 查看正式出版前的待办 | [内部审校报告](handbook/附录B-最终出版编辑与对抗式审校报告.md) · [正式版关闭清单](handbook/附录C-出版前最终关闭清单.md) |

## 参与复核与试点

- 发现引用错配、术语歧义或模板运行错误时，请附上章节位置、证据和复核方法。[提交技术复核问题](https://github.com/YIMO691/human-ai-verifiable-engineering/issues/new?template=technical-review.md)
- 准备在一个真实业务上试用时，先记录现有做法和成本，再请非原作者按相同口径完成诊断。[建立项目试点记录](https://github.com/YIMO691/human-ai-verifiable-engineering/issues/new?template=project-pilot.md)

贡献指南说明了如何提交修订。版本记录中给出了当前试点报告 YAML 模板的修正写法。[贡献指南](CONTRIBUTING.md) · [版本记录](CHANGELOG.md)
