# 01｜Harness Engineering：概念与总体架构

## 摘要

当 Agent 从代码补全发展为能够检索仓库、修改文件、运行命令、调用工具和迭代修复的执行者时，单纯依赖提示词已不足以治理其行为。Agent 的表现不仅由模型能力决定，也受到任务定义、上下文质量、工具接口、权限、反馈、验证机制和项目结构影响。 [6, 41, 71]

本章将 Harness Engineering 定义为：**围绕 Agent 完成特定工程任务而设计的环境、约束、工具、反馈和治理机制。** Harness 不是一个 Prompt，也不是某个 Agent 框架，而是让 Agent 在真实项目中可靠工作的工程系统。 [6, 41, 71]

---

## 1. 为什么需要 Harness

同一个模型在两个项目中可能表现差异很大：

- 项目 A：模块边界清晰，规则可检索，测试可靠，工具接口稳定；
- 项目 B：历史规则互相冲突，目录结构混乱，构建不可重复，测试不可信。 [7, 70, 73]

即使使用相同模型和相似提示词，结果也可能显著不同。

因此，不能把 Agent 的成功或失败全部归因于模型。需要同时检查：

1. 任务是否定义清楚；
2. Agent 是否获得权威上下文；
3. 约束是否可见且可执行；
4. 工具是否能安全完成操作；
5. 执行是否有有效反馈；
6. 结果是否独立验证；
7. 过程是否可审计和恢复。 [7, 70, 73]

## 2. Harness 的工作定义

本研究将 Harness 分为七个部分：

**表 39　Harness 的组件及作用**

| 部分 | 作用 | 典型资产 |
|---|---|---|
| Task Interface | 定义目标、范围、输入、输出和完成条件 | Task Spec、验收标准 |
| Context System | 提供任务所需知识和证据 | 项目导航、规范索引、检索器 |
| Policy System | 提供约束、权限和决策边界 | Rules、Contracts、Approval Policy |
| Tool System | 提供可调用的工程能力 | CLI、MCP、API、脚本、IDE |
| Execution Orchestration | 管理任务步骤、状态和交接 | Workflow、状态机、Agent Roles |
| Feedback & Verification | 提供运行反馈和独立判定 | 编译、测试、Lint、Eval |
| Observability & Governance | 记录执行、成本、风险和决策 | Trace、Audit、Run Log、Owner |

## 3. 总体架构

**图 22　Agent 执行环境中的人员、工具和边界**

```mermaid
flowchart TB
    U["人类 Owner<br/>目标、决策、审批、验收"]
    T["Task Interface<br/>范围、契约、完成条件"]
    H["Harness Control Plane"]
    C["Context System<br/>知识、规则、ADR、代码导航"]
    P["Policy & Permission<br/>约束、授权、风险等级"]
    O["Orchestration<br/>任务状态、步骤、交接"]
    A["Agent / Model"]
    X["Tools<br/>代码、构建、测试、数据、发布"]
    V["Feedback & Verification<br/>测试、门禁、Eval"]
    R["Observability & Audit<br/>记录、证据、成本、事件"]

    U --> T --> H
    H --> C
    H --> P
    H --> O
    O <--> A
    A <--> X
    X --> V
    V --> O
    O --> R
    X --> R
    R --> U
    P --> O
```

这里划分的是逻辑职责。仓库文件、脚本和 CI 可以承担这些职责，是否拆成独立服务由团队根据规模、权限和维护成本决定。

## 4. Harness 与相邻概念的边界

**表 40　Harness 与相邻概念的分工**

| 概念 | 主要职责 | 与 Harness 的关系 |
|---|---|---|
| Prompt Engineering | 编写指令 | Harness 中的一种输入方式 |
| Context Engineering | 选择和组织信息 | Harness 的上下文子系统 |
| Agent Framework | 提供 Agent 执行抽象 | Harness 可使用框架，但不等于框架 |
| MCP | 标准化模型与工具/资源交互 | Harness 可通过 MCP 暴露工具 |
| CI/CD | 自动构建、测试、发布 | Harness 可调用并消费其结果 |
| Eval | 评测行为与能力 | Harness 的反馈和质量验证机制 |
| Governance | 责任、权限、审计和风险管理 | Harness 的控制面组成部分 |

## 5. Harness 设计原则

### 5.1 任务先于工具

先定义要完成的任务和验收，再决定给 Agent 哪些工具。不要因为某个工具可用，就把它加入工作流。

### 5.2 权威知识单一来源

规范、ADR 和契约应有权威位置。Agent 入口文件负责导航，不应复制全部规则正文。

### 5.3 最小必要上下文

只提供完成当前任务所需的信息，并允许 Agent 按需发现更多资料。

### 5.4 硬约束尽量机器执行

确定性规则优先由类型、脚本、静态分析、测试和 CI 检查，而不是只依赖模型自觉。

### 5.5 权限与风险匹配

读取、修改、删除、线上写入和发布具有不同风险。权限应按任务授予，而不是默认全开。

### 5.6 反馈必须可判定

“看起来不错”不是有效反馈。编译、测试、差异检查、运行证据和人工决策应明确记录。

### 5.7 失败必须可停止、可恢复

Agent 应知道何时停止、如何报告阻塞、如何保留现场和如何交接。

## 6. 最小可行 Harness

小团队不必先建设复杂平台。可以从以下资产开始：

```text
repo/
├── AGENTS.md                 # 短入口：工作边界与导航
├── docs/
│   ├── architecture/
│   ├── decisions/
│   ├── specifications/
│   └── runbooks/
├── skills/
│   ├── feature-implementation/
│   └── resource-lifecycle/
├── scripts/
│   ├── validate/
│   └── diagnostics/
├── tests/
└── .github/workflows/
```

同时定义任务模板、只读调查流程、修改授权、验证命令和完成报告。

## 7. 本章结论

Harness 的价值不在于让 Agent 获得更多自由，而在于让它在正确边界内有效行动。

**模型提供生成和推理能力；Harness 提供项目知识、约束、工具、反馈和治理。可靠性来自两者与工程体系的共同作用。** [6, 41, 71]

[阅读路线与版本](../../00-出版说明与阅读路线.md) · [参考文献](../../参考文献.md) · [证据边界](../../附录A-证据边界与引用审查.md)
