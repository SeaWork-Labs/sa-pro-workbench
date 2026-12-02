---
id: sa-ex-01
title: "案例——零售全渠道数字化转型架构"
layer: example
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1-G12, DG1-DG6, AI-ADVERSARIAL, HI-1, HI-2, HI-4, HI-5]
related:
  - SKILL.md
  - references/01-sa-methodology-skeleton.md
  - references/03-framework-library.md
  - references/04-diagram-standards.md
  - templates/01-hld-template.md
  - templates/03-adr-template.md
  - workflows/01-sa-full-lifecycle-workflow.md
  - tools/05-decision-trees.md
---

# 案例——零售全渠道数字化转型架构

> **示例案例**。一个 SA 售前客户接触的完整展示：为某大型零售商设计全渠道数字化转型架构。展示方法论的实际应用——路由、框架选择、ADR 纪律、NFR 规定与闸门应用。所有客户细节已脱敏（HI-3）。

---

## 接触背景

**客户**：某大型零售商（已脱敏），年营收超 100 亿元，全国门店网络覆盖多个省市。
**目标**：全渠道转型，统一客户体验与库存视图，提升可扩展性、可用性与客户体验。
**路由**：`workflows/01-sa-full-lifecycle-workflow.md`（全生命周期）。

## 步骤1 — 客户分析（发现者帽）

- **痛点（P0）**：大促期间结账系统崩溃；跨区域库存同步延迟。
- **约束**：多区域数据驻留；预算上限；12 个月上线。
- **提取的 NFR**：结账 p99 延迟、库存同步 RPO、大促可用性 SLA。

**闸门检查**：G1（可溯源）、G2（量化）。

## 步骤2 — 模式选择（设计者帽）

决策情境：Cynefin **复杂域**（可分析，需专家分析）。

模式决策树（`tools/05-decision-trees.md`）：
- 遗留系统迁移？否——新平台为绿地建设。
- 异步/实时？是——库存同步需要事件驱动架构。
- **选定模式**：事件驱动架构（EDA）做库存同步 + 多区域多活做可用性。

**ADR**：ADR-001——"采用事件驱动架构做跨区域库存同步"。选项：EDA vs 批量 ETL vs 轮询。选定：EDA。可逆性：半单向门（可迁移但有成本）。记录于 `templates/03-adr-template.md`。

**闸门检查**：G3、G4。

## 步骤3 — HLD（设计者帽）

基于 `templates/01-hld-template.md` 产出：

- **结论先行**："采用事件驱动、多区域多活架构，配合 C4 C2 容器设计。"
- **C4 图**：C1 上下文（零售链 + 支付网关 + 物流 + 客户）、C2 容器（Web、移动端、API 网关、订单服务、库存服务、事件总线、数据存储）。
- **NFR（量化）**：
  - 结账 p99 ≤ 500ms（大促峰值）
  - 库存同步 RPO ≤ 5min，RTO ≤ 30min
  - 跨区域可用性 ≥ 99.95%
  - 大促容量：50k RPS

**动态输入**：云厂商对比经 DH-001（实时检索市场份额+厂商能力）。合规：数据驻留经 DH-002（实时检索法规）。

**闸门检查**：G1-G12、DG1-DG6、对抗总闸。

## 步骤4 — 详细设计（设计者帽）

深化 HLD 设计：
- 事件总线 schema（库存事件的 Kafka topic）
- 数据流（DFD L0-L1）
- 集成设计（API 契约、MQ 事件）
- 部署拓扑（多区域、AZ 边界）
- **信创适配**（如适用）：国产化部署分层方案，经 DH-003 核实。

**闸门检查**：G1-G12、对抗总闸。

## 步骤5 — 图表集（设计者帽）

按 `references/04-diagram-standards.md` 生成：
- C1 系统上下文、C2 容器、技术架构（五层）、系统集成（枢纽-辐射）、部署架构、数据架构（五层）、实施路线图（甘特图）。

**闸门检查**：G8（图表文一致）。

## 步骤6 — FinOps / TCO（运营者帽）

- TCO 模型：CapEx + OpEx + 隐性成本（公式+来源逐行——G5）。
- FinOps 建议：稳定后预留实例、非关键负载用 Spot、成本标签。
- 动态输入：云定价经 DH-001。

**闸门检查**：G5、HI-2（ROI 含假设+区间）。

## 步骤7 — 交付交接（运营者帽）

- 产出运维手册、SLI/SLO 目标、治理闸。
- 汇编 ADR 集、交接包。
- 运行现场知识闭环（`playbooks/01-field-knowledge-loop-playbook.md`）捕获学习。

**闸门检查**：G1-G12、G13、G14、对抗总闸。

## 现场学习（第五支柱）

现场日志（`templates/09-field-log-template.md`）捕获：
- **模式**："对多区域零售库存同步，每区域独立事件总线的事件驱动架构，比集中式轮询降低跨区域延迟。"
- **交叉校验**：在 3 个不同零售接触中确认（G14）。
- **回流**：沉淀至 `references/03-framework-library.md` 模式注释。

## 闸门汇总

| 闸门系列 | 状态 |
|---|---|
| G1-G12（静态） | 通过 |
| DG1-DG6（动态） | 通过 |
| AI 对抗共识总闸 | 通过（得分 0.72，无红队否决） |
| G13/G14（现场闭环） | 通过 |

## 关键要点

1. **先路由**——基于接触范围选择全生命周期工作流。
2. **先模式后细节**——Cynefin + 决策树先于详细设计。
3. **NFR 量化**——无形容词 NFR，全部带数字。
4. **ADR 纪律**——模式选择记录为半单向门 ADR。
5. **动态输入实时**——云市场份额与合规要求经检索获取，非硬编码。
6. **现场学习回流**——模式经 3 次接触交叉校验后沉淀。

---

> **下一步去哪**：→ [SA 全生命周期工作流](workflows/01-sa-full-lifecycle-workflow.md) | → [框架库](references/03-framework-library.md) | → [决策树](tools/05-decision-trees.md)
