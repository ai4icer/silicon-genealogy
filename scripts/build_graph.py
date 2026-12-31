#!/usr/bin/env python3
"""芯谱 Silicon Genealogy 数据流水线 v1。

fetch: 种子 CSV -> OpenAlex 按标题补全作者/机构（限速、缓存、断点续跑）
build: 缓存 -> data/graph.json + data/stats.json + site/graph-data.js
candidates: 固定末位合著启发式 -> data/advisor_candidates.csv（仅候选，非已证实）

用法:
  python3 scripts/build_graph.py fetch --limit 450
  python3 scripts/build_graph.py build
  python3 scripts/build_graph.py candidates
  python3 scripts/build_graph.py all --limit 450
"""
import argparse, csv, hashlib, json, re, sys, time, unicodedata
import urllib.parse, urllib.request, urllib.error
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEED = ROOT.parent.parent / "pll-survey/repo/data/pll_vco_unified.csv"
CACHE = ROOT / "data/cache/metadata.jsonl"
PROGRESS = ROOT / "data/cache/progress.json"
API = "https://api.openalex.org/works"
RATE_SLEEP = 0.22  # <=5 req/s

def norm_title(t):
    t = unicodedata.normalize("NFKD", t or "").lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()

def title_key(t):
    return hashlib.sha1(norm_title(t).encode()).hexdigest()[:16]

def load_seed():
    with open(SEED, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r.get("title", "").strip()]
    # 近年优先：申研看活跃圈子；同年顶会优先
    venue_rank = {"ISSCC": 0, "JSSC": 1, "VLSI": 2, "CICC": 3}
    def bucket(r):
        y = int(r["year"]) if r["year"].isdigit() else 0
        return 0 if 2010 <= y <= 2025 else (1 if y < 2010 else 2)  # 2026 多未入 OpenAlex
    rows.sort(key=lambda r: (bucket(r),
                             -(int(r["year"]) if r["year"].isdigit() else 0),
                             venue_rank.get(r["venue"], 9)))
    return rows

def load_cache():
    cache = {}
    if CACHE.exists():
        for line in CACHE.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                cache[rec["key"]] = rec
    return cache

def clean_title(title):
    # 剥 ISSCC 场次号前缀（如 "12.1 A 74fs..."）与特殊负号
    return re.sub(r"^\d+\.\d+\s+", "", title).replace("−", "-")

def openalex_search(title):
    q = urllib.parse.urlencode({
        "search": title, "per-page": 3,
        "select": "id,doi,title,publication_year,authorships,primary_location",
    })
    req = urllib.request.Request(f"{API}?{q}", headers={
        "User-Agent": "silicon-genealogy/0.1 (open research metadata)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp).get("results", [])

def match_work(title, results, title_of=lambda w: w.get("title")):
    nt = norm_title(clean_title(title))
    best, best_score = None, 0.0
    for w in results:
        score = SequenceMatcher(None, nt, norm_title(clean_title(title_of(w) or ""))).ratio()
        if score > best_score:
            best, best_score = w, score
    return (best, round(best_score, 3)) if best_score >= 0.85 else (None, round(best_score, 3))

def slim_work(w):
    authors = []
    for a in w.get("authorships", []):
        au = a.get("author") or {}
        insts = [i.get("display_name") for i in a.get("institutions", []) if i.get("display_name")]
        if au.get("display_name"):
            authors.append({"openalex_id": (au.get("id") or "").rsplit("/", 1)[-1],
                            "name": au["display_name"], "orcid": au.get("orcid"),
                            "position": a.get("author_position"), "institutions": insts})
    return {"openalex_id": (w.get("id") or "").rsplit("/", 1)[-1],
            "doi": w.get("doi"), "title": w.get("title"),
            "year": w.get("publication_year"), "authors": authors}

def crossref_search(title):
    q = urllib.parse.urlencode({
        "query.bibliographic": title, "rows": 3,
        "select": "DOI,title,author,published,container-title"})
    req = urllib.request.Request(f"https://api.crossref.org/works?{q}", headers={
        "User-Agent": "silicon-genealogy/0.1 (open research metadata)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)["message"].get("items", [])

def slim_crossref(w):
    authors = []
    for i, a in enumerate(w.get("author", [])):
        name = " ".join(x for x in [a.get("given"), a.get("family")] if x).strip()
        if not name:
            continue
        orcid = (a.get("ORCID") or "").rsplit("/", 1)[-1] or None
        authors.append({"openalex_id": ("orcid:" + orcid) if orcid else "",
                        "name": name, "orcid": orcid,
                        "position": "first" if i == 0 else "additional",
                        "institutions": [x["name"] for x in a.get("affiliation", [])
                                         if x.get("name")]})
    year = None
    try:
        year = w["published"]["date-parts"][0][0]
    except Exception:
        pass
    return {"openalex_id": "", "doi": "https://doi.org/" + w["DOI"] if w.get("DOI") else None,
            "title": (w.get("title") or [""])[0], "year": year, "authors": authors}

def openaire_search(title):
    q = urllib.parse.urlencode({"title": title, "format": "json", "size": 3})
    req = urllib.request.Request(
        f"https://api.openaire.eu/search/publications?{q}",
        headers={"User-Agent": "silicon-genealogy/0.1 (open research metadata)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    results = (((data.get("response") or {}).get("results") or {}).get("result")) or []
    if isinstance(results, dict):
        results = [results]
    out = []
    for r in results:
        try:
            meta = r["metadata"]["oaf:entity"]["oaf:result"]
        except Exception:
            continue
        def vals(x):
            if x is None:
                return []
            return x if isinstance(x, list) else [x]
        titles = [t.get("$", "") for t in vals(meta.get("title"))]
        creators = sorted(vals(meta.get("creator")),
                          key=lambda c: int(c.get("@rank", 99)))
        dois = [p.get("$") for p in vals(meta.get("pid"))
                if p.get("@classid") == "doi"]
        year = str((meta.get("dateofacceptance") or {}).get("$", ""))[:4]
        out.append({"title": titles[0] if titles else "",
                    "doi": dois[0] if dois else None,
                    "year": int(year) if year.isdigit() else None,
                    "creators": [c.get("$", "") for c in creators]})
    return out

def slim_openaire(w):
    return {"openalex_id": "",
            "doi": "https://doi.org/" + w["doi"] if w.get("doi") else None,
            "title": w["title"], "year": w.get("year"),
            "authors": [{"openalex_id": "", "name": n, "orcid": None,
                         "position": "first" if i == 0 else "additional",
                         "institutions": []}
                        for i, n in enumerate(w["creators"]) if n]}

def cmd_fetch(limit, source="crossref"):
    rows, cache = load_seed(), load_cache()
    todo = [r for r in rows if title_key(r["title"]) not in cache][:limit]
    print(f"seed={len(rows)} cached={len(cache)} todo_this_run={len(todo)}")
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    matched = missed = failed = 0
    def fetch_one(r):
        time.sleep(RATE_SLEEP)
        ct = clean_title(r["title"])
        if source == "openalex":
            work, score = match_work(ct, openalex_search(ct))
            slim = slim_work(work) if work else None
        elif source == "openaire":
            work, score = match_work(ct, openaire_search(ct))
            slim = slim_openaire(work) if work else None
        else:  # crossref（并发过高会 429，续跑请降并发/加 mailto 礼貌池）
            work, score = match_work(ct, crossref_search(ct),
                                     lambda w: (w.get("title") or [""])[0])
            slim = slim_crossref(work) if work else None
        return {"key": title_key(r["title"]), "seed_title": r["title"],
                "venue": r["venue"], "year": r["year"], "topic": r["topic"],
                "arch_technique": r["arch_technique"], "source": source,
                "match_score": score, "work": slim}
    # 单请求延迟数秒，3 路并发（Crossref 5 路曾触发 429，聚合速率保持保守）
    from concurrent.futures import ThreadPoolExecutor, as_completed
    rate_limited = False
    with open(CACHE, "a", encoding="utf-8") as out, \
            ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(fetch_one, r): r for r in todo}
        for i, fut in enumerate(as_completed(futs), 1):
            r = futs[fut]
            try:
                rec = fut.result()
                matched += bool(rec["work"]); missed += not rec["work"]
            except Exception as e:
                if "429" in str(e):  # 限速硬停：不缓存、不重试，续跑时再试
                    print(f"RATE LIMITED: {e}; cancelling remaining")
                    rate_limited = True
                    for f in futs:
                        f.cancel()
                    break
                rec = {"key": title_key(r["title"]), "seed_title": r["title"],
                       "venue": r["venue"], "year": r["year"], "topic": r["topic"],
                       "arch_technique": r["arch_technique"], "source": source,
                       "match_score": 0, "work": None, "error": str(e)[:200]}
                failed += 1
            out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
            if i % 50 == 0:
                print(f"  {i}/{len(todo)} matched={matched} missed={missed} failed={failed}",
                      flush=True)
    if rate_limited:
        print("fetch stopped early due to rate limit; rerun to resume")
    cache = load_cache()
    total_matched = sum(1 for v in cache.values() if v.get("work"))
    progress = {"seed_rows": len(rows), "attempted": len(cache),
                "matched": total_matched, "remaining": len(rows) - len(cache),
                "resume": "python3 scripts/build_graph.py fetch --limit 450"}
    PROGRESS.write_text(json.dumps(progress, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(progress, ensure_ascii=False))

# 顶会顶刊分级口径（中性计数，非排名/总分）：顶会与顶刊分列，
# 计数仅覆盖图内入图论文（种子 PLL/VCO 调研库匹配的 1,275 篇），
# 非全生涯发表记录；同名归属以消歧 v1 的人物节点为准，存疑不另计。
TOP_CONF = ["ISSCC", "VLSI", "IEDM", "CICC", "ESSCIRC", "A-SSCC", "RFIC", "ISCAS", "DAC", "ICCAD", "DATE", "ASP-DAC"]
TOP_JOURNAL = ["JSSC", "TCAS-I", "TCAS-II", "TMTT", "TCAD", "TED", "TVLSI"]
# venue 分档权重（2026-12-30 定版，DAC 于 2026-12-30 定版降至 T2、VLSI 保持 T2；依据与披露口径见 docs/data-model.md）：
# 按 IC 设计圈声望而非期刊分区；专题 Transactions 低分表示与 IC 设计核心
# 的相关性低，不表示刊物质量低。加权分 = 库内论文 Σ w(venue)。
VENUE_TIERS = {
    "T1": (10, ["JSSC", "ISSCC", "Nature Electronics", "IEDM"]),
    "T2": (7, ["VLSI", "DAC", "CICC", "ESSCIRC", "A-SSCC", "RFIC", "TCAS-I", "TMTT", "TCAD", "TED"]),
    "T3": (5, ["TCAS-II", "SSCL", "MWTL", "EDL", "TVLSI", "TBioCAS", "IMS", "TPEL", "ICCAD", "DATE", "JEDS"]),
    "T4": (3, ["ISCAS", "TIE", "TVT", "TWC", "TCOM", "TMC", "TCSI", "ASP-DAC", "OJ-SSCS", "Sensors"]),
    # T5=2 其他 IEEE Transactions/Letters、区域 CAS 会（APCCAS/MWSCAS 等）
    # T6=1 其他同行评议 venue（兜底，每篇入库论文都有分）
}
VENUE_WEIGHT = {v: w for w, vs in VENUE_TIERS.values() for v in vs}
VENUE_TIER_OF = {v: t for t, (w, vs) in VENUE_TIERS.items() for v in vs}
# 已识别的专题 Transactions（TPEL 现 T3，其余 T4 明列 + T5 兜底识别，供后续补论文入图）
SPECIALIST_TRANS = ["TPEL", "TIE", "TVT", "TWC", "TCOM", "TSP", "TPDS", "TMC",
                    "TCSI", "TAES", "TAP", "TGRS", "TITS", "TSG", "TII", "TMECH",
                    "TNANO", "TUFFC", "TEMC", "TNET", "TIFS", "TKDE", "TSE"]
def venue_weight(canon, raw=""):
    """返回 (权重, 档)。canon 为 norm_venue 结果。"""
    if canon in VENUE_WEIGHT:
        return VENUE_WEIGHT[canon], VENUE_TIER_OF[canon]
    s = f"{canon or ''} {raw or ''}".lower()
    if (canon in SPECIALIST_TRANS or "transactions on" in s or "transactions of" in s
            or "letters" in s or "apccas" in s or "mwscas" in s
            or "asia-pacific conference on circuits" in s
            or "midwest symposium on circuits" in s or "bciCTS".lower() in s):
        return 2, "T5"
    return 1, "T6"
_VENUE_ALIASES = [
    (r"solid-state circuits conference|\(isscc\)|^isscc", "ISSCC"),
    (r"journal of solid-state circuits|^jssc", "JSSC"),
    (r"circuits and systems ii|^tcas-ii", "TCAS-II"),
    (r"circuits and systems i\b|^tcas-i", "TCAS-I"),
    (r"microwave theory and techniques|^tmtt", "TMTT"),
    (r"radio frequency integrated circuits|^rfic", "RFIC"),
    (r"european solid-state circuits|^esscirc", "ESSCIRC"),
    (r"electron devices meeting|^iedm", "IEDM"),
    (r"computer-aided design of integrated circuits|^tcad", "TCAD"),
    (r"transactions on electron devices|^ted$", "TED"),
    (r"design automation conference|^dac$", "DAC"),
    (r"computer-aided design.*\(iccad\)|^iccad", "ICCAD"),
    (r"custom integrated circuits|^cicc", "CICC"),
    (r"vlsi circuits|^vlsi$", "VLSI"),
    (r"asian solid-state circuits|^a-sscc", "A-SSCC"),
    (r"circuits and systems.*\(iscas\)|^iscas", "ISCAS"),
    (r"design, automation.*test in europe|^date$", "DATE"),
    (r"asia and south pacific design automation|^asp-dac", "ASP-DAC"),
    (r"very large scale integration.*\(vlsi\) systems|^tvlsi", "TVLSI"),
    (r"nature electronics", "Nature Electronics"),
    (r"microwave symposium|\(ims\)|^ims$", "IMS"),
    (r"solid-state circuits letters|^sscl$", "SSCL"),
    (r"microwave and wireless components letters|microwave and wireless technology letters|^mwcl$|^mwtl$", "MWTL"),
    (r"electron device letters|^edl$", "EDL"),
    (r"biomedical circuits and systems|^tbiocas$", "TBioCAS"),
    (r"journal of the electron devices society|^jeds$", "JEDS"),
    (r"transactions on power electronics|^tpel$", "TPEL"),
    (r"transactions on industrial electronics|^tie$", "TIE"),
    (r"transactions on vehicular technology|^tvt$", "TVT"),
    (r"transactions on wireless communications|^twc$", "TWC"),
    (r"transactions on mobile computing|^tmc$", "TMC"),
    (r"transactions on computational social systems|^tcsi$|transactions on circuits and systems i.*regular papers", "TCSI"),
    (r"open journal of the solid-state circuits society|^oj-sscs$", "OJ-SSCS"),
    (r"ieee sensors journal|sensors journal", "Sensors"),  # 只含 IEEE Sensors Journal，MDPI Sensors 不入此档
    (r"transactions on communications|^tcom$", "TCOM"),
    (r"transactions on signal processing|^tsp$", "TSP"),
    (r"transactions on parallel and distributed systems|^tpds$", "TPDS"),
    (r"transactions on aerospace and electronic systems|^taes$", "TAES"),
    (r"transactions on antennas and propagation|^tap$", "TAP"),
    (r"transactions on geoscience and remote sensing|^tgrs$", "TGRS"),
    (r"transactions on intelligent transportation systems|^tits$", "TITS"),
    (r"transactions on smart grid|^tsg$", "TSG"),
    (r"transactions on industrial informatics|^tii$", "TII"),
    (r"transactions on mechatronics|^tmech$", "TMECH"),
    (r"transactions on nanotechnology|^tnano$", "TNANO"),
    (r"ultrasonics, ferroelectrics|^tuffc$", "TUFFC"),
    (r"transactions on electromagnetic compatibility|^temc$", "TEMC"),
    (r"transactions on networking|^tnet$", "TNET"),
    (r"transactions on information forensics|^tifs$", "TIFS"),
    (r"transactions on knowledge and data engineering|^tkde$", "TKDE"),
    (r"transactions on software engineering|^tse$", "TSE"),
    (r"european solid state circuits|esserc", "ESSCIRC"),
    (r"asian solid state circuits", "A-SSCC"),
]
def norm_venue(v):
    s = (v or "").strip().lower()
    if not s:
        return None
    for pat, canon in _VENUE_ALIASES:
        if re.search(pat, s):
            return canon
    return (v or "").strip()

def norm_name(n):
    n = unicodedata.normalize("NFKD", n or "")
    n = "".join(c for c in n if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z ]+", " ", n).strip()


def load_corresponding():
    """data/corresponding.csv：逐 DOI 通讯作者（OpenAlex authorships.is_corresponding
    公开元数据，source 列为 OpenAlex work URL；NR 表示 OpenAlex 无此 DOI）。
    返回 {doi: (corr_openalex_ids set, corr_norm_names set)}，仅含已匹配行。"""
    path = ROOT / "data/corresponding.csv"
    out = {}
    if not path.exists():
        return out
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if (r.get("source") or "").startswith("NR"):
                continue
            ids = {x.strip() for x in (r.get("corr_openalex_ids") or "").split(";") if x.strip()}
            names = {norm_name(x) for x in (r.get("corr_names") or "").split(";") if x.strip()}
            out[(r.get("doi") or "").strip().lower()] = (ids, names)
    return out

def load_retractions():
    """data/retractions.csv：逐 DOI 官方撤稿/更正核查（Crossref updated-by，
    含 Retraction Watch 数据与出版社声明关系；只认官方声明，不挂 PubPeer、
    不标争议作者）。返回 ({doi: row}, stats)，row 仅含命中行。"""
    path = ROOT / "data/retractions.csv"
    out, stats = {}, {"checked": 0, "retracted": 0, "corrected": 0,
                      "concern": 0, "checked_date": None}
    if not path.exists():
        return out, stats
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("status") == "error":
                continue
            stats["checked"] += 1
            stats["checked_date"] = max(stats["checked_date"] or "",
                                        r.get("checked_date") or "")
            if r.get("status") in ("retracted", "corrected", "concern"):
                stats[r["status"]] += 1
                out[(r.get("doi") or "").strip().lower()] = r
    return out, stats

# 作者角色系数（2026-12-30 定版，乘在 venue 权重上；多角色取最高不叠加）：
# 通讯 1.0 / 一作 1.0 / 共同一作 0.8 / 共同通讯 0.8 / 第二作者 0.5 / 其他 0.3。
# 共同一作/共同通讯标记公开元数据普遍缺失，不编造，按普通一作/通讯计（口径披露）。
def role_coef(ai, is_corr):
    if is_corr or ai == 0:
        return 1.0
    if ai == 1:
        return 0.5
    return 0.3

def load_aliases():
    """data/person_aliases.csv：审计确证同一人多节点别名映射（防回潮）。
    返回 (alias_id->(canonical_id,canonical_name), alias_norm_name->canonical_norm_name)。"""
    path = ROOT / "data/person_aliases.csv"
    by_id, by_name = {}, {}
    if path.exists():
        with open(path, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("confidence") == "confirmed" and r.get("alias_id"):
                    by_id[r["alias_id"]] = (r["canonical_id"], r["canonical_name"])
                    by_name[norm_name(r["alias_name"])] = norm_name(r["canonical_name"])
    return by_id, by_name

ALIAS_BY_ID, ALIAS_BY_NAME = load_aliases()

def load_exclusions():
    """data/person_exclusions.csv：排除名单学者（防后续批次回潮）。
    构建时该姓名不建节点、不入合作/师承边、不建 stub；论文原文作者列表
    不改，站上不可搜、无人物卡、不入排名。"""
    path = ROOT / "data/person_exclusions.csv"
    out = set()
    if path.exists():
        with open(path, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("name"):
                    out.add(norm_name(r["name"]))
    return out

EXCLUDED_NAMES = load_exclusions()

def canon_name_key(name):
    return ALIAS_BY_NAME.get(norm_name(name), norm_name(name))

def load_disambiguation():
    """data/author_disambiguation.csv：同名不同人逐 DOI 作者改名拆分。"""
    path = ROOT / "data/author_disambiguation.csv"
    out = {}
    if path.exists():
        with open(path, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                out[((r.get("doi") or "").strip().lower(),
                     norm_name(r.get("original_name")))] = r["new_name"].strip()
    return out

DISAMBIG = load_disambiguation()

def load_extra_papers(cache):
    """data/papers_extra.csv：种子库外补充入图论文（Scholar 线索、DOI/venue
    公开出处核实后人工录入）。按 DOI 与归一化标题与种子缓存查重，重复跳过。
    列：title,venue,year,doi,authors(分号分隔,论文顺序),evidence_url,topic"""
    path = ROOT / "data/papers_extra.csv"
    if not path.exists():
        return []
    seen_doi, seen_title = set(), set()
    for rec in cache.values():
        w = rec.get("work") or {}
        if w.get("doi"):
            seen_doi.add(w["doi"].lower().replace("https://doi.org/", ""))
        if w.get("title"):
            seen_title.add(norm_title(clean_title(w["title"])))
    out = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            title = (r.get("title") or "").strip()
            doi = (r.get("doi") or "").strip().lower().replace("https://doi.org/", "")
            authors = [a.strip() for a in (r.get("authors") or "").split(";") if a.strip()]
            if not title or not authors:
                continue
            if (doi and doi in seen_doi) or norm_title(clean_title(title)) in seen_title:
                continue
            seen_doi.add(doi); seen_title.add(norm_title(clean_title(title)))
            year = int(r["year"]) if (r.get("year") or "").strip().isdigit() else None
            out.append({"venue": (r.get("venue") or "").strip(), "year": str(year or ""),
                        "arch_technique": (r.get("topic") or "").strip(),
                        "work": {"openalex_id": "",
                                 "doi": ("https://doi.org/" + doi) if doi else None,
                                 "title": title, "year": year,
                                 "authors": [{"openalex_id": "", "name": a, "orcid": None,
                                              "position": "first" if i == 0 else "additional",
                                              "institutions": []}
                                             for i, a in enumerate(authors)]}})
    return out

def build_graph():
    cache = load_cache()
    corr_map = load_corresponding()
    retr_map, retr_stats = load_retractions()
    persons, papers, edge_w, edge_papers = {}, [], Counter(), defaultdict(list)
    corr_stats = {"papers": 0, "doi_matched": 0, "with_corr_flag": 0}
    seen_doi = set()
    for rec in list(cache.values()) + load_extra_papers(cache):
        w = rec.get("work")
        if not w or not w["authors"]:
            continue
        _d = (w.get("doi") or "").lower().replace("https://doi.org/", "")
        if _d and _d in seen_doi:
            continue  # 同 DOI 重复条目只入图一次（审计 12 组）
        if _d:
            seen_doi.add(_d)
        pid_list = []
        venue_canon = norm_venue(rec.get("venue"))
        _doi = (w.get("doi") or "").lower().replace("https://doi.org/", "")
        _corr = corr_map.get(_doi)
        corr_stats["papers"] += 1
        _retr = retr_map.get(_doi)  # 官方撤稿/更正（Crossref updated-by）
        _retracted = bool(_retr and _retr["status"] == "retracted")
        if _corr is not None:
            corr_stats["doi_matched"] += 1
            if _corr[0] or _corr[1]:
                corr_stats["with_corr_flag"] += 1
        for ai, a in enumerate(w["authors"]):
            _new = DISAMBIG.get((_doi, norm_name(a["name"])))
            if _new:
                a = dict(a, name=_new, openalex_id="")
            if norm_name(a["name"]) in EXCLUDED_NAMES:
                continue  # 排除名单：不建节点/合作边（作者序 ai 不变，他人角色系数不受影响）
            pid = a["openalex_id"] or ("name:" + norm_name(a["name"]).replace(" ", "-"))
            _disp = a["name"]
            if pid in ALIAS_BY_ID:
                pid, _disp = ALIAS_BY_ID[pid]
            p = persons.setdefault(pid, {"id": pid, "name": _disp, "orcid": a.get("orcid"),
                "institutions": Counter(), "topics": Counter(), "venues": Counter(),
                "venue_tier": Counter(), "venue_first": 0, "venue_corr": 0,
                "venue_years": [], "venue_recent": Counter(),
                "w_score": 0, "w_recent": 0, "w_first_corr": 0, "w_corr": 0,
                "w_tiers": Counter(), "w_venues": Counter(),
                "paper_count": 0, "first_year": None, "last_year": None, "papers": []})
            if _disp != a["name"]:
                p["name"] = _disp
            if a.get("orcid") and not p.get("orcid"):
                p["orcid"] = a["orcid"]
            _w, _tier = venue_weight(venue_canon, rec.get("venue"))
            _y0 = w.get("year") or (int(rec["year"]) if str(rec["year"]).isdigit() else None)
            _is_corr = bool(_corr and ((a.get("openalex_id") and a["openalex_id"] in _corr[0])
                                       or norm_name(a["name"]) in _corr[1]))
            _rw = _w * role_coef(ai, _is_corr)  # 角色加权分
            if not _retracted:  # 已撤稿（官方）：排名计数与加权分剔除
                p["paper_count"] += 1
                p["w_score"] += _rw
                p["w_tiers"][_tier] += _rw
                p["w_venues"][venue_canon or "Other"] += _rw
                if _y0 and 2021 <= _y0 <= 2026:
                    p["w_recent"] += _rw
                if ai == 0 or _is_corr:
                    p["w_first_corr"] += _rw
                if _is_corr:
                    p["w_corr"] += _rw
            if not _retracted and (venue_canon in TOP_CONF or venue_canon in TOP_JOURNAL):
                p["venue_tier"][venue_canon] += 1
                if ai == 0:
                    p["venue_first"] += 1
                if _is_corr:
                    p["venue_corr"] += 1
                _y = w.get("year") or (int(rec["year"]) if str(rec["year"]).isdigit() else None)
                if _y:
                    p["venue_years"].append(_y)
                    if 2021 <= _y <= 2026:
                        p["venue_recent"][venue_canon] += 1
            for inst in a["institutions"]:
                p["institutions"][inst] += 1
            if rec.get("arch_technique"):
                p["topics"][rec["arch_technique"]] += 1
            if rec.get("venue"):
                p["venues"][rec["venue"]] += 1
            y = w.get("year") or (int(rec["year"]) if str(rec["year"]).isdigit() else None)
            if y:
                p["first_year"] = min(p["first_year"] or y, y)
                p["last_year"] = max(p["last_year"] or y, y)
            if len(p["papers"]) < 8 or _retr:
                _sample = {"title": w["title"], "venue": rec.get("venue"),
                           "year": y, "doi": w.get("doi")}
                if _retr:
                    _sample["status"] = _retr["status"]
                    _sample["official_url"] = _retr.get("official_url") or None
                    _sample["notice_date"] = _retr.get("notice_date") or None
                if _sample not in p["papers"]:
                    p["papers"].append(_sample)
            pid_list.append(pid)
        _paper = {"title": w["title"], "venue": rec.get("venue"),
                  "year": w.get("year"), "doi": w.get("doi"),
                  "topic": rec.get("arch_technique"), "authors": pid_list}
        if _retr:
            _paper["status"] = _retr["status"]
            _paper["official_url"] = _retr.get("official_url") or None
            _paper["notice_date"] = _retr.get("notice_date") or None
        papers.append(_paper)
        for x, y in combinations(sorted(set(pid_list)), 2):
            edge_w[(x, y)] += 1
            if len(edge_papers[(x, y)]) < 5:
                edge_papers[(x, y)].append(w["title"])
    person_list = []
    for p in persons.values():
        person_list.append({"id": p["id"],
            "name": re.sub(r"\s+\d{4}$", "", p["name"]),  # 去 DBLP 式消歧后缀显示
            "orcid": p["orcid"],
            "institutions": [k for k, _ in p["institutions"].most_common(3)],
            "topics": [k for k, _ in p["topics"].most_common(4)],
            "venues": dict(p["venues"].most_common(4)),
            "venue_tier": ({"counts": dict(p["venue_tier"].most_common()),
                            "conf": sum(p["venue_tier"][v] for v in TOP_CONF),
                            "journal": sum(p["venue_tier"][v] for v in TOP_JOURNAL),
                            "total": sum(p["venue_tier"].values()),
                            "first_author": p["venue_first"],
                            "corresponding_author": p["venue_corr"],
                            "year_min": min(p["venue_years"]) if p["venue_years"] else None,
                            "year_max": max(p["venue_years"]) if p["venue_years"] else None,
                            "recent_counts": dict(p["venue_recent"].most_common()),
                            "recent_conf": sum(p["venue_recent"][v] for v in TOP_CONF),
                            "recent_journal": sum(p["venue_recent"][v] for v in TOP_JOURNAL),
                            "recent_total": sum(p["venue_recent"].values())}
                           if p["venue_tier"] else None),
            "weighted": ({"score": round(p["w_score"], 1), "recent": round(p["w_recent"], 1),
                          "first_corr": round(p["w_first_corr"], 1),
                          "corr": round(p["w_corr"], 1),
                          "tiers": {k: round(v, 1) for k, v in sorted(p["w_tiers"].items())},
                          "venues": {k: round(v, 1) for k, v in p["w_venues"].most_common(6)}}
                         if p["w_score"] else None),
            "h_index": None,
            "paper_count": p["paper_count"], "first_year": p["first_year"],
            "last_year": p["last_year"], "papers": p["papers"],
            # 以下字段由师承核查/社区贡献填充（EDA Family Tree / Caltech CHIC 借鉴），可空
            "name_zh": None, "fields": [],  # 无证据不标 pll（2026-12-30 清理默认标签）
            "bio_zh": None, "bio_en": None, "bio_evidence_url": None,
            "degree_institution": None, "degree_year": None,
            "career_path": [], "industry_destination": None})
    person_list.sort(key=lambda p: -p["paper_count"])
    edges = [{"source": x, "target": y, "weight": w, "papers": edge_papers[(x, y)]}
             for (x, y), w in edge_w.items()]
    edges.sort(key=lambda e: -e["weight"])
    return person_list, edges, papers, corr_stats, retr_stats

def load_advisor_edges(persons):
    """已审核师承边（advisor_edges.csv），按姓名匹配入图人物。
    端点不在合作图内（如导师已退休、学生去工业界）时建 stub 人物节点，
    谱系完整性优先于合作图边界；stub 标 paper_count=0、stub=True。
    返回 (edges, stub_persons)。"""
    path = ROOT / "data/advisor_edges.csv"
    if not path.exists():
        return [], []
    by_name = {norm_name(p["name"]): p["id"] for p in persons}
    stubs = {}
    def resolve(name):
        key = canon_name_key(name)
        if key in by_name:
            return by_name[key]
        if key not in stubs:
            sid = "stub-" + hashlib.sha1(key.encode()).hexdigest()[:10]
            stubs[key] = {"id": sid, "name": name.strip(), "orcid": None,
                          "institutions": [], "topics": [], "venues": {},
                          "paper_count": 0, "first_year": None, "last_year": None,
                          "papers": [], "name_zh": None, "fields": [],
                          "bio_zh": None, "bio_en": None, "bio_evidence_url": None,
                          "venue_tier": None, "weighted": None, "h_index": None,
                          "degree_institution": None,
                          "degree_year": None, "career_path": [],
                          "industry_destination": None, "stub": True}
            by_name[key] = sid
        return by_name[key]
    out, seen = [], set()
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("status") != "verified":
                continue
            if (norm_name(r.get("student", "")) in EXCLUDED_NAMES
                    or norm_name(r.get("advisor", "")) in EXCLUDED_NAMES):
                continue  # 排除名单：师承边与 stub 一并跳过
            s = resolve(r.get("student", ""))
            a = resolve(r.get("advisor", ""))
            if s == a or (s, a) in seen:
                continue
            seen.add((s, a))
            out.append({"student": s, "advisor": a,
                        "relation_type": r.get("relation_type", "phd"),
                        "degree_institution": (r.get("degree_institution") or "").strip() or None,
                        "degree_year": int(r["degree_year"]) if (r.get("degree_year") or "").strip().isdigit() else None,
                        "confidence": r.get("confidence", "L1"),
                        "evidence_url": r.get("evidence_url", "")})
    return out, list(stubs.values())


def load_name_zh(persons):
    """中文名（data/name_zh.csv）：每条带公开证据URL，核对拼音+机构/方向后填。
    按归一化英文名匹配；查不到证据者 name_zh 保持 None，绝不按拼音猜汉字。"""
    path = ROOT / "data/name_zh.csv"
    if not path.exists():
        return 0
    zh = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("name") and r.get("name_zh") and r.get("evidence_url"):
                # name_zh_type: native=本名（默认）/ transliteration=通行译名
                zh[canon_name_key(r["name"])] = (r["name_zh"].strip(),
                    (r.get("name_zh_type") or "native").strip() or "native")
    n = 0
    for p in persons:
        z = zh.get(norm_name(p["name"]))
        if z:
            p["name_zh"], p["name_zh_type"] = z
            n += 1
    return n

def load_field_tags(persons):
    """领域标签（data/field_tags.csv）：一人可多标签。pll 只保留
    field_tags/bios field_suggest 有证据者，无证据默认空标签。"""
    from collections import Counter
    path = ROOT / "data/field_tags.csv"
    if not path.exists():
        return {}
    tags = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("name") and r.get("field"):
                tags.setdefault(canon_name_key(r["name"]), set()).add(r["field"].strip())
    for p in persons:
        t = tags.get(norm_name(p["name"]))
        if t:
            p["fields"] = sorted(set(p.get("fields") or []) | t)
    return dict(Counter(f for p in persons for f in p.get("fields") or []))

def load_bios(persons):
    """学者简介（data/bios.csv）：bio_zh/bio_en 各 1-2 句（机构/职位+领域+
    代表方向），每条带公开证据URL（大学主页/实验室页/百科/出版社）；
    查不到公开页者仅写图内可证信息、evidence_url 留空并标注 graph-only。
    按归一化英文名匹配。返回 (应用节点数, 带证据数)。"""
    path = ROOT / "data/bios.csv"
    if not path.exists():
        return 0, 0
    bios = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("name") and (r.get("bio_zh") or r.get("bio_en")):
                bios[canon_name_key(r["name"])] = (
                    (r.get("bio_zh") or "").strip() or None,
                    (r.get("bio_en") or "").strip() or None,
                    (r.get("evidence_url") or "").strip() or None,
                    [f.strip() for f in (r.get("field_suggest") or "").split(";") if f.strip()],
                    r["name"].strip())
    # 仅有简介、无论文/师承边入图的学者（如哈工大威海组）建 stub 节点，
    # 否则简介与中文名在站点不可见；谱系目录完整性优先。
    known = {norm_name(p["name"]) for p in persons}
    for key, b in bios.items():
        if key in EXCLUDED_NAMES:
            continue  # 排除名单：不建简介 stub
        if key not in known:
            persons.append(
                {"id": "stub-" + hashlib.sha1(key.encode()).hexdigest()[:10],
                 "name": b[4], "orcid": None, "institutions": [], "topics": [],
                 "venues": {}, "paper_count": 0, "first_year": None,
                 "last_year": None, "papers": [], "name_zh": None, "fields": [],
                 "bio_zh": None, "bio_en": None, "bio_evidence_url": None,
                 "venue_tier": None, "weighted": None, "h_index": None, "degree_institution": None,
                 "degree_year": None, "career_path": [],
                 "industry_destination": None, "stub": True})
    n = ev = 0
    for p in persons:
        b = bios.get(norm_name(p["name"]))
        if b:
            p["bio_zh"], p["bio_en"], p["bio_evidence_url"] = b[:3]
            if b[3]:
                # 简介批次按证据页核定的领域标签为权威集（可移除种子默认 pll 等误标）
                p["fields"] = sorted(set(b[3]) | (set(p.get("fields") or []) & {"rfic", "rfid", "trx"}))
            n += 1
            ev += bool(b[2])
    return n, ev

def load_hindex(persons):
    """h-index（data/hindex.csv）：逐人公开来源数值+来源标签+采集日期，
    各数据库口径差异大，显示时必须带来源，不裸比。按归一化姓名匹配
    （同名重复节点同值，与 bios/name_zh 同口径）。返回 (记录数, 应用节点数)。"""
    path = ROOT / "data/hindex.csv"
    if not path.exists():
        return 0, 0
    recs = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("name") and (r.get("h") or "").strip().isdigit():
                recs[canon_name_key(r["name"])] = {
                    "h": int(r["h"]),
                    "source_url": (r.get("source_url") or "").strip() or None,
                    "source_label": (r.get("source_label") or "").strip() or None,
                    "date": (r.get("date") or "").strip() or None}
    n = 0
    for p in persons:
        h = recs.get(norm_name(p["name"]))
        if h:
            p["h_index"] = h
            n += 1
    return len(recs), n

def cmd_build():
    persons, edges, papers, corr_stats, retr_stats = build_graph()
    advisor_edges, stubs = load_advisor_edges(persons)
    persons = persons + stubs
    bio_count, bio_evidence_count = load_bios(persons)
    name_zh_count = load_name_zh(persons)
    load_field_tags(persons)
    hindex_records, hindex_nodes = load_hindex(persons)
    _nick = {}
    _np = ROOT / "data/nicknames.csv"
    if _np.exists():
        with open(_np, encoding="utf-8", newline="") as _f:
            for _r in csv.DictReader(_f):
                if _r.get("name"):
                    _nick[norm_name(_r["name"])] = {
                        "nickname_zh": (_r.get("nickname_zh") or "").strip() or None,
                        "nickname_en": (_r.get("nickname_en") or "").strip() or None,
                        "nickname_basis": (_r.get("basis") or "").strip() or None}
                    _nick.setdefault(canon_name_key(_r["name"]), {
                        "nickname_zh": (_r.get("nickname_zh") or "").strip() or None,
                        "nickname_en": (_r.get("nickname_en") or "").strip() or None,
                        "nickname_basis": (_r.get("basis") or "").strip() or None})
    for _p in persons:
        _n = _nick.get(norm_name(_p["name"]))
        if _n:
            _p.update(_n)
    field_counts = dict(Counter(f for p in persons for f in p.get("fields") or []))
    graph = {"persons": persons, "coauthor_edges": edges, "papers": papers,
             "advisor_edges": advisor_edges}
    (ROOT / "data/graph.json").write_text(
        json.dumps(graph, ensure_ascii=False), encoding="utf-8")
    # 站点精简数据（file:// 可直接加载，无跨域问题）
    slim = {"meta": {"papers": len(papers), "persons": len(persons),
                     "coauthor_edges": len(edges),
                     "advisor_edges": len(advisor_edges),
                     "venue_tier_papers": sum(1 for r in papers if norm_venue(r.get("venue")) in TOP_CONF + TOP_JOURNAL),
                     "hindex_records": hindex_records,
                     "corr_papers": corr_stats["papers"],
                     "corr_doi_matched": corr_stats["doi_matched"],
                     "corr_with_flag": corr_stats["with_corr_flag"],
                     "retr_checked": retr_stats["checked"],
                     "retr_retracted": retr_stats["retracted"],
                     "retr_corrected": retr_stats["corrected"],
                     "retr_concern": retr_stats["concern"],
                     "retr_checked_date": retr_stats["checked_date"]},
            "persons": [{k: p.get(k) for k in ("id", "name", "name_zh", "name_zh_type", "fields", "institutions", "topics",
             "bio_zh", "bio_en", "bio_evidence_url", "venue_tier", "weighted", "h_index",
             "paper_count", "first_year", "last_year", "papers", "nickname_zh", "nickname_en", "nickname_basis")} for p in persons],
            "edges": [{"source": e["source"], "target": e["target"], "weight": e["weight"]}
                      for e in edges],
            "advisor_edges": advisor_edges}
    (ROOT / "site/graph-data.js").write_text(
        "window.GRAPH=" + json.dumps(slim, ensure_ascii=False) + ";", encoding="utf-8")
    endpoint_ids = {e["student"] for e in advisor_edges} | {e["advisor"] for e in advisor_edges}
    cache = load_cache()
    stats = {"seed_rows": 1295, "attempted": len(cache),
             "matched_papers": len(papers), "persons": len(persons),
             "coauthor_edges": len(edges),
             "advisor_edges_verified": len(advisor_edges),
             "stub_persons": len(stubs),
             "persons_ge2_papers": sum(1 for p in persons if p["paper_count"] >= 2),
             "institutions_covered": len({i for p in persons for i in p["institutions"]}),
             "name_zh_count": name_zh_count,
             "name_zh_transliteration_count": sum(1 for p in persons if p.get("name_zh_type") == "transliteration"),
             "field_counts": field_counts,
             "name_zh_endpoint_count": sum(1 for p in persons if p.get("name_zh") and p["id"] in endpoint_ids),
             "bio_count": bio_count,
             "bio_evidence_count": bio_evidence_count,
             "bio_advisor_count": sum(1 for p in persons if p.get("bio_zh")
                 and p["id"] in {e["advisor"] for e in advisor_edges}),
             "advisor_endpoint_count": len({e["advisor"] for e in advisor_edges}),
             "venue_tier_persons": sum(1 for p in persons if p.get("venue_tier")),
             "venue_tier_papers": sum(1 for r in papers if norm_venue(r.get("venue")) in TOP_CONF + TOP_JOURNAL),
             "hindex_records": hindex_records,
             "hindex_nodes": hindex_nodes,
             "weighted_persons": sum(1 for p in persons if p.get("weighted")),
             "corresponding_coverage": corr_stats,
             "retraction_coverage": retr_stats,
             "unlabeled_persons": sum(1 for p in persons if not p.get("fields")),
             "paper_venue_counts": dict(Counter(norm_venue(r.get("venue")) or "Other" for r in papers).most_common()),
             "paper_year_counts": dict(sorted(Counter(str(r.get("year")) for r in papers).items())),
             "top_weighted": [{"name": p["name"], "score": p["weighted"]["score"],
                               "recent": p["weighted"]["recent"],
                               "first_corr": p["weighted"]["first_corr"],
                               "corr": p["weighted"]["corr"]}
                              for p in sorted((p for p in persons if p.get("weighted")),
                                              key=lambda p: -p["weighted"]["score"])[:15]],
             "top_persons": [{"name": p["name"], "papers": p["paper_count"]}
                             for p in persons[:10]]}
    (ROOT / "data/stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=1))

def cmd_candidates():
    """L2 候选：同一对（首作者, 末作者）合著>=2 且共享机构>=1。
    仅 inferred_candidate，未经证据核查不得当作师承事实展示。"""
    cache = load_cache()
    pair = defaultdict(lambda: {"count": 0, "shared_inst": 0, "evidence": []})
    for rec in cache.values():
        w = rec.get("work")
        if not w or len(w["authors"]) < 2:
            continue
        first, last = w["authors"][0], w["authors"][-1]
        if first["name"] == last["name"]:
            continue
        d = pair[(first["name"], last["name"])]
        d["count"] += 1
        if set(first["institutions"]) & set(last["institutions"]):
            d["shared_inst"] += 1
        d["evidence"].append(w.get("doi") or w["title"])
    rows = [{"student_candidate": s, "advisor_candidate": a,
             "coauthored_papers": d["count"], "shared_institution_papers": d["shared_inst"],
             "status": "inferred_candidate", "confidence": "L2_candidate",
             "evidence": " ; ".join(d["evidence"][:5])}
            for (s, a), d in pair.items()
            if (d["count"] >= 2 and d["shared_inst"] >= 1) or d["count"] >= 3]
    rows.sort(key=lambda r: -r["coauthored_papers"])
    with open(ROOT / "data/advisor_candidates.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else
            ["student_candidate", "advisor_candidate", "coauthored_papers",
             "shared_institution_papers", "status", "confidence", "evidence"])
        wr.writeheader(); wr.writerows(rows)
    print(f"advisor_candidates={len(rows)} (inferred only, not verified)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["fetch", "build", "candidates", "all"])
    ap.add_argument("--limit", type=int, default=450)
    ap.add_argument("--source", choices=["crossref", "openalex", "openaire"],
                    default="openaire")
    args = ap.parse_args()
    if args.cmd in ("fetch", "all"):
        cmd_fetch(args.limit, args.source)
    if args.cmd in ("build", "all"):
        cmd_build()
    if args.cmd in ("candidates", "all"):
        cmd_candidates()
