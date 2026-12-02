# 05｜Agent 任务执行与反馈闭环

## 摘要

Agent 的任务执行不是简单的“给 Prompt—等待代码”。复杂工程任务需要明确目标、分阶段调查、逐步扩大权限、根据工具反馈调整、在适当时机请求人工决策，并以独立证据完成交付。 [6, 41, 71]

本章给出任务生命周期模型，强调任务状态、停止条件、失败处理和交接。

---

## 1. 任务生命周期

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Clarifying
    Clarifying --> Blocked: 关键决策未定
    Blocked --> Clarifying: 获得补充信息
    Clarifying --> Investigating
    Investigating --> Planning
    Planning --> AwaitingApproval
    AwaitingApproval --> Implementing: 获得授权
    Planning --> Implementing: 无需审批
    Implementing --> Verifying
    Verifying --> Implementing: 验证失败且允许修复
    Verifying --> Blocked: 环境或决策阻塞
    Verifying --> Completed: 证据满足验收
    Completed --> [*]
```

状态名称可按实际平台调整，但应区分“正在做”“等待决策”“等待授权”“验证失败”和“完成”。

## 2. 任务契约

每个任务至少应有：

```yaml
task:
  id: "TASK-XXXX"
  objective: "要实现的业务结果"
  scope:
    included: []
    excluded: []
  constraints: []
  authoritative_sources: []
  unresolved_questions: []
  risk_level: "low | medium | high | critical"
  allowed_actions:
    read: true
    modify_workspace: false
    run_tests: true
    external_write: false
    production_write: false
  acceptance:
    - "可观察的完成条件"
  stop_conditions:
    - "关键业务规则未决"
    - "需要超出授权范围的操作"
  deliverables:
    - "修改清单"
    - "验证结果"
    - "未解决问题"
```

## 3. 先只读调查，再决定是否修改

对于复杂或高风险任务，推荐：

1. 读取任务和工作区状态；
2. 查找权威规则、契约和 ADR；
3. 分析模块入口、依赖和数据流；
4. 列出假设和未决问题；
5. 分析影响范围；
6. 提出实施计划；
7. 等待必要审批；
8. 实施并逐步验证。

简单、低风险任务可以缩短流程，但不应跳过必要的权限和验证。

## 4. 反馈循环

Agent 的行动应形成：

```text
计划
  ↓
执行一个有界步骤
  ↓
获取工具反馈
  ↓
解释反馈
  ↓
更新任务状态和假设
  ↓
决定继续、修复、澄清或停止
```

不能只记录最终输出。对重要任务，需要保留中间验证结果和关键决策。

## 5. 停止条件

Agent 应在以下情况停止并请求人类介入：

- 关键业务决策未定；
- 权威规则冲突；
- 需要超出授权的工具或数据；
- 发现高风险数据迁移或不可逆副作用；
- 测试环境与目标环境差异无法解释；
- 证据不足以判断结果；
- 连续修复仍未收敛；
- 任务范围发生重大变化；
- 发现可能影响安全、隐私或生产稳定性的风险。 [43, 44, 45]

## 6. 失败和重试

重试应有界：

- 限制次数；
- 记录失败原因；
- 避免重复执行有副作用的操作；
- 区分工具失败与业务失败；
- 检查幂等性；
- 必要时恢复工作区或回到只读调查。

“再试一次”不能成为没有边界的默认策略。

## 7. 完成报告必须给出证据

推荐结构：

```text
任务目标：
实际修改：
未修改范围：
关键设计决定：
关联规范和契约：
执行过的命令：
测试及结果：
人工审批：
未验证事项：
已知风险：
回滚或恢复方式：
结论：
```

不要只写“已完成，测试通过”。应指出运行了哪些测试、测试覆盖什么、哪些内容没有验证。

## 8. 人机交接

交接时必须保留：

- 当前任务状态；
- 已完成步骤；
- 当前分支和工作区状态；
- 修改文件及差异；
- 已验证证据；
- 未解决问题；
- 下一步建议；
- 当前权限和审批状态。 [43, 44, 45]

新 Agent 或新会话不应仅凭上一会话的自然语言总结继承未经验证的结论。

## 9. 本章结论

可靠的 Agent 工作流不是追求每次都自主完成，而是能够在正确的地方自主推进，在错误的地方及时停止，并保留可接手的执行状态。 [6, 41, 71]

**任务完成必须以验收证据为准，而不是以 Agent 宣称完成为准。**
