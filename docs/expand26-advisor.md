# 扩批26 师承边（+110 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand26.csv`（110 边，列同
`advisor_edges_expand25.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行批次文件未触碰（开工时 HEAD e93c110、
工作树干净）。

口径：沿用 expand7–25——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Chittoor V.
Ramamoorthy、George L. Turin、Joseph Gonzalez、Anca Dragan
（四位此前在全部批次中作导师均为 0 边，作学生亦无既有边）。
页上原文照引未改：Ramamoorthy 整表 Yu-King R. Mok 1982 条目题中
「Validatiion」拼写照页保留。

取表说明：自 expand25「留后续」清单取四张整表整表全入：
Chittoor V. Ramamoorthy 49 条（分布式系统/软件工程）、George L.
Turin 29 条（通信/信号处理）、Joseph Gonzalez 19 条（机器学习
系统）、Anca Dragan 13 条（人机交互/机器人），条目数与 expand25
留置数字逐一相符，合计 110 条，查重剔除 0，实际入边 110 条
（目标 +100 已达）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Chittoor V. Ramamoorthy」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ramamoorthy.html | 49 条（1973–1998） | 49 | expand25 留置表；此前作导师 0 边；含 Shashi Shekhar、Vijay K. Garg、Benjamin W.-S. Wah |
| UC Berkeley EECS「Ph.D. Dissertations - George L. Turin」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/turin.html | 29 条（1963–1991） | 29 | expand25 留置表；此前 0 边；含 Rajiv Ramaswami、Audrey M. Viterbi、Stephen B. Weinstein |
| UC Berkeley EECS「Ph.D. Dissertations - Joseph Gonzalez」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jegonzal.html | 19 条（2017–2026） | 19 | expand25 留置表；此前 0 边；含 Lianmin Zheng、Charles Packer、Shishir Patil |
| UC Berkeley EECS「Ph.D. Dissertations - Anca Dragan」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/anca.html | 13 条（2019–2026） | 13 | expand25 留置表；此前 0 边；含 Dylan Hadfield-Menell、Rohin Shah、Smitha Milli |

合计整表 110 条、入边 110 条，全部 phd，年份 1963–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–25 已覆盖的 Berkeley 导师整表（含
expand25 的 Seshia/Waller/Kubiatowicz/Wilensky/Hearst/Tygar/
Hilfinger/Bin Yu/Goldwasser/Shewchuk/Vetterli 十一表）及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批四张整表
此前均未整表入过（四位作导师既有边均为 0，已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,658 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 110 条整表条目与既有
  边重复 0；内部重复 0，查重剔除 0，入边 110。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：24 名——Keith B. Vanderveen（既有 Lotfi A.
  Zadeh，1998）；Joseph Gonzalez 表 14 名：Simon Mo（既有 Ion
  Stoica，2026）、Justin Wong（既有 Sanjit A. Seshia，2026）、
  Lisa Dunlap（既有 Trevor Darrell，2026）、Peter Schafhalter
  （既有 Ion Stoica，2025）、Sarah Wooders（既有 Ion Stoica，
  2024）、Lianmin Zheng（既有 Ion Stoica，2024）、Kevin Lin
  （既有 Dan Klein，2024）、Shishir Patil（既有 Ion Stoica，
  2024）、Paras Jain（既有 Ion Stoica，2023）、Brijen
  Thananjeyan（既有 Ken Goldberg，2022）、Nathan Pemberton
  （既有 Randy H. Katz，2022）、Xin Wang（既有 Trevor Darrell，
  2020）、Neeraja Yadwadkar（既有 Randy H. Katz，2018）、
  Francois Belletti（既有 Alexandre Bayen，2017）；Anca Dragan
  表 9 名：Jessy Lin（既有 Dan Klein，2026）、Andrea Bajcsy
  （既有 Claire J. Tomlin，2022）、Siddharth Reddy（既有 Sergey
  Levine，2022）、Kush Bhatia（既有 Peter Bartlett，2022）、
  Ellis Ratner（既有 Claire J. Tomlin，2022）、Dylan
  Hadfield-Menell（既有 Stuart J. Russell 与 Pieter Abbeel，
  2021）、Rohin Shah（既有 Stuart J. Russell 与 Pieter Abbeel，
  2020）、Jaime Fernandez-Fisac（既有 S. Shankar Sastry 与
  Claire J. Tomlin，2019）、Sandy Huang（既有 Pieter Abbeel，
  2019）。另 Justin Wong 另有既有边（Sayeef Salahuddin，2018）
  同名异年，不作共同指导、合并时勿凭姓名并为同一人，须按学位
  记录分开核（同 expand25 提示）。其余 86 名学生此前无任何既有
  导师边（归一化精确匹配）。
- 四位导师此前均无作学生或作导师的既有边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：上述 24 名共同指导学生图内均已有同名节点（23 名
  paper_count 0 的 stub；Xin Wang 图内同名节点 paper_count 6，
  是否为同一人须合并时复核、勿凭姓名直并），合并时并该节点、
  勿新建；另 Tianjun Zhang（本批 Gonzalez 2024，此前无既有
  导师边）图内已有同名节点（paper_count 1），合并时复核后并
  节点。四位导师图内均无同名记录。名-姓宽松近名（勿直并）：
  Chien Chen ~ Chien-Wei Chen（paper_count 3）、Wen-Tsuen Chen
  ~ Wen Chen（paper_count 7）/ Wen-Lung Chen（paper_count 0），
  均疑同一人须复核。
- 其余学生图内无同名记录。Xin Wang、Kevin Lin、Jessy Lin、
  Chien Chen、Moon H. Kim 等常见名合并时仍按本批 Berkeley
  学位记录处理、勿凭姓名并入他校同名者。

## 抽检说明

- 4 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（49+29+19+13=110 条）；每页标题行后
  条目段题名/姓名年份严格交替、无未解析条目段落。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 216 张，其中 evidence_url 已用 slug 112 张、
  本批 4 张、未用 100 张（脚本核）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（expand25 留置清单余部，本轮
  逐张 curl 复核标题行与条目数、此前作导师均为 0 边，留
  expand27 起按整表取）：Michael A. Harrison 17 条
  （harrison.html）、Jerome R. Singer 13 条（singer.html）、
  Armando Fox 10 条（fox.html）、Thomas F. Budinger 9 条
  （budinger.html）、Edwin R. Lewis 9 条（lewis.html）、Angjoo
  Kanazawa 7 条（kanazawa.html）、Avishay Tal 4 条
  （atal.html）、Edward L. Keller 4 条（keller.html）、Stella Yu
  4 条（stellayu.html）、Jack Gallant 3 条（gallant.html），
  十表合计 80 条，不足一轮 +100，须与索引未用 100 张中其他
  整表组合（注意 Eric Brewer 27 条、William G. Oldham 30 条、
  John R. Whinnery 36 条、Thomas A. Henzinger 11 条此前各有
  2 条散边，及 Elad Alon、Bernhard Boser、Clark Nguyen、
  Borivoje Nikolic、Rikky Muller 等索引内导师此前已有散边，
  整表取时须逐对查重）。
- **Roger Howe（Berkeley）**（expand10–25 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：四张整表由 expand25 留置清单直接定位，逐页亲自
打开核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
