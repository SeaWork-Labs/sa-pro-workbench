# CHANGELOG（哈希链 · 防篡改）

> 本 Skill 的所有变更均使用**哈希链**记录以实现防篡改：
> 每条目的 `this_hash = SHA-256(prev_hash + 条目正文)`。任何历史条目被修改
> 都会破坏后续所有哈希，在检查时被自动发现。
> 自迭代引擎（`scripts/self_iterate.py`）在每次运行后追加条目。
> 用 `python scripts/self_iterate.py --verify-chain` 验证。

---

> **哈希链规范（由 `scripts/self_iterate.py` 锚定，可通过 `--verify-chain` 重算）**:
> `this_hash = SHA-256(prev_hash_hex + "\n" + body)`，其中 body = 条目文本从
> `## [version]` 头部到下一个 `---` 分隔符，去掉 prev_hash/this_hash 行
> 并剥离尾部页脚；首条 prev = 64 个 0。
---

## [2.0.0] - 2026-11-19 · 全量去知识库化与五支柱活体专家系统升级

- SKILL.md 从 1602 行知识堆肥瘦身为约 200 行方法论骨架。
- 新增交叉引用网：每个 `.md` 文件均带 8 字段 frontmatter + "下一步去哪"导航块；0 断链，0 孤立文件。
- 新增保鲜引擎：快变内容经 `:::dynamic-hook` 实时检索（11 字段契约，T1-T4 权威级，R1-R4 可检索性）。钩子注册表见 `data/02-freshness-ledger.md` 与 `references/05-domestic-benchmarks-hooks.md`。
- 新增严谨性闸门：G1-G12 静态 + DG1-DG6 动态 + AI 对抗共识总闸。核验器见 `tools/02`、`tools/03`、`tools/04`。
- 新增自迭代引擎：`scripts/self_iterate.py` 七步流水线 + SHA-256 哈希链 CHANGELOG + 黄金问答自测。
- 新增现场知识闭环（支柱五）：现场日志 → 模式提取 → 模板沉淀 → 交叉校验（≥3 次接触）→ 回流。G13/G14 闸门见 `playbooks/01-field-knowledge-loop-playbook.md`。
- 硬不变量 HI-1~HI-6 定义于 `data/03-hard-invariants.md`。
- 完成全量文件集：references（01-05）、data（01-04）、tools（01-05）、templates（01-09）、playbooks（01）、workflows（01-03）、examples（01）。
- 国内版特有：新增信创全栈钩子（DH-003）、招投标法规钩子（DH-006），硬不变量精简为 HI-1~HI-6，决策树新增信创适配策略。
- 全部内容为简体中文。

---

prev_hash: 0000000000000000000000000000000000000000000000000000000000000000
this_hash: d70c87bb5a488f47f09c8180ed0732fb14d1ef6a0f530869195a88374c92d2bc

---


---

## [1.2.0] - 2026-07-07 · 原始国内版

- 原始国内版 SA-Pro Workbench。
- 1602 行 SKILL.md + 方法论参考。
- 五支柱架构前版本。

---

prev_hash: d70c87bb5a488f47f09c8180ed0732fb14d1ef6a0f530869195a88374c92d2bc
this_hash: 314b2cce2f51bcf99614d9e711102ba4e2b4316bc699c0364e58ac168c3fd73f
> Changelog maintained by the self-iteration engine (zero-human-intervention).
> L3 compliance/safety changes pass the AI adversarial-consensus gate automatically.
> Quarantined items marked `QUARANTINED`, rolled-back items marked `ROLLBACK`.

---

> **法律声明**：本 Skill 为个人原创作品，仅供个人学习使用。
> 未经作者书面授权，不得用于商业用途。
>
> **免责声明**：变更日志仅供参考，不构成专业建议。自动更新可能因来源偏差或
> 检索失败产生错误；v2.0 采用 AI 对抗总闸 + 隔离 + 自愈保证质量；仍建议用户
> 定期审阅摘要。
