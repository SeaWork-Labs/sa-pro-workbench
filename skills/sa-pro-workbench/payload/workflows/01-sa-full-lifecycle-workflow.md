---
id: sa-wf-01
title: "SA 全生命周期工作流"
layer: workflow
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1-G12, DG1-DG6, AI-ADVERSARIAL, HI-1-HI-6]
related:
  - SKILL.md
  - references/01-sa-methodology-skeleton.md
  - tools/01-sa-workflow-router.md
  - templates/01-hld-template.md
  - templates/02-solution-plan-template.md
  - templates/03-adr-template.md
  - workflows/02-architecture-design-workflow.md
  - workflows/03-rfp-bid-response-workflow.md
---

# SA 全生命周期工作流

> **操作工作流**。端到端 SA 客户接触：发现 → 设计 → 交付交接。适用于完整客户接触，而非仅提案的捷径。每个阶段出口过闸。

---

## 阶段1 — 客户分析与材料审阅（发现者帽）

1. 阅读全部客户材料；交叉引用；将矛盾标记为"待澄清"，缺口标记为"待补充"。
2. 产出结构化客户画像：行业、规模、IT 成熟度、干系人（2×2 矩阵）。
3. **禁止猜测**：缺失信息标记为"待确认"，附建议核实方式。
4. **NFR 优先**：从一开始即提取非功能需求。

**出口闸**：G1（可溯源）、G9（受众分层）。

## 阶段2 — 需求挖掘与 SPIN 探询（发现者帽）

1. 运行 SPIN 挖掘（见 `references/03-framework-library.md`）：背景、难点、暗示、需求-价值。
2. 确认痛点 P0/P1/P2；尽可能量化。
3. 产出需求理解 + 缺口清单。

**出口闸**：G1、G2（量化指标）。

## 阶段3 — 框架方案与 HLD（设计者帽）

1. 基于 `templates/01-hld-template.md` 产出 HLD。
2. 应用方法论组合（`references/01-sa-methodology-skeleton.md`）。
3. 生成 C4 C1/C2 图（`references/04-diagram-standards.md`）。
4. 获取动态输入：云市场（DH-001）、合规要求（DH-002）。
5. 关键决策记录为 ADR（`templates/03-adr-template.md`）。

**出口闸**：G1-G12、DG1-DG6（含动态内容时）、对抗总闸。

## 阶段4 — 蓝图/详细设计（设计者帽）

1. 基于 `templates/01-hld-template.md` 深化设计（国内版无独立 LLD 模板，HLD 已覆盖设计深度）。
2. 细化数据、集成、部署、NFR。
3. 验证可构建性与可运维性。

**出口闸**：G1-G12、对抗总闸。

## 阶段5 — 图表工场（设计者帽）

1. 按 `references/04-diagram-standards.md` 生成所需图表。
2. 交付 `.drawio` + `.png`；文档中仅引用 `.png`。

**出口闸**：G8（图表文一致）。

## 阶段6 — 方案汇报工场（销售者帽）

1. 产出方案汇报、高管简报或述标材料。
2. 每页必须有视觉元素；禁止纯文字页。

**出口闸**：G9、G10。

## 阶段7 — SOW / RFP 支撑（谈判者帽）

1. 产出 SOW（`templates/05-sow-template.md`）和/或 RFP 响应（`templates/06-rfp-response-template.md`）。
2. 经 DH-002 / DH-006 适配国内评测模型与招投标法规。

**出口闸**：G1-G12、DG1-DG6、对抗总闸。

## 阶段8 — FinOps / TCO 建模（运营者帽）

1. 构建 TCO 模型（公式+来源逐行，见 `references/01-sa-methodology-skeleton.md`）。
2. 提供 FinOps 建议（知悉 → 优化 → 运营）。
3. 经 DH-001 获取当前云定价/市场份额。

**出口闸**：G5（成本可复算）、HI-2。

## 阶段9 — 交付交接（运营者帽）

1. 产出运维手册、SLI/SLO 目标、治理闸。
2. 汇编 ADR 集、交接包。
3. 运行现场知识闭环（`playbooks/01-field-knowledge-loop-playbook.md`）捕获学习。

**出口闸**：G1-G12、G13、G14、对抗总闸。

## 工作流纪律

1. **先路由**：通过 `tools/01-sa-workflow-router.md` 路由——目标不明不开工。
2. **一阶段一帽**：不在同一遍中混合发现者与设计者工作。
3. **出口必过闸**：未过闸不进入下一阶段。
4. **动态输入实时**：不硬编码云市场份额、合规要求、定价。
5. **决策留痕**：每个不可逆决策必须记录 ADR。

---

> **下一步去哪**：→ [架构设计工作流](workflows/02-architecture-design-workflow.md) | → [RFP 投标响应工作流](workflows/03-rfp-bid-response-workflow.md) | → [SA 工作流路由器](tools/01-sa-workflow-router.md)
