# 芯谱 Silicon Genealogy

**谁带谁、谁跟谁做、方向往哪走。**
**Who mentored whom, who works with whom, and where the field is heading.**

在线探索 / Live site: <https://ai4icer.github.io/silicon-genealogy/>
（师承文本树 / Advisor text tree: <https://ai4icer.github.io/silicon-genealogy/tree.html>；排名板块 / Rankings: <https://ai4icer.github.io/silicon-genealogy/rankings.html>）

| 入图学者 Scholars | 已证实师承边 Verified mentorship edges | 合作边 Collaboration edges | 入图论文 Papers |
|---:|---:|---:|---:|
| **8,566** | **2,944** | **40,134** | **3,475**（种子 seed 1,295 + 补充 extra 2,218，查重/别名合并后入图） |

每条师承边都带证据链接；抽检 50 条关系，50/50 可溯源。中文名仅在有公开证据时填写（当前 761 条证据记录（含知名学者通行译名 18，译名标「译」与本名区分；中文界面优先显示、支持中文搜索）。1,642 条中英简介（导师端点全量 + ≥2 篇学者全量，≥2 篇覆盖 1,110/1,110），领域标签含 rfid/rfic/trx（50/596/577 人，搜索 rf/rfic/RFID/TRX/transceiver/收发机互通）；人物卡带顶会顶刊库内计数（分 venue+一作/通讯）、角色加权分构成（venue 权重 T1=10…T6=1 × 作者角色系数：通讯/一作 1.0、共同一作/共同通讯 0.8、第二作者 0.5、其他 0.3，公开分档表见 docs/data-model.md）、带来源的 h-index（定版 27 人）与 Google 学术检索跳转链接；领域标签只标有证据者（pll 1,168 人，无证据为空标签）。站点另有两人距离/共同祖先查询（师承图 BFS）、[师承树](https://ai4icer.github.io/silicon-genealogy/tree.html)（世代分层、学生按毕业年份时序、折叠/搜索定位）与[排名板块](https://ai4icer.github.io/silicon-genealogy/rankings.html)（角色加权分/近五年加权/一作通讯加权/通讯加权/顶会顶刊计数/近五年活跃/学生数/一作/通讯/h-index 多榜单，十二领域+未标注筛选；库内覆盖口径，非全生涯记录、非学术质量排名）。
Every mentorship edge carries an evidence link; in a spot check of 50
relations, 50/50 traced back to a source. Chinese names are shown only
where a public source verifies them (761 evidence records, including 18 established transliterations of well-known scholars, marked 译).
1,642 bilingual bios (all advisor endpoints plus every scholar with
>=2 in-library papers, 1,110/1,110 covered);
field tags include rfid/rfic/trx (50/596/577 people;
rf/rfic/RFID/TRX/transceiver search aliases). Profile cards show top-venue counts within this library
(per-venue, first/last-author split), a venue-weighted score with tier
breakdown (public T1=10…T6=1 table, see docs/data-model.md), sourced
h-index values (27 scholars) and a Google Scholar search
link; field tags are evidence-based only (pll: 1,168 people, otherwise
unlabeled). The site also offers advisor-graph distance / common-ancestor
queries, an [advisor tree](https://ai4icer.github.io/silicon-genealogy/tree.html)
(layered by generation, students in graduation-year order, collapsible
with search-to-locate) and a [rankings board](https://ai4icer.github.io/silicon-genealogy/rankings.html)
(weighted / recent-weighted / first-last-weighted / top-venue counts /
recent activity / students / first-author / last-author / h-index,
filterable by twelve fields plus unlabeled; in-library coverage, not a
full publication record, not a quality ranking).

## 这是什么 / What this is

芯谱是一张 IC 设计领域的学术谱系图：以公开论文与公开资料为据，
梳理学者之间的师承关系与合作关系，并呈现各研究方向的传承与演进。
它为准备申请研究生的同学提供一张可查证的地图——在选择导师之前，
先看清一个课题组从哪里来、与谁相连、正在往哪个方向走。
当前覆盖全 IC 设计（模拟/RF/ADC/电源/SerDes/数字/EDA/器件），种子源于 PLL/VCO 调研库，二期已扩至模拟/RF 全域（Berkeley Gray/Meyer、Stanford Murmann/Wooley、MIT、Columbia Tsividis、Georgia Tech/UCSD/UT Dallas/Caltech、中国六校等批次），第二批续扩 ADC 专线、电源管理与 SerDes/高速接口（UT Austin、TU Delft、Oregon State、Virginia Tech CPES、Berkeley Sanders、Toronto ISL 等），人物带 pll/analog/rf/adc/power/serdes 领域标签。三期第一批再扩数字/VLSI、EDA 与器件/工艺（Berkeley Wawrzynek/Asanović/Brayton/Sangiovanni-Vincentelli/Hu、Stanford Dally/Wong、UCLA Cong、UT Austin Pan、Georgia Tech Lim/Cressler、清华 NICS/喻文健组、北大器件组等），新增 digital/eda/device 标签。三期第二批定向补全 Horowitz/Olukotun、UIUC EDA（Deming Chen/Martin Wong/Rutenbar）、器件（Pop/Palacios/Klimeck/Ye/Lundstrom、清华器件组）与 Laskar/Tentzeris/Rebeiz 余者。三期第三批续补 Rutenbar CMU 期、Martin Wong 余者、UCLA Ken Yang、Georgia Tech 数字组、Palacios/Klimeck 缺口与 Kinget 本人导师边（Steyaert）。TRX 批次新增收发机领域标签与近五年顶会顶刊活跃组（Michigan WICS、UCSD/UCSB Buckwalter、KU Leuven Reynaert、TU Delft、Twente、Pavia、清华池保勇/陈文华、港科大、东工大 Okada 等），师承边 +268。

Silicon Genealogy is an academic genealogy map of integrated-circuit
design. Built from published papers and public records, it traces
mentorship and collaboration among researchers and shows how research
directions are inherited and evolve. For students preparing for graduate
school, it offers a verifiable map: before choosing an advisor, see where
a group comes from, whom it connects to, and where it is heading.
Coverage spans all of IC design (analog/RF/ADC/power/SerDes/digital/EDA/devices), seeded from a PLL/VCO survey and extended through analog/RF (Berkeley Gray/Meyer, Stanford Murmann/Wooley, MIT, Columbia Tsividis, Georgia Tech/UCSD/UT Dallas/Caltech, and six Chinese universities) and beyond, with evidence-based field tags per person.

## 与 SiliconPath 的分工 / How it relates to SiliconPath

- **[SiliconPath](https://github.com/ai4icer/siliconpath)** 回答「学什么」——芯片设计的知识路径。
- **芯谱** 回答「跟谁学、在哪个圈子」——学术谱系与研究共同体。

两者互为补充：一边是知识的地图，一边是人的地图。

- **SiliconPath** answers *what to learn* — the knowledge path of chip design.
- **Silicon Genealogy** answers *whom to learn from, and in which community*.

## 编辑方针 / Editorial principles

- **Evidence first / Publication after review**：先有证据，再经审阅，才发布；
  无出处的师承关系不入图。师承边标注置信等级（L1 已证实 / L2 推断候选），
  推断候选明确标注、不冒充事实。
- **精选实质分支，非排名**：呈现有实质传承、后代可验证的分支；
  本站不是排名、不是完整名单，入图与否不构成任何评价。
- **中性呈现**：只陈述可查证的公开学术信息，不收匿名评价；加权分/h-index 为带口径与来源的库内覆盖指标，非质量排名。
- **争议先隐藏后核查**：收到有依据的异议后 48 小时内先隐藏该条，再核查定夺。
- **更正通道**：发现错误或缺失，欢迎按 [docs/contributing.md](docs/contributing.md)
  通过 issue 提交更正并附证据链接。

- **Evidence first / Publication after review**: no mentorship claim enters
  the graph without a source, and nothing is published before review.
- **Curated branches, not rankings**: substantive, verifiable lineages only.
- **Neutral presentation**: verifiable facts only, no anonymous reviews; weighted scores and h-index are in-library coverage metrics with stated method and sources, not quality rankings.
- **Disputed entries are hidden pending verification** (within 48 hours).
- **Corrections welcome**: open an issue with an evidence link.

## 贡献三步 / Contributing in three steps

1. **提议并附证据**：通过 issue 提出新增/更正，附公开证据链接
   （学位论文页、导师主页毕业生名单、本人 CV、机构官方页面）。
2. **审阅核查**：维护者核对证据与关系表述，标注置信等级。
3. **合并发布**：审阅通过后合并入图，保留证据链接供任何人复查。

1. **Propose with evidence** via an issue with a public evidence link.
2. **Review**: maintainers verify the source and the stated relation.
3. **Publish**: once approved, the entry joins the graph with its evidence link.

## 结构 / Layout

- `site/` — 静态站点（搜索 → 局部谱系图 → 人物卡，中英切换，无外部依赖；
  `tree.html` 为交互式师承树，文本版见 `docs/text-tree.md`）
- `data/` — `graph.json` / `stats.json` / `advisor_edges.csv`（已证实师承，人工审核）
  / `advisor_candidates.csv`（算法候选，仅供核查队列）
- `scripts/` — 数据流水线：种子论文 → OpenAIRE/Crossref/OpenAlex 补全作者 → 图数据
- `docs/` — 数据模型、贡献与更正流程、核查日志、缺失清单、参考项目

## 本地运行 / Run locally

```bash
python3 -m http.server 8000 --directory site   # 打开 http://localhost:8000
# 也可直接打开 site/index.html（数据内嵌于 graph-data.js）
python3 scripts/build_graph.py build           # 重新生成图数据
python3 scripts/build_graph.py candidates      # 重新生成师承候选队列
```

节点展开渲染实测（Node DOM-stub 计算口径，不含浏览器绘制）：
最高度中心 20 个 × 5 轮共 100 次，avg 0.59ms / p95 1.11ms / max 1.84ms；
图数据解析 avg 24ms。目标 <800ms。

## 许可 / License

- 代码 Code: [MIT](LICENSE)
- 数据 Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，引用请注明来源。
- 论文元数据来自 Crossref / OpenAlex / OpenAIRE 等开放源。
