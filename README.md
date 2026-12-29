# 芯谱 Silicon Genealogy

> 谁带谁、谁跟谁做、方向往哪走。/ Who mentored whom, who works with whom, and where the field is heading.

一张可点击的 IC 学术谱系图：师承为骨、合作为脉、方向与去向为肉，
帮申研同学在选导师前看清一个课题组的真实结构。
An explorable academic genealogy of the IC design community — advisor lineage,
co-authorship, research directions and graduate destinations — built to help
prospective graduate students understand how research groups actually work.

状态 / Status: MVP 第一切片，私有打磨中，PLL/VCO 圈。Private MVP slice, PLL/VCO circle.

## 编辑方针 / Editorial policy

- **精选实质分支，非排名**：优先收录有实质学术分支、后代可验证的谱系；
  本站不是排名、不是完整名单，入图与否不构成任何评价。
  Curated for substantive, verifiable branches. Not a ranking, not a complete list.
- **中性呈现**：只呈现可核查的公开学术信息（论文、机构、师承证据、去向）；
  不做导师打分、不收匿名评价、不给任何人贴负面标签。
  Neutral, verifiable public academic information only. No scores, no anonymous reviews.
- **每条边有证据**：师承边标注置信等级（L1 已证实 / L2 推断候选）与证据链接；
  推断候选明确标注，不冒充事实。
- **更正通道**：发现归属错误或希望补充/移除自己的条目，请按
  [docs/contributing.md](docs/contributing.md) 提交；争议条目先隐藏、后核查（48 小时内）。
  Corrections welcome; disputed entries are hidden first, then verified.

## 结构 / Layout

- `data/` — graph.json / stats.json / advisor_edges.csv（已证实师承，人工审核）
  / advisor_candidates.csv（算法候选，仅供核查队列）
- `scripts/build_graph.py` — 数据流水线：种子论文 → OpenAIRE/Crossref/OpenAlex 补全作者 → 图数据
- `site/index.html` — 静态原型（搜索 → 局部合作图 → 人物卡，中英切换，无外部依赖）
- `docs/` — 数据模型、贡献与更正流程、参考项目

## 本地运行 / Run locally

```bash
python3 scripts/build_graph.py fetch --limit 450   # 补全作者（缓存断点续跑）
python3 scripts/build_graph.py build               # 生成 graph.json 与站点数据
python3 scripts/build_graph.py candidates          # 生成师承候选队列
python3 -m http.server 8000 --directory site       # 打开 http://localhost:8000
# 也可直接双击 site/index.html（数据内嵌于 graph-data.js）
```

## 许可 / License

代码 MIT（见 LICENSE）；数据 CC BY 4.0，引用请注明来源。
论文元数据来自 Crossref / OpenAlex 等开放源。
