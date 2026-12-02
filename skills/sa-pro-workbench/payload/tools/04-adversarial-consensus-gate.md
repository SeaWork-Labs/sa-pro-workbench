---
id: sa-tool-04
title: "AI 对抗共识总闸"
layer: tool
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [AI-ADVERSARIAL, HI-1, HI-2, HI-3, HI-4, HI-5, HI-6]
related:
  - SKILL.md
  - tools/02-gate-checker-g1-g12.md
  - tools/03-dynamic-gate-checker-dg1-dg6.md
  - data/01-authority-source-map.md
  - data/03-hard-invariants.md
  - scripts/self_iterate.py
---

# AI 对抗共识总闸

> 决策工具。主闸：四角色专家理事会从独立视角对每个 SA 交付物打分。交付要求共识分 ≥ 0.60 且无红队否决。此闸在静态（G1-G12）与动态（DG1-DG6）闸通过后运行。

---

## 何时使用

- G1-G12 静态闸通过后。
- DG1-DG6 动态闸通过后（涉及快变内容时）。
- 任何交付物发布给客户或进入正式产物前。

## 四角色理事会

| 角色 | 审查视角 | 评分维度 |
|---|---|---|
| **架构守门人** | 技术合理性 | 严谨（T）、技术正确性、NFR 充分性 |
| **财务审计官** | 成本可复算 | 财务（F）、TCO/ROI 假设、FinOps |
| **客户代言人** | 用户与业务价值 | 战略（S）、业务对齐、干系人契合 |
| **红队攻击手** | 对抗压力 | 鲁棒（R）、反证、隐藏风险 |

## 置信度公式

```
Score = 0.35×T（严谨） + 0.25×S（战略） + 0.20×F（财务） + 0.20×R（鲁棒）
```

每个角色对其维度打 0.0–1.0，加权求和得共识分。

## 决策规则

- **分 ≥ 0.60 且无红队否决** → 通过（授权发布）。
- **分 < 0.60 或红队否决** → 隔离（`data/03-hard-invariants.md`），不发布。

**红队否决触发**（任一即自动失败，不论分数）：

1. 编造事实或无来源断言（HI-1）。
2. NFR/指标保证无假设与区间（HI-2）。
3. 公开产物含可识别客户数据（HI-3）。
4. 合规红线被忽略（HI-4）。
5. 不可构建或不可运营的推荐（HI-8 关联）。

## 确定性 HI 检查（自迭代引擎）

`scripts/self_iterate.py --gate` 命令对提案 JSON 运行这些检查的确定性子集。提案须含：`text`、`category`、`source_tier`、`dual_source`、`confidence`、`consensus_n`、`has_sl`、`cites_repealed`、`no_source_phrase`。脚本执行：

- **HI-1**：安全/合规/标准断言要求 T1 来源。
- **HI-2**：不引用已废止标准。
- **HI-3**：安全关键结论须注明 SL/SIL 或故障安全。
- **HI-4**：安全/合规/标准要求 `dual_source=true`。
- **HI-5**：引用格式须含来源+日期。
- **HI-6**：无无来源断言（"研究表明"等）。
- **置信度**：≥ 阈值（默认 0.6）且共识 ≥ N（默认 2）。

## 检查流程

1. **先运行** G1-G12 与 DG1-DG6；全部通过才推进。
2. **用四角色理事会对每个维度打分**。
3. **套用置信度公式**。
4. **检查红队否决触发**。
5. **决策**：通过（发布）或隔离。
6. **记录**分与决策于交付物的闸门状态。

## SA 领域理事会提示

- **架构守门人**审视：NFR 是否量化？架构模式是否合适（Wardley/Cynefin 契合）？单向门是否隔离？
- **财务审计官**审视：TCO 可否复算？FinOps 建议是否基于当前云定价（DH-001）？
- **客户代言人**审视：方案是否解决客户陈述的问题？干系人是否覆盖（HI-6）？
- **红队攻击手**审视：存在哪些反证？哪些隐藏风险（数据驻留、合规、迁移）未应对？

---

> **下一步去哪**：→ [闸门核验器 G1-G12](tools/02-gate-checker-g1-g12.md) | → [动态闸门核验器 DG1-DG6](tools/03-dynamic-gate-checker-dg1-dg6.md) | → [硬不变量](data/03-hard-invariants.md)
