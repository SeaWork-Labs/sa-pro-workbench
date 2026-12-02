---
id: sa-wf-02
title: "架构设计工作流"
layer: workflow
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1-G12, DG1-DG6, AI-ADVERSARIAL, HI-1-HI-6]
related:
  - SKILL.md
  - references/01-sa-methodology-skeleton.md
  - references/03-framework-library.md
  - references/04-diagram-standards.md
  - templates/01-hld-template.md
  - templates/03-adr-template.md
  - templates/04-ai-adr-template.md
  - tools/05-decision-trees.md
  - workflows/01-sa-full-lifecycle-workflow.md
---

# 架构设计工作流

> **操作工作流**。聚焦架构设计：HLD 与详细设计。适用于以设计为核心的客户接触，而非全生命周期。每个阶段出口过闸。

---

## 阶段1 — 需求与约束（发现者 + 设计者帽）

1. 与客户确认功能需求 + NFR 需求。
2. 识别约束：预算、时间线、合规（DH-002）、数据驻留。
3. 按 Cynefin 分类决策情境（`references/03-framework-library.md`）。

**出口闸**：G1、G2、G7。

## 阶段2 — 架构模式选择（设计者帽）

1. 运行模式决策树（`tools/05-decision-trees.md`）。
2. 应用 Wardley Mapping 做自建/采购/外包/标准化决策。
3. 选择架构模式（绞杀者、EDA、CQRS/ES、数据网格、单元化、多活）。
4. 在 ADR（`templates/03-adr-template.md`）中记录决策。

**出口闸**：G3、G4。

## 阶段3 — HLD（设计者帽）

1. 基于 `templates/01-hld-template.md` 产出 HLD。
2. 应用方法论组合（`references/01-sa-methodology-skeleton.md`）。
3. 生成 C4 C1 上下文 + C2 容器图（`references/04-diagram-standards.md`）。
4. 对引用的市场或合规数据，获取动态输入（DH-001、DH-002）。

**出口闸**：G1-G12、DG1-DG6、对抗总闸。

## 阶段4 — 详细设计（设计者帽）

1. 深化 HLD 设计（国内版在 HLD 模板中覆盖设计深度）。
2. 细化数据设计（ER、DFD L0-L2）、集成设计、部署设计。
3. 以具体数字规定 NFR：p99 延迟、RTO/RPO、SLA%、吞吐量。
4. 验证可构建性与可运维性。

**出口闸**：G1-G12、对抗总闸。

## 阶段5 — 图表集（设计者帽）

1. 按 `references/04-diagram-standards.md` 生成所需图表。
2. 确保图表文一致（G8）。
3. 交付 `.drawio` + `.png`。

**出口闸**：G8。

## 阶段6 — ADR 汇编（设计者帽）

1. 汇编设计决策中的全部 ADR。
2. 确保每个单向门有 ADR，附爆炸半径缓解。
3. 交叉检查 ADR 可逆性分类。

**出口闸**：G3、HI-5。

## 工作流纪律

1. **先模式后细节**：先选模式，再细化设计。
2. **NFR 必须量化**：禁止形容词 NFR（G2）。
3. **单向门隔离**：在 ADR 中记录爆炸半径。
4. **动态输入实时**：合规与市场数据在检索时核实。
5. **可构建性检查**：每项建议必须可构建、可运维。

---

> **下一步去哪**：→ [SA 全生命周期工作流](workflows/01-sa-full-lifecycle-workflow.md) | → [RFP 投标响应工作流](workflows/03-rfp-bid-response-workflow.md) | → [决策树](tools/05-decision-trees.md)
