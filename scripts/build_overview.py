#!/usr/bin/env python3
"""Build site/overview-data.js for the WebGL star-map (overview.html).

Reads site/graph-data.js (the single source the data rounds rebuild) and
precomputes a deterministic layout: primary-field clusters on a ring,
phyllotaxis spiral inside each cluster ordered by weighted score.
Re-run after data rounds to refresh; the front end tolerates stale data
(it only renders what this file contains and shows its scholar count).

Edges: all advisor edges + strongest coauthor edges (weight>=4, cap 12000)
so mobile GPUs stay smooth. No personal data beyond the public graph.
"""
import hashlib
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "site", "graph-data.js")
DST = os.path.join(ROOT, "site", "overview-data.js")
FIELDS = ["pll", "analog", "rf", "rfic", "rfid", "trx", "adc", "power",
          "serdes", "digital", "eda", "device"]


def load_graph():
    s = open(SRC, encoding="utf-8").read()
    return json.loads(s[s.index("{"):s.rstrip().rstrip(";").rindex("}") + 1])


def jitter(pid, salt):
    h = hashlib.md5((pid + salt).encode()).hexdigest()
    return (int(h[:6], 16) / 0xFFFFFF - 0.5)


def main():
    g = load_graph()
    persons = g["persons"]
    students = {}
    for e in g.get("advisor_edges", []):
        students[e["advisor"]] = students.get(e["advisor"], 0) + 1

    # Unlabeled scholars (majority) are placed near their labeled
    # advisor/coauthor neighbors' dominant field, but keep gray color:
    # placement only, never presented as a field label.
    primary = {p["id"]: (p.get("fields") or [None])[0] for p in persons}
    votes = {}
    for e in g.get("advisor_edges", []):
        for a, b in ((e["advisor"], e["student"]), (e["student"], e["advisor"])):
            if primary.get(b) in FIELDS:
                votes.setdefault(a, {}).setdefault(primary[b], 0)
                votes[a][primary[b]] += 3
    for e in g.get("edges", []):
        if e.get("weight", 0) < 2:
            continue
        for a, b in ((e["source"], e["target"]), (e["target"], e["source"])):
            if primary.get(b) in FIELDS:
                votes.setdefault(a, {}).setdefault(primary[b], 0)
                votes[a][primary[b]] += 1
    clusters = {}
    for p in persons:
        f = primary[p["id"]]
        if f not in FIELDS:
            v = votes.get(p["id"])
            f = max(v, key=v.get) if v else "none"
        clusters.setdefault(f, []).append(p)

    centers = {}
    for i, f in enumerate(FIELDS):
        a = 2 * math.pi * i / len(FIELDS) - math.pi / 2
        centers[f] = (850 * math.cos(a), 850 * math.sin(a))
    centers["none"] = (0.0, 0.0)

    nodes, index = [], {}
    for f, members in clusters.items():
        members.sort(key=lambda p: -(p.get("weighted") or {}).get("score", 0))
        cx, cy = centers[f]
        spread = 16 if f == "none" else 7.5
        for i, p in enumerate(members):
            r = spread * math.sqrt(i + 1)
            a = i * 2.399963  # golden angle
            x = cx + r * math.cos(a) + jitter(p["id"], "x") * 14
            y = cy + r * math.sin(a) + jitter(p["id"], "y") * 14
            score = (p.get("weighted") or {}).get("score", 0)
            size = round(1.6 + min(7.0, math.sqrt(students.get(p["id"], 0)) * 1.1
                                   + math.sqrt(score) / 6), 2)
            index[p["id"]] = len(nodes)
            nodes.append([p["id"], p["name"], p.get("name_zh") or "",
                          round(x, 1), round(y, 1), size,
                          FIELDS.index(f) if f in FIELDS else -1,
                          round(score, 1)])

    edges = []
    for e in g.get("advisor_edges", []):
        a, b = index.get(e["advisor"]), index.get(e["student"])
        if a is not None and b is not None and a != b:
            edges.append([a, b, 1])
    co = [e for e in g.get("edges", []) if e.get("weight", 0) >= 4]
    co.sort(key=lambda e: -e["weight"])
    for e in co[:12000]:
        a, b = index.get(e["source"]), index.get(e["target"])
        if a is not None and b is not None and a != b:
            edges.append([a, b, 0])

    out = {"meta": {"persons": len(nodes), "edges": len(edges),
                    "advisor_edges": sum(1 for e in edges if e[2] == 1),
                    "fields": FIELDS,
                    "source_persons": g.get("meta", {}).get("persons")},
           "nodes": nodes, "edges": edges}
    with open(DST, "w", encoding="utf-8") as fh:
        fh.write("window.OVERVIEW=")
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")
    print(f"overview: {len(nodes)} nodes, {len(edges)} edges "
          f"({out['meta']['advisor_edges']} advisor) -> {DST} "
          f"({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
