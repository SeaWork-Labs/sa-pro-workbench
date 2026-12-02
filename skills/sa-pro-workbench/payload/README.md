---
id: README
title: "SA-Pro Workbench（国内版）— README"
layer: meta
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1-G12, DG1-DG6, AI-ADVERSARIAL]
related:
  - SKILL.md
  - CHANGELOG.md
  - references/01-sa-methodology-skeleton.md
  - data/02-freshness-ledger.md
  - scripts/self_iterate.py
---

# SA-Pro Workbench（国内版）

面向国内 Solution Architect（解决方案架构师）与售前顾问的五支柱**活体专家系统**。方法论 + 决策工具 + 模板 + 工作流构成的活体专家系统。全部内容为**简体中文**。

## 五支柱

| 支柱 | 功能 |
|---|---|
| **1. 交叉引用网** | 每个 `.md` 均有 8 字段 frontmatter + "下一步去哪"导航块。0 断链，0 孤立文件。 |
| **2. 保鲜引擎** | 快变内容经 `:::dynamic-hook` 实时检索（T1-T4 权威级、R1-R4 可检索性）。绝不硬编码。 |
| **3. 严谨性闸门** | G1-G12 静态 + DG1-DG6 动态 + AI 对抗共识总闸。不过闸不交付。 |
| **4. 自迭代引擎** | `scripts/self_iterate.py` 七步流水线 + SHA-256 哈希链 CHANGELOG + 黄金问答。 |
| **5. 现场知识闭环** | 现场日志 → 模式 → 模板 → 交叉校验（≥3）→ 回流。G13/G14 闸门。 |

## 目录结构

```
sa-pro-workbench/
├── SKILL.md                      # 根：方法论骨架 + 路由 + 五支柱
├── README.md                     # 本文件
├── CHANGELOG.md                  # SHA-256 哈希链，防篡改
├── _meta.json                    # Skill 元数据
├── references/                   # 方法论深度（静态、可检索）
│   ├── 01-sa-methodology-skeleton.md
│   ├── 02-sa-role-boundaries.md
│   ├── 03-framework-library.md
│   ├── 04-diagram-standards.md
│   └── 05-domestic-benchmarks-hooks.md
├── data/                         # 结构化数据 + 保鲜
│   ├── 01-authority-source-map.md
│   ├── 02-freshness-ledger.md
│   ├── 03-hard-invariants.md
│   └── 04-golden-qa.md
├── tools/                        # 决策工具 + 闸门核验器
│   ├── 01-sa-workflow-router.md
│   ├── 02-gate-checker-g1-g12.md
│   ├── 03-dynamic-gate-checker-dg1-dg6.md
│   ├── 04-adversarial-consensus-gate.md
│   └── 05-decision-trees.md
├── templates/                    # 交付模板
│   ├── 01-hld-template.md
│   ├── 02-solution-plan-template.md
│   ├── 03-adr-template.md
│   ├── 04-ai-adr-template.md
│   ├── 05-sow-template.md
│   ├── 06-rfp-response-template.md
│   ├── 07-competitive-analysis-template.md
│   ├── 08-customer-communication-template.md
│   └── 09-field-log-template.md
├── playbooks/                    # 现场知识闭环操作手册
│   └── 01-field-knowledge-loop-playbook.md
├── workflows/                    # 端到端操作工作流
│   ├── 01-sa-full-lifecycle-workflow.md
│   ├── 02-architecture-design-workflow.md
│   └── 03-rfp-bid-response-workflow.md
├── examples/                     # 案例库
│   └── 01-retail-digital-transformation-case.md
└── scripts/
    └── self_iterate.py           # 七步自迭代引擎（仅标准库）
```

## 快速开始

1. 阅读 `SKILL.md` 获取方法论骨架与路由索引。
2. 根据场景从 `workflows/` 中选择工作流。
3. 用 `templates/` 产出交付物。
4. 用 `tools/02` → `tools/03` → `tools/04` 校验严谨性。
5. 运行 `scripts/self_iterate.py --self-test` 验证系统。

## 自检命令

```bash
python scripts/self_iterate.py --check-links        # 0 断链，0 孤立文件
python scripts/self_iterate.py --check-mesh          # 交叉引用网完整性
python scripts/self_iterate.py --verify-chain        # CHANGELOG SHA-256 哈希链
python scripts/self_iterate.py --golden-qa           # 黄金问答自测
python scripts/self_iterate.py --self-test           # 完整模块自测
python scripts/self_iterate.py --pipeline            # 完整七步流水线
```

## 版本

2.0.0 — 五支柱活体专家系统（2026-11-19）。

## 许可

内部工作台。所引用的方法论框架均为公开文献（TOGAF、ArchiMate、C4 模型、The Open Group、阿里云/华为云/第三方云架构中心）。不含专有客户数据。

## 下一步去哪

- **从这里开始**：`SKILL.md`
- **方法论深度**：`references/01-sa-methodology-skeleton.md`
- **保鲜钩子**：`data/02-freshness-ledger.md`
- **自测**：`scripts/self_iterate.py --self-test`

---

**上一条**：`CHANGELOG.md` · **下一条**：`SKILL.md`
