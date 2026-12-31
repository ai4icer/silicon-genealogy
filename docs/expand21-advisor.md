# 扩批21 师承边（+102 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand21.csv`（102 边，列同
`advisor_edges_expand20.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行批次文件未触碰。

口径：沿用 expand7–20——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Elijah Polak、
Eugene Wong、Avideh Zakhor、Charles K. (Ned) Birdsall、Jerome A.
Feldman（五位此前在全部批次中作导师均为 0 边）。页上原文照引未改：
Polak 整表 Ismail S. K. Bustany 1999 条目题中「Inteerstitial」、
Thomas H. Yang 1991 条目题中「Distrubances」、Clifton D. Cullum, Jr.
1966 条目题中「Classifiction」；Zakhor 整表 Nelson L. A. Chang 1999
条目题中「Scences」；Birdsall 整表 Nathan E. Lindgren 1970 条目题中
「Oscillatiions」。

取表说明：自 expand20「留后续」清单（Berkeley EECS 学位论文
Faculty 索引中已定位、此前未整表入过、作导师 0 边的整表）取五张
EE 相关整表整表全入：Elijah Polak 30 条（优化/控制/CAD）、Eugene
Wong 21 条（随机系统/数据库）、Avideh Zakhor 20 条（图像视频压缩/
无线网络/光刻掩模）、Charles K. (Ned) Birdsall 16 条（等离子体/
粒子模拟）、Jerome A. Feldman 15 条（连接主义/认知计算），条目数
与 expand20 留置数字逐一相符，合计 102 条全入、无剔除。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Elijah Polak」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/polak.html | 30 条（1964–1999） | 30 | expand20 留置表；此前作导师 0 边（expand20 已作 Desoer 学生入边，1962）；含 Septimiu E. Salcudean、André L. Tits、William T. Nye |
| UC Berkeley EECS「Ph.D. Dissertations - Eugene Wong」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/wong.html | 21 条（1963–1987） | 21 | expand20 留置表；此前 0 边；含 Stéphane Lafortune、Randy H. Katz、Bruce E. Hajek。slug 为 wong（ewong 为 404，已核） |
| UC Berkeley EECS「Ph.D. Dissertations - Avideh Zakhor」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/zakhor.html | 20 条（1992–2024） | 20 | expand20 留置表；此前 0 边；含 David S. Taubman、Minghua Chen、Sen-Ching Cheung |
| UC Berkeley EECS「Ph.D. Dissertations - Charles K. (Ned) Birdsall」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/birdsall.html | 16 条（1962–2001） | 16 | expand20 留置表；此前 0 边；含 Liu Chen、Akira Hasegawa、Kevin J. Bowers |
| UC Berkeley EECS「Ph.D. Dissertations - Jerome A. Feldman」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/feldman.html | 15 条（1992–2010） | 15 | expand20 留置表；此前 0 边；含 Christoph Bregler、Andreas Stolcke、Terrance P. Regier |

合计整表 102 条、入边 102 条，全部 phd，年份 1962–2024，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–20 已覆盖的 Berkeley 导师整表及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批五张整表
此前均未整表入过（polak/wong/zakhor/birdsall/feldman 五位作导师
既有边均为 0，已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,112 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 102 边重复 0，内部
  重复 0，查重剔除 0。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：2 名——William T. Nye（既有 Alberto L.
  Sangiovanni-Vincentelli，1983）、Christoph Bregler（既有
  Jitendra Malik，1998）。其余 100 名学生此前无任何既有导师边
  （归一化精确匹配）。
- 五位导师中 Elijah Polak 此前已作学生入图（Charles A. Desoer，
  1962，expand20），本批补其作导师一边；其余四位导师此前无作
  学生的既有边。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：William T. Nye、Stéphane Lafortune、Randy H. Katz、
  Christoph Bregler 图内已有同名 stub 节点（paper_count 0），
  合并时并该节点、勿新建；Elijah Polak 图内已有同名 stub 节点
  （paper_count 0），合并时并该节点；Yong Liu 图内同名
  paper_count 1，常见名、方向年代未核，合并前复核勿凭姓名直并；
  其余四位导师图内无同名记录。名-姓宽松近名（勿直并）：
  Ismail S. K. Bustany ~ Ismail Bustany（paper_count 3，疑同一人
  须复核）、Thinh P. Q. Nguyen ~ Thinh Nguyen（paper_count 1，
  疑同一人须复核）、Tao-Yuan Chang ~ Tao-Yao Chang
  （paper_count 1，中名不同、疑非同一人）。
- 其余学生图内无同名记录。Wei Wei、Minghua Chen、Eric Turner、
  Ricardo Garcia、Liu Chen、Hsin-I Liu、Steve Sinha、Thomas H.
  Yang、Limin He 等常见名合并时仍按本批 Berkeley 学位记录处理、
  勿凭姓名并入他校同名者。

## 抽检说明

- 5 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（30+21+20+16+15=102 条）；每页另核
  「[年份]」出现次数与解析条目数一致、无未解析条目段落。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（expand20 留置清单余部，标题行与
  条目数已于 expand19/20 curl 核，此前作导师均为 0 边，留
  expand22 起按整表取）：John F. Canny 40 条、Richard M.
  Karp 39 条、Dan Klein 30 条、Michael Stonebraker 30 条、
  David Wagner 29 条、Manuel Blum 28 条、Nelson Morgan
  28 条、Susan L. Graham 27 条、Carlo H. Séquin 26 条、
  Martin Wainwright 14 条、Ren Ng 9 条、Vern Paxson 8 条、
  Yi Ma 5 条、William M. Kahan 4 条、Elwyn R. Berlekamp
  3 条。索引 216 张中尚有百余张未逐张核条目数，后续批次可
  继续自索引定位（注意 Elad Alon、Bernhard Boser、Clark
  Nguyen、Borivoje Nikolic、Rikky Muller 等索引内导师此前
  已有散边，整表取时须逐对查重）。
- **Roger Howe（Berkeley）**（expand10–20 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：五张整表由 expand20 留置清单直接定位，逐页亲自
打开核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
