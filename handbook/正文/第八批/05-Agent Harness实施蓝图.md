# 05｜Agent Harness 实施蓝图

## 1. 目标

让 Codex、CLI Agent、IDE Agent 或内部 Agent 能够在项目内：

- 找到权威知识；
- 理解任务范围；
- 按风险使用工具；
- 执行受控修改；
- 获取真实反馈；
- 运行独立验证；
- 保留证据和交接状态。 [6, 7, 41]

本方案不绑定某个模型或 Agent 产品。

## 2. 最小架构

```text
Task
  ↓
Short Project Entry
  ↓
Task/Risk Classifier
  ↓
Context Resolver
  ↓
Relevant Rules + Contracts + ADR + Skill
  ↓
Agent Execution
  ↓
Tools (read / edit / build / test / diagnose)
  ↓
Verification + Eval
  ↓
Evidence Report + Human Review
```

## 3. 项目入口文件

`AGENTS.md` 应短而稳定，建议包含：

- 项目身份和技术栈；
- 关键目录导航；
- 最高优先级约束；
- 任务开始前必须检查的内容；
- 领域规范索引；
- 验证命令入口；
- 禁止事项和审批边界。 [21, 23, 25]

不应把所有领域规范复制到入口文件。

## 4. Agent 任务模板

```yaml
task:
  id: "TASK-XXXX"
  objective: "具体业务目标"
  risk: "L0-L4"

  scope:
    included: []
    excluded: []

  authoritative_sources:
    requirements: []
    contracts: []
    specifications: []
    adrs: []

  unresolved_questions: []

  permissions:
    read: true
    modify_workspace: true
    run_build: true
    run_tests: true
    external_write: false
    production_write: false

  acceptance:
    - "可观察结果"

  stop_conditions:
    - "关键业务决策未定"
    - "发现超出授权的副作用"

  deliverables:
    - "变更摘要"
    - "测试证据"
    - "未知和风险"
```

知识结构与决策记录的背景见 [21, 23, 25]。模板中的字段和值供本章示例使用。

## 5. 任务开始阶段

Agent 应先：

1. 确认仓库、分支、工作区状态；
2. 阅读任务和验收；
3. 找到相关模块和权威规范；
4. 检查规则冲突与版本适用性；
5. 区分事实、假设、未知；
6. 分析影响范围；
7. 判断是否需要人工裁决；
8. 输出实施计划。 [4, 14, 17]

对简单低风险任务可压缩步骤，但不应虚构已读取资料。

## 6. 工具分类

**表 70　工程工具的类别和权限**

| 工具类别 | 示例 | 权限建议 |
|---|---|---|
| Read/Search | 代码、文档、Git、配置读取 | 默认优先只读 |
| Analysis | 依赖图、静态扫描、差异分析 | 限定仓库范围 |
| Modify | 编辑源码、配置、文档 | 工作区授权 |
| Build/Test | 编译、单测、集成测试 | 受控执行环境 |
| Diagnose | 查询脱敏日志和业务流水 | 只读、审计 |
| Deploy/Operate | 发布、补偿、生产写入 | 单独审批 |

## 7. 执行与停止

Agent 应在以下情况停止：

- 关键业务决策未定；
- 规范和需求冲突；
- 工作区出现非预期改动；
- 需要超出授权的操作；
- 测试环境不能代表目标环境；
- 连续修复未收敛；
- 发现不可逆数据风险。

## 8. 完成报告

必须报告：

- 实际修改；
- 未修改范围；
- 使用的权威依据；
- 关键设计决定；
- 执行的命令；
- 测试结果；
- 未验证内容；
- 风险和恢复方式；
- 需要人工决定的事项。

不能只写“完成、测试通过”。

## 9. 不要过度自动化

第一阶段不必建设多 Agent 自动组织、长期自治和复杂审批平台。先让单个 Agent 在一个明确领域中做到可重复、可验证和可审计，再根据瓶颈增加编排能力。

## 10. 本章结论

Harness 的第一目标是降低 Agent 的无依据行动，而不是最大化自主程度。**先建立可靠的单 Agent 任务闭环，再逐步扩大权限和自动化范围。** [6, 7, 41]

[阅读路线与版本](../../00-出版说明与阅读路线.md) · [参考文献](../../参考文献.md) · [证据边界](../../附录A-证据边界与引用审查.md)
