---
id: sa-data-03
title: "硬不变量与隔离区"
layer: data
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [HI-1, HI-2, HI-3, HI-4, HI-5, HI-6]
related:
  - SKILL.md
  - references/05-domestic-benchmarks-hooks.md
  - tools/02-gate-checker-g1-g12.md
  - tools/04-adversarial-consensus-gate.md
  - data/01-authority-source-map.md
  - data/02-freshness-ledger.md
---

# 硬不变量与隔离区

> 本 SA-Pro 工作台的硬不变量（HI-1 至 HI-6）。违反任一即作废输出并记入下方隔离区。这是硬约束，非指南。

---

## 硬不变量

| ID | 不变量 | 判据 | 违规信号 |
|---|---|---|---|
| HI-1 | 不编造事实 | 断言有溯源或实时检索 | 无来源或无检索的断言 |
| HI-2 | 不承诺不可达指标 | ROI/SLA/NFR 保证有假设+区间 | 无区间的保证指标 |
| HI-3 | 不泄露客户机密 | 公开产物无可识别客户数据 | 出现可识别客户数据 |
| HI-4 | 不无视合规红线 | 等保 2.0/密评/数安法等已应对 | 合规被忽略 |
| HI-5 | 不脱离业务约束 | 分析基于预算、工期、范围 | 分析无视约束 |
| HI-6 | 不忽视干系人 | 关键干系人群体已覆盖 | 干系人群体未覆盖 |

## 隔离区

> 违反硬不变量的输出记于此以供审计与学习。输入支柱五（现场知识闭环）做模式分析。

| 日期 | 违反 HI | 描述 | 根因 | 教训 |
|---|---|---|---|---|
| （空——违规时填入） | | | | |

**隔离纪律**：每个隔离项须记录违反的不变量、描述、根因与教训。隔离区的模式输入方法论与反模式更新。

## SA 领域不变量提示

- **HI-2（NFR）**：可用性、时延、RTO/RPO、SLA 须携带具体数字及适用假设。"高可用"无数字即违规。
- **HI-4（合规）**：任何涉及等保/密评/数据安全的方案须经 DH-002 实时检索应对——绝不引用过期合规状态。政务/央企/金融项目等保+密评"双合规"是强制门槛。
- **HI-5（业务约束）**：方案须基于客户实际预算、工期与范围，不脱离约束做过度设计。
- **HI-6（干系人）**：决策者、技术评估者、使用者、预算审批者均须在干系人地图中覆盖。

## 验证

严谨性闸门核验器（`tools/02-gate-checker-g1-g12.md`、`tools/04-adversarial-consensus-gate.md`）强制执行这些不变量。未过 HI 检查的交付物在发布前隔离。

---

> **下一步去哪**：→ [闸门核验器 G1-G12](tools/02-gate-checker-g1-g12.md) | → [对抗共识总闸](tools/04-adversarial-consensus-gate.md) | → [权威来源映射](data/01-authority-source-map.md)
