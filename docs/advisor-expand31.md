# 扩批31 师承边（+104 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand31.csv`（104 边，列同
`advisor_edges_expand30.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD d58f1a4；并行批次文件未触碰。

口径：沿用 expand7–30——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。

取表说明：expand30 留置 Berkeley 未用整表可入 316 条，本批取其中
规模最大的五张整表全入（Domenico Ferrari 40 + T. Kenneth
Gustafson 24 + Raluca Ada Popa 14 + Benjamin Recht 13 +
Björn Hartmann 13 = 104 条），查重剔除 0 条，实际入边 104 条
（目标 +100 已达）。五位导师此前作导师均为 0 边、作学生亦无既有边，
图内均无同名记录。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Domenico Ferrari」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ferrari.html | 40 条（1972–2000） | 40 | expand30 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - T. Kenneth Gustafson」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/gustafson.html | 24 条（1971–2005） | 24 | expand30 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Raluca Ada Popa」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ralucap.html | 14 条（2019–2026） | 14 | expand30 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Benjamin Recht」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/brecht.html | 13 条（2019–2026） | 13 | expand30 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Björn Hartmann」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hartmann.html | 13 条（2016–2026） | 13 | expand30 留置未用表 |

合计整表 104 条、入边 104 条，全部 phd，年份 1971–2026，学位
机构均为 University of California, Berkeley。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 6,196 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：整表 104 条中重复既有边
  0 条；页内重复 0 条。入边 104，内部重复 0，与既有边重叠 0。
- 本批内共同指导（同一学生本批两张整表同题同年）：0 名。
- 本批学生此前已有另一导师边：20 名。其中 18 名为同年共同指导
  另一半边——Stuart Sechrest（Ferrari 表 1988，既有 George L.
  Turin 1988）、Mordehai Heiblum（Gustafson 表 1978，既有 John R.
  Whinnery 1978）、Shih Yuan Wang（Gustafson 表 1977，既有 John R.
  Whinnery 1977）、Devesh Rathee（Popa 表 2026，既有 Dawn Song
  2026）、Jean-Luc Watson（Popa 表 2024，既有 Prabal Dutta 2024）、
  Emma Dauterman（Popa 表 2024，既有 Ion Stoica 2024）、Sam Kumar
  （Popa 表 2023，既有 David E. Culler 2023）、Ankur Dave（Popa 表
  2020，既有 Ion Stoica 2020）、Wenting Zheng（Popa 表 2020，既有
  Ion Stoica 2020）、Michael P Andersen（Popa 表 2019，既有 David E.
  Culler 2019）、Paula Gradu（Recht 表 2026，既有 Michael I. Jordan
  2026）、Esther Rolf（Recht 表 2022，既有 Michael I. Jordan 2022）、
  Max Simchowitz（Recht 表 2021，既有 Michael I. Jordan 2021）、
  Horia Mania（Recht 表 2020，既有 Michael I. Jordan 2020）、
  Orianna DeMasi（Recht 表 2019，既有 James Demmel 2019）、Rebecca
  Roelofs（Recht 表 2019，既有 James Demmel 2019）、Richard Lin
  （Hartmann 表 2021，既有 Elad Alon 2021）、Andrew Head（Hartmann
  表 2020，既有 Marti Hearst 2020）。另 2 名年份不一致、疑同名异人，
  合并时勿凭姓名直接并入既有节点，须按本批 Berkeley 学位记录另建
  或核身份：Amit Gupta（Ferrari 表 1995，既有 William J. Dally
  2007）、Hui Zhang（Ferrari 表 1993，既有 Jan M. Rabaey 2004）。
  其余 84 条边对应学生此前无任何既有导师边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确匹配，图内
  17,963 人）：21 名学生图内已有同名节点——上述 20 名既有导师边
  学生全部在图内（Hui Zhang paper_count 1、其余 19 名 0），另有
  Wei Mao（Gustafson 表 2005，paper_count 3）图内有同名节点但此前
  无导师边，系常见名，合并时按本批 Berkeley 学位记录核身份、勿凭
  姓名直接并入。五位导师图内均无同名记录；其余学生图内无同名记录。

## 抽检说明

- 5 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数与 expand30 留置数字
  逐一相符（40/24/14/13/13）；每页条目段题名/姓名年份严格交替、
  无未解析条目段落（带年份条目段数与解析条数相等）。
- 脚本逐条回核：104/104 条 evidence_note 所引论文题、学生名、
  [年份] 与整表标题均在对应来源页原文中逐字命中。抽检准确率
  自查：逐条核标题行与条目段，104/104 无误。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 slug 216 张，已用 158 张、未用 58 张；本轮逐张
  抓未用 58 张复核规模与查重，可入合计仍为 316 条（与 expand30
  一致），本批取 5 张 104 条后余可入 212 条（见下）。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 未用整表余部**（本轮逐张 curl 复核标题行、条目数
  与查重，均为整表可入，合计可入 212 条、48 张表）：Yun S. Song
  13、Lawrence A. Rowe 11、Moritz Hardt 10、Alan J. Smith 10、
  Anthony D. Joseph 9、Prasad Raghavendra 9、William J. Welch 9、
  Jiantao Jiao 8、Jacob Steinhardt 8、Allan J. Lichtenberg 8、
  Nir Yosef 8、James O'Brien 8、Eric Paulos 7、Sanjam Garg 7、
  Gopala Krishna Anumanchipalli 6、Charles Susskind 6、Aram J.
  Thomasian 6，其余 31 张各 ≤5 条合计 69 条（完整清单按 slug：
  aditik 2、adityagp 3、alexch 5、aligh 1、aydin 5、bachrach 5、
  baolshausen 5、borgs 1、colella 1、cwfletcher 1、denero 1、
  derenzo 1、emmapierson 1、grisha 1、hfarid 1、jasondlee 1、
  jrk 3、listgarten 5、marsden 1、minilek 4、ncrooks 1、nika 3、
  nilah 3、parekh 1、rabebe 2、schasins 1、sojoudi 5、stavros 2、
  sturmfels 1、venkatg 1、yala 1）。下一续跑点建议：expand32 取
  Song 13 + Rowe 11 + Hardt 10 + Smith 10 + Joseph 9 +
  Raghavendra 9 + Welch 9 + Jiao 8 + Steinhardt 8 + Lichtenberg 8 +
  Yosef 8 + O'Brien 8 = 111 条整表组合；其后 Berkeley 余部约
  101 条（Paulos 7 + Garg 7 + 三张 6 条表 18 + 31 张小表 69），
  接近一张 +100 批的下限，再往后须转 Caltech EE Alumni 等其他
  整表来源。
- **Elad Alon / Bernhard Boser / Clark Nguyen / Borivoje
  Nikolic / Rikky Muller（Berkeley）**：本轮复核整表仍逐对全
  重复（25/21/15/44/9 条可入 0），勿再取。
- **Roger Howe（Berkeley）**（expand10–30 留置）：Faculty
  索引中无 howe 整表页，仍未定位其整表，未单独收边。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：五张整表由 expand30 留置清单直接定位，逐页亲自打开
核措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组
找线索（实际模型/token：无）。
