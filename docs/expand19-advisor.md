# 扩批19 师承边（+110 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand19.csv`（110 边，列同
`advisor_edges_expand18.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行改动（bios 线）未触碰。

口径：沿用 expand7–18——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Luca Trevisan、
Nathan W. Cheung、Kameshwar Poolla、Richard J. Fateman、
David A. Hodges、Richard S. Muller、Kam Y. Lau（除 Hodges 外
六位此前在全部批次中作导师均为 0 边；Hodges 见查重）。
页上原文照引未改：Muller 整表 Alan E. Comer 1983 条目题中
「Suface-Acoustic-Wave」、Lau 整表 Petar K. Pepelijugoski 1993
条目题末句号。Muller 整表 Yuh Yaw 1987 条目题为分布式系统方向
（「Analysis and Synthesis of Distributed Systems and
Protocols」），与该表 MEMS 主线不类，系整表明文、整表全入不挑拣，
合并时按页记录处理。

取表说明：expand18 留置四表（Trevisan 9、Cheung 9、Poolla 8、
Fateman 7，合计 33）本批全取，条目数与留置数字逐一相符；
Hodges 整表 28 条本批亦取（逐对查重后净增 26，见下）。五表
合计净增 59，不足 100，故自 Berkeley EECS 学位论文 Faculty
索引（216 张整表）另定位此前未整表入过、作导师 0 边的两张
整表补足：Richard S. Muller 34 条（MEMS/器件）、Kam Y. Lau
17 条（光电子），整表全入。本批合计整表 112 条、入边 110 条。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Luca Trevisan」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/trevisan.html | 9 条（2005–2019） | 9 | expand18 留置表；此前 0 边；理论 CS/计算复杂性，含 Madhur Tulsiani、Andrej Bogdanov |
| UC Berkeley EECS「Ph.D. Dissertations - Nathan W. Cheung」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/cheung.html | 9 条（1984–1999） | 9 | expand18 留置表；此前 0 边；离子注入/等离子体工艺。勿与索引中 Alvin Cheung 混 |
| UC Berkeley EECS「Ph.D. Dissertations - Kameshwar Poolla」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/poolla.html | 8 条（1994–2023） | 8 | expand18 留置表；此前 0 边；控制/系统辨识，含 Bruno Sinopoli、Sundeep Rangan |
| UC Berkeley EECS「Ph.D. Dissertations - Richard J. Fateman」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/fateman.html | 7 条（1980–2001） | 7 | expand18 留置表；此前 0 边；计算机代数，含 James Richard Larus |
| UC Berkeley EECS「Ph.D. Dissertations - David A. Hodges」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hodges.html | 28 条（1972–1989） | 26 | expand18 留置表；模拟/VLSI，含 Deog-Kyoon Jeong、Ian A. Young。2 条与既有边重复剔除（见查重），余 26 全入 |
| UC Berkeley EECS「Ph.D. Dissertations - Richard S. Muller」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/muller.html | 34 条（1968–2008） | 34 | 本批新定位；此前 0 边；MEMS/微传感器，含 Yu-Chong Tai、Roger T. Howe、Ping K. Ko、Robert W. Dutton。**勿与图内/既有导师 Rikky Muller（18 边）混为一人** |
| UC Berkeley EECS「Ph.D. Dissertations - Kam Y. Lau」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/lau.html | 17 条（1992–2001） | 17 | 本批新定位；此前 0 边；半导体激光/光通信 |

合计整表 112 条、入边 110 条（差额为 Hodges 整表 2 条与既有边
重复），全部 phd，年份 1968–2023，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5–18 已覆盖的 Berkeley 导师整表（索引
216 张中已有 70 张 slug 见于既有边 evidence_url）及 Michigan、
Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST
ICDC、Caltech Hajimiri/Emami 等均未再用；本批七张整表此前均未
整表入过（Hodges 仅有 2 名学生散边，见下）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 4,894 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 110 边重复 0，内部
  重复 0。
- Hodges 整表 28 条中 2 条与既有边同对、已剔除不入本批：
  Hae-Seung Lee [1984]、Charles G. Sodini [1982]（既有证据为
  各自 TechRpt 页）。expand18 文档记「Hodges 作导师此前已有
  4 边」系主表+批次文件重复计数，唯一学生-导师对实为 2 对，
  本批净增 26。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：9 名——Anindya De、Thomas Watson（既有
  Umesh Vazirani）；Utkarsha Agwan、Mason L. Freed（既有
  Costas J. Spanos）；Bruno Sinopoli（既有 S. Shankar
  Sastry）；Shing Ip Kong（既有 David A. Patterson）；
  Robert C.-T. Yen、Daniel Senderowicz（既有 Paul R.
  Gray）；Blake Ching-Yu Lin（既有 Tsu-Jae King Liu）。
  其余 101 名学生此前无任何既有导师边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：共同指导学生 9 名中 8 名（Anindya De、Thomas
  Watson、Utkarsha Agwan、Bruno Sinopoli、Mason L. Freed、
  Shing Ip Kong、Robert C.-T. Yen、Daniel Senderowicz）及
  Blake Ching-Yu Lin、Ping K. Ko 图内已有同名 stub 节点
  （paper_count 0），合并时并该节点、勿新建；导师侧
  **David A. Hodges** 图内已有同名 stub（paper_count 0），
  合并时并该节点，其余六位导师图内无同名记录（Richard S.
  Muller ≠ 图内 Rikky Muller，见上表注）。
  以下同名/近名合并时须逐一核、勿凭姓名直并：
  **Deog-Kyoon Jeong**（Hodges，1989）图内同名 paper_count
  18（首尔大学、PLL 方向 ISSCC/JSSC/TCAS-II），方向与年代
  吻合、疑同一人，合并前复核；**Ian A. Young**（Hodges，
  1978）图内同名 paper_count 1（ISSCC 2011 片上 PLL），
  疑同一人（年代跨度大），合并前复核；**Roger T. Howe**
  （Muller，1984，MEMS 传感器）图内同名 paper_count 1
  （ASP-DAC 2022 CGRA 路由），方向不类、存疑，勿直接并；
  **Rodrigo Marti Henriquez Auba**（Poolla，2022，电力系统
  脱碳）~ 图内 Rodrigo Henriquez-Auba（paper_count 1，
  TPWRS 2024），疑同一人，合并时核名变体；
  **James T.-C. Chen**（Muller，1972）≠ 图内 James Chen
  stub，勿凭名-姓并。
- 其余学生图内无同名记录。Thomas Watson、Erin C. Jones、
  James S. Chan、Hing Wong、Sheng Fang、Daebum Lee、
  Hyun J. Shin、John Park、Bin Wu、Leonard P. Chen、
  Lian K. Chen、Jonathan X. Lin 等常见名合并时仍按本批
  Berkeley 学位记录处理、勿凭姓名并入他校同名者。

## 抽检说明

- 7 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（9+9+8+7+28+34+17=112 条，剔除
  Hodges 重复 2 条后 110 边）；每页另核「[年份]」出现次数
  与解析条目数一致、无未解析条目段落。
- 为定位补足整表，另 curl 核 Berkeley Faculty 索引（216 张）
  与 23 张候选整表标题行/条目数（见「留后续」），未打开核
  条目入边；候选导师此前作导师边数已由查重脚本核（均为 0，
  除注明者）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（本批已达标未取，标题行与条目数
  已 curl 核，此前作导师均为 0 边，留 expand20 起按整表取）：
  Charles A. Desoer 42 条、John F. Canny 40 条、Richard M.
  Karp 39 条、Theodore Van Duzer 36 条、Dan Klein 30 条、
  David G. Messerschmitt 30 条、Elijah Polak 30 条、Michael
  Stonebraker 30 条、David Wagner 29 条、Manuel Blum 28 条、
  Nelson Morgan 28 条、Susan L. Graham 27 条、Carlo H.
  Séquin 26 条、Eugene Wong 21 条、Avideh Zakhor 20 条、
  Charles K. (Ned) Birdsall 16 条、Jerome A. Feldman 15 条、
  Martin Wainwright 14 条、Ren Ng 9 条、Vern Paxson 8 条、
  Yi Ma 5 条、William M. Kahan 4 条、Elwyn R. Berlekamp
  3 条。索引 216 张中尚有百余张未逐张核条目数，后续批次可
  继续自索引定位（注意 Elad Alon、Bernhard Boser、Clark
  Nguyen、Borivoje Nikolic、Rikky Muller 等索引内导师此前
  已有散边，整表取时须如 Hodges 逐对查重）。
- **Roger Howe（Berkeley）**（expand10–18 留置）：本批核
  Faculty 索引 216 张中无 howe 整表页，仍未定位其整表，未
  单独收边（本批 Muller 整表含其作学生 1984 一边）；留后续
  整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：五张整表由 expand18 留置清单直接定位、两张新表
自 Berkeley Faculty 索引定位，逐页亲自打开核措辞已达标，
模型线索不作证据，故无需 research 组找线索（实际模型/token：
无）。
