# 扩批22 师承边（+108 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand22.csv`（108 边，列同
`advisor_edges_expand21.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行批次文件未触碰。

口径：沿用 expand7–21——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：John F. Canny、
Richard M. Karp、Dan Klein（三位此前在全部批次中作导师均为 0 边，
作学生亦无既有边）。页上原文照引未改：Canny 整表 James Lin 2005
条目题中「Early-State」、Paul B. Horton II 1997 条目题中
「Strings Algorithms」。

取表说明：自 expand21「留后续」清单（Berkeley EECS 学位论文
Faculty 索引中已定位、此前未整表入过、作导师 0 边的整表）取三张
整表整表全入：John F. Canny 40 条（人机交互/机器人/机器学习）、
Richard M. Karp 39 条（算法/计算生物学）、Dan Klein 30 条
（自然语言处理），条目数与 expand21 留置数字逐一相符，合计
109 条；其中 Klein 整表内 Kevin Yang 2023 同题
「Controlling Long-Form Large Language Model Outputs」重复登记
两条（链接 EECS-2024-9 与 EECS-2024-8），内部重复剔除 1 条，
实际入边 108 条（Canny 40 + Karp 39 + Klein 29）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - John F. Canny」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/canny.html | 40 条（1989–2025） | 40 | expand21 留置表；此前作导师 0 边；含 Ming C. Lin、Dinesh Manocha、Paul E. Jacobs |
| UC Berkeley EECS「Ph.D. Dissertations - Richard M. Karp」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/karp.html | 39 条（1970–2013） | 39 | expand21 留置表；此前 0 边；含 Rajeev Motwani、Noam Nisan、Sally J. Floyd、Michael G. Luby、Narendra K. Karmarkar |
| UC Berkeley EECS「Ph.D. Dissertations - Dan Klein」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/klein.html | 30 条（2009–2026） | 29 | expand21 留置表；此前 0 边；含 Jacob Andreas、Mohit Bansal、Percy Shuo Liang、Slav Orlinov Petrov；整表内 Kevin Yang 2023 重复登记 1 条已剔除 |

合计整表 109 条、入边 108 条，全部 phd，年份 1970–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–21 已覆盖的 Berkeley 导师整表及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批三张整表
此前均未整表入过（canny/karp/klein 三位作导师既有边均为 0，
已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,214 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 109 条整表条目与既有
  边重复 0；内部重复 1 条（Klein 整表 Kevin Yang 2023 同题
  重复登记，见上），查重剔除 1，入边 108。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：7 名——Daniel Seita（既有 Ken Goldberg，
  2021）、Eric Poe Xing（既有 Stuart J. Russell 与 Michael I.
  Jordan，2004）、Sanjay Subramanian（既有 Trevor Darrell，
  2026）、Eric Wallace（既有 Dawn Song，2025）、Mitchell Stern
  （既有 Michael I. Jordan，2020）、Percy Shuo Liang（既有
  Michael I. Jordan，2011）、Alexandre Bouchard-Cote（既有
  Michael I. Jordan，2010）。其余 101 名学生此前无任何既有
  导师边（归一化精确匹配）。
- 三位导师此前均无作学生的既有边。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：Daniel Seita、Eric Poe Xing、Sanjay Subramanian、
  Eric Wallace、Mitchell Stern、Percy Shuo Liang、Alexandre
  Bouchard-Cote 图内已有同名 stub 节点（paper_count 0），
  合并时并该节点、勿新建；Suhong Moon、Yan Zhuang 图内同名
  paper_count 1，合并前复核勿凭姓名直并；三位导师图内无同名
  记录。名-姓宽松近名（勿直并）：David Chan ~ David C.-W.
  Chan（paper_count 0，疑同一人须复核）、Keng-hao Chang ~
  Keng-Tuan Chang（paper_count 1，中名不同、疑非同一人）、
  Kevin Yang ~ Kevin J. Yang（paper_count 0，疑同一人须复核）。
- 其余学生图内无同名记录。David Chan、Catherine Chen、Kevin
  Lin、Kevin Yang、James Lin、David Hall、Jingtao Wang 等
  常见名合并时仍按本批 Berkeley 学位记录处理、勿凭姓名并入
  他校同名者。

## 抽检说明

- 3 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（40+39+30=109 条，剔除内部重复
  1 条后入边 108）；每页另核「[年份]」出现次数与解析条目数
  一致、无未解析条目段落。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（expand21 留置清单余部，标题行与
  条目数已于 expand19–21 curl 核，此前作导师均为 0 边，留
  expand23 起按整表取）：Michael Stonebraker 30 条、David
  Wagner 29 条、Manuel Blum 28 条、Nelson Morgan 28 条、
  Susan L. Graham 27 条、Carlo H. Séquin 26 条、Martin
  Wainwright 14 条、Ren Ng 9 条、Vern Paxson 8 条、Yi Ma
  5 条、William M. Kahan 4 条、Elwyn R. Berlekamp 3 条。
  索引 216 张中尚有百余张未逐张核条目数，后续批次可继续自
  索引定位（注意 Elad Alon、Bernhard Boser、Clark Nguyen、
  Borivoje Nikolic、Rikky Muller 等索引内导师此前已有散边，
  整表取时须逐对查重）。
- **Roger Howe（Berkeley）**（expand10–21 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：三张整表由 expand21 留置清单直接定位，逐页亲自
打开核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
