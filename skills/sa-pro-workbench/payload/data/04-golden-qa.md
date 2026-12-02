---
id: sa-data-04
title: "黄金问答回归集"
layer: data
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1, G3, G7, HI-1, HI-4]
related:
  - SKILL.md
  - references/01-sa-methodology-skeleton.md
  - references/03-framework-library.md
  - references/05-domestic-benchmarks-hooks.md
  - scripts/self_iterate.py
  - data/03-hard-invariants.md
---

# 黄金问答回归集

> 领域调校的黄金问答集，由自迭代引擎（`scripts/self_iterate.py --golden`）用于检测方法论退化。每项检查核心 SA-Pro 概念在语料中仍存在且连贯。失败项触发自愈回滚。

---

## 黄金问答项

| QID | 主题 | 检查（语料须含） | 最小命中 |
|---|---|---|---|
| Q01 | 五支柱架构 | 交叉引用网、保鲜引擎、严谨性闸门 | 3 |
| Q02 | SA 方法论骨架 | 五帽、铁律、TOGAF | 2 |
| Q03 | C4 模型 | C4、系统上下文、容器 | 2 |
| Q04 | ArchiMate / TOGAF | ArchiMate、TOGAF、ADM、4A | 2 |
| Q05 | NFR 纪律 | 非功能、NFR、时延、可用性、RTO | 2 |
| Q06 | ADR 纪律 | ADR、决策记录、可逆性、权衡 | 2 |
| Q07 | 硬不变量 | 硬不变量、HI-1、隔离区 | 1 |
| Q08 | 保鲜协议 | :::dynamic-hook、保鲜、过期 | 1 |
| Q09 | 图表标准 | C4、图表、draw.io、BPMN | 2 |
| Q10 | 现场知识闭环 | 现场知识、交叉验证、沉淀、G13 | 1 |

## 工作原理

1. 引擎将 Skill 根目录下所有 `.md` 文件加载为语料。
2. 对每个黄金项，检查所需术语（或其认可替代）是否出现在语料中。
3. 命中数达最小值即通过。
4. 任何失败项即**退化信号**——流水线触发回滚至最新快照，并在 `CHANGELOG.md` 记 `ROLLBACK` 条目。

## 维护纪律

- **何时新增**：引入新的核心 SA-Pro 能力（如新图表类型、新闸门）。
- **何时更新术语**：概念更名时，同步更新术语列表与最小命中数。
- **绝不**为强行通过而放松最小值——若语料确实丢失某概念，正确做法是恢复概念，而非降低门槛。

## 领域调校说明

这些检测术语调校至**解决方案架构师**领域（TOGAF、C4 模型、ArchiMate、NFR、ADR、云架构、信创）——而非通用 BA 或 PM 术语。确保回归测试真正守护 SA-Pro 方法论完整性。

---

> **下一步去哪**：→ [SA 方法论骨架](references/01-sa-methodology-skeleton.md) | → [自迭代引擎](scripts/self_iterate.py) | → [硬不变量](data/03-hard-invariants.md)
