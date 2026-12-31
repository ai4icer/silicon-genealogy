#!/usr/bin/env python3
"""补采通讯作者：OpenAlex works authorships.is_corresponding（公开元数据）。

读 data/graph.json 入图论文 DOI，批量 filter=doi: 查询，逐 DOI 写
data/corresponding.csv（doi,corr_openalex_ids,corr_names,source；
source=OpenAlex work URL，NR=OpenAlex 无此 DOI 或未采集）。
断点续跑：已匹配行跳过；遇 429 立即硬停（共享 IP 预算），已采部分落盘。
可选 OPENALEX_API_KEY 环境变量：有则带 api_key 参数走自有预算；
key 只从环境读取，不进仓库/日志（日志只报有无），无 key 行为不变。
用法: OPENALEX_API_KEY=... python3 scripts/collect_corresponding.py
      && python3 scripts/build_graph.py build
"""
import csv, json, os, sys, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/corresponding.csv"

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
                if not (r.get("source") or "").startswith("NR"):
                    done[r["doi"]] = r
    todo = [d for d in dois if d not in done]
    api_key = os.environ.get("OPENALEX_API_KEY", "").strip()
    print(f"dois={len(dois)} done={len(done)} todo={len(todo)} "
          f"api_key={'set' if api_key else 'unset'}")
    stopped = False
    for i in range(0, len(todo), 50):
        batch = todo[i:i + 50]
        params = {"filter": "doi:" + "|".join(batch),
                  "select": "id,doi,authorships", "per-page": 50,
                  "mailto": "ai4icer@users.noreply.github.com"}
        if api_key:
            params["api_key"] = api_key
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={
            "User-Agent": "silicon-genealogy/1.0 (mailto:ai4icer@users.noreply.github.com)"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
        except urllib.error.HTTPError as e:
            print(f"HTTP {e.code} at batch {i}; hard stop, progress saved", file=sys.stderr)
            stopped = True
            break
        for w in data.get("results", []):
            d = (w.get("doi") or "").lower().replace("https://doi.org/", "")
            corr = [a for a in w.get("authorships", []) if a.get("is_corresponding")]
            done[d] = {"doi": d,
                       "corr_openalex_ids": ";".join(a["author"]["id"] for a in corr),
                       "corr_names": ";".join(a["author"]["display_name"] for a in corr),
                       "source": w["id"]}
        print(f"{i + len(batch)}/{len(todo)} matched={len(done)}")
        time.sleep(0.3)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["doi", "corr_openalex_ids", "corr_names", "source"])
        for d in dois:
            r = done.get(d)
            wr.writerow([d, r["corr_openalex_ids"], r["corr_names"], r["source"]]
                        if r else [d, "", "", "NR:not-collected-or-not-in-openalex"])
    with_flag = sum(1 for r in done.values() if r["corr_openalex_ids"])
    print(f"matched={len(done)} with_corr_flag={with_flag} stopped={stopped}")

if __name__ == "__main__":
    main()
