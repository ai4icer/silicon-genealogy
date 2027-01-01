# 扩批29 师承边（+107 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand29.csv`（107 边，列同
`advisor_edges_expand28.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD bc19e2c；并行批次文件未触碰。

口径：沿用 expand7–28——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。

取表说明：expand28 留置十一表整表全入（Michael Gastpar 8 + Jose M.
Carmena 7 + David Attwood 7 + Thomas Courtade 6 + Chunlei Liu 5 +
Alvin Cheung 4 + Alexandra von Meier 4 + Steven Conolly 2 +
Jun-Chau Chien 2 + Irene Chen 1 + Nilou Salehi 1 = 47 条）+
Berkeley Faculty 索引未用整表中 IC/EE 相关三表整表全入（Donald O.
Pederson 32，EDA/SPICE 与模拟电路 CAD；Kenneth K. Mei 25，
电磁场/微波天线；Boubacar Kanté 7，光子学/硅光器件）= 整表条目
111 条；查重剔除 4 条（见下），实际入边 107 条（目标 +100 已达）。
留置十一表中 Gastpar、Carmena、Attwood、Courtade、Chunlei Liu、
Alvin Cheung、Conolly、Irene Chen、Salehi 此前作导师均为 0 边，
von Meier 此前 2 对、Jun-Chau Chien 此前 1 对（即查重剔除的对应
对）；Pederson 此前仅 1 对散边（查重剔除的 Bruce A. Wooley 对），
Mei、Kanté 此前作导师均为 0 边。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Michael Gastpar」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/gastpar.html | 8 条（2008–2013） | 8 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Jose M. Carmena」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/carmena.html | 7 条（2010–2022） | 7 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - David Attwood」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/attwood.html | 7 条（1994–2011） | 7 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Thomas Courtade」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/courtade.html | 6 条（2020–2026） | 6 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Chunlei Liu」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/chunleiliu.html | 5 条（2021–2025） | 5 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Alvin Cheung」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/akcheung.html | 4 条（2025–2026） | 4 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Alexandra von Meier」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/vonmeier.html | 4 条（2020–2022） | 2 | expand28 留置表；查重剔除 2 条 |
| UC Berkeley EECS「Ph.D. Dissertations - Steven Conolly」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sconolly.html | 2 条（2023–2025） | 2 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Jun-Chau Chien」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jcchien.html | 2 条（2025–2026） | 1 | expand28 留置表；查重剔除 1 条 |
| UC Berkeley EECS「Ph.D. Dissertations - Irene Chen」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/iychen.html | 1 条（2025） | 1 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Nilou Salehi」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/nsalehi.html | 1 条（2023） | 1 | expand28 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Donald O. Pederson」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/pederson.html | 32 条（1957–1990） | 31 | 索引未用表，EDA/模拟电路 CAD；查重剔除 1 条 |
| UC Berkeley EECS「Ph.D. Dissertations - Kenneth K. Mei」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/mei.html | 25 条（1966–1992） | 25 | 索引未用表，电磁场/微波 |
| UC Berkeley EECS「Ph.D. Dissertations - Boubacar Kanté」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bkante.html | 7 条（2022–2026） | 7 | 索引未用表，光子学/硅光 |

合计整表 111 条、入边 107 条，全部 phd，年份 1957–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–28 已覆盖整表均未再用；Elad Alon 整表
（elad.html，25 条）本轮复核仍 25 条与既有边逐对全重复，未再收边
（同类全重复未用表另有 Bernhard Boser 21、Clark Nguyen 15、
Borivoje Nikolic 44、Rikky Muller 9，均已由其他证据入边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,977 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：整表 111 条中重复既有边
  4 条——Jaimie Swartz–Alexandra von Meier（2022，主表已有
  co-advised 边）、Kyle Brady–Alexandra von Meier（2020，主表
  已有 co-advised 边）、Antroy Roy Chowdhury–Jun-Chau Chien
  （2025，主表已有 co-advised 边）、Bruce A. Wooley–Donald O.
  Pederson（1970，主表已有 phd 边）；页内重复 0 条。剔除后
  入边 107，内部重复 0，与既有边重叠 0。
- 本批内共同指导（同一学生本批两张整表同题同年）：1 名——
  Kelvin So（2013，Gastpar 表与 Carmena 表同题，两边均入）。
- 本批学生此前已有另一导师边（多为同年共同指导另一半边）：
  14 名——Gastpar 表 2 名：Nebojsa Milosavljevic（既有 Kannan
  Ramchandran，2013）、Krish Eswaran（既有 Kannan
  Ramchandran，2009）；Carmena 表 1 名：Subramaniam
  Venkatraman（既有 Kristofer S. J. Pister，2010）；Courtade
  表 3 名：Yigit Efe Erginbas（既有 Kannan Ramchandran，
  2026）、Vipul Gupta（既有 Kannan Ramchandran，2021）、
  Ashwin Pananjady Martin（既有 Martin Wainwright，2020）；
  Alvin Cheung 表 2 名：Sahil Bhatia（既有 Sanjit A. Seshia，
  2026）、Shadaj Laddad（既有 Joseph M. Hellerstein，2025）；
  von Meier 表 2 名：Keith Moffat（既有 Claire J. Tomlin，
  2022）、Mohini Bariya（既有 Kannan Ramchandran，2021）；
  Jun-Chau Chien 表 1 名：Wahid Rahman（既有 Vladimir
  Stojanovic，2026 同年；另有 Ali Sheikholeslami，2017，
  年份不同）；Irene Chen 表 1 名：Jichan Chung（既有 Kannan
  Ramchandran，2025）；Pederson 表 2 名：Bing J. Sheu（既有
  Chenming Hu，1985）、Garth H. Wilson（既有 Charles A.
  Desoer，1962）。其余 93 条边对应学生此前无任何既有导师边
  （归一化精确匹配；Kelvin So 两条均在此列）。
- 十四位导师中仅 Jun-Chau Chien 此前有作学生的既有边（既有
  Ali M. Niknejad，2015），其余十三位无；作导师此前边数见
  取表说明。
- 图内同名核查（graph persons 按姓名归一化精确匹配）：18 名
  学生图内已有同名节点——上述 14 名既有导师边学生全部在图内
  （Wahid Rahman paper_count 2、其余 13 名 0），
  另有 4 名学生图内有同名节点但此前无导师边：Paul Botros
  （paper_count 2，Carmena 表 2022）、Kartikeya Mayaram
  （6，Pederson 表 1988）、Andrei Vladimirescu（3，Pederson
  表 1982）、David A. Hodges（0，Pederson 表 1966）；合并时
  并上述节点、勿新建。导师中 Chunlei Liu（paper_count 2）、
  Jun-Chau Chien（22）图内有同名节点，Alexandra von Meier、
  Donald O. Pederson 图内有同名 stub（paper_count 0），其余
  十位导师图内无同名记录；其余学生图内无同名记录。Vipul
  Gupta、Emma Martin 等常见名合并时按本批 Berkeley 学位记录
  处理、勿凭姓名并入他校同名者。

## 抽检说明

- 14 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数与 expand28 留置数字
  逐一相符（8/7/7/6/5/4/4/2/2/1/1）；每页条目段题名/姓名年份
  严格交替、条目段后紧接站点导航、无未解析条目段落。
- 脚本逐条回核：107/107 条 evidence_note 所引论文题、学生名、
  [年份] 与整表标题均在对应来源页原文中逐字命中（整表 111 条
  含查重剔除 4 条亦逐字命中）。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 slug 216 张（href 实测），开工前已用 133 张、
  未用 83 张（脚本核；未用 83 张本轮逐张抓页解析规模与查重，
  含 boser/ctnguyen/elad/nikolic/rikky 五张整表已全重复者，
  本批取 14 张后余未用 69 张）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 未用整表余部**（本轮逐张 curl 复核标题行、条目数
  与查重，均为整表可入，合计可入约 428 条）：IC/EE 相关优先
  ——Felix F. Wu 19 条（wu-f.html，电力系统）、Otto J.M. Smith
  18 条（smith-o.html，控制）、Steven E. Schwarz 17 条
  （schwarz.html，半导体器件）、Arthur R. Bergen 11 条
  （bergen.html，电力）、Martin H. Graham 11 条（graham-m.html）、
  Michael A. Lieberman 10 条（lieberman.html，等离子体/微波）、
  Jaijeet Roychowdhury 4 条（jr.html，EDA）、Sophia Shao 4 条
  （ysshao.html，计算机体系结构/加速器）、Duncan Callaway
  可入 3 条（dcal.html，整表 4、重复 1，电力）、Alp Sipahigil
  1 条（alp.html，量子/光子）；其余多为 CS/统计/应用数学整表
  （Domenico Ferrari 40、T. Kenneth Gustafson 24、Koushik Sen
  14、Raluca Ada Popa 14、Benjamin Recht 13、Björn Hartmann
  13、Yun S. Song 13 等），留 expand30 起按 IC/EE 相关性组合。
- **Elad Alon / Bernhard Boser / Clark Nguyen / Borivoje
  Nikolic / Rikky Muller（Berkeley）**：整表已全入既有边
  （25/21/15/44/9 条逐对全重复），勿再取。
- **Roger Howe（Berkeley）**（expand10–28 留置）：Faculty
  索引中无 howe 整表页，仍未定位其整表，未单独收边。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：十一张留置表由 expand28 留置清单直接定位、补足三表
由 Faculty 索引未用清单按 IC/EE 相关性选定，逐页亲自打开核
措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组
找线索（实际模型/token：无）。
