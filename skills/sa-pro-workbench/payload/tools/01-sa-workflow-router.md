---
id: sa-tool-01
title: "SA 工作流路由器"
layer: tool
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1, G3, G9, HI-6, HI-7]
related:
  - SKILL.md
  - references/01-sa-methodology-skeleton.md
  - references/02-sa-role-boundaries.md
  - workflows/01-sa-full-lifecycle-workflow.md
  - workflows/02-architecture-design-workflow.md
  - workflows/03-rfp-bid-response-workflow.md
  - tools/05-decision-trees.md
---

# SA 工作流路由器

> 决策工具。基于项目类型、阶段与帽子，将 SA 项目请求路由到正确的入口工作流。开始任何 SA 项目前用此工具选定工作流。

---

## 路由决策树

```
这是什么项目？
├── 完整端到端 SA 项目（发现 → 设计 → 交付）
│   └── → workflows/01-sa-full-lifecycle-workflow.md
├── 架构设计/细化（HLD、LLD、蓝图）
│   └── → workflows/02-architecture-design-workflow.md
├── RFP/RFI 响应或投标材料包
│   └── → workflows/03-rfp-bid-response-workflow.md
├── 为具体架构决策选框架
│   └── → tools/05-decision-trees.md + references/03-framework-library.md
├── 生成/标准化图表
│   └── → references/04-diagram-standards.md
├── 核验交付物严谨性
│   └── → tools/02 → tools/03 → tools/04
└── 记录/沉淀现场经验
    └── → playbooks/01 + templates/09-field-log-template.md
```

## 项目类型 → 工作流映射

| 项目类型 | 入口工作流 | 主帽子 |
|---|---|---|
| 新客户，完整方案项目 | `workflows/01-sa-full-lifecycle-workflow.md` | 发现者 → 设计者 |
| 架构设计/蓝图 | `workflows/02-architecture-design-workflow.md` | 设计者 |
| RFP/投标响应 | `workflows/03-rfp-bid-response-workflow.md` | 谈判者 / 销售者 |
| 技术选型决策 | `tools/05-decision-trees.md` | 设计者 |
| 图表生成 | `references/04-diagram-standards.md` | 设计者 |
| 现场经验捕获 | `playbooks/01-field-knowledge-loop-playbook.md` | 运营者 |

## 基于帽子的路由

| 若请求主要是… | 路由到 |
|---|---|
| 发现/客户分析 | `workflows/01` 阶段 1-2（发现者帽） |
| 架构设计/图表 | `workflows/02`（设计者帽） |
| 谈判/范围/决策 | `workflows/01` 阶段 7（谈判者帽） |
| 价值叙事/汇报 | `workflows/01` 阶段 6（销售者帽） |
| Runbook/治理/交接 | `workflows/01` 阶段 8-9（运营者帽） |

## 路由纪律

1. **先定决策或交付物**，再路由——无明确目标不启动工作流。
2. **先查角色边界**（`references/02-sa-role-boundaries.md`）——任务超出 SA 范围则转介。
3. **一个项目一个入口工作流**——无明确阶段边界不并行跑多个工作流。
4. **每阶段出口过闸**——交付物未过相关严谨性闸门（`tools/02`、`tools/03`、`tools/04`）不推进。

---

> **下一步去哪**：→ [SA 全生命周期工作流](workflows/01-sa-full-lifecycle-workflow.md) | → [架构设计工作流](workflows/02-architecture-design-workflow.md) | → [RFP 投标响应工作流](workflows/03-rfp-bid-response-workflow.md)
