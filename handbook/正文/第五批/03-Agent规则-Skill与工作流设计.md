# 03｜Agent 规则、Skill 与工作流设计

## 摘要

Rule、Skill、Workflow 和工具经常被混为一谈。若职责不清，规则会重复，Skill 会变成大段知识副本，Workflow 会固化过多细节，Agent 也可能在不合适的任务中加载错误流程。 [23, 26, 42]

本章定义它们的职责，并给出适合大型工程仓库的组织方式。

---

## 1. 四类对象的区别

| 对象 | 回答的问题 | 典型内容 |
|---|---|---|
| Rule | 必须遵守什么？ | 全局和领域约束 |
| Skill | 如何完成某类任务？ | 专业步骤、检索指引、工具使用 |
| Workflow | 多个步骤如何编排？ | 阶段、条件、交接和状态 |
| Tool | Agent 能实际做什么？ | 搜索、读写、构建、测试、查询 |

Rule 是约束，Skill 是任务能力，Workflow 是过程编排，Tool 是执行能力。

## 2. Rule 设计

Rule 应具备：

- 明确的适用范围；
- 明确的约束强度；
- 简洁、无歧义的表达；
- 权威来源；
- 例外条件；
- 验证方式。

不应把所有领域知识放进全局 Rule。全局规则只保留真正适用于绝大多数任务的约束。

## 3. Skill 设计

Skill 适合封装重复任务中的专业方法，例如：

- Unity UI 生命周期审查；
- 资源加载与释放检查；
- 新增活动配置；
- 服务端协议变更；
- 排行榜结算调查；
- 热更新发布前检查；
- 线上奖励未到账诊断。

推荐结构：

```text
skills/
└── unity-resource-lifecycle/
    ├── SKILL.md
    ├── references/
    │   ├── ownership-rule.md
    │   ├── async-loading-contract.md
    │   └── project-api-map.md
    ├── scripts/
    │   └── scan-handles.py
    └── examples/
        ├── valid-pattern.md
        └── invalid-pattern.md
```

Skill 正文应说明：

1. 触发条件；
2. 适用范围；
3. 前置检查；
4. 权威资料入口；
5. 执行步骤；
6. 工具调用方式；
7. 验证方法；
8. 输出格式；
9. 停止条件；
10. 本项目为高后果步骤约定的人工审批点。

Skill 应引用权威 Rule、ADR 和契约，而不是复制其正文。

## 4. Workflow 设计

Workflow 适合管理多阶段任务：

```mermaid
flowchart TD
    A["接收任务"] --> B["需求预检"]
    B --> C{"关键歧义是否解决？"}
    C -- "否" --> D["向 Owner 澄清"]
    D --> B
    C -- "是" --> E["只读调查"]
    E --> F["方案与影响分析"]
    F --> G{"是否需要审批？"}
    G -- "是" --> H["等待授权"]
    H --> I["实施"]
    G -- "否" --> I
    I --> J["测试与独立验证"]
    J --> K{"是否通过？"}
    K -- "否" --> L["分析失败并修复"]
    L --> J
    K -- "是" --> M["报告证据并交付"]
```

Workflow 不应把每一个工具调用写死。它应定义阶段、状态、决策条件和交接，而将具体操作交给 Skill 和 Tool。 [23, 26, 42]

## 5. 一个任务可以组合多个 Skill

例如新增活动配置功能：

- Requirement Clarification；
- Activity Architecture Navigation；
- Config Schema Validation；
- Server/Client Contract Check；
- UI Lifecycle Check；
- Test Generation；
- Change Impact Analysis。

编排器或 Agent 根据任务需要选择，不应无差别加载所有 Skill。

## 6. 规则冲突和优先级

Agent 应遵循明确的权威层级，并在冲突时停止关键操作：

1. 法律、安全和组织政策；
2. 已批准的当前业务决策；
3. 当前项目的架构与契约；
4. 当前有效的领域规范；
5. 通用工程建议；
6. 历史文档和旧实现；
7. Agent 自行推断。 [23, 26, 42]

具体项目应建立正式优先级，不能把该示例直接当成所有组织的统一制度。

## 7. Skill 的质量标准

- 是否只在合适任务触发？
- 是否引用权威资料？
- 是否说明失败和停止条件？
- 是否能被其他 Agent 或新人理解？
- 是否提供必要工具而非要求无效重复劳动？
- 是否有正例、反例和 Eval？
- 规则更新时是否能同步发现影响？ [20, 48]

## 8. 本章结论

Rule 约束行为，Skill 封装专业方法，Workflow 管理任务过程，Tool 提供实际能力。

**四者组合，才构成可维护的 Agent 工作方式；任何一个都不应成为知识和逻辑的垃圾桶。**

[阅读路线与版本](../../00-出版说明与阅读路线.md) · [参考文献](../../参考文献.md) · [证据边界](../../附录A-证据边界与引用审查.md)
