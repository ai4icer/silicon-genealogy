# 师承扩边 expand3 批次 B（2026-12-31）

产出：`data/advisor_edges_expand3_batchB.csv`，共 **144 条**新边（phd 123 / co-advised 21），
与 `data/advisor_edges.csv`（2,946 边）按 student+advisor 对查重，候选 148 条中剔除主表已有 4 条，
批内无重复。未改主表、未 git 提交。

## 来源整表清单与每源入边数

| 来源整表 | 页面条目 | 入边 | 说明 |
|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Robert W. Brodersen」整表 | 59 | 55 | 剔除主表已有 4：Anantha P. Chandrakasan、Ada S. Y. Poon、Danijela Cabric、Dejan Marko Markovic（co-advised）；补回 Allstot/Kaneshiro 的 Brodersen 共导半边（Gray 半边主表已有）；Mishra 与 Anant Sahai 共导按 co-advised |
| UC Berkeley EECS「Ph.D. Dissertations - Kurt Keutzer」整表 | 26 | 26 | Hooper（与 Sophia Shao）、Sheng Shen（与 Trevor Darrell）、Colorado Reed（与 Trevor Darrell）、Mark Murphy（与 Michael Lustig）按 co-advised，措辞见各边 note |
| UC Berkeley EECS「Ph.D. Dissertations - A. Richard Newton」整表 | 27 | 27 | EDA/CAD 一脉；未查到共导措辞，均为 phd |
| Michigan ECE「Alumni in Academia」2017–2024 段非电路条目 | 40 候选边 | 36 | Advisor/Advisors/Co-advisor 字段逐条核；剔除主表已有 4（Sijia Geng/Jennifer Marley/Michael Fisher→Ian Hiskens、Anna K. Stuhlmacher→Johanna Mathieu）；2017 年前整段（约 2,200 行）未在本批展开，留后续整表批次 |

证据页（均亲自打开核对）：
- https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/brodersen.html
- https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/keutzer.html
- https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/newton.html
- https://ece.engin.umich.edu/alumni/alumni-in-academia/

口径说明：Berkeley faculty 整表页以「Ph.D. Dissertations - <导师>」为归属措辞（与主表既有 341 条 Faculty 页证据同口径）；
共导判定另查年份页 `[advisor: X and Y]` / 学位论文记录 `Advisors:` 字段，查到的 7 条标 co-advised 并在 note 写明共导人，
其余标 phd——faculty 页本身不区分共导，未逐年翻年份页者可能有个别共导未标出，合并时可按年份页复核。
Michigan 页 Jeff/Jeffrey Fessler 两种写法统一为 Jeffrey Fessler 节点，note 保留原文引文。
Shuo-Wei Chen 学生节点用主表名 Mike Shuo-Wei Chen，note 注明原文名。

## 查无整表源（本批未入边，不凑数）

- Andrea Baschirotto：CV 只写「Tutor of >20 PhD thesis (11 running)」，无毕业生名单；Pavia 工业博士项目页只有在读学生 Tutor 表，未入。
- Yuanjin Zheng（NTU）：无 alumni 整表，仅单篇学位论文致谢 supervisor 措辞（如 Lei Qiu、Xiaohua Feng），本批未逐条入。
- 王国兴（上交 BiCASL）：只有招生导师清单与实验室新闻（如刘博晓导师：连勇、王国兴），无毕业生整表。
- 东南大学数字/EDA：只有人才培养简报中的单点导师字段（如陈超导师：吴建辉），无带导师列整表。
- Willy Sansen（KU Leuven）：公开页只给 supervised 63–65 篇博士论文总数，无学生名单整表（Steyaert/Gielen/Silva-Martinez 单点已知，未在本批入）。
- Wooley/Laskar/Tentzeris/Rebeiz 余者、MIT/Stanford/Georgia Tech 整表：本批未展开（Berkeley 其余导师 + Michigan 非电路已达标），仍待后续批次。

## 主要来源构成

Berkeley 三导师整表 108 条（Brodersen 55 / Newton 27 / Keutzer 26）+ Michigan 非电路 36 条
（Lafortune 4、Mingyan Liu 4、Stephen Forrest 4、Jeffrey Fessler 5 等）。
