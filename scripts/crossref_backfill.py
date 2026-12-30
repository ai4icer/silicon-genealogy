#!/usr/bin/env python3
"""Crossref 顺序补全：回收未匹配论文 + 回填作者 affiliation。

OpenAlex 共享预算耗尽（429）期间的替代源。Crossref 非礼貌池限速
x-rate-limit-limit=1/1s，严格顺序 1 req/s；429 立即停源不重试，
已处理部分落盘（cache 追加、load 时后写覆盖先写），续跑跳过已补。
用法:
  python3 scripts/crossref_backfill.py missed    # 回收 work=None 的种子
  python3 scripts/crossref_backfill.py affiliations  # 给无机构作者回填
  python3 scripts/crossref_backfill.py compact   # cache 去重压缩
"""
import html, json, re, sys, time, unicodedata
import urllib.parse, urllib.request, urllib.error
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data/cache/metadata.jsonl"
UA = {"User-Agent": "silicon-genealogy/0.1 (open research metadata; "
                    "https://github.com/ai4icer/silicon-genealogy)"}
SLEEP = 1.05

def norm_title(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    t = re.sub(r"\$[^$]*\$", " ", t)  # Crossref 标题里的 LaTeX 片段
    t = unicodedata.normalize("NFKD", t).lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()

def clean_title(t):
    return re.sub(r"^\d+\.\d+\s+", "", t).replace("−", "-")

def norm_name(n):
    n = unicodedata.normalize("NFKD", n or "")
    n = "".join(c for c in n if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z ]+", " ", n).strip()

def load_cache():
    cache = {}
    for line in CACHE.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            cache[rec["key"]] = rec
    return cache

def crossref_search(title):
    q = urllib.parse.urlencode({
        "query.bibliographic": title, "rows": 3,
        "select": "DOI,title,author,published,container-title"})
    req = urllib.request.Request(f"https://api.crossref.org/works?{q}", headers=UA)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)["message"].get("items", [])

def match(title, items):
    nt = norm_title(clean_title(title))
    best, score = None, 0.0
    for it in items:
        s = SequenceMatcher(None, nt,
                            norm_title((it.get("title") or [""])[0])).ratio()
        if s > score:
            best, score = it, s
    return (best, round(score, 3)) if score >= 0.85 else (None, round(score, 3))

COUNTRY = re.compile(r",\s*(USA|U\.S\.A\.|China|Japan|Korea|Taiwan|"
                     r"Belgium|Netherlands|Italy|Germany|France|"
                     r"Switzerland|Singapore|India|Canada|UK|"
                     r"United States|South Korea)\s*$", re.I)

COUNTRIES = {"usa", "u.s.a.", "china", "japan", "korea", "south korea",
             "taiwan", "belgium", "netherlands", "italy", "germany",
             "france", "switzerland", "singapore", "india", "canada",
             "uk", "united states", "sweden", "ireland", "austria",
             "spain", "portugal", "australia", "israel", "finland",
             "denmark", "norway", "poland", "turkey", "egypt", "brazil",
             "macau", "hong kong"}
ORG = re.compile(r"University|Institute|College|Politecnico|Polytechnic|"
                 r"Academy|Samsung|Intel|Ericsson|IBM|Qualcomm|MediaTek|"
                 r"Broadcom|Apple|Google|Microsoft|Huawei|TSMC|NXP|"
                 r"Infineon|STMicro|Texas Instruments|Analog Devices|"
                 r"Marvell|Renesas|Sony|Toshiba|Hitachi|Fujitsu|Nokia", re.I)

def clean_inst(name):
    """机构名轻归一：去院系前缀、尾部国家/城市段（展示层清洗）。"""
    n = html.unescape(name or "").strip()
    m = re.match(r"^(Department|School|Dept\.?|Faculty|College|Division|"
                 r"Laboratory|Lab\.?)\b[^,]*,\s*(.+)$", n, re.I)
    if m and ORG.search(m.group(2)):
        n = m.group(2).strip()
    parts = [p.strip() for p in n.split(",")]
    while len(parts) > 1 and parts[-1].lower() in COUNTRIES:
        parts.pop()
    if (len(parts) > 1 and ORG.search(parts[-2])
            and not re.search(r"University|Institute|College|Inc|Ltd|Corp|"
                              r"Company|Laborator|Research|Center|Centre|"
                              r"School|Department", parts[-1], re.I)
            and len(parts[-1].split()) <= 3):
        parts.pop()
    return ", ".join(parts)

def slim(it):
    authors = []
    for i, a in enumerate(it.get("author", [])):
        name = " ".join(x for x in [a.get("given"), a.get("family")] if x).strip()
        if not name:
            continue
        orcid = (a.get("ORCID") or "").rsplit("/", 1)[-1] or None
        authors.append({"openalex_id": ("orcid:" + orcid) if orcid else "",
                        "name": name, "orcid": orcid,
                        "position": "first" if i == 0 else "additional",
                        "institutions": [clean_inst(x["name"])
                                         for x in a.get("affiliation", [])
                                         if x.get("name")]})
    year = None
    try:
        year = it["published"]["date-parts"][0][0]
    except Exception:
        pass
    return {"openalex_id": "",
            "doi": "https://doi.org/" + it["DOI"] if it.get("DOI") else None,
            "title": html.unescape(re.sub(r"<[^>]+>", "",
                                          (it.get("title") or [""])[0])),
            "year": year, "authors": authors}

def run(mode):
    cache = load_cache()
    if mode == "missed":
        todo = [r for r in cache.values() if not r.get("work")]
    else:
        todo = [r for r in cache.values() if r.get("work") and
                not r.get("affil_checked") and
                any(not a.get("institutions") for a in r["work"]["authors"])]
    print(f"mode={mode} todo={len(todo)}", flush=True)
    done = recovered = filled_papers = filled_authors = 0
    with open(CACHE, "a", encoding="utf-8") as out:
        for rec in todo:
            time.sleep(SLEEP)
            try:
                doi = (rec.get("work") or {}).get("doi") if mode != "missed" else None
                if doi:  # DOI 直查远快于 bibliographic 检索
                    d = doi.replace("https://doi.org/", "")
                    req = urllib.request.Request(
                        "https://api.crossref.org/works/" +
                        urllib.parse.quote(d, safe=""), headers=UA)
                    with urllib.request.urlopen(req, timeout=30) as resp:
                        it = json.load(resp)["message"]
                    score = 1.0
                    # 防 DOI 指向异文：标题相似度复核
                    _, score = match(rec["seed_title"], [it])
                    if score < 0.85:
                        it = None
                else:
                    it, score = match(rec["seed_title"],
                                      crossref_search(clean_title(rec["seed_title"])))
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    print(f"RATE LIMITED after {done}; stopping (hard stop)")
                    break
                print(f"HTTP {e.code} on {rec['seed_title'][:50]}; skip")
                continue
            except Exception as e:
                print(f"ERR {e} on {rec['seed_title'][:50]}; skip")
                continue
            done += 1
            if mode == "missed":
                if it:
                    rec = {**rec, "source": "crossref-slice4",
                           "match_score": score, "work": slim(it)}
                    recovered += 1
                else:
                    rec = {**rec, "source": "crossref-slice4-missed",
                           "match_score": score}
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out.flush()
            else:
                rec = json.loads(json.dumps(rec))  # deep copy
                rec["affil_checked"] = True
                if it:
                    by_name = {norm_name(a["name"]): a["institutions"]
                               for a in slim(it)["authors"]}
                    n = 0
                    for a in rec["work"]["authors"]:
                        if not a.get("institutions"):
                            insts = by_name.get(norm_name(a["name"]))
                            if insts:
                                a["institutions"] = insts
                                n += 1
                    if n:
                        filled_papers += 1
                        filled_authors += n
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out.flush()
            if done % 50 == 0:
                print(f"  {done}/{len(todo)} recovered={recovered} "
                      f"filled_papers={filled_papers} filled_authors={filled_authors}",
                      flush=True)
    print(f"done={done} recovered={recovered} filled_papers={filled_papers} "
          f"filled_authors={filled_authors}")

def compact():
    cache = load_cache()
    with open(CACHE, "w", encoding="utf-8") as f:
        for rec in cache.values():
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"compacted to {len(cache)} records")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "missed"
    if mode == "compact":
        compact()
    else:
        run(mode)
