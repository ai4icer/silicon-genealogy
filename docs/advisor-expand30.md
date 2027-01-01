# 扩批30 师承边（+112 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand30.csv`（112 边，列同
`advisor_edges_expand29.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 3200f4d；并行批次文件未触碰。

口径：沿用 expand7–29——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。

取表说明：expand29 留置 IC/EE 相关十表整表全入（Felix F. Wu 19 +
Otto J.M. Smith 18 + Steven E. Schwarz 17 + Arthur R. Bergen 11 +
Martin H. Graham 11 + Michael A. Lieberman 10 + Jaijeet
Roychowdhury 4 + Sophia Shao 4 + Duncan Callaway 整表 4 +
Alp Sipahigil 1 = 99 条）+ Berkeley Faculty 索引未用 CS 整表一张
整表全入（Koushik Sen 14，软件工程/程序分析）= 整表条目 113 条；
查重剔除 1 条（见下），实际入边 112 条（目标 +100 已达）。
十位留置导师中 Callaway 此前 1 对（即查重剔除的对应对），其余九位
与 Koushik Sen 此前作导师均为 0 边；Felix F. Wu 此前有作学生的
既有边（Charles A. Desoer），其余十位无。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Felix F. Wu」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/wu-f.html | 19 条（1979–2002） | 19 | expand29 留置表，电力系统 |
| UC Berkeley EECS「Ph.D. Dissertations - Otto J.M. Smith」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/smith-o.html | 18 条（1951–1975） | 18 | expand29 留置表，控制 |
| UC Berkeley EECS「Ph.D. Dissertations - Steven E. Schwarz」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/schwarz.html | 17 条（1969–1994） | 17 | expand29 留置表，半导体器件 |
| UC Berkeley EECS「Ph.D. Dissertations - Arthur R. Bergen」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bergen.html | 11 条（1961–1985） | 11 | expand29 留置表，电力 |
| UC Berkeley EECS「Ph.D. Dissertations - Martin H. Graham」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/graham-m.html | 11 条（1969–1987） | 11 | expand29 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Michael A. Lieberman」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/lieberman.html | 10 条（1972–2006） | 10 | expand29 留置表，等离子体/微波 |
| UC Berkeley EECS「Ph.D. Dissertations - Jaijeet Roychowdhury」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jr.html | 4 条（2011–2025） | 4 | expand29 留置表，EDA |
| UC Berkeley EECS「Ph.D. Dissertations - Sophia Shao」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ysshao.html | 4 条（2025–2026） | 4 | expand29 留置表，计算机体系结构/加速器 |
| UC Berkeley EECS「Ph.D. Dissertations - Duncan Callaway」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/dcal.html | 4 条（2022–2026） | 3 | expand29 留置表，电力；查重剔除 1 条 |
| UC Berkeley EECS「Ph.D. Dissertations - Alp Sipahigil」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/alp.html | 1 条（2023） | 1 | expand29 留置表，量子/光子 |
| UC Berkeley EECS「Ph.D. Dissertations - Koushik Sen」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ksen.html | 14 条（2012–2026） | 14 | 索引未用 CS 表，补足至 ≥100 |

合计整表 113 条、入边 112 条，全部 phd，年份 1951–2026，学位
机构均为 University of California, Berkeley。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 6,084 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：整表 113 条中重复既有边
  1 条——Ciaran Roberts–Duncan Callaway（2023，主表已有
  co-advised 边，与 expand29 留置清单「Callaway 可入 3」预告
  一致）；页内重复 0 条。剔除后入边 112，内部重复 0，
  与既有边重叠 0。
- 本批内共同指导（同一学生本批两张整表同题同年）：0 名。
- 本批学生此前已有另一导师边（均为同年共同指导另一半边）：
  7 名——David Boyden Rutledge（Schwarz 表 1980，既有 Kenneth
  K. Mei 1980）、Coleman Hooper（Shao 表 2026，既有 Kurt
  Keutzer 2026）、Seah Kim（Shao 表 2025，既有 Borivoje
  Nikolic 2025）、Sunash Sharma（Callaway 表 2026，既有 Claire
  J. Tomlin 2026）、Gabriel Colon-Reyes（Callaway 表 2025，
  既有 Claire J. Tomlin 2025）、Rodrigo Marti Henriquez Auba
  （Callaway 表 2022，既有 Kameshwar Poolla 2022）、Christos
  Stergiou（Sen 表 2013，既有 Edward A. Lee 2013）。其余
  105 条边对应学生此前无任何既有导师边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确匹配，图内
  17,488 人）：8 名学生图内已有同名节点——上述 7 名既有导师边
  学生全部在图内（Coleman Hooper paper_count 1、Seah Kim 3、
  其余 5 名 0），另有 Sungjin Kim（Lieberman 表 2006，
  paper_count 5）图内有同名节点但此前无导师边，系常见名，
  合并时按本批 Berkeley 学位记录核身份、勿凭姓名直接并入。
  导师中 Duncan Callaway、Felix F. Wu 图内有同名 stub
  （paper_count 0），其余九位导师图内无同名记录；其余学生
  图内无同名记录。

## 抽检说明

- 11 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数与 expand29 留置数字
  逐一相符（19/18/17/11/11/10/4/4/4/1，Koushik Sen 表 14）；
  每页条目段题名/姓名年份严格交替、无未解析条目段落。
- 脚本逐条回核：112/112 条 evidence_note 所引论文题、学生名、
  [年份] 与整表标题均在对应来源页原文中逐字命中（整表 113 条
  含查重剔除 1 条亦逐字命中）。抽检准确率自查：逐条核标题行
  与条目段，112/112 无误。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 slug 216 张，本批取 11 张后余未用 58 张
  （脚本核：全部 advisor_edges*.csv 的 evidence_url 已覆盖
  索引 slug 158 张）；未用 58 张本轮逐张抓页解析规模与查重，
  可入合计 316 条（见下）。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 未用整表余部**（本轮逐张 curl 复核标题行、条目数
  与查重，均为整表可入，合计可入 316 条）：多为 CS/统计/应用
  数学整表——Domenico Ferrari 40、T. Kenneth Gustafson 24、
  Raluca Ada Popa 14、Benjamin Recht 13、Björn Hartmann 13、
  Yun S. Song 13、Lawrence A. Rowe 11、Moritz Hardt 10、
  Alan J. Smith 10、Anthony D. Joseph 9、Prasad Raghavendra 9、
  William J. Welch 9、Jiantao Jiao 8、Jacob Steinhardt 8、
  Allan J. Lichtenberg 8、Nir Yosef 8、James O'Brien 8、
  Eric Paulos 7、Sanjam Garg 7，其余 34 张各 ≤6 条合计 87 条
  （完整清单按 slug：aditik 2、adityagp 3、alexch 5、aligh 1、
  aydin 5、bachrach 5、baolshausen 5、borgs 1、colella 1、
  cwfletcher 1、denero 1、derenzo 1、emmapierson 1、gopala 6、
  grisha 1、hfarid 1、jasondlee 1、jrk 3、listgarten 5、
  marsden 1、minilek 4、ncrooks 1、nika 3、nilah 3、parekh 1、
  rabebe 2、schasins 1、sojoudi 5、stavros 2、sturmfels 1、
  susskind 6、thomasian 6、venkatg 1、yala 1），
  留 expand31 起组合。
- **Elad Alon / Bernhard Boser / Clark Nguyen / Borivoje
  Nikolic / Rikky Muller（Berkeley）**：本轮复核整表仍逐对全
  重复（25/21/15/44/9 条可入 0），勿再取。
- **Roger Howe（Berkeley）**（expand10–29 留置）：Faculty
  索引中无 howe 整表页，仍未定位其整表，未单独收边。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：十张留置表由 expand29 留置清单直接定位、补足一表由
Faculty 索引未用清单选定，逐页亲自打开核措辞已达标，事实逐页核、
模型线索不作证据，故无需 research 组找线索（实际模型/token：无）。
