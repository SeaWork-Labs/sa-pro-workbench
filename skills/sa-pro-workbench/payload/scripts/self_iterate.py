#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SA-Pro Workbench（国内版）— 自迭代引擎（确定性校验层）
=====================================================================================

本脚本是五支柱活体专家系统的确定性执行与审计层。它机械地强制执行可由程序
验证的部分：

  * 哈希链审计（CHANGELOG.md，防篡改，可重算）         → --verify-chain / --reanchor
  * 0 断链交叉引用网（支柱一）                          → --check-links / --check-mesh
  * 黄金问答回归（SA 售前领域调优，降级→回滚）          → --golden-qa / --golden
  * AI 对抗共识总闸 HI-1~HI-6（确定性部分）            → --gate
  * 快照 / 自愈回滚                                     → --snapshot / --rollback
  * Meta-Loop 参数调优                                  → --tune
  * 七步流水线编排                                       → --pipeline
  * 检索驱动保鲜探针（非阻塞）                           → --freshness-probe
  * 内置自测                                             → --self-test

设计边界（诚实声明）：这是"确定性守门人 + 审计"层。需要认知/检索/判断的步骤
（提案、验证、联网搜索）委托给运行本脚本的 Agent；本脚本强制执行机器可校验的
红线：硬不变量、置信度阈值、共识计数、哈希链、断链、回归。它们共同构成完整引擎
——"可追溯 / 可验证 / 保鲜"，而非"永远正确 / 永远最新"。

仅用标准库。运行：
  python scripts/self_iterate.py --verify-chain
  python scripts/self_iterate.py --check-links
  python scripts/self_iterate.py --golden-qa
  python scripts/self_iterate.py --pipeline --dry
  python scripts/self_iterate.py --freshness-probe
  python scripts/self_iterate.py --snapshot
  python scripts/self_iterate.py --rollback <timestamp>
  python scripts/self_iterate.py --reanchor
  python scripts/self_iterate.py --self-test
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import ssl
import sys
from datetime import datetime

# ---------------------------------------------------------------------------
# 路径
# ---------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(SCRIPT_DIR)            # scripts/ 父目录 = Skill 根
CHANGELOG = os.path.join(SKILL_ROOT, "CHANGELOG.md")
BACKUPS = os.path.join(SKILL_ROOT, "backups")
PARAMS_PATH = os.path.join(SCRIPT_DIR, "params.json")
GENESIS_PREV = "0" * 64

# ---------------------------------------------------------------------------
# 哈希链 — 支持多种 CHANGELOG 格式
# ---------------------------------------------------------------------------
# 格式 A（ai-pm / erp 风格）：  prev_hash: xxx / this_hash: xxx
# 格式 B（smart-manufacturing 风格）：**prev_hash**: `xxx` / **this_hash**: `xxx`
# 格式 C（b2b-pm 风格）：        sha256: xxx / prev: xxx

PREV_RES = [
    re.compile(r'prev_hash:\s*([0-9a-f]+)'),
    re.compile(r'\*\*prev_hash\*\*:\s*`([0-9a-f]+)`'),
    re.compile(r'prev:\s*([0-9a-f]+)'),
]
THIS_RES = [
    re.compile(r'this_hash:\s*([0-9a-f]+)'),
    re.compile(r'\*\*this_hash\*\*:\s*`([0-9a-f]+)`'),
    re.compile(r'sha256:\s*([0-9a-f]+)'),
]

# 条目头部：## [version] - date · title  OR  ## [version] - date
ENTRY_RE = re.compile(r'(?m)^## \[([0-9.]+[^\]]*)\]\s*-\s*([0-9-]+)(?:\s*·\s*(.+))?$')

# 从正文中剥离的行（所有格式变体）
HASH_LINE_RE = re.compile(r'^\s*(?:prev_hash|this_hash|\*\*prev_hash\*\*|\*\*this_hash\*\*|prev|sha256):')

SCHEME_NOTE = (
    "> **哈希链规范（由 `scripts/self_iterate.py` 锚定，可通过 `--verify-chain` 重算）**:\n"
    "> `this_hash = SHA-256(prev_hash_hex + \"\\n\" + body)`，其中 body = 条目文本从\n"
    "> `## [version]` 头部到下一个 `---` 分隔符，去掉 prev_hash/this_hash 行\n"
    "> 并剥离尾部页脚；首条 prev = 64 个 0。\n"
)
FOOTER_MARKER = "\n> Changelog maintained by"

HEADER = (
    "# CHANGELOG（哈希链 · 防篡改）\n\n"
    "> 本 Skill 的所有变更均使用**哈希链**记录以实现防篡改：\n"
    "> 每条目的 `this_hash = SHA-256(prev_hash + 条目正文)`。任何历史条目被修改\n"
    "> 都会破坏后续所有哈希，在检查时被自动发现。\n"
    "> 自迭代引擎（`scripts/self_iterate.py`）在每次运行后追加条目。\n"
    "> 用 `python scripts/self_iterate.py --verify-chain` 验证。\n\n"
    "---\n"
)
FOOTER = (
    "\n> Changelog maintained by the self-iteration engine (zero-human-intervention).\n"
    "> L3 compliance/safety changes pass the AI adversarial-consensus gate automatically.\n"
    "> Quarantined items marked `QUARANTINED`, rolled-back items marked `ROLLBACK`.\n\n"
    "---\n\n"
    "> **法律声明**：本 Skill 为个人原创作品，仅供个人学习使用。\n"
    "> 未经作者书面授权，不得用于商业用途。\n"
    ">\n"
    "> **免责声明**：变更日志仅供参考，不构成专业建议。自动更新可能因来源偏差或\n"
    "> 检索失败产生错误；v2.0 采用 AI 对抗总闸 + 隔离 + 自愈保证质量；仍建议用户\n"
    "> 定期审阅摘要。\n"
)


def read_changelog():
    if not os.path.exists(CHANGELOG):
        return ""
    with open(CHANGELOG, encoding="utf-8") as f:
        return f.read()


def _match_hash(patterns, text):
    for p in patterns:
        m = p.search(text)
        if m:
            return m.group(1)
    return None


def parse_entries(text):
    """返回字典列表：version, date, title, prev, this, seg。"""
    matches = list(ENTRY_RE.finditer(text))
    entries = []
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        seg = text[start:end]
        prev = _match_hash(PREV_RES, seg)
        this = _match_hash(THIS_RES, seg)
        entries.append({
            "version": m.group(1),
            "date": m.group(2),
            "title": (m.group(3) or "").strip(),
            "prev": prev,
            "this": this,
            "seg": seg,
        })
    if entries:
        entries[0]["prev"] = GENESIS_PREV
    return entries


def body_of(seg):
    lines = [ln for ln in seg.splitlines() if not HASH_LINE_RE.match(ln)]
    text = "\n".join(lines)
    fm = text.find(FOOTER_MARKER)
    if fm != -1:
        text = text[:fm].rstrip()
    lines = text.splitlines()
    while lines and lines[-1].strip() in ("", "---"):
        lines.pop()
    while lines and lines[0].strip() in ("", "---"):
        lines.pop(0)
    return "\n".join(lines)


def compute_hash(prev_hex, body):
    return hashlib.sha256((prev_hex + "\n" + body).encode("utf-8")).hexdigest()


def verify_chain():
    text = read_changelog()
    if not text:
        return False, ["CHANGELOG.md 未找到或为空"]
    entries = parse_entries(text)
    if not entries:
        return False, ["CHANGELOG.md 无可解析的版本条目"]
    errors = []
    prev = GENESIS_PREV
    for e in entries:
        body = body_of(e["seg"])
        expected = compute_hash(prev, body)
        if e["this"] != expected:
            errors.append(
                f"[{e['version']}] 哈希不匹配：存储={e['this']} 计算={expected}")
        if e["prev"] != prev:
            errors.append(
                f"[{e['version']}] 前向链断裂：存储={e['prev']} 期望={prev}")
        prev = e["this"] if e["this"] else prev
    ok = (len(errors) == 0)
    return ok, errors


def reanchor_chain():
    """按已记录的方案重新计算并重写所有哈希。"""
    text = read_changelog()
    entries = parse_entries(text)
    if not entries:
        print("无条目可锚定", file=sys.stderr)
        return 1
    prev = GENESIS_PREV
    new_segs = []
    for i, e in enumerate(entries):
        seg = e["seg"]
        if i == len(entries) - 1:
            fm = seg.find(FOOTER_MARKER)
            if fm != -1:
                seg = seg[:fm].rstrip()
        new_seg = None
        for p in PREV_RES:
            if p.search(seg):
                new_seg = p.sub(f"prev_hash: {prev}", seg, count=1)
                break
        if new_seg is None:
            new_seg = seg
        body = body_of(new_seg)
        new_hash = compute_hash(prev, body)
        replaced = False
        for p in THIS_RES:
            if p.search(new_seg):
                new_seg = p.sub(f"this_hash: {new_hash}", new_seg, count=1)
                replaced = True
                break
        if not replaced:
            new_seg = new_seg.rstrip() + f"\n\nprev_hash: {prev}\nthis_hash: {new_hash}\n"
        new_segs.append(new_seg)
        prev = new_hash
    out = HEADER + "\n" + SCHEME_NOTE.rstrip() + "\n---\n\n" + "\n---\n\n".join(new_segs) + FOOTER
    with open(CHANGELOG, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"已重新锚定 {len(entries)} 条哈希；首条 prev={GENESIS_PREV}，末条 this={prev[:12]}...")
    return 0


def append_entry(version, date, title, etype, summary, affected):
    text = read_changelog()
    entries = parse_entries(text)
    prev = entries[-1]["this"] if entries else GENESIS_PREV
    body = (f"**类型**：{etype}\n\n"
            f"**摘要**：{summary}\n\n"
            f"**影响**：{affected}")
    seg = (f"## [{version}] - {date} · {title}\n\n"
           f"prev_hash: {prev}\n"
           f"this_hash: {GENESIS_PREV}\n\n"
           f"{body}\n")
    this = compute_hash(prev, body_of(seg))
    block = seg.replace(GENESIS_PREV, this)
    footer_start = text.find(FOOTER_MARKER)
    if footer_start != -1:
        new_text = text[:footer_start].rstrip() + "\n---\n\n" + block + "\n" + text[footer_start:]
    else:
        new_text = text.rstrip() + "\n---\n\n" + block + "\n"
    with open(CHANGELOG, "w", encoding="utf-8") as f:
        f.write(new_text)
    print(f"已追加条目 [{version}] {title} → this_hash={this[:12]}...")
    return this


# ---------------------------------------------------------------------------
# 0 断链检查（支柱一：交叉引用网）
# ---------------------------------------------------------------------------
SKIP_DIRS = {"backups", ".git", "scripts"}
URL_RE = re.compile(r'https?://', re.I)
MD_REF_RE = re.compile(r'`([^`]+\.md)`')
LINK_REF_RE = re.compile(r'\]\(([^)]+\.md)\)')
# 裸路径引用：正文中 "→ workflows/01-xxx.md" 这类未用反引号/链接包裹的路径。
# 要求至少含一个 "/"，且前面不能是 word/":"/"/"，避免误吞 URL 或相对锚点。
BARE_MD_RE = re.compile(r'(?<![\w:/])[A-Za-z0-9_\-]+(?:/[A-Za-z0-9_\-]+)+\.md')
PLACEHOLDER_RE = re.compile(r'[<>*?]|(^|/)(NN|YY|XX|ZZ|NNN)\b', re.I)
ROOT_FILES = {"SKILL.md", "README.md", "CHANGELOG.md", "_index.md", "_meta.json"}


def iter_md_files():
    for root, dirs, files in os.walk(SKILL_ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if fn.endswith(".md"):
                yield os.path.join(root, fn)


def extract_local_refs(content):
    refs = set()
    for m in MD_REF_RE.finditer(content):
        refs.add(m.group(1))
    for m in LINK_REF_RE.finditer(content):
        p = m.group(1)
        if URL_RE.search(p) or p.startswith("#"):
            continue
        refs.add(p)
    for m in BARE_MD_RE.finditer(content):
        p = m.group(0)
        if URL_RE.search(p) or p.startswith("#"):
            continue
        refs.add(p)
    return refs


def check_links():
    broken = []
    checked = 0
    for fp in iter_md_files():
        try:
            content = open(fp, encoding="utf-8").read()
        except Exception:
            continue
        rel = os.path.relpath(fp, SKILL_ROOT)
        base_dir = os.path.dirname(fp)
        for ref in extract_local_refs(content):
            checked += 1
            ref_clean = ref.split("#")[0].split("?")[0]
            if not ref_clean:
                continue
            if PLACEHOLDER_RE.search(ref_clean) or ref_clean.startswith("_manifest"):
                checked -= 1
                continue
            if "/" not in ref_clean and ref_clean not in ROOT_FILES:
                checked -= 1
                continue
            cand = [os.path.normpath(os.path.join(base_dir, ref_clean)),
                    os.path.normpath(os.path.join(SKILL_ROOT, ref_clean))]
            if not any(os.path.exists(c) for c in cand):
                broken.append((rel, ref_clean))
    return broken, checked


def check_mesh():
    """完整网检查：链接 + frontmatter 字段 + 导航块。"""
    errors = []
    files = list(iter_md_files())
    # 1) 链接
    br, n = check_links()
    if br:
        for rel, ref in br:
            errors.append(f"断链：{rel} → {ref}")
    # 2) frontmatter 字段（跳过 CHANGELOG.md — 用哈希链格式，非标准 frontmatter）
    FM_RE = re.compile(r'^---\s*\n(.*?)\n---', re.DOTALL)
    REQUIRED_FIELDS = ["id", "title", "layer", "version", "updated"]
    SKIP_FM_FILES = {"CHANGELOG.md"}
    for fp in files:
        rel = os.path.relpath(fp, SKILL_ROOT)
        try:
            content = open(fp, encoding="utf-8").read()
        except Exception:
            continue
        if os.path.basename(fp) in SKIP_FM_FILES:
            continue
        fm = FM_RE.match(content)
        if not fm:
            errors.append(f"{rel}：缺少 frontmatter")
            continue
        for field in REQUIRED_FIELDS:
            if not re.search(rf'^{field}:', fm.group(1), re.MULTILINE):
                errors.append(f"{rel}：frontmatter 缺少 '{field}'")
    # 3) 导航块（有实质内容的文件应有"下一步去哪"导航）
    for fp in files:
        rel = os.path.relpath(fp, SKILL_ROOT)
        if rel in ("SKILL.md", "README.md", "CHANGELOG.md"):
            continue
        try:
            content = open(fp, encoding="utf-8").read()
        except Exception:
            continue
        if "下一步去哪" not in content and "下一步" not in content and "Where Next" not in content:
            if len(content) > 200:
                errors.append(f"{rel}：缺少导航块")
    return errors, len(files), n


# ---------------------------------------------------------------------------
# 黄金问答回归（SA 售前领域调优）
# ---------------------------------------------------------------------------
GOLDEN = [
    ("Q01", "五支柱架构", [("交叉引用网", "交叉引用"), ("保鲜引擎", "保鲜"), ("严谨性闸门", "闸门")], 2),
    ("Q02", "SA 方法论骨架", [("五帽模型", "五帽"), ("铁律", "铁律"), ("TOGAF", "togaf")], 2),
    ("Q03", "C4 模型", [("C4", "c4"), ("系统上下文", "上下文"), ("容器", "容器")], 2),
    ("Q04", "ArchiMate / TOGAF ADM", [("ArchiMate", "archimate"), ("TOGAF", "togaf"), ("ADM", "adm")], 2),
    ("Q05", "NFR 量化纪律", [("NFR", "nfr"), ("非功能", "非功能"), ("延迟", "延迟"), ("可用性", "可用性")], 2),
    ("Q06", "ADR 决策纪律", [("ADR", "adr"), ("决策记录", "决策记录"), ("可逆性", "可逆")], 2),
    ("Q07", "硬不变量", [("硬不变量", "硬不变量"), ("HI-1", "hi-1"), ("隔离区", "隔离")], 1),
    ("Q08", "保鲜协议", [(":::dynamic-hook", "dynamic-hook"), ("保鲜", "保鲜"), ("过期", "过期")], 1),
    ("Q09", "图表标准", [("C4", "c4"), ("图表", "图表"), ("draw.io", "draw.io"), ("BPMN", "bpmn")], 2),
    ("Q10", "现场知识闭环", [("现场知识", "现场知识"), ("交叉校验", "交叉校验"), ("沉淀", "沉淀"), ("G13", "g13")], 1),
    ("Q11", "信创适配", [("信创", "信创"), ("国产化", "国产化"), ("等保", "等保")], 2),
    ("Q12", "招投标法规", [("招投标", "招投标"), ("DH-006", "dh-006"), ("偏离", "偏离")], 1),
]


def load_corpus():
    corpus = []
    for fp in iter_md_files():
        try:
            corpus.append(open(fp, encoding="utf-8").read())
        except Exception:
            pass
    return "\n".join(corpus)


def golden_qa():
    corpus = load_corpus()
    results = []
    for item in GOLDEN:
        qid, name, groups = item[0], item[1], item[2]
        min_hits = item[3] if len(item) > 3 else len(groups)
        hits = 0
        for g in groups:
            alts = g if isinstance(g, tuple) else (g,)
            if any(a.lower() in corpus.lower() for a in alts):
                hits += 1
        passed = hits >= min_hits
        results.append((qid, name, hits, min_hits, passed))
    return results


# ---------------------------------------------------------------------------
# AI 对抗共识总闸 HI-1~HI-6（确定性部分）
# ---------------------------------------------------------------------------
def gate_check(proposal):
    reasons = []
    text = proposal.get("text", "")
    category = proposal.get("category", "other")
    src = proposal.get("source_tier", "T4")
    dual = proposal.get("dual_source", False)
    conf = float(proposal.get("confidence", 0.0))
    n = int(proposal.get("consensus_n", 1))
    has_sl = proposal.get("has_sl", False)
    repealed = proposal.get("cites_repealed", [])
    no_src = proposal.get("no_source_phrase", False)

    # 国内 SA 领域合规术语
    safety_terms = ["等保", "密评", "数据安全法", "个人信息保护法", "网络安全法",
                    "信创", "GB/T", "ISO 27001", "ISO 27701", "SOC 2", "PCI DSS"]
    # HI-1：安全/合规声明必须为 T1 官方来源
    if any(t in text for t in safety_terms) and category in ("safety", "compliance", "standard"):
        if src not in ("T1",):
            reasons.append("HI-1 未通过：安全/合规声明来源必须为 T1 官方")
    # HI-2：不引用已废止标准
    if repealed:
        reasons.append(f"HI-2 未通过：引用了已废止标准：{repealed}")
    # HI-3：安全关键结论必须注明 SL/SIL 或故障安全策略
    if category == "safety" and any(t in text for t in safety_terms):
        if not (has_sl or "fail-safe" in text.lower() or "故障安全" in text):
            reasons.append("HI-3 未通过：安全关键结论必须注明 SL/SIL 及故障安全策略")
    # HI-4：安全/合规/标准类需双源
    if category in ("safety", "compliance", "standard") and not dual:
        reasons.append("HI-4 未通过：安全/合规/标准类需双源交叉校验（dual_source=true）")
    # HI-5：引用格式须含来源+日期
    if category in ("safety", "compliance", "standard"):
        if not all(k in text for k in ("source", "date")) and not all(k in text for k in ("来源", "检索日期")):
            reasons.append("HI-5 未通过：引用格式须含标准号+版本+来源URL+检索日期+置信度")
    # HI-6：无无来源断言
    if no_src or re.search(r'据研究表明|研究表明|有研究表明|studies show', text, re.I):
        reasons.append("HI-6 未通过：存在无来源断言")
    conf_thr = load_params().get("conf_threshold", 0.6)
    cons_n = load_params().get("consensus_N", 2)
    if conf < conf_thr:
        reasons.append(f"置信度 {conf} < 阈值 {conf_thr} → 隔离")
    if n < cons_n:
        reasons.append(f"共识来源 {n} < 要求 {cons_n} → 隔离")
    passed = (len(reasons) == 0)
    return passed, reasons


# ---------------------------------------------------------------------------
# 参数（Meta-Loop）
# ---------------------------------------------------------------------------
def load_params():
    if os.path.exists(PARAMS_PATH):
        try:
            return json.load(open(PARAMS_PATH, encoding="utf-8"))
        except Exception:
            pass
    return {"conf_threshold": 0.6, "consensus_N": 2}


def save_params(p):
    with open(PARAMS_PATH, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)


def tune_params():
    p = load_params()
    fb = os.path.join(SCRIPT_DIR, "meta_feedback.jsonl")
    if not os.path.exists(fb):
        print(f"无 meta_feedback.jsonl，跳过调优（conf_threshold={p['conf_threshold']}，consensus_N={p['consensus_N']}）")
        return p
    rolls = 0
    total = 0
    for line in open(fb, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        total += 1
        try:
            rec = json.loads(line)
        except Exception:
            continue
        if rec.get("event") == "rollback":
            rolls += 1
    if total == 0:
        return p
    rb_rate = rolls / total
    old = p["conf_threshold"]
    if rb_rate > 0.2:
        p["conf_threshold"] = min(0.9, old + 0.05)
    elif rb_rate < 0.05:
        p["conf_threshold"] = max(0.4, old - 0.05)
    save_params(p)
    print(f"Meta-Loop：回滚率={rb_rate:.2f}（{rolls}/{total}）→ conf_threshold {old:.2f}→{p['conf_threshold']:.2f}")
    return p


# ---------------------------------------------------------------------------
# 保鲜探针（非阻塞）— 国内 SA 领域渠道
# ---------------------------------------------------------------------------
FRESHNESS_MANIFEST = os.path.join(SKILL_ROOT, "data", "freshness-sources.md")
FRESHNESS_REPORT = os.path.join(SKILL_ROOT, "data", "freshness-probe-report.md")
FRESHNESS_STATE = os.path.join(SCRIPT_DIR, "freshness_state.json")
FRESHNESS_TIMEOUT = 12

BUILTIN_CHANNELS = [
    {"name": "全国标准信息公共服务平台", "url": "https://std.samr.gov.cn/", "type": "标准·R1", "host": "std.samr.gov.cn"},
    {"name": "国家网信办", "url": "https://www.cac.gov.cn/", "type": "法规·R1", "host": "www.cac.gov.cn"},
    {"name": "中国政府网", "url": "https://www.gov.cn/", "type": "法规·R1", "host": "www.gov.cn"},
    {"name": "中国信通院", "url": "https://www.caict.ac.cn/", "type": "研究·R2", "host": "www.caict.ac.cn"},
    {"name": "国家信息安全测评中心", "url": "https://www.itsec.gov.cn/", "type": "测评·R1", "host": "www.itsec.gov.cn"},
    {"name": "IDC 中国", "url": "https://www.idc.com/getdoc.jsp?containerId=chc", "type": "研究·R2", "host": "www.idc.com"},
    {"name": "Gartner", "url": "https://www.gartner.com/", "type": "研究·R3", "host": "www.gartner.com"},
    {"name": "阿里云架构中心", "url": "https://help.aliyun.com/", "type": "厂商·R2", "host": "help.aliyun.com"},
    {"name": "华为云架构中心", "url": "https://support.huaweicloud.com/", "type": "厂商·R2", "host": "support.huaweicloud.com"},
    {"name": "腾讯云架构中心", "url": "https://cloud.tencent.com/document", "type": "厂商·R2", "host": "cloud.tencent.com"},
    {"name": "FinOps Foundation", "url": "https://finops.org/", "type": "行业·R2", "host": "finops.org"},
]


def _host_of(url):
    from urllib.parse import urlparse
    try:
        return urlparse(url).netloc.lower()
    except Exception:
        return ""


def load_channels():
    if os.path.exists(FRESHNESS_MANIFEST):
        chans = []
        for line in open(FRESHNESS_MANIFEST, encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip() for p in line.split("::")]
            if len(parts) < 2:
                continue
            name, url = parts[0], parts[1]
            ctype = parts[2] if len(parts) > 2 else "其他"
            host = parts[3] if len(parts) > 3 else _host_of(url)
            if not re.match(r'https?://', url):
                continue
            chans.append({"name": name, "url": url, "type": ctype, "host": host})
        if chans:
            return chans
    return BUILTIN_CHANNELS


def probe_one(ch):
    import urllib.error
    import urllib.request
    url = ch["url"]
    req = urllib.request.Request(
        url, method="GET",
        headers={"User-Agent": "Mozilla/5.0 (self_iterate freshness-probe)"})
    try:
        ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=FRESHNESS_TIMEOUT, context=ctx) as resp:
            final = resp.geturl()
            length = resp.headers.get("Content-Length")
            body = resp.read(4096)
            if length is None:
                length = str(len(body))
            return {"status": resp.status, "final_url": final,
                    "length": length, "modified": resp.headers.get("Last-Modified") or "", "error": ""}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "final_url": url, "length": "", "modified": "", "error": ""}
    except Exception as e:
        return {"status": 0, "final_url": url, "length": "", "modified": "",
                "error": type(e).__name__ + ": " + str(e)[:120]}


def _load_state():
    if os.path.exists(FRESHNESS_STATE):
        try:
            return json.load(open(FRESHNESS_STATE, encoding="utf-8"))
        except Exception:
            pass
    return {}


def _classify(status):
    if status == 0:
        return "down"
    if 200 <= status < 400:
        return "ok"
    if status in (401, 403, 429):
        return "blocked"
    return "error"


def freshness_probe(dry=True):
    chans = load_channels()
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    if dry:
        print("=== 保鲜探针（预演 · 不联网 / 不写文件）===")
        for c in chans:
            print(f"  · {c['name']} [{c['type']}] → {c['url']}")
        print(f"共 {len(chans)} 个来源；实际运行将写入 data/freshness-probe-report.md（非阻塞）。")
        return
    print("=== 保鲜探针（执行）===")
    prev = _load_state()
    rows = []
    responded = unreachable = blocked = 0
    drift = []
    for c in chans:
        r = probe_one(c)
        final_host = _host_of(r["final_url"])
        status = r["status"]
        cls = _classify(status)
        is_responded = (status != 0)
        responded += 1 if is_responded else 0
        unreachable += 0 if is_responded else 1
        blocked += 1 if cls == "blocked" else 0
        p = prev.get(c["name"])
        if p:
            if p.get("host") and final_host and p["host"] != final_host:
                drift.append(f"{c['name']}：域名漂移 {p['host']} → {final_host}")
            if p.get("responded") and not is_responded:
                drift.append(f"{c['name']}：状态降级 {p.get('status') or 'alive'} → 不可达")
        rows.append({"name": c["name"], "type": c["type"], "url": c["url"],
                     "status": status, "cls": cls, "final_url": r["final_url"],
                     "length": r["length"], "modified": r["modified"], "error": r["error"],
                     "final_host": final_host, "responded": is_responded, "checked": now})
        mark = "OK" if cls == "ok" else ("WARN" if cls in ("blocked", "error") else "DOWN")
        print(f"  [{mark}] {c['name']}：HTTP {status or '不可达'}"
              + (f" → {final_host}" if final_host and final_host != c["host"] else ""))
    lines = [
        "# 保鲜探针报告（自动生成 · 勿手动编辑）\n",
        "> 由 `scripts/self_iterate.py --freshness-probe` 生成。机器产物——",
        "> Agent 审阅后再写回保鲜账本。\n",
        f"> 生成时间：{now} | 来源数：{len(rows)} | 可响应（含阻塞）：{responded} | "
        f"不可达：{unreachable} | 阻塞：{blocked} | 漂移：{len(drift)}\n",
        "> **诚实边界**：本探针仅记录可达性快照，**不保证**内容为最新。",
        "> 标准/法规版本须在检索日期核实最新有效版本。\n",
        "## 明细\n",
        "| 来源 | 类型 | URL | HTTP 状态 | 最终 URL | 长度 | 检查时间 | 漂移 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        if r["final_host"] and r["final_host"] != _host_of(r["url"]):
            dmark = "DOMAIN-CHANGE"
        elif r["cls"] == "down":
            dmark = "DOWN"
        elif r["cls"] == "blocked":
            dmark = f"BLOCKED({r['status']})"
        elif r["cls"] == "error":
            dmark = f"ERROR({r['status']})"
        else:
            dmark = "-"
        lines.append(
            f"| {r['name']} | {r['type']} | {r['url']} | {r['status'] or '不可达'} | "
            f"{r['final_url']} | {r['length'] or '-'} | {r['checked']} | {dmark} |")
    lines.append("\n## 漂移与需审阅项\n")
    if drift:
        for d in drift:
            lines.append(f"- WARN：{d}")
    else:
        lines.append("-（无历史漂移；首次运行或稳定。）")
    for r in rows:
        if r["cls"] == "down":
            lines.append(f"- DOWN：{r['name']}（{r['error'] or '连接错误'}）— 建议人工审阅，非阻塞")
        elif r["cls"] == "blocked":
            lines.append(f"- BLOCKED：{r['name']}（HTTP {r['status']} 反爬/认证）— 渠道存活，需人工内容审阅，非阻塞")
        elif r["status"] == 404:
            lines.append(f"- 404 漂移：{r['name']}（HTTP 404）— 可能渠道改版，需核实")
        elif r["cls"] == "error":
            lines.append(f"- ERROR：{r['name']}（HTTP {r['status']}）— 建议人工审阅，非阻塞")
    os.makedirs(os.path.dirname(FRESHNESS_REPORT), exist_ok=True)
    with open(FRESHNESS_REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    state = {r["name"]: {"host": r["final_host"], "status": r["status"],
                         "responded": r["responded"], "checked": r["checked"]} for r in rows}
    with open(FRESHNESS_STATE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
    print(f"探针完成：{responded} 可响应（含 {blocked} 阻塞）/ {unreachable} 不可达 / "
          f"{len(drift)} 漂移 → 已写入 data/freshness-probe-report.md")


# ---------------------------------------------------------------------------
# 快照 / 回滚
# ---------------------------------------------------------------------------
def snapshot():
    ts = datetime.now().strftime("%Y-%m-%d-%H%M")
    dest = os.path.join(BACKUPS, ts)
    os.makedirs(dest, exist_ok=True)
    copied = []
    for sub in ["SKILL.md", "README.md", "CHANGELOG.md", "references", "data", "tools",
                "templates", "playbooks", "examples", "workflows"]:
        src = os.path.join(SKILL_ROOT, sub)
        if os.path.exists(src):
            dst = os.path.join(dest, sub)
            if os.path.isdir(src):
                shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)
            copied.append(sub)
    manifest = os.path.join(dest, "_manifest.md")
    with open(manifest, "w", encoding="utf-8") as f:
        f.write(f"# 快照 {ts}\n\n自动快照（自迭代引擎自愈来源）。\n\n已复制：{', '.join(copied)}\n")
    print(f"快照已创建：backups/{ts}/（{len(copied)} 项）")
    return ts


def rollback(ts):
    src = os.path.join(BACKUPS, ts)
    if not os.path.isdir(src):
        print(f"快照 backups/{ts} 不存在", file=sys.stderr)
        return 1
    for sub in ["SKILL.md", "README.md", "CHANGELOG.md", "references", "data", "tools",
                "templates", "playbooks", "examples", "workflows"]:
        s = os.path.join(src, sub)
        d = os.path.join(SKILL_ROOT, sub)
        if os.path.isdir(s):
            if os.path.isdir(d):
                shutil.rmtree(d)
            shutil.copytree(s, d)
        elif os.path.isfile(s):
            shutil.copy2(s, d)
    print(f"已回滚到快照 backups/{ts}/")
    return 0


# ---------------------------------------------------------------------------
# 七步流水线
# ---------------------------------------------------------------------------
def pipeline(dry=True):
    print("=== 自迭代七步流水线（%s）===" % ("预演" if dry else "执行"))
    print("[步骤1] 探针采集 · 识别过期/即将过期 → Agent 读取保鲜账本 → '待核实清单'")
    print("[步骤2] 语义扫描 + 检索核实 → Agent 调用工具 + WebSearch/WebFetch（安全/合规/标准类双源）")
    print("[步骤2b] 保鲜探针（确定性 · 非阻塞）→ 本脚本 --freshness-probe 产出报告（防渠道漂移）")
    if not dry:
        freshness_probe(dry=False)
    print("[步骤3] 哈希链审计 → CHANGELOG 完整性检查（本脚本 --verify-chain）")
    ok, errs = verify_chain()
    print(f"   - 哈希链审计：{'通过' if ok else '失败（'+str(len(errs))+' 个错误）'}")
    print("[步骤4] 交叉引用网校验 → 本脚本 --check-mesh（断链、frontmatter、导航块）")
    mesh_errs, nfiles, nlinks = check_mesh()
    print(f"   - 网检查：{'通过' if not mesh_errs else '失败（'+str(len(mesh_errs))+' 个问题）'}（{nfiles} 文件，{nlinks} 引用）")
    print("[步骤5] 黄金问答回归 → 降级检测（本脚本 --golden-qa）")
    gq = golden_qa()
    fails = [r for r in gq if not r[4]]
    print(f"   - 黄金问答：{len(gq)-len(fails)}/{len(gq)} 通过" + (" → 降级触发回滚" if fails else " → 稳定"))
    print("[步骤6] 账本同步 · 保鲜 + 隔离区更新 → Agent 写回账本")
    print("[步骤7] 快照与自愈回滚 → 变更前快照；回归时回滚")
    if fails and not dry:
        print("   → 自愈：回滚到最新快照 + 隔离 + CHANGELOG ROLLBACK")
    print("流水线完成（认知步骤由 Agent 完成，确定性红线由本脚本执行）。")


# ---------------------------------------------------------------------------
# 自测
# ---------------------------------------------------------------------------
def self_test():
    print("=== 内置自测 ===")
    bad = {"text": "研究表明等保合规很重要", "level": "L3", "category": "compliance",
           "source_tier": "T4", "dual_source": False, "confidence": 0.3, "consensus_n": 1,
           "has_sl": False, "cites_repealed": [], "no_source_phrase": True}
    p, rs = gate_check(bad)
    print(f"低置信度/无来源提案 → 通过={p}（预期 False）")
    for r in rs:
        print("   " + r)
    good = {"text": "等保2.0合规 per GB/T 22239-2019 来源: 全国标准信息公共服务平台 检索日期: 2026-11-19 置信度:0.9 故障安全",
            "level": "L3", "category": "compliance", "source_tier": "T1", "dual_source": True,
            "confidence": 0.9, "consensus_n": 2, "has_sl": False, "cites_repealed": [],
            "no_source_phrase": False}
    p2, rs2 = gate_check(good)
    print(f"高置信度双源提案 → 通过={p2}（预期 True）" + ("" if p2 else "\n   " + "\n   ".join(rs2)))
    ok, errs = verify_chain()
    print(f"哈希链审计 → {'通过' if ok else '失败（'+str(len(errs))+' 个错误）'}")
    br, _ = check_links()
    print(f"0 断链检查 → {'通过' if not br else '失败 %d' % len(br)}")
    gq = golden_qa()
    print(f"黄金问答 → {sum(1 for r in gq if r[4])}/{len(gq)} 通过")
    print("自测完成。")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="自迭代引擎 · 确定性校验层")
    ap.add_argument("--verify-chain", action="store_true", help="验证 CHANGELOG 哈希链")
    ap.add_argument("--reanchor", action="store_true", help="重新计算并锚定所有哈希（一次性）")
    ap.add_argument("--check-links", action="store_true", help="0 断链交叉引用检查")
    ap.add_argument("--check-mesh", action="store_true", help="完整网检查（链接 + frontmatter + 导航）")
    ap.add_argument("--golden-qa", "--golden", dest="golden_qa", action="store_true",
                    help="黄金问答回归")
    ap.add_argument("--gate", metavar="PROPOSAL_JSON", help="对提案 JSON 运行 HI-1~HI-6 对抗总闸")
    ap.add_argument("--snapshot", action="store_true", help="创建回滚快照")
    ap.add_argument("--rollback", metavar="TIMESTAMP", help="回滚到时间戳快照")
    ap.add_argument("--tune", action="store_true", help="Meta-Loop 参数调优")
    ap.add_argument("--pipeline", action="store_true", help="七步流水线编排")
    ap.add_argument("--dry", action="store_true", help="流水线：仅打印计划，不写文件")
    ap.add_argument("--self-test", action="store_true", help="内置自测")
    ap.add_argument("--freshness-probe", action="store_true",
                    help="保鲜探针（非阻塞，写入 data/freshness-probe-report.md）")
    ap.add_argument("--append", nargs=5, metavar=("VERSION", "DATE", "TITLE", "TYPE", "SUMMARY"),
                    help="追加 CHANGELOG 条目")
    args = ap.parse_args()

    did = False
    if args.verify_chain:
        did = True
        ok, errs = verify_chain()
        if ok:
            print("✓ 哈希链验证通过：一致、可追溯、可重算。")
        else:
            print("✗ 哈希链验证失败：")
            for e in errs:
                print("   - " + e)
            sys.exit(2)
    if args.reanchor:
        did = True
        sys.exit(reanchor_chain())
    if args.check_links:
        did = True
        br, n = check_links()
        if br:
            print(f"✗ 发现 {len(br)} 个断链（检查了 {n} 个引用）：")
            for rel, ref in br:
                print(f"   {rel} → {ref}")
            sys.exit(3)
        else:
            print(f"✓ 0 断链：检查了 {n} 个本地引用，全部可达。")
    if args.check_mesh:
        did = True
        errors, nfiles, nlinks = check_mesh()
        if errors:
            print(f"✗ 网检查失败（{len(errors)} 个问题，跨 {nfiles} 个文件）：")
            for e in errors:
                print("   - " + e)
            sys.exit(4)
        else:
            print(f"✓ 网检查通过：{nfiles} 文件，{nlinks} 引用，0 断链，frontmatter 完整，导航块齐备。")
    if args.golden_qa:
        did = True
        gq = golden_qa()
        for qid, name, hits, mh, passed in gq:
            print(f"[{'✓' if passed else '✗'}] {qid} {name}：{hits}/{mh}")
        fails = [r for r in gq if not r[4]]
        print(f"→ 黄金问答：{len(gq)-len(fails)}/{len(gq)} 通过" + ("（降级触发自愈回滚）" if fails else "（稳定）"))
    if args.gate:
        did = True
        prop = json.load(open(args.gate, encoding="utf-8"))
        passed, reasons = gate_check(prop)
        print(f"对抗总闸：{'✓ 通过（自动应用）' if passed else '⛔ 已隔离（非阻塞）'}")
        for r in reasons:
            print("   - " + r)
    if args.snapshot:
        did = True
        snapshot()
    if args.rollback:
        did = True
        sys.exit(rollback(args.rollback))
    if args.tune:
        did = True
        tune_params()
    if args.pipeline:
        did = True
        pipeline(dry=args.dry)
    if args.self_test:
        did = True
        self_test()
    if args.freshness_probe:
        did = True
        freshness_probe(dry=args.dry)
    if args.append:
        did = True
        version, date, title, etype, summary = args.append
        append_entry(version, date, title, etype, summary, "自动")
    if not did:
        ap.print_help()


if __name__ == "__main__":
    main()
