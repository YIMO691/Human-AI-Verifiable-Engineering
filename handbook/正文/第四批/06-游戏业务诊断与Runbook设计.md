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

**表 36　Runbook 和 Playbook 的使用时机**

| 类型 | 适用情况 | 内容 |
|---|---|---|
| SOP | 稳定、已知的重复操作 | 步骤、输入、输出、检查点 |
| Runbook | 已知运维操作或故障处置 | 监控、操作命令、回滚、恢复和升级路径 |
| Playbook | 故障原因未知，需要调查 | 假设、证据、分流、决策和下一步 |
| Incident Record | 已发生事件的历史记录 | 影响、时间线、原因、处置和行动项 |

## 3. 示例：奖励未到账 Playbook

**图 21　奖励未到账时如何判断证据是否充分**

```mermaid
flowchart TD
    A["收到玩家反馈"] --> B["固定玩家、区服、业务操作与截止版本"]
    B --> C{"能否确认领取请求？"}
    C -- "记录完整，未查到" --> D["调查客户端入口、网络和资格"]
    C -- "范围或权限不明" --> U["证据不足：记录缺口和补查人，暂停处置"]
    C -- "能" --> E["按同一操作查询权威奖励流水"]
    E --> F{"是否有匹配的入账交易？"}
    F -- "有" --> G["确认入账，核对账本与展示的版本"]
    F -- "未查到" --> W{"覆盖本次操作且完整到截止版本？"}
    W -- "否或未知" --> U
    W -- "是" --> H["截至约定版本未入账，调查发奖事务和异常队列"]
    G --> M["记录结论、证据范围和后续动作"]
    H --> M
    G -- "已定位展示错误" --> P["按审批和回滚规则处置，再核对实际结果"]
    H -- "已定位失败且确认可安全恢复" --> P
    P --> M
    D --> M
    U --> M
```

一次 HTTP 200 只能确认请求层的响应。查到账本交易后，核对金额、操作标识和展示读取的版本。查询为空时，只有确认权限、范围和完整水位均覆盖约定截止点，才能判断截至该时点未入账。证据不足时记录缺口和补查人，暂停补发、回滚或补偿。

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
      found: null  # 查询范围未知时保留空值
      request_id: null
    operation:
      status: "unknown"
      operation_id: null
    transaction:
      found: null  # 已确认时填 true 或 false
      transaction_id: null
      ledger_revision: null
      query_scope: null
      query_permission_confirmed: null
      cutoff_revision: null
      complete_through_revision: null
      missing_evidence_owner: null
    inventory:
      status: "unknown"
      observed_revision: null
    config_version: null
    server_version: null

  hypotheses:
    - statement: "可能原因"
      evidence_for: []
      evidence_against: []
      status: "unverified"

  conclusion:
    status: "unknown"  # 核实后可填 confirmed 或 probable
    cause: null
    limitations: []

  action:
    type: "none"  # 处置经审批后记录实际操作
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

[阅读路线与版本](../../00-出版说明与阅读路线.md) · [参考文献](../../参考文献.md) · [证据边界](../../附录A-证据边界与引用审查.md)
