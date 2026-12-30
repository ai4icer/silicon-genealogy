#!/usr/bin/env python3
"""Generate a text-tree view (SEO/diff friendly) from verified advisor edges.

Reads data/advisor_edges.csv, writes site/tree.html and docs/text-tree.md.
Indentation denotes advisor->student; relation type shown when not phd.
Only verified edges are included.
"""
import csv
import html
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_edges():
    path = ROOT / "data" / "advisor_edges.csv"
    with open(path, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r.get("status") == "verified"]


def load_name_zh():
    path = ROOT / "data" / "name_zh.csv"
    zh = {}
    if path.exists():
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r.get("name") and r.get("name_zh"):
                    z = r["name_zh"].strip()
                    if (r.get("name_zh_type") or "").strip() == "transliteration":
                        z += "（译）"
                    zh[r["name"].strip()] = z
    return zh


def load_bios():
    """学者简介短版（data/bios.csv 的 bio_zh，截断展示；全文与证据见站点人物卡）。"""
    path = ROOT / "data" / "bios.csv"
    bios = {}
    if path.exists():
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r.get("name") and r.get("bio_zh"):
                    b = r["bio_zh"].strip()
                    bios[r["name"].strip()] = b if len(b) <= 64 else b[:63] + "…"
    return bios


def load_venue_tier():
    """顶会顶刊库内计数短版（graph.json venue_tier；口径见 data-model）。"""
    path = ROOT / "data" / "graph.json"
    out = {}
    if path.exists():
        g = json.loads(path.read_text(encoding="utf-8"))
        for p in g.get("persons", []):
            vt = p.get("venue_tier")
            if vt:
                # 同名多节点取计数最大者（消歧 v1 已知局限）
                prev = out.get(p["name"])
                if prev is None or vt["total"] > prev[0]:
                    out[p["name"]] = (vt["total"], f"顶会{vt['conf']}/顶刊{vt['journal']}")
    return {k: v[1] for k, v in out.items()}


def disp(name, zh, bios=None, venue=None):
    z = zh.get(name)
    s = f"{z} ({name})" if z else name
    v = (venue or {}).get(name)
    if v:
        s += f" [{v}]"
    b = (bios or {}).get(name)
    return f"{s} — {b}" if b else s


def build_lines(edges, zh=None, bios=None, venue=None):
    zh = zh or {}
    bios = bios or {}
    children = defaultdict(list)
    students = set()
    for e in edges:
        children[e["advisor"]].append(e)
        students.add(e["student"])
    for v in children.values():
        v.sort(key=lambda e: (e.get("degree_year") or "9999", e["student"]))
    roots = sorted(a for a in children if a not in students)
    lines = []

    def walk(name, depth, seen):
        for e in children.get(name, []):
            rel = "" if e["relation_type"] == "phd" else f" [{e['relation_type']}]"
            year = f" {e['degree_year']}" if e.get("degree_year") else ""
            inst = f" ({e['degree_institution']}{year})" if e.get("degree_institution") else ""
            lines.append(("  " * depth + f"- {disp(e['student'], zh, bios, venue)}{inst}{rel}", e))
            if e["student"] not in seen:
                walk(e["student"], depth + 1, seen | {e["student"]})

    for r in roots:
        lines.append((disp(r, zh, bios, venue), None))
        walk(r, 1, {r})
    return lines


def main():
    edges = load_edges()
    lines = build_lines(edges, load_name_zh(), load_bios(), load_venue_tier())
    md = ["# 芯谱 Silicon Genealogy — 师承文本树", "",
          f"已证实师承边 {len(edges)} 条（每条证据见 data/advisor_edges.csv）。",
          "缩进表示导师→学生；非 phd 关系显式标注。",
          "[顶会X/顶刊Y] 为本库入图论文内的顶会顶刊计数（口径见 docs/data-model.md），非全生涯发表记录。", ""]
    md += [t for t, _ in lines]
    (ROOT / "docs" / "text-tree.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    items = []
    for text, e in lines:
        if e is None:
            items.append(f"<h2>{html.escape(text)}</h2>")
        else:
            depth = (len(text) - len(text.lstrip())) // 2
            label = html.escape(text.strip()[2:])
            items.append(
                f'<div style="margin-left:{depth * 1.5}em">'
                f'<a href="{html.escape(e["evidence_url"])}">{label}</a></div>')
    page = ("<!DOCTYPE html><html lang=\"zh\"><head><meta charset=\"utf-8\">"
            "<title>芯谱 Silicon Genealogy — 师承文本树</title></head><body>"
            f"<h1>芯谱 Silicon Genealogy</h1><p>Verified advisor edges: {len(edges)}. "
            "Indentation denotes advisor to student; links go to evidence.</p>"
            + "\n".join(items) + "</body></html>\n")
    (ROOT / "site" / "tree.html").write_text(page, encoding="utf-8")
    print(f"text tree: {len(edges)} edges, {len(lines)} lines")


if __name__ == "__main__":
    main()
