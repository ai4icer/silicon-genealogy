# 扩批23 师承边（+115 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand23.csv`（115 边，列同
`advisor_edges_expand22.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行批次文件未触碰。

口径：沿用 expand7–22——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Michael
Stonebraker、David Wagner、Manuel Blum、Nelson Morgan（四位此前
在全部批次中作导师均为 0 边，作学生亦无既有边）。页上原文照引
未改：Stonebraker 整表 Anant D. Jhingran 1990 条目题中
「Alterenatives」、Morgan 整表 John E. Fosler-Lussier 1999 条目
题中「Pronounciation」。

取表说明：自 expand22「留后续」清单（Berkeley EECS 学位论文
Faculty 索引中已定位、此前未整表入过、作导师 0 边的整表）取四张
整表整表全入：Michael Stonebraker 30 条（数据库）、David Wagner
29 条（安全/隐私）、Manuel Blum 28 条（计算复杂性/密码学）、
Nelson Morgan 28 条（语音识别），条目数与 expand22 留置数字逐一
相符，合计 115 条，查重剔除 0，实际入边 115 条（目标 +100 已达，
未再续取 Susan L. Graham 整表）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Michael Stonebraker」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/stonebraker.html | 30 条（1973–1999） | 30 | expand22 留置表；此前作导师 0 边；含 Margo Ilene Seltzer、Michael J. Carey、Clifford A. Lynch、Antonin Guttman |
| UC Berkeley EECS「Ph.D. Dissertations - David Wagner」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/wagner.html | 29 条（2004–2026） | 29 | expand22 留置表；此前 0 边；含 Nicholas Carlini、Adrienne Porter Felt、Norman Mu |
| UC Berkeley EECS「Ph.D. Dissertations - Manuel Blum」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/blum.html | 28 条（1972–1998） | 28 | expand22 留置表；此前 0 边；含 Shafrira Goldwasser、Silvio Micali、Leonard M. Adleman、Michael F. Sipser、Umesh V. Vazirani、Vijay V. Vazirani、Mor Harchol-Balter |
| UC Berkeley EECS「Ph.D. Dissertations - Nelson Morgan」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/morgan.html | 28 条（1993–2018） | 28 | expand22 留置表；此前 0 边；含 Oriol Vinyals、Jeff A. Bilmes、Brian E. D. Kingsbury |

合计整表 115 条、入边 115 条，全部 phd，年份 1972–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–22 已覆盖的 Berkeley 导师整表及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批四张整表
此前均未整表入过（stonebraker/wagner/blum/morgan 四位作导师
既有边均为 0，已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,322 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 115 条整表条目与既有
  边重复 0；内部重复 0，查重剔除 0，入边 115。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：1 名——Norman Mu（既有 Trevor Darrell，
  2025）。其余 114 名学生此前无任何既有导师边（归一化精确
  匹配），惟 Hao Chen（本批 Berkeley 2004）与既有 Hao Chen→
  David Z. Pan 2023 同名不同人（年份/领域均不合），非共同
  指导，合并时勿并为同一人。
- 四位导师此前均无作学生的既有边。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：Norman Mu 图内已有同名 stub 节点（paper_count 0），
  合并时并该节点、勿新建；Wei Hong 图内同名 paper_count 4、
  Hao Chen 图内同名 paper_count 10，合并前复核勿凭姓名直并
  （Hao Chen 图内节点疑为 David Z. Pan 2023 一系、非本批
  Berkeley 2004 者）。名-姓宽松近名（勿直并）：Umesh V.
  Vazirani ~ Umesh Vazirani（paper_count 0，疑同一人须复核）、
  Wei Hong ~ Wei-Kai Hong（paper_count 1，中名不同、疑非同一
  人）；导师 Nelson Morgan 图内无同名、近名 Nelson H. Morgan
  （paper_count 0，疑同一人须复核）；其余三位导师图内无同名
  记录。
- 其余学生图内无同名记录。Wei Hong、Hao Chen、Hang Su、
  Timothy Tsai、Daniel J. Gildea 等常见名合并时仍按本批
  Berkeley 学位记录处理、勿凭姓名并入他校同名者。

## 抽检说明

- 4 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（30+29+28+28=115 条）；每页另核
  「[年份]」出现次数与解析条目数一致、标题行后条目段题名/
  姓名年份严格交替、无未解析条目段落。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（expand22 留置清单余部，标题行与
  条目数已于 expand19–22 curl 核，此前作导师均为 0 边，留
  expand24 起按整表取）：Susan L. Graham 27 条、Carlo H.
  Séquin 26 条、Martin Wainwright 14 条、Ren Ng 9 条、Vern
  Paxson 8 条、Yi Ma 5 条、William M. Kahan 4 条、Elwyn R.
  Berlekamp 3 条。注：本轮试 graham.html 返回 404，Graham
  整表 URL slug 须自 Faculty 索引重新定位后再取。索引 216 张
  中尚有百余张未逐张核条目数，后续批次可继续自索引定位
  （注意 Elad Alon、Bernhard Boser、Clark Nguyen、Borivoje
  Nikolic、Rikky Muller 等索引内导师此前已有散边，整表取时
  须逐对查重）。
- **Roger Howe（Berkeley）**（expand10–22 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：四张整表由 expand22 留置清单直接定位，逐页亲自
打开核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
