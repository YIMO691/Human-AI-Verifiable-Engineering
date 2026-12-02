# 06｜游戏业务诊断与 Runbook 设计

## 摘要

线上问题通常先以玩家语言出现，而不是以技术异常出现。客服说“奖励没有到账”，运营说“活动没刷新”，玩家说“更新后还是旧界面”。这些描述是调查入口，不是根因结论。

本章研究如何把玩家反馈转化为可执行的诊断流程，并区分 SOP、Runbook 和 Playbook。

---

## 1. 从玩家语言到工程问题

玩家说“奖励没到账”，可能表示：

- 资格不满足；
- 请求没有发出；
- 请求被拒绝；
- 业务操作成功但资产没有提交；
- 资产提交成功但客户端没有刷新；
- 奖励发到邮件而不是背包；
- 道具被自动转换；
- 玩家查看了错误角色或区服。 [38]

诊断流程必须先确定玩家实际观察到什么，再查找权威业务事实。

## 2. Runbook 与 Playbook

| 类型 | 适用情况 | 内容 |
|---|---|---|
| SOP | 稳定、已知的重复操作 | 步骤、输入、输出、检查点 |
| Runbook | 已知运维操作或故障处置 | 监控、操作命令、回滚、恢复和升级路径 |
| Playbook | 故障原因未知，需要调查 | 假设、证据、分流、决策和下一步 |
| Incident Record | 已发生事件的历史记录 | 影响、时间线、原因、处置和行动项 |

## 3. 示例：奖励未到账 Playbook

```mermaid
flowchart TD
    A["收到玩家反馈"] --> B["确认玩家、区服、角色、时间和奖励"]
    B --> C{"是否存在领取请求？"}
    C -- "否" --> D["调查客户端入口、网络和资格"]
    C -- "是" --> E["查询权威请求处理结果"]
    E --> F{"是否有奖励交易记录？"}
    F -- "有" --> G["核对背包、邮件和客户端展示"]
    F -- "无" --> H["调查资格、发奖事务和异常队列"]
    G --> I{"业务结果是否正确？"}
    H --> I
    I -- "否" --> J["评估补发、回滚或补偿"]
    I -- "是" --> K["解释结果或修复展示问题"]
    J --> L["审批并执行处置"]
    K --> M["记录结论和证据"]
    L --> M
```

每一步都应说明查询入口、权限要求、预期结果和停止条件。

## 4. 诊断模板

```yaml
incident:
  id: "INC-XXXX"
  reported_symptom: "玩家反馈奖励未到账"

  subject:
    player_ref: "受控查询标识"
    server_or_region: "区服"
    client_version: "版本"
    reported_at: "时间"

  expected_behavior:
    rule_id: "关联业务规则"

  evidence:
    request:
      found: "true | false | unknown"
      request_id: null
    operation:
      status: "unknown"
      operation_id: null
    transaction:
      found: "true | false | unknown"
      transaction_id: null
    inventory:
      status: "unknown"
    config_version: null
    server_version: null

  hypotheses:
    - statement: "可能原因"
      evidence_for: []
      evidence_against: []
      status: "unverified"

  conclusion:
    status: "confirmed | probable | unknown"
    cause: null
    limitations: []

  action:
    type: "none | retry | compensate | rollback | escalate"
    approval: "required-if-applicable"
```

示例字段为模板，真实项目应遵守隐私、权限和数据保留政策。

## 5. 运行手册的可执行性验收

让没有参与编写的人按手册执行：

- 能否找到正确入口？
- 是否知道需要什么权限？
- 是否知道查询条件和时间范围？
- 是否知道结果意味着什么？
- 是否知道下一步做什么？
- 是否知道何时停止并升级？
- 是否可能误操作其他玩家或区服？
- 是否有审计记录？

如果执行者必须反复询问作者，手册还不具备独立执行能力。

## 6. 人工处置边界

以下操作通常需要明确授权：

- 修改玩家资产；
- 全服补发或回收；
- 修改排行榜结果；
- 撤回已发放奖励；
- 重放业务事件；
- 修改线上配置；
- 回滚数据；
- 删除或导出敏感数据。 [36]

AI 可以辅助查询、整理证据和提出方案，但不应因为能调用工具就自动拥有业务处置权。

## 7. 事故复盘与知识回流

事故结束后，区分：

- 具体故障事实；
- 直接技术原因；
- 深层设计或流程条件；
- 为什么测试没有发现；
- 为什么监控没有发现；
- 哪些规范缺失或难以执行；
- 哪些知识没有被 Agent 找到；
- 哪些数据没有被记录；
- 哪些改进项需要进入 Eval。

不要把复盘简化成“某个人忘记检查”。应优先寻找可改善的系统条件。

## 8. 本章结论

Runbook 让已知操作可以被重复执行，Playbook 让未知问题能够被有序调查。

**真正可读的线上系统，不仅让专家能查出原因，还应让没有参与原始开发的人沿着证据完成诊断，并知道何时不能继续猜测。**
