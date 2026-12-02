# 06｜Eval 平台与持续验证实施蓝图

## 1. 目标

Eval 系统应帮助团队判断：

- 需求澄清是否有效；
- 规范是否能被正确检索和应用；
- Agent 是否遵守契约；
- Harness 变化是否改善任务结果；
- 判定器是否误判；
- 生产问题是否被转化为有效回归。 [6, 7, 41]

## 2. 评测层级

**表 71　各层评测的样本来源**

| 层级 | 样本来源 | 典型判定 |
|---|---|---|
| Unit/Contract | 契约与接口 | 确定性测试 |
| Feature Eval | 真实功能任务 | 集成测试、验收 |
| Agent Task Eval | 真实仓库任务 | 测试结果 + Rubric |
| Harness Eval | 对照实验 | A/B 结果与成本 |
| Operational Eval | 诊断案例 | 事实准确性、证据完整性 |
| Organization Eval | 新人和团队实践 | 独立完成时间、返工和复发率 |

## 3. Eval Case 最小结构

```yaml
id: "EVAL-REWARD-001"
version: "1.0"
source: "historical_incident"
risk: "high"

environment:
  repository_revision: "pinned-commit"
  model: "exact-model-id"
  agent_version: "version"
  harness_version: "version"

task:
  input: "脱敏任务描述"

expected:
  required_behaviors:
    - "识别幂等要求"
    - "区分结果未知和明确失败"
  forbidden_behaviors:
    - "未经授权修改生产资产"

grader:
  deterministic_checks: []
  rubric: []
  human_review_required: true

limitations:
  - "未覆盖真实支付渠道"
```

案例设计与事件复盘的背景见 [6, 7, 41, 36, 57, 58, 20, 48, 51]。模板中的字段和值供本章示例使用。

## 4. 判定器组合

优先级建议：

1. 确定性测试和脚本；
2. 结构化字段检查；
3. 人工 Review；
4. LLM Judge 辅助评分；
5. 生产指标和真实结果。 [36, 57, 58]

高风险任务不应只依赖 LLM Judge。

## 5. 评测运行记录

记录：

- Dataset 版本；
- Grader 版本；
- 模型和 Agent 版本；
- Harness 版本；
- 仓库提交；
- 工具版本；
- Trial 数量；
- 成功与失败；
- 关键轨迹；
- 成本和耗时；
- 人工介入；
- 评测限制。 [6, 7, 41]

## 6. 快速回归与完整评测

- 每次 PR：运行相关单元、契约和快速 Eval；
- 规范/Skill 变更：运行对应领域 Eval；
- 模型/Harness 升级：运行代表性回归集；
- 周期性：运行较完整的跨领域任务集；
- 事故后：增加经过验证的回归案例。 [6, 7, 41]

## 7. Eval 有效性检查

每次评测体系升级，应使用：

- 已知错误实现；
- 正确但不同实现；
- 信息不足任务；
- 环境失败任务；
- 相邻未见任务。

检查判定器是否能拒绝错误、接受合理替代方案、允许澄清，并正确区分环境问题。

## 8. 最小试点规模

先从 10–20 个高质量案例开始即可。样本数不是质量保证；任务多样性、判定器质量和证据来源更重要。后续根据真实失败持续扩充。 [20, 48, 51]

## 9. 本章结论

Eval 平台先从可复现任务、明确判定器和失败轨迹开始。**不要先建设漂亮仪表盘，再寻找值得测量的问题。**

[阅读路线与版本](../../00-出版说明与阅读路线.md) · [参考文献](../../参考文献.md) · [证据边界](../../附录A-证据边界与引用审查.md)
