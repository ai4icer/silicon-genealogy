#!/usr/bin/env python3
"""核查入图论文的官方撤稿/更正记录：Crossref works/{doi} 的 updated-by 字段
（含 Crossref 收录的 Retraction Watch 数据与出版社声明关系），只认官方声明
DOI，不使用 PubPeer/匿名评论。逐 DOI 写 data/retractions.csv：
doi,status,notice_doi,notice_type,notice_date,source,official_url,checked_date
status: retracted / corrected / concern / none（none=已核查无官方记录）。
断点续跑：已核查 DOI 跳过；429/5xx 退避重试，仍失败标 error 下轮再查。
用法: python3 scripts/collect_retractions.py && python3 scripts/build_graph.py build
"""
import csv, json, sys, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/retractions.csv"
FIELDS = ["doi", "status", "notice_doi", "notice_type", "notice_date",
          "source", "official_url", "checked_date"]
RETRACT_TYPES = {"retraction", "withdrawal", "removal", "partial_retraction"}
CORRECT_TYPES = {"correction", "erratum", "corrigendum", "addendum", "clarification"}
CONCERN_TYPES = {"expression_of_concern", "concern"}

def classify(updates):
    """updated-by 列表 -> (status, notice)；撤稿优先于更正。"""
    best = ("none", None)
    rank = {"none": 0, "corrected": 1, "concern": 2, "retracted": 3}
    for u in updates or []:
        t = (u.get("type") or "").lower()
        if t in RETRACT_TYPES:
            s = "retracted"
        elif t in CONCERN_TYPES:
            s = "concern"
        elif t in CORRECT_TYPES:
            s = "corrected"
        else:
            continue
        if rank[s] > rank[best[0]]:
            best = (s, u)
    return best

def check(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    req = urllib.request.Request(url, headers={
        "User-Agent": "silicon-genealogy/1.0 (official retraction check; "
                      "https://github.com/ai4icer/silicon-genealogy)",
        "Accept": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                msg = json.load(r)["message"]
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return doi, "none", None, "crossref-404"
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(2 ** attempt * 2)
                continue
            return doi, "error", None, f"http-{e.code}"
        except Exception as e:
            if attempt < 3:
                time.sleep(2 ** attempt * 2)
                continue
            return doi, "error", None, type(e).__name__
    status, notice = classify(msg.get("updated-by"))
    # relation 里的 is-retracted-by 等关系作补充（同样是出版社登记的官方关系）
    if status == "none":
        for rel, items in (msg.get("relation") or {}).items():
            if "retract" in rel and items:
                status = "retracted"
                notice = {"DOI": items[0].get("id", ""), "type": rel,
                          "source": "crossref-relation"}
                break
    return doi, status, notice, "crossref"

def main():
    g = json.loads((ROOT / "data/graph.json").read_text(encoding="utf-8"))
    dois = []
    for p in g["papers"]:
        d = (p.get("doi") or "").lower().replace("https://doi.org/", "").strip()
        if d and d not in dois:
            dois.append(d)
    done = {}
    if OUT.exists():
        with open(OUT, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("status") != "error":
                    done[r["doi"]] = r
    todo = [d for d in dois if d not in done]
    print(f"dois={len(dois)} done={len(done)} todo={len(todo)}", flush=True)
    today = date.today().isoformat()
    rows = dict(done)
    n = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(check, d): d for d in todo}
        for fut in as_completed(futs):
            doi, status, notice, src = fut.result()
            notice = notice or {}
            nd = (notice.get("DOI") or "").lower()
            upd = (notice.get("updated") or {}).get("date-time", "")[:10]
            rows[doi] = {"doi": doi, "status": status, "notice_doi": nd,
                         "notice_type": notice.get("type", ""),
                         "notice_date": upd,
                         "source": notice.get("source") or src,
                         "official_url": ("https://doi.org/" + nd) if nd else "",
                         "checked_date": today}
            n += 1
            if status not in ("none", "error"):
                print(f"HIT {status} {doi} notice={nd} {upd}", flush=True)
            if n % 500 == 0:
                print(f"checked {n}/{len(todo)}", flush=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for d in dois:
            if d in rows:
                w.writerow(rows[d])
    from collections import Counter
    print(Counter(r["status"] for r in rows.values()))

if __name__ == "__main__":
    main()
