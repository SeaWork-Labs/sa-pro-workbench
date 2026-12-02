---
id: sa-tool-05
title: "SA 决策树"
layer: tool
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1, G3, G4, G7, HI-1, HI-8]
related:
  - SKILL.md
  - references/03-framework-library.md
  - references/02-sa-role-boundaries.md
  - references/04-diagram-standards.md
  - templates/03-adr-template.md
  - data/03-hard-invariants.md
---

# SA 决策树

> 决策工具。常见 SA 架构决策的结构化决策树。每棵树路由到相应框架、模式或交付物。始终在 ADR（`templates/03-adr-template.md`）中记录决策路径。

---

## 决策树 1 — 自建 vs 采购 vs 外包 vs 标准化

```
该组件是单向门（难逆转）？
├── 是 → 是否为商品（Wardley 阶段：商品）？
│   ├── 是 → 用云/SaaS（外包）
│   └── 否 → 是否核心差异化？
│       ├── 是 → 定制自建（创生/定制阶段）
│       └── 否 → 采购头部产品（产品阶段）
└── 否（双向门）→ 是否行业通用？
    ├── 是 → 标准化（无聊决策）
    └── 否 → 按成本+可逆性评估自建 vs 采购
```

**框架**：Wardley Mapping（`references/03-framework-library.md`）。**产出**：ADR。

## 决策树 2 — 架构模式选择

```
主要驱动是什么？
├── 遗留迁移（单体 → 微服务）
│   └── → 绞杀者模式
├── 异步/实时/松耦合
│   └── → 事件驱动架构（EDA）
├── 高读写比 + 审计轨迹
│   └── → CQRS + 事件溯源
├── 多域企业数据
│   └── → 数据网格
├── 超高可用 / 缩小爆炸半径
│   └── → 单元化架构
└── 全球用户 + 数据驻留 + DR < 5min RTO
    └── → 多活多区域
```

**框架**：模式选择矩阵（`references/03-framework-library.md`）。**产出**：ADR + 模式理由。

## 决策树 3 — C4 图表层级选择

```
受众是谁？
├── 非技术/高管
│   └── → C1 系统上下文
├── 开发/运维/架构师
│   └── → C2 容器
├── 内部开发
│   └── → C3 组件
└── 代码审查/重构
    └── → C4 代码（可选）
```

**框架**：C4 模型（`references/03-framework-library.md`）。**产出**：按 `references/04-diagram-standards.md` 出图。

## 决策树 4 — 决策情境（Cynefin）

```
问题是否被充分理解？
├── 是（清晰）→ 应用最佳实践（感知→归类→响应）
├── 需专家分析（繁杂）→ 分析（感知→分析→响应）
├── 不可预测（复杂）→ 提供探索路径（探索→感知→响应）
└── 高度动荡（混乱）→ 立即行动（行动→感知→响应）
```

**框架**：Cynefin（`references/03-framework-library.md`）。**产出**：决策方法 + 验证计划。

## 决策树 5 — 云厂商/多云策略

```
是否有合规或数据驻留约束？
├── 是 → 选有主权云/区域存在的厂商（经 DH-002 核实）
└── 否 → 单一厂商锁定是否可接受？
    ├── 是 → 按 TCO + 能力评估单一厂商（DH-001）
    └── 否 → 多云：隔离厂商特有服务；倾向可移植模式（K8s、抽象层）
```

**框架**：TCO 模型 + FinOps（`references/03-framework-library.md`）。**产出**：ADR + TCO 分析。

## 决策树 6 — 信创适配策略

```
客户是否要求信创/国产化？
├── 是 → 哪层需国产化替代？
│   ├── 芯片 → 鲲鹏/海光/飞腾（经 DH-003 核实）
│   ├── OS → 麒麟/统信/openEuler
│   ├── 数据库 → 达梦/OceanBase/GaussDB/TiDB
│   └── 中间件 → 东方通/宝兰德/中创
│   └── 产出：分层替代方案 + 对标映射（如"达梦→Oracle"）
└── 否 → 按常规 TCO + 能力评估选型（DH-001）
```

**框架**：TOGAF 4A + 信创分层（`references/03-framework-library.md`）。**产出**：ADR + 信创替代清单。

## 决策树 7 — AI 方案设计

```
AI 用例是什么？
├── 分类/抽取（简单）
│   └── → 小模型，低时延，近零成本（分层路由）
├── 对话/RAG
│   └── → 中模型 + RAG 2.0（混合检索、重排序、上下文压缩）
├── 推理/规划
│   └── → 大模型或推理模型
└── 多智能体编排
    └── → Agent 框架 + Orchestrator-Worker 模式 + 护栏
```

**框架**：AI 原生架构（`references/04-diagram-standards.md`）。**产出**：AI ADR（`templates/04-ai-adr-template.md`）。

## 决策纪律

1. **始终在 ADR 记录决策路径**——树是骨架，ADR 是记录。
2. **实时校验动态输入**——云份额、合规、定价是动态的（DH-001、DH-002、DH-003）；绝不硬编码。
3. **显化权衡**——树的每个分叉都有权衡；记录它（G4）。
4. **检查可逆性**——单向门需更多严谨性；隔离它们。

---

> **下一步去哪**：→ [框架库](references/03-framework-library.md) | → [ADR 模板](templates/03-adr-template.md) | → [SA 角色边界](references/02-sa-role-boundaries.md)
