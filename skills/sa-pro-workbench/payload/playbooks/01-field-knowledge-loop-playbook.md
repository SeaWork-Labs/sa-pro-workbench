---
id: sa-pb-01
title: "现场知识闭环 Playbook"
layer: playbook
version: 2.0.0
updated: 2026-11-19
volatility: hybrid
owner_gates: [G13, G14, HI-3, HI-5]
related:
  - SKILL.md
  - templates/09-field-log-template.md
  - data/03-hard-invariants.md
  - data/04-golden-qa.md
  - scripts/self_iterate.py
  - references/01-sa-methodology-skeleton.md
---

# 现场知识闭环 Playbook

> **操作手册**。五步现场知识闭环：将真实售前/交付实践中的学习沉淀为可复用的方法论。这是第五支柱。闸门 G13（现场可行性）与 G14（知识捕获完备性）控制回流。

---

## 五步闭环

```
现场日志捕获 → 模式提取 → 模板沉淀 → 交叉校验（≥3）→ 回流
```

### 第1步 — 现场日志捕获

- **时机**：每次客户接触中及接触后立即，趁上下文新鲜。
- **方法**：对每个决策点、摩擦点或观察到的模式，填写 `templates/09-field-log-template.md`。
- **闸门 G13（现场可行性）**：日志必须可在实际场景中应用——具体、非涉密（HI-3）、可操作。拒绝含糊、推测性或含客户可识别信息的日志。

### 第2步 — 模式提取

- **时机**：接触结束或每周批量处理。
- **方法**：运行 `scripts/self_iterate.py --extract-patterns`（或手动评审），从现场日志中提炼简洁、可泛化的模式。
- **输出**：候选模式陈述，附适用条件与边界情况。

### 第3步 — 模板沉淀

- **时机**：模式确认且可复用时。
- **方法**：将模式转化为新增或更新的模板（`templates/`）、操作手册（`playbooks/`）或方法论参考（`references/`）。
- **纪律**：只沉淀可泛化的模式，不沉淀一次性的项目特有细节。

### 第4步 — 交叉校验

- **时机**：回流前。
- **方法**：将沉淀的模式应用到 ≥3 个**不同**的客户接触中。在被沉淀模式的现场日志交叉校验表中记录确认结果。
- **闸门 G14（知识捕获完备性）**：模式必须有 ≥3 次确认、记录边界情况、注明反证。确认不足 3 次的模式不得回流。

### 第5步 — 回流

- **时机**：G14 通过后。
- **方法**：
  - 对受影响文件做版本递增。
  - 通过 `scripts/self_iterate.py --append` 追加一条哈希链 CHANGELOG 条目。
  - 更新相关导航块与 frontmatter `related` 字段。
  - 运行 `scripts/self_iterate.py --check-mesh` 确认无断链。

## 闸门定义

### G13 — 现场可行性

现场日志必须可在实际客户场景中产生和应用。

| 检查项 | 通过标准 |
|---|---|
| 具体性 | 模式表述具体，而非含糊建议 |
| 非涉密性 | 不含客户可识别数据（HI-3） |
| 可操作性 | 从业者可直接应用该模式 |
| 可溯源 | 关联到真实的现场观察 |

### G14 — 知识捕获完备性

模式必须足够完备，才能沉淀。

| 检查项 | 通过标准 |
|---|---|
| 交叉校验 | ≥3 个不同客户接触确认该模式 |
| 边界情况 | 记录模式可能不成立的条件 |
| 反证 | 已记录，未隐藏 |
| 沉淀目标 | 明确（模板 / Playbook / 参考） |

## 反模式

| 反模式 | 为何失败 | 纠正方式 |
|---|---|---|
| 仅 1 次接触即沉淀 | 过早泛化 | 要求 ≥3 次（G14） |
| 记录客户可识别数据 | 违反 HI-3 | 脱敏；泄漏则隔离 |
| 沉淀项目特有细节 | 不可泛化 | 仅提取可泛化模式 |
| 跳过交叉校验 | 未验证的模式回流 | 始终执行第4步 |

## 国内版特别提示

- **信创适配模式**：信创全栈适配的现场经验（如国产化替代的分层策略、兼容性验证方法）是高价值沉淀方向，经 G13/G14 后可回流至 `references/03-framework-library.md` 或 `tools/05-decision-trees.md`。
- **招投标经验**：国内招投标中的特殊规则与评分偏好，经核实后可沉淀为 `workflows/03-rfp-bid-response-workflow.md` 的纪律补充（DH-006 实时核实后再回流）。
- **等保密评实践**：等保 2.0 / 密评实施中的常见问题与应对，经 DH-002 核实后沉淀至 `references/05-domestic-benchmarks-hooks.md` 或 `references/04-diagram-standards.md`。

## 集成

- 现场日志模板：`templates/09-field-log-template.md`
- 隔离区：`data/03-hard-invariants.md`
- 自迭代引擎：`scripts/self_iterate.py`
- 黄金问答：`data/04-golden-qa.md`

---

> **下一步去哪**：→ [现场日志模板](templates/09-field-log-template.md) | → [硬不变量](data/03-hard-invariants.md) | → [自迭代引擎](scripts/self_iterate.py)
