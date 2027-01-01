# 扩批32 师承边（+109 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand32.csv`（109 边，列同
`advisor_edges_expand31.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 4b13fb1；并行批次文件
（bios_expand32 等）未触碰。

口径：沿用 expand7–31——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。

取表说明：按 expand31 建议组合取 Berkeley 未用整表 12 张
（Yun S. Song 13 + Lawrence A. Rowe 11 + Moritz Hardt 10 +
Alan J. Smith 10 + Anthony D. Joseph 9 + Prasad Raghavendra 9 +
William J. Welch 9 + Jiantao Jiao 8 + Jacob Steinhardt 8 +
Allan J. Lichtenberg 8 + Nir Yosef 8 + James O'Brien 8 = 111 条），
slug 从 Faculty 索引页核（见下表）。其中 2 条为页内重复条目
（同一学生-导师-题名-年份在同一整表出现两次、TechRpt 编号不同），
剔除后实际入边 109 条（目标 +100 已达）：Moritz Hardt 表
Chloe Hsu 2023 重复 1 条（入 9）、Nir Yosef 表 Ruchir Rastogi
2026 重复 1 条（入 7），其余十表全入。十二位导师此前作导师
均为 0 边、作学生亦无既有边，图内均无同名记录。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Yun S. Song」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/yssong.html | 13 条（2010–2026） | 13 | expand31 留置未用表；slug yssong（song 为另一导师表） |
| UC Berkeley EECS「Ph.D. Dissertations - Lawrence A. Rowe」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/rowe.html | 11 条（1982–2001） | 11 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Moritz Hardt」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/mhardt.html | 10 条（2022–2025） | 9 | 页内重复 Chloe Hsu 2023 剔 1 |
| UC Berkeley EECS「Ph.D. Dissertations - Alan J. Smith」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/smith-a.html | 10 条（1979–2002） | 10 | slug smith-a（smith-o 为另一导师表） |
| UC Berkeley EECS「Ph.D. Dissertations - Anthony D. Joseph」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/joseph.html | 9 条（2003–2021） | 9 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Prasad Raghavendra」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/praghavendra.html | 9 条（2015–2026） | 9 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - William J. Welch」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/welch.html | 9 条（1964–2007） | 9 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Jiantao Jiao」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jiantao.html | 8 条（2022–2026） | 8 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Jacob Steinhardt」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jsteinhardt.html | 8 条（2022–2026） | 8 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Allan J. Lichtenberg」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/lichtenberg.html | 8 条（1961–1991） | 8 | expand31 留置未用表 |
| UC Berkeley EECS「Ph.D. Dissertations - Nir Yosef」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/niryosef.html | 8 条（2018–2026） | 7 | 页内重复 Ruchir Rastogi 2026 剔 1 |
| UC Berkeley EECS「Ph.D. Dissertations - James O'Brien」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/obrien.html | 8 条（2006–2020） | 8 | expand31 留置未用表 |

合计整表 111 条、入边 109 条，全部 phd，年份 1961–2026，学位
机构均为 University of California, Berkeley。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 6,300 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：整表 111 条中重复既有边
  0 条；页内重复 2 条（见上，Chloe Hsu / Ruchir Rastogi 各 1）。
  入边 109，内部重复 0（剔后），与既有边重叠 0。
- 本批内共同指导（同一学生本批两张整表同题同年）：3 名——
  Sebastian Prillo（Song + Yosef，2026）、Frances Ding
  （Hardt + Steinhardt，2024）、Alyssa Morrow（Joseph + Yosef，
  2021），两边均入（共同指导另一半边）。
- 本批学生此前已有另一导师边：28 名，全部为同年共同指导另一半边
  （年份与本批一致，无年份不一致的疑同名异人）：Junming Yin
  （Song 表 2010，既有 Michael I. Jordan 2010）、Juan Perdomo
  （Hardt 表 2023，既有 Peter Bartlett 2023）、Tijana Zrnic
  （Hardt 表 2023，既有 Michael I. Jordan 2023）、Yu Sun
  （Hardt 表 2023，既有 Alexei A. Efros 2023）、Smitha Milli
  （Hardt 表 2022，既有 Anca Dragan 2022）、Lydia Liu（Hardt 表
  2022，既有 Michael I. Jordan 2022）、Mark Donald Hill
  （Smith 表 1987，既有 David A. Patterson 1987）、Frank
  Nothaft（Joseph 表 2017，既有 David A. Patterson 2017）、
  Alex Kantchelian（Joseph 表 2016，既有 Doug Tygar 2016）、
  Bradley Miller（Joseph 表 2015，既有 Doug Tygar 2015）、
  David Wu（Raghavendra 表 2026，既有 Anant Sahai 2026）、
  Pasin Manurangsi（Raghavendra 表 2019，既有 Luca Trevisan
  2019）、Tselil Schramm（Raghavendra 表 2017，既有 Satish Rao
  2017）、Baihe Huang（Jiao 表 2026，既有 Michael I. Jordan
  2026）、Druv Pai（Jiao 表 2026，既有 Yi Ma 2026）、Hanlin Zhu
  （Jiao 表 2026，既有 Stuart J. Russell 2026）、Nived
  Rajaraman（Jiao 表 2025，既有 Kannan Ramchandran 2025）、
  Tianhao Wu（Jiao 表 2025，既有 Kannan Ramchandran 2025）、
  Banghua Zhu（Jiao 表 2025，既有 Michael I. Jordan 2025）、
  Paria Rashidinejad（Jiao 表 2022，既有 Stuart J. Russell
  2022）、Ruiqi Zhong（Steinhardt 表 2025，既有 Dan Klein
  2025）、Erik Jones（Steinhardt 表 2025，既有 Anca Dragan
  2025）、Meena Jagadeesan（Steinhardt 表 2025，既有 Michael
  I. Jordan 2025）、Alexander Wei（Steinhardt 表 2023，既有
  Michael I. Jordan 2023）、Daniel Hendrycks（Steinhardt 表
  2022，既有 Dawn Song 2022）、Romain Lopez（Yosef 表 2021，
  既有 Michael I. Jordan 2021）、Tolga Gokce Goktekin
  （O'Brien 表 2011，既有 S. Shankar Sastry 2011）、Bryan
  Matthew Klingner（O'Brien 表 2008，既有 Jonathan Shewchuk
  2008）。其余 81 条边对应学生此前无任何既有导师边（归一化
  精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确匹配，图内
  18,140 人）：28 名学生图内已有同名节点，即上述 28 名既有
  导师边学生，全部为 paper_count 0 的 stub 节点（系既有边
  生成），无额外同名节点；其中 Yu Sun、David Wu、Lydia Liu
  为常见名，合并时按同年 Berkeley 学位记录对齐 stub、勿凭
  姓名并入其他同名真实学者节点。十二位导师图内均无同名记录；
  其余学生图内无同名记录。

## 抽检说明

- 12 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核，与目标导师逐一相符（slug
  yssong/rowe/mhardt/smith-a/joseph/praghavendra/welch/
  jiantao/jsteinhardt/lichtenberg/niryosef/obrien）；条目数与
  expand31 留置数字逐一相符（13/11/10/10/9/9/9/8/8/8/8/8）；
  每页条目段题名/姓名年份严格交替、无未解析条目段落。
- 脚本逐条回核：109/109 条 evidence_note 所引论文题、学生名、
  [年份] 与整表标题均在对应来源页原文（HTML 反转义后）中
  逐字命中。抽检准确率自查：逐条核标题行与条目段，109/109 无误。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 slug 216 张；本轮另逐张抓 Berkeley 余部
  36 张可入表复核（见下）。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 未用整表余部**（本轮逐张 curl 复核标题行、条目数
  与查重，均为整表可入，合计条目 101、去页内重复后可入
  98 条、36 张表；expand31 估 101 条，未计页内重复）：
  Eric Paulos 7、Sanjam Garg 7、Charles Susskind 6、Aram J.
  Thomasian 6、Gopala Krishna Anumanchipalli 6 条去重后 5、
  Alessandro Chiesa 5、Aydin Buluç 5、Jonathan Bachrach 5、
  Bruno Olshausen 5、Somayeh Sojoudi 5、Jennifer Listgarten
  5 条去重后 4、Jelani Nelson 4、Aditya Parameswaran 3、
  Jonathan Ragan-Kelley 3、Nika Haghtalab 3、Nilah Ioannidis
  3 条去重后 2、Aditi Krishnapriyan 2、Rediet Abebe 2、
  Stavros Tripakis 2，其余 17 张各 1 条（slug：aligh、borgs、
  colella、cwfletcher、denero、derenzo、emmapierson、grisha、
  hfarid、jasondlee、marsden、ncrooks、parekh、schasins、
  sturmfels、venkatg、yala）。下一批 Berkeley 余部全取仅
  98 条、不足 +100，须并入 Caltech EE Alumni 等其他整表来源
  补足，或接受 98 条一批。
- **Elad Alon / Bernhard Boser / Clark Nguyen / Borivoje
  Nikolic / Rikky Muller（Berkeley）**：expand31 复核整表逐对
  全重复（可入 0），本轮未再取，勿再取。
- **Roger Howe（Berkeley）**（expand10–31 留置）：Faculty
  索引中无 howe 整表页，仍未定位其整表，未单独收边。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批（建议与 Berkeley 余部 98 条合并凑批）。

## Magpie 使用

未用 Magpie：十二张整表由 expand31 留置清单直接定位，逐页亲自
打开核措辞已达标，事实逐页核、模型线索不作证据，故无需 research
组找线索（实际模型/token：无）。
