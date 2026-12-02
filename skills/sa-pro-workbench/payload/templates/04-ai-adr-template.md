---
id: sa-tpl-04
title: "AI 选型架构决策记录模板（AI-ADR）"
layer: template
version: 2.0.0
updated: 2026-11-19
volatility: static
owner_gates: [G3, G4, G6, G10, G11, HI-1, HI-2, HI-5]
related:
  - SKILL.md
  - references/01-sa-methodology-skeleton.md
  - templates/03-adr-template.md
  - tools/05-decision-trees.md
  - workflows/02-architecture-design-workflow.md
---

# AI 选型架构决策记录（AI-ADR）

> **ADR 编号**：`AI-ADR-{NNN}`
> **日期**：YYYY-MM-DD · **状态**：[提议 / 已接受 / 已废弃 / 已取代]
> **关联**：`templates/03-adr-template.md`（通用架构决策记录）
> **交付模板**。AI 能力选型决策留痕。发布前过 G3-G4 + G10-G11 + 对抗总闸。

---

## 标题

[一句话描述 AI 相关决策，如"采用 Multi-Agent Orchestrator-Worker 模式支撑智能客服" / "RAG 引擎选用 PGVector + 混合检索" / "接入层统一经 AI 网关收敛模型调用"]

## 上下文

[描述需要做出该 AI 决策的业务与技术背景和约束]

- **业务背景**：[为什么需要 AI 能力？要解决什么客户痛点或售前价值？]
- **技术约束**：[延迟/合规/私有化/算力/数据驻留等限制]
- **成本约束**：[token/推理预算、是否有自建算力]
- **干系人**：[客户架构师 / 安全合规 / 业务方 / 最终用户]

## 决策

**我们决定**：[决策内容]

**关键选型**（按需勾选/填写）：

- **是否引入 Agent / 多智能体编排**：[是 / 否；模式 Orchestrator-Worker / Supervisor]
- **模型分层路由策略**：[小/中/大/推理模型的触发条件与兜底]
- **检索策略（RAG 2.0）**：[混合检索 / GraphRAG / 重排序 / 上下文压缩]
- **向量库选型**：[Milvus / PGVector / Qdrant / Chroma / 其他]
- **工具接入方式**：[MCP Server/Client / Function Calling / 自建插件]
- **护栏与评测**：[Prompt 注入防护 / 越狱防护 / 红队 / RAGAS 评测门槛]
- **成本红线**：[每问答 / 每任务成本上限、预算告警阈值]

## 后果

**正面**：
- [如：效果提升、单位成本下降、合规可达]

**负面 / 风险**：
- [如：编排复杂度上升、需要评测回归体系、推理时延波动]

**权衡与替代方案**：
- 替代方案 A：[简述]
- 替代方案 B：[简述]
- 为何选当前方案：[理由]

## 评测与复盘

- **上线前红队结论**：[通过 / 遗留项]
- **客观指标门槛**：[faithfulness ≥ X；answer relevancy ≥ Y]
- **成本实测**：[每任务 token / 成本]
- **复盘时点**：[上线后 N 周复核]

## 输出块要求

1. **结论先行**：一句话 AI 选型决策。
2. **证据**：选型理由+评测指标，标注合规与成本约束（G10-G11）。
3. **权衡**：显式替代方案与正负面后果。
4. **免责**：模型能力与成本随版本变化，需定期复核（DH-004）。

---

> **下一步去哪**：→ [通用 ADR 模板](templates/03-adr-template.md) | → [决策树](tools/05-decision-trees.md) | → [架构设计工作流](workflows/02-architecture-design-workflow.md)
