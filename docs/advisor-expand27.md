# 扩批27 师承边（+108 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand27.csv`（108 边，列同
`advisor_edges_expand26.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 58e079d、工作树干净；并行批次
文件（bios 等）未触碰。

口径：沿用 expand7–26——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。

取表说明：expand26 留置清单十表整表全入（80 条）+ William G.
Oldham 整表 30 条（半导体器件/IC，与本库方向最贴）= 整表条目
110 条；查重剔除 1 条（Charles G. Sodini–Oldham 1982，既有
co-advised 边已在主表），页内重复剔除 1 条（Jack Gallant 整表
Cheol Jun Cho 2026 同题同名同年出现两次，只入一条），实际入边
108 条（目标 +100 已达）。十位留置导师此前作导师均为 0 边；
Oldham 此前仅 Sodini 一对散边。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Michael A. Harrison」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/harrison.html | 17 条（1967–1998） | 17 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Jerome R. Singer」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/singer.html | 13 条（1959–1993） | 13 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Armando Fox」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/fox.html | 10 条（2010–2022） | 10 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Thomas F. Budinger」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/budinger.html | 9 条（1980–2007） | 9 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Edwin R. Lewis」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/lewis.html | 9 条（1972–1996） | 9 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Angjoo Kanazawa」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/kanazawa.html | 7 条（2023–2026） | 7 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Avishay Tal」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/atal.html | 4 条（2025–2026） | 4 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Edward L. Keller」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/keller.html | 4 条（1974–1991） | 4 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Stella Yu」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/stellayu.html | 4 条（2019–2026） | 4 | expand26 留置表 |
| UC Berkeley EECS「Ph.D. Dissertations - Jack Gallant」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/gallant.html | 3 条（2024–2026，含 1 条页内重复） | 2 | expand26 留置表；Cheol Jun Cho 重复条目只入一条 |
| UC Berkeley EECS「Ph.D. Dissertations - William G. Oldham」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/oldham.html | 30 条（1969–2004） | 29 | 此前仅 Sodini 散边 1 对，查重剔除该条 |

合计整表 110 条、入边 108 条，全部 phd，年份 1959–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–26 已覆盖整表均未再用；本轮另抓
Bernhard Boser（21 条）、Clark Nguyen（15 条）、Richard S.
Muller（34 条，索引 muller.html 非 Rikky Muller）、Borivoje
Nikolic（44 条）四表核查，四表条目与既有边逐对全重复（整表
此前已入），未再收边。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,768 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：整表 110 条中重复既有边
  1 条（Charles G. Sodini–William G. Oldham，1982，主表已有
  co-advised 边）、页内重复 1 条（Cheol Jun Cho–Jack Gallant
  同题出现两次），剔除后入边 108，内部重复 0，与既有边重叠 0。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：18 名——Armando Fox 表 8 名：Nathaniel
  Weinman（既有 Marti Hearst，2022）、Michael Driscoll（既有
  Katherine A. Yelick，2018）、Erin Carson（既有 James
  Demmel，2015）、Kristal Curtis（既有 David A. Patterson，
  2015）、Michael Armbrust（既有 David A. Patterson，2013）、
  Shoaib Ashraf Kamil（既有 Katherine A. Yelick，2012）、
  Peter Bodik（既有 David A. Patterson 与 Michael I. Jordan，
  2010）、Wei Xu（既有 David A. Patterson，2010）；Gregory J.
  Wolodkin（既有 Kameshwar Poolla，1996，Lewis 表）；Angjoo
  Kanazawa 表 4 名：Vongani Maluleke（既有 Jitendra Malik，
  2026）、Evonne Ng（既有 Trevor Darrell，2024）、Shubham Goel
  （既有 Jitendra Malik，2023）、Matthew Tancik（既有 Ren Ng，
  2023）；Orr Paradise（既有 Shafi Goldwasser，2025，Tal 表）；
  Utkarsh Singhal（既有 Ren Ng，2025，Stella Yu 表）；Catherine
  Chen（既有 Dan Klein，2024，Gallant 表）；Oldham 表 2 名：
  Sharad N. Nandgaonkar（既有 Andrew R. Neureuther，1984）、
  John L. Reynolds（既有 Andrew R. Neureuther，1983）。其余
  90 名学生此前无任何既有导师边（归一化精确匹配）。
- 十一位导师此前均无作学生的既有边；除 Oldham（Sodini 一对）
  外，十位留置导师作导师此前均为 0 边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确匹配）：上述
  18 名共同指导学生图内均已有同名 stub 节点（paper_count 0），
  合并时并该节点、勿新建；导师中仅 William G. Oldham 图内有
  同名 stub（paper_count 0），其余十位导师图内无同名记录；
  其余学生图内无同名记录。Wei Xu、Catherine Chen、Ke Wang 等
  常见名合并时按本批 Berkeley 学位记录处理、勿凭姓名并入他校
  同名者。

## 抽检说明

- 11 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数与 expand26 留置数字
  逐一相符（17+13+10+9+9+7+4+4+4+3=80，Oldham 30）；每页
  条目段题名/姓名年份严格交替、非条目段仅页脚两段，无未解析
  条目段落。
- 脚本逐条回核：108/108 条 evidence_note 所引论文题、学生名、
  [年份] 与整表标题均在对应来源页原文中逐字命中。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 216 张，本批前已用 slug 116 张、本批新增
  11 张、未用 89 张（脚本核）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（本轮逐张 curl 复核标题行与条目
  数）：Eric Brewer 27 条（brewer.html，与既有边重复 1 对）、
  John R. Whinnery 36 条（whinnery.html，重复 1 对）、Thomas A.
  Henzinger 11 条（henzinger.html，重复 1 对），三表合计可入
  约 71 条，留 expand28 起组合（索引未用 89 张中其余整表未逐张
  核规模；Elad Alon 表为 elad.html，本轮未抓）。
- **Roger Howe（Berkeley）**（expand10–26 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：十一张整表由 expand26 留置清单与索引直接定位，
逐页亲自打开核措辞已达标，事实逐页核、模型线索不作证据，故
无需 research 组找线索（实际模型/token：无）。
