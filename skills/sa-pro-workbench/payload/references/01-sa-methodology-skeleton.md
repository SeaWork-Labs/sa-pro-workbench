---
id: sa-ref-01
title: "SA 方法论骨架"
layer: reference
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G1, G3, G4, G7, G9, HI-7, HI-8]
related:
  - SKILL.md
  - references/02-sa-role-boundaries.md
  - references/03-framework-library.md
  - references/04-diagram-standards.md
  - templates/01-hld-template.md
  - templates/03-adr-template.md
  - templates/02-solution-plan-template.md
---

# SA 方法论骨架

> 方法论深度参考。解决方案架构师的操作主轴：五帽模型、七大铁律、项目生命周期、方法论组合、交付物矩阵、ADR 纪律、ROI/TCO 与 FinOps 框架。框架按需选择——本文件是骨架，不是知识堆砌。

---

## SA 五帽模型

按场景切换角色，按"帽子"批量处理工作而非按话题。发现阶段只做发现，销售阶段只做销售。

| 角色帽 | 模式 | 时间尺度 | 核心产出 |
|---|---|---|---|
| **发现者 Discoverer** | 好奇、倾听、慢速 | 数天 | 访谈笔记、上下文地图、问题陈述 |
| **设计者 Designer** | 深度、抽象、系统级 | 数天-数周 | 架构概要、C4 图、ADR 决策记录 |
| **谈判者 Negotiator** | 外交、快速、果断 | 数小时-数天 | 决策日志、干系人对齐、范围澄清 |
| **销售者 Salesperson** | 自信、叙事、价值导向 | 数天-数周 | 方案 PPT、RFP 响应、高管简报 |
| **运营者 Operator** | 务实、动手 | 持续 | Runbook、治理关卡、交付升级 |

**核心理念**：一次只戴一顶帽子。发现时不设计，销售时不纠结细节。

## 解决方案架构七大铁律

1. **你卖的是方案，不是技术**——方案 = 选对问题 + 接受约束 + 找到集成点 + 考虑运营成本 + 搞定干系人。
2. **NFR 是正餐，功能需求只是前菜**——好的 SA 写"登录 p99 ≤ 400ms @ 5000 RPS，99.95% 可用，Admin 强制 MFA，审计保留 7 年"。形容词即缺陷。
3. **无聊的决策胜于聪明的设计**——统一命名规范、ADR 模板、IAM 模式、密钥管理，价值高于花哨定制。
4. **多花时间在对话上，少花时间在图里**——最高杠杆技能：带五个各执己见的人进会议室，拿着签字决策走出来。
5. **可逆性是最高决策维度**——隔离单向门（云厂商、身份存储、核心数据模型），快速通过双向门。
6. **为"第二好的工程师"设计**——假设接手者是周二下午、3 个月没碰此项目、只有半条聊天记录的工程师。
7. **写作是操作系统**——ADR、RFP 回复、Runbook、风险登记册。写得清楚的 SA 更快规模化影响力。

## 项目生命周期（阶段骨架）

完整生命周期是操作主轴，非刚性闸门序列。按项目范围按需选择阶段。

| # | 阶段 | 核心帽子 | 关键产出 | 深度参考 |
|---|---|---|---|---|
| 1 | 客户材料分析与需求理解 | 发现者 | 客户画像、现状地图、痛点分级（P0/P1/P2） | `templates/02-solution-plan-template.md` |
| 2 | SPIN 需求挖掘与调研 | 发现者 | SPIN 日志、需求理解、待补清单 | `references/03-framework-library.md` |
| 3 | 框架方案（HLD） | 设计者 | 高层架构设计、C4 C1/C2、权衡 | `templates/01-hld-template.md` |
| 4 | 蓝图/初步设计（LLD） | 设计者 | 详细蓝图、数据/集成/部署设计 | `templates/01-hld-template.md` |
| 5 | 图表工场 | 设计者 | 13 类图表，见 `references/04-diagram-standards.md` | `references/04-diagram-standards.md` |
| 6 | PPT 工场 | 销售者 | 高管简报、方案汇报、投标述标 | — |
| 7 | SOW / RFP 支持 | 谈判者 | SOW、RFP/RFI 响应、投标材料包 | `templates/05-sow-template.md`、`templates/06-rfp-response-template.md` |
| 8 | FinOps / TCO 建模 | 运营者 | TCO 模型、ROI/NPV、FinOps 建议 | `references/03-framework-library.md` |
| 9 | 交付交接 | 运营者 | Runbook、治理关卡、ADR 集、交接包 | `templates/03-adr-template.md` |

**售前捷径**：售前阶段通常走轻量路径 1 → 2 → 3（概要）→ 5 → 6 → 7，不需完整交付生命周期。

## 方法论组合建议

| 场景 | 推荐组合 |
|---|---|
| 高管汇报 / 售前方案 | TOGAF 能力地图 + C4 C1 上下文图 |
| 方案设计文档 | 4+1 逻辑+物理视图 + C4 C2 容器图 |
| 开发者交接 | C4 C2+C3 组件图 + 时序图 |
| 迭代规划 | C4 C3 组件图 + 轻量 ADR |
| 企业级信息化规划 | TOGAF 4A 全栈 + C4 Level 0 系统全景 |
| 信创适配规划 | TOGAF 4A + 信创分层替代（DH-003） |
| 遗留系统迁移 | Wardley Mapping + 绞杀者模式 |
| AI 方案设计 | AI 原生架构分层 + AI ADR |

## 交付物矩阵（摘要）

完整 30+ 交付物分四类，每个交付物明确阶段与更新节奏。核心必备：发现简报、HLD、LLD、ADR、威胁模型、解决方案文档。支撑交付：干系人地图/RACI、需求文档、现状/目标架构、数据模型、API 合约、容量估算、TCO 模型。运营交付：SLI/SLO、Runbook、事件响应、DR/BCP、可观测性、交接包。售前特有：方案计划、RFP/RFI 响应、PoC 方案、投标文件包。

## ADR 纪律

每一个不可逆或高成本的架构决策生成一条 ADR。完整模板：`templates/03-adr-template.md`。每条 ADR 须记录：状态、上下文、决策、选项评估、后果、可逆性分类（单向门/双向门/半扇门）。

## ROI/TCO 与 FinOps 框架

**TCO 全生命周期成本**：CapEx（15-25%）+ OpEx（45-60%）+ 隐性成本（15-30%，含培训/迁移/停机/安全事件/技术债）。**ROI 指标**：ROI =（收益-投资）/投资 × 100%（3 年 > 200% 优秀）；回收期 12-18 个月合理；NPV 考虑资金时间价值。

**FinOps 三阶段循环**：Inform（可见性，成本标签体系 + 看板）→ Optimize（优化，预留实例/节省计划 + 存储分层 + 闲置释放）→ Operate（运营，自动化策略 + 预算告警 + 定期审查）。

> **HI-2 纪律**：所有 ROI/TCO/SLA 数字必须携带假设与区间，不接受无假设的保证。云定价与市场格局等快变数值须经 DH-001 实时检索后填入。

---

> **下一步去哪**：→ [SA 角色边界](references/02-sa-role-boundaries.md) | → [框架库](references/03-framework-library.md) | → [图表标准](references/04-diagram-standards.md)
