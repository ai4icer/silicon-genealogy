# 扩批24 师承边（+109 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand24.csv`（109 边，列同
`advisor_edges_expand23.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行批次文件未触碰。

口径：沿用 expand7–23——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Susan L. Graham、
Carlo H. Séquin、Martin Wainwright、Ren Ng、Vern Paxson、Yi Ma、
William M. Kahan、Elwyn R. Berlekamp、Brian A. Barsky（九位此前
在全部批次中作导师均为 0 边）。页上原文照引未改：Kahan 整表
Douglas S. Greer 1989 条目题中「Reconstuctuing」、Yi Ma 整表
Simon Zhai 2025 条目题中「Vision-LanguageFoundationModels:
Limitations,Improvements」连写、Barsky 整表 Anthony D. DeRose
1985 条目题中冒号后双空格。

取表说明：自 expand23「留后续」清单取八张整表整表全入：Susan L.
Graham 27 条（编译器/编程语言；expand23 试 graham.html 404，
本轮自 Faculty 索引重新定位 slug 为 graham-s.html，标题行核为
「Ph.D. Dissertations - Susan L. Graham」）、Carlo H. Séquin 26 条
（图形学/VLSI 版图）、Martin Wainwright 14 条（统计学习）、
Ren Ng 9 条（计算摄影）、Vern Paxson 8 条（网络安全）、Yi Ma
5 条（计算机视觉/机器学习）、William M. Kahan 4 条（数值分析）、
Elwyn R. Berlekamp 3 条（编码/组合博弈），条目数与 expand23
留置数字逐一相符，合计 96 条；不足 100，再自 Berkeley Faculty
索引（216 张）定位此前作导师 0 边的新整表 Brian A. Barsky
13 条（计算机图形学）整表全入，合计 109 条，查重剔除 0，
实际入边 109 条（目标 +100 已达）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Susan L. Graham」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/graham-s.html | 27 条（1973–2006） | 27 | expand23 留置表，slug 自 Faculty 索引重新定位（graham.html 404、graham-s.html 为正表，另有 graham-m.html 勿混）；此前作导师 0 边；含 Marshall Kirk McKusick、Mark N. Wegman、David Francis Bacon |
| UC Berkeley EECS「Ph.D. Dissertations - Carlo H. Séquin」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sequin.html | 26 条（1983–2013） | 26 | expand23 留置表；此前 0 边；含 Seth Jared Teller、Thomas Allen Funkhouser、Richard M. Fujimoto、Emmanuel-Manolis George Katevenis |
| UC Berkeley EECS「Ph.D. Dissertations - Martin Wainwright」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/wainwright.html | 14 条（2008–2025） | 14 | expand23 留置表；此前 0 边；含 John Duchi、Alekh Agarwal、Georgios Alexandros Dimakis |
| UC Berkeley EECS「Ph.D. Dissertations - Ren Ng」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/yirenng.html | 9 条（2018–2026） | 9 | expand23 留置表；此前 0 边；含 Matthew Tancik、Benjamin Mildenhall、Pratul Srinivasan、Lingqi Yan |
| UC Berkeley EECS「Ph.D. Dissertations - Vern Paxson」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/paxson.html | 8 条（2013–2026） | 8 | expand23 留置表；此前 0 边；含 Kurt Thomas、Paul Pearce |
| UC Berkeley EECS「Ph.D. Dissertations - Yi Ma」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/yima.html | 5 条（2020–2026） | 5 | expand23 留置表；此前作导师 0 边（作学生已有 S. Shankar Sastry 2000 边）；含 Haozhi Qi、Yaodong Yu |
| UC Berkeley EECS「Ph.D. Dissertations - William M. Kahan」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/kahan.html | 4 条（1977–1989） | 4 | expand23 留置表；此前 0 边；含 James W. Demmel、Jerome T. Coonen |
| UC Berkeley EECS「Ph.D. Dissertations - Elwyn R. Berlekamp」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/berlekamp.html | 3 条（1974–1991） | 3 | expand23 留置表；此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Brian A. Barsky」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/barsky.html | 13 条（1985–2013） | 13 | 本轮自 Faculty 索引新定位补足整表；此前作导师 0 边；含 Paul S. Heckbert、Anthony D. DeRose |

合计整表 109 条、入边 109 条，全部 phd，年份 1973–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–23 已覆盖的 Berkeley 导师整表及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批九张整表
此前均未整表入过（九位作导师既有边均为 0，已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,437 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 109 条整表条目与既有
  边重复 0；内部重复 0，查重剔除 0，入边 109。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：13 名——Reese Pathak（既有 Michael I. Jordan，
  2025）、Wenlong Mou（既有 Peter Bartlett，2023）、Nihar Shah
  （既有 Kannan Ramchandran，2017）、Yuchen Zhang（既有
  Michael I. Jordan，2016）、Mert Pilanci（既有 Laurent
  El Ghaoui，2016）、John Duchi（既有 Michael I. Jordan，
  2014）、Alekh Agarwal（既有 Peter Bartlett，2012）、Georgios
  Alexandros Dimakis（既有 Kannan Ramchandran，2008）、Julien
  Piet（既有 David Wagner，2026）、Grant Ho（既有 David Wagner，
  2020）、Haozhi Qi（既有 Jitendra Malik，2025）、Simon Zhai
  （既有 Sergey Levine，2025）、Yaodong Yu（既有 Michael I.
  Jordan，2024）。其余 96 名学生此前无任何既有导师边（归一化
  精确匹配）。
- 九位导师中仅 Yi Ma 此前有作学生的既有边（S. Shankar Sastry，
  2000）；其余八位此前无作学生的既有边。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：上述 13 名共同指导学生图内均已有同名 stub 节点
  （paper_count 0），合并时并该节点、勿新建；导师 Yi Ma 图内
  已有同名 stub 节点（paper_count 0），合并时并该节点；其余
  八位导师图内无同名记录。名-姓宽松近名（勿直并）：James W.
  Demmel ~ James Demmel（paper_count 0，疑同一人须复核；James
  Demmel 作导师已有整表边在既有批次）。
- 其余学生图内无同名记录。Frank Li、Yuchen Zhang、Fanny Yang、
  Cecilia Zhang、Grace Kuo、James Andrews 等常见名合并时仍按
  本批 Berkeley 学位记录处理、勿凭姓名并入他校同名者。

## 抽检说明

- 9 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（27+26+14+9+8+5+4+3+13=109 条）；
  每页标题行后条目段题名/姓名年份严格交替、无未解析条目段落。
- Faculty 索引页亲自打开核 slug：索引 216 张，graham-s.html
  与 graham-m.html 并存，Graham 正表为 graham-s；Ren Ng 为
  yirenng.html、Yi Ma 为 yima.html，均以标题行复核。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（本轮自 Faculty 索引候选核查、
  标题行与条目数已 curl 核、此前作导师均为 0 边，留 expand25
  起按整表取）：Sanjit A. Seshia 23 条（seshia.html）、Laura
  Waller 15 条（waller.html）、John D. Kubiatowicz 13 条
  （kubiatowicz.html）、Robert Wilensky 13 条（wilensky.html）、
  Marti Hearst 11 条（hearst.html）、Doug Tygar 10 条
  （tygar.html）、Paul N. Hilfinger 9 条（hilfinger.html）、
  Bin Yu 6 条（binyu.html）、Shafi Goldwasser 4 条
  （goldwasser.html）、Jonathan Shewchuk 4 条（shewchuk.html）、
  Martin Vetterli 4 条（vetterli.html）。索引 216 张中尚有
  数十张未逐张核条目数，后续批次可继续自索引定位（注意
  Elad Alon、Bernhard Boser、Clark Nguyen、Borivoje Nikolic、
  Rikky Muller 等索引内导师此前已有散边，整表取时须逐对
  查重）。
- **Roger Howe（Berkeley）**（expand10–23 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：八张整表由 expand23 留置清单直接定位、补足整表
自 Faculty 索引定位，逐页亲自打开核措辞已达标，事实逐页核、
模型线索不作证据，故无需 research 组找线索（实际模型/token：
无）。
