---
id: sa-tool-03
title: "动态闸门核验器 DG1-DG6"
layer: tool
version: 2.0.0
updated: 2026-11-19
volatility: dynamic
owner_gates: [DG1, DG2, DG3, DG4, DG5, DG6]
related:
  - SKILL.md
  - data/01-authority-source-map.md
  - data/02-freshness-ledger.md
  - references/05-domestic-benchmarks-hooks.md
  - tools/02-gate-checker-g1-g12.md
  - tools/04-adversarial-consensus-gate.md
  - data/03-hard-invariants.md
---

# 动态闸门核验器 DG1-DG6

> 决策工具。交付物涉及快变内容时应用的 6 个动态闸门，与静态 G1-G12 闸互补。动态闸不过，动态内容不发布。

---

## 何时使用

- 交付物引用云市场份额、法规、合规时点、信创清单、技术版本或任何快变外部事实时。
- 任何 `:::dynamic-hook` 检索后，检索内容进入交付物前。
- 实时检索内容与硬编码内容的边界处。

## 6 个动态闸门

| 闸 | 名称 | 检查重点 | 通过判据 |
|---|---|---|---|
| DG1 | 钩子完整性 | 每个动态事实有对应钩子且 11 字段契约完整 | 11 字段齐全无缺 |
| DG2 | 权威门槛 | 检索来源达要求权威级（T1-T4） | 权威级 ≥ 闸最低要求 |
| DG3 | 双源交叉 | 关键数据经 ≥2 个独立来源交叉验证 | ≥2 个独立来源一致 |
| DG4 | 时效窗口 | 检索数据在保鲜窗口（cache_ttl）内 | 在 TTL 内或已标注过期 |
| DG5 | 废止扫描 | 引用法规/标准未被废止或替代 | 无废止/替代发现 |
| DG6 | 降级可见 | 降级被显式标注，绝不静默 | "数据可能过期"可见 |

## 闸门详解

### DG1 — 钩子完整性

每个动态事实须溯源到 `data/02-freshness-ledger.md` 中注册的钩子。钩子 11 字段：`id`、`target`、`authority_tier`、`retrievability`、`retrieval`、`dual_source`、`cache_ttl`、`fallback`、`fallback_date`、`verify`、`output_req`。

**失败信号**：数字或事实出现但无钩子，或钩子缺任一字段。

### DG2 — 权威门槛

匹配钩子 `authority_tier` 与闸最低要求：

- **合规/法规** → 要求 T1
- **云市场份额/基准** → 要求 T2
- **信创/市场数据** → 要求 T2
- **一般背景** → T3 最低

**失败信号**：T3 来源用于合规断言，或 T4 来源用于基准。

### DG3 — 双源交叉

关键数据（云份额、合规时点、基准区间）须 ≥2 个独立来源。独立指不同发布方，非同方引用两次。

**失败信号**：单源数据作为既定事实呈现，或两个来源共享同一上游。

### DG4 — 时效窗口

对照 `cache_ttl` 检查检索日期。缓存值超 TTL 须重新检索或显式标注过期。

**失败信号**：90 天 TTL 的云份额引用 200 天前的快照而无过期标注。

### DG5 — 废止扫描

对法规/标准引用，扫描自上次检索以来的废止、替代或修订公告。被替代法规仍作为现行引用即合规缺陷。

**失败信号**：引用等保/密评相关时点或法规条款已被修订却未标注修订。

### DG6 — 降级可见

检索失败或使用回退快照时，交付物须显式声明数据可能过期。静默降级禁止。

**失败信号**：使用回退数据却无过期标注。

## 检查流程

1. **识别**交付物中所有动态事实。
2. **映射**每个事实到其钩子（DG1）。
3. **校验**权威级（DG2）、双源（DG3）、时效（DG4）。
4. **扫描**废止/替代（DG5）。
5. **确认**任何降级已显式标注（DG6）。
6. **任一失败** → 隔离至 `data/03-hard-invariants.md`，不发布动态内容。
7. **全部通过** → 进入对抗共识总闸（`tools/04-adversarial-consensus-gate.md`）。

## 集成

- 钩子注册表：`references/05-domestic-benchmarks-hooks.md`
- 账本：`data/02-freshness-ledger.md`
- 权威级：`data/01-authority-source-map.md`
- 静态闸：`tools/02-gate-checker-g1-g12.md`
- 对抗闸：`tools/04-adversarial-consensus-gate.md`

---

> **下一步去哪**：→ [对抗共识总闸](tools/04-adversarial-consensus-gate.md) | → [权威来源映射](data/01-authority-source-map.md) | → [闸门核验器 G1-G12](tools/02-gate-checker-g1-g12.md)
