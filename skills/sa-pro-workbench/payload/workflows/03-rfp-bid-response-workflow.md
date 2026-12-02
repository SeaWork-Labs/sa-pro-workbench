---
id: sa-wf-03
title: "RFP 投标响应工作流"
layer: workflow
version: 2.0.0
updated: 2026-11-19
volatility: hybrid
owner_gates: [G1-G12, DG1-DG6, AI-ADVERSARIAL, HI-1, HI-4, HI-5]
related:
  - SKILL.md
  - references/05-domestic-benchmarks-hooks.md
  - data/02-freshness-ledger.md
  - templates/02-solution-plan-template.md
  - templates/05-sow-template.md
  - templates/06-rfp-response-template.md
  - workflows/01-sa-full-lifecycle-workflow.md
---

# RFP 投标响应工作流

> **操作工作流**。RFP/RFI 响应与投标包生成，适配国内招投标评测模型与法规。合规声明需实时检索（DH-002、DH-006）。每个阶段出口过闸。

---

## 阶段1 — RFP 分析（谈判者 + 发现者帽）

1. 阅读 RFP；提取评分标准、评分模型、强制（M）与加分（D）要求。
2. 识别国内招投标特有预期（等保/密评、信创适配、国产化部署）。
3. 将合规要求映射到 DH-002 / DH-006 实时检索。

**出口闸**：G1、G7、DG1。

## 阶段2 — 合规矩阵（谈判者帽）

1. 构建合规矩阵：每条的满足/部分满足/偏离/替代方案。
2. 对每个偏离，提供理由与替代方案。
3. 通过 DH-002 / DH-006 核实所有合规声明（标注来源 URL + 检索日期 + 权威级）。

**出口闸**：G7、DG2、DG3、DG5。

## 阶段3 — 技术响应（设计者帽）

1. 产出与 RFP 章节编号一致的技术响应。
2. 引用方案计划（`templates/02-solution-plan-template.md`）。
3. 包含 C1/C2 图（`references/04-diagram-standards.md`）。
4. 获取动态输入：云市场（DH-001）、市场预测（DH-005）、信创厂商（DH-003）。

**出口闸**：G1-G12、DG1-DG6、对抗总闸。

## 阶段4 — 商务响应（谈判者帽）

1. 使定价与国内市场惯例及招投标法规一致（DH-006）。
2. 如要求，包含投标保证金/投标担保。
3. 确保成本模型可复算（G5）。

**出口闸**：G5、G10。

## 阶段5 — 本地化与差异化（销售者帽）

1. 展示本地服务能力与本地语言支持。
2. 回应数据驻留与主权要求。
3. 产出差异化信息。

**出口闸**：G9、G10、HI-4。

## 阶段6 — QA 与红队评审（全帽）

1. 运行 RFP 质量检查清单（`templates/06-rfp-response-template.md`）。
2. 内部评审：法务、商务、技术、交付——全部签署。
3. 红队评审：独立评审者模拟评委视角。

**出口闸**：G1-G12、DG1-DG6、对抗总闸。

## 工作流纪律

1. **镜像 RFP**：技术响应编号必须与 RFP 结构一致。
2. **合规实时**：绝不凭记忆引用合规状态；始终经 DH-002 / DH-006 检索。
3. **偏离显式**：每个偏离均有理由，绝不静默。
4. **本地化**：适配国内评测模型、语言与内容。
5. **红队**：发布前强制进行独立评委模拟。

---

> **下一步去哪**：→ [SA 全生命周期工作流](workflows/01-sa-full-lifecycle-workflow.md) | → [架构设计工作流](workflows/02-architecture-design-workflow.md) | → [国内基准动态钩子](references/05-domestic-benchmarks-hooks.md)
