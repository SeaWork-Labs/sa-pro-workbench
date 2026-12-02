---
id: sa-ref-05
title: "国内基准与动态钩子"
layer: reference
version: 2.0.0
updated: 2026-11-19
volatility: dynamic
owner_gates: [DG1, DG2, DG3, DG4, DG5, DG6, HI-1, HI-4]
related:
  - SKILL.md
  - references/03-framework-library.md
  - data/01-authority-source-map.md
  - data/02-freshness-ledger.md
  - data/03-hard-invariants.md
  - tools/03-dynamic-gate-checker-dg1-dg6.md
---

# 国内基准与动态钩子

> 方法论骨架。快变的国内内容——云市场格局、信创厂商清单、等保/密评法规、招投标规则、技术版本、市场预测——**一律经 `:::dynamic-hook` 实时检索**，绝不硬编码。本文件是钩子注册表，每个钩子遵循 11 字段契约。

---

## 动态钩子注册表

### DH-001 — 国内云市场格局与厂商份额

```yaml
:::dynamic-hook
id: DH-001
target: "国内云市场格局与厂商份额（阿里云/华为云/第三方云/天翼云/移动云等，份额%、增速、政务云细分）"
authority_tier: T2
retrievability: R1
retrieval: "WebSearch + IDC / 赛迪顾问 / 中国信通院云市场报告检索与原文抓取"
dual_source: true
cache_ttl: "90d"
fallback: "使用最近缓存快照并标注可能过期"
fallback_date: "2026-11-19"
verify: "检查 IDC/赛迪/信通院来源可达性 + 跨源一致性"
output_req: "标注来源URL + 采集时间 + 权威级 + 双源确认"
:::
```

### DH-002 — 国内合规与法规

```yaml
:::dynamic-hook
id: DH-002
target: "国内合规与法规（等保 2.0、密评《商用密码应用安全性评估管理办法》、数据安全法、个人信息保护法、关键信息基础设施安全保护条例）"
authority_tier: T1
retrievability: R2
retrieval: "WebSearch + 官方法规站抓取（全国人大常委会、国家密码管理局、公安部、网信办官网）"
dual_source: true
cache_ttl: "180d"
fallback: "使用最近缓存快照并标注可能过期"
fallback_date: "2026-11-19"
verify: "检查官方法规站可达性 + 废止/修订扫描"
output_req: "标注来源URL + 生效日期 + 权威级 + 合规状态分阶段说明"
:::
```

### DH-003 — 信创全栈厂商清单

```yaml
:::dynamic-hook
id: DH-003
target: "信创全栈厂商清单（芯片→OS→数据库→中间件，覆盖鲲鹏/海光/飞腾/麒麟/统信/达梦/OceanBase/东方通等，含对标替代关系）"
authority_tier: T2
retrievability: R1
retrieval: "WebSearch + 信创产业联盟 / 工信部 / 厂商官网产品目录检索"
dual_source: true
cache_ttl: "180d"
fallback: "使用最近缓存快照并标注可能过期"
fallback_date: "2026-11-19"
verify: "检查厂商官网与信创目录可达性 + 版本/认证一致性"
output_req: "标注来源URL + 版本号 + 采集时间 + 权威级 + 国产化替代层级标注"
:::
```

### DH-004 — 技术栈与框架版本演进

```yaml
:::dynamic-hook
id: DH-004
target: "技术栈与框架版本演进（TOGAF、ArchiMate、C4 工具、国产技术栈版本、云服务版本）"
authority_tier: T2
retrievability: R1
retrieval: "WebSearch + 标准组织 / 厂商官方文档检索"
dual_source: true
cache_ttl: "180d"
fallback: "使用最近缓存快照并标注可能过期"
fallback_date: "2026-11-19"
verify: "检查标准组织/厂商文档可达性 + 版本一致性"
output_req: "标注来源URL + 版本号 + 采集时间 + 权威级"
:::
```

### DH-005 — 国内 IT 服务与云市场预测

```yaml
:::dynamic-hook
id: DH-005
target: "国内 IT 服务与云市场预测（市场规模、CAGR、细分预测、信创市场预测）"
authority_tier: T2
retrievability: R1
retrieval: "WebSearch + IDC / 赛迪顾问 / 信通院 IT 支出预测检索"
dual_source: true
cache_ttl: "180d"
fallback: "使用最近缓存快照并标注可能过期"
fallback_date: "2026-11-19"
verify: "检查 IDC/赛迪/信通院来源可达性 + 跨源一致性"
output_req: "标注来源URL + 采集时间 + 权威级 + 预测期"
:::
```

### DH-006 — 国内招投标法规与评标标准

```yaml
:::dynamic-hook
id: DH-006
target: "国内招投标法规与评标标准（招标投标法、政府采购法、评标办法、资质要求、加分项规则）"
authority_tier: T1
retrievability: R2
retrieval: "WebSearch + 中国政府采购网 / 国家发展改革委 / 财政部官网法规检索"
dual_source: true
cache_ttl: "180d"
fallback: "使用最近缓存快照并标注可能过期"
fallback_date: "2026-11-19"
verify: "检查官方招投标法规站可达性 + 修订扫描"
output_req: "标注来源URL + 生效日期 + 权威级 + 评标标准适用性说明"
:::
```

## 钩子纪律

1. **使用时实时检索**——绝不硬编码数值（DG1）。
2. **标注输出**：来源 URL + 采集时间 + 权威级。
3. **双源交叉**（DG3）：关键数据须 ≥2 个独立来源。
4. **权威门槛**（DG2）：合规要求 T1；基准要求 T2+。
5. **降级可见**（DG6）：来源不可用时标注"数据可能过期"——绝不静默降级。
6. **废止扫描**（DG5）：核实引用的法规/标准未被废止或替代。
7. **时效窗口**（DG4）：缓存值超过 `cache_ttl` 须重新检索或标注过期。

## 未钩取的内容（静态方法论）

以下保持静态参考，因属慢变方法论而非快变数据：
- C4 模型层级、4+1 视图、TOGAF 4A 分层（架构概念——`references/03-framework-library.md`）
- 图表标准与布局原则（`references/04-diagram-standards.md`）
- ADR 格式、需求挖掘框架（SPIN、5 Whys）
- 治理模型与角色边界（`references/01-sa-methodology-skeleton.md`）

**边界**：事实变化快于年度的，用钩子；稳定方法论概念，保持静态。

---

> **下一步去哪**：→ [权威来源映射](data/01-authority-source-map.md) | → [保鲜账本](data/02-freshness-ledger.md) | → [动态闸门核验器](tools/03-dynamic-gate-checker-dg1-dg6.md)
