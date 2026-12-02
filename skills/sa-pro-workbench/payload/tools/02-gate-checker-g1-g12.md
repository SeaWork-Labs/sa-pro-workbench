---
id: sa-tool-02
title: "闸门核验器 G1-G12（静态闸）"
layer: tool
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1, G2, G3, G4, G5, G6, G7, G8, G9, G10, G11, G12]
related:
  - SKILL.md
  - data/03-hard-invariants.md
  - tools/03-dynamic-gate-checker-dg1-dg6.md
  - tools/04-adversarial-consensus-gate.md
  - data/04-golden-qa.md
---

# 闸门核验器 G1-G12（静态闸）

> 决策工具。SA 交付物发布前须通过的 12 个静态闸门。闸不过，不交付。这是三闸系列的首闸。

---

## 何时使用

- 发布任何 SA 交付物前（HLD、LLD、ADR、方案计划、SOW、RFP 响应、图表集）。
- SA 生命周期每个阶段出口闸。
- 任何内容进入客户可见产物前。

## 12 个静态闸门

| 闸 | 名称 | 检查重点 | 通过判据 |
|---|---|---|---|
| G1 | 需求可溯源 | 每条需求溯源到干系人需求 | 100% 需求有溯源 ID |
| G2 | NFR 量化 | 性能/可用性/安全指标有具体数字 | 无模糊形容词；所有 NFR 量化 |
| G3 | 决策留痕 | 关键架构决策有 ADR | 决策记录含选项+理由 |
| G4 | 显式权衡 | 关键选择有 ≥2 个替代方案对比 | 权衡表存在 |
| G5 | 成本可复算 | TCO/FinOps 模型可独立复算 | 每行有公式+来源 |
| G6 | 风险与反证 | 风险有概率×影响+缓解 | 评分存在 |
| G7 | 合规映射 | 数据/安全特性有合规映射 | 合规章节存在（经 DH-002） |
| G8 | 图表文一致 | 图表与实际数字/文字一致 | 零悬空引用 |
| G9 | 受众语言分层 | 技术与商务语言分层 | 每节标注受众 |
| G10 | 可交付性 | 交付物映射到验收标准 | 逐项映射 |
| G11 | 数据隐私红线 | 数据处理符合隐私规则 | 数据分级标注 |
| G12 | 版本与时效 | 外部数据标注版本/有效期 | 零无版本数据 |

## 检查流程

1. **对交付物逐闸运行**。
2. **记录**每闸通过/失败。
3. **任一失败** → 隔离至 `data/03-hard-invariants.md`，不发布。
4. **全部通过** → 若含快变内容，进入 DG1-DG6 动态闸（`tools/03-dynamic-gate-checker-dg1-dg6.md`）。

## SA 专项闸门提示

- **G2（NFR）**："高可用""快速""安全"无数字即自动失败。每个 NFR 须携带可测目标（时延 p99、RTO/RPO、SLA%、吞吐）。
- **G3（ADR）**：每个不可逆或高成本决策（云厂商、身份存储、数据模型、核心中间件、信创选型）须有 ADR。用 `templates/03-adr-template.md`。
- **G7（合规）**：合规断言须引用实时检索的法规（DH-002），非记忆中的状态。引用法规编号、版本、来源 URL、检索日期。
- **G8（图表一致）**：图表标签、数字、文字须与文档一致。图示 5 个服务而正文说 6 个即失败。

## 集成

- 硬不变量执行：`data/03-hard-invariants.md`
- 黄金问答回归：`data/04-golden-qa.md`
- 动态闸：`tools/03-dynamic-gate-checker-dg1-dg6.md`
- AI 对抗共识：`tools/04-adversarial-consensus-gate.md`

---

> **下一步去哪**：→ [动态闸门核验器 DG1-DG6](tools/03-dynamic-gate-checker-dg1-dg6.md) | → [对抗共识总闸](tools/04-adversarial-consensus-gate.md) | → [硬不变量](data/03-hard-invariants.md)
