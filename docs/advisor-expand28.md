# 扩批28 师承边（+101 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand28.csv`（101 边，列同
`advisor_edges_expand27.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 4285360、工作树干净；并行批次
文件（bios 等）未触碰。

口径：沿用 expand7–27——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。

取表说明：expand27 留置三表整表全入（Eric Brewer 27 + John R.
Whinnery 36 + Thomas A. Henzinger 11 = 74 条）+ Berkeley Faculty
索引未用整表中 IC/EE 相关三表整表全入（Prabal Dutta 13，嵌入式/
传感系统；Michael Lustig 14，MRI/EE；Andreas Kuehlmann 3，EDA）
= 整表条目 104 条；查重剔除 3 条（每张留置表各 1 条与既有边
重复，见下），实际入边 101 条（目标 +100 已达）。Dutta、Lustig、
Kuehlmann 此前作导师均为 0 边；Brewer、Whinnery、Henzinger
此前各仅 1 对散边（即查重剔除的三对）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Eric Brewer」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/brewer.html | 27 条（1998–2021） | 26 | expand27 留置表；查重剔除 1 条 |
| UC Berkeley EECS「Ph.D. Dissertations - John R. Whinnery」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/whinnery.html | 36 条（1953–1993） | 35 | expand27 留置表；查重剔除 1 条 |
| UC Berkeley EECS「Ph.D. Dissertations - Thomas A. Henzinger」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/henzinger.html | 11 条（1999–2008） | 10 | expand27 留置表；查重剔除 1 条 |
| UC Berkeley EECS「Ph.D. Dissertations - Prabal Dutta」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/prabal.html | 13 条（2020–2026） | 13 | 索引未用表，嵌入式/传感系统 |
| UC Berkeley EECS「Ph.D. Dissertations - Michael Lustig」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/mlustig.html | 14 条（2011–2026） | 14 | 索引未用表，MRI/EE |
| UC Berkeley EECS「Ph.D. Dissertations - Andreas Kuehlmann」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/kuehlmann.html | 3 条（2009–2013） | 3 | 索引未用表，EDA |

合计整表 104 条、入边 101 条，全部 phd，年份 1953–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–27 已覆盖整表均未再用；本轮另抓 Elad
Alon 整表（elad.html，25 条）核查，25 条与既有边逐对全重复
（整表此前已由其他证据入边，与 expand27 的 Boser/Nguyen/
Muller/Nikolic 同类），未再收边。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,876 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：整表 104 条中重复既有边
  3 条——Achintya Madduri–Eric Brewer（2015，主表已有
  co-advised 边）、Chenming Hu–John R. Whinnery（1973，主表
  已有 phd 边）、Arkadeb Ghosal–Thomas A. Henzinger（2008，
  主表已有 co-advised 边）；页内重复 0 条。剔除后入边 101，
  内部重复 0，与既有边重叠 0。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：15 名——Brewer 表 2 名：Yahel Ben David
  （既有 Scott Shenker，2015）、Richard Edward Honicky
  （既有 John F. Canny，2010）；Henzinger 表 2 名：Slobodan
  Matic（既有 Edward A. Lee，2008）、Vinayak Prabhu（既有
  Pravin Varaiya，2008）；Dutta 表 3 名：Shishir Patil（既有
  Ion Stoica 与 Joseph Gonzalez，2024）、Romil Bhardwaj
  （既有 Ion Stoica，2023）、Joshua Adkins（既有 John
  Wawrzynek，2022）；Lustig 表 8 名：Alfredo De Goyeneche
  Macaya（既有 Stella Yu，2026）、Biqi Rebekah Zhao（既有
  Rikky Muller，2025）、Ke Wang（既有 Stella Yu，2023）、
  Karthik Gopalan（既有 Ana Claudia Arias，2022）、Michael
  Kellman（既有 Laura Waller，2020）、Pat Virtue（既有
  Stella Yu，2019）、Joseph Corea（既有 Ana Claudia Arias，
  2016）、Mark Murphy（既有 Kurt Keutzer，2011）。其余
  86 名学生此前无任何既有导师边（归一化精确匹配）。
- 六位导师此前均无作学生的既有边；Dutta、Lustig、Kuehlmann
  作导师此前均为 0 边，Brewer、Whinnery、Henzinger 各仅上述
  1 对散边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确匹配）：上述
  15 名共同指导学生图内均已有同名节点（Biqi Rebekah Zhao
  paper_count 3、Karthik Gopalan 1、其余 0），合并时并该
  节点、勿新建；另有 4 名学生图内有同名节点但此前无导师边：
  Yu Zhu（paper_count 5，Brewer 表 2017）、Feng Zhou（0，
  Brewer 表 2007）、Armando Fox（0，Brewer 表 1998，即
  expand27 的导师本人）、Theodore Van Duzer（0，Whinnery
  表 1961）；导师中 Brewer、Whinnery、Henzinger 图内有同名
  stub（paper_count 0）、Lustig 图内有同名节点（paper_count
  2），Dutta、Kuehlmann 图内无同名记录；其余学生图内无同名
  记录。Yu Zhu、Feng Zhou、Ke Wang、Mark Murphy 等常见名
  合并时按本批 Berkeley 学位记录处理、勿凭姓名并入他校
  同名者。

## 抽检说明

- 6 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数与 expand27 留置数字
  逐一相符（27/36/11）；每页条目段题名/姓名年份严格交替、
  条目段后紧接站点导航、无未解析条目段落。
- 脚本逐条回核：101/101 条 evidence_note 所引论文题、学生名、
  [年份] 与整表标题均在对应来源页原文中逐字命中。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 slug 209 张（href 实测），含本批已用
  130 张、未用 79 张（脚本核；未用中含 boser/ctnguyen/
  nikolic/elad 四张整表已全重复者，实际可取未用约 75 张）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（本轮逐张 curl 复核标题行、条目
  数与查重，均为整表可入）：Michael Gastpar 8 条
  （gastpar.html）、Jose M. Carmena 7 条（carmena.html）、
  David Attwood 7 条（attwood.html）、Thomas Courtade 6 条
  （courtade.html）、Chunlei Liu 5 条（chunleiliu.html）、
  Alvin Cheung 4 条（akcheung.html）、Alexandra von Meier
  4 条（vonmeier.html，与既有边重复 2 对、可入 2）、Steven
  Conolly 2 条（sconolly.html）、Jun-Chau Chien 2 条
  （jcchien.html，重复 1 对、可入 1）、Irene Chen 1 条
  （iychen.html）、Nilou Salehi 1 条（nsalehi.html），合计
  可入约 44 条，留 expand29 起组合（索引未用其余整表未逐张
  核规模）。
- **Elad Alon（Berkeley）**：整表 25 条已全入既有边，勿再取。
- **Roger Howe（Berkeley）**（expand10–27 留置）：Faculty
  索引中无 howe 整表页，仍未定位其整表，未单独收边。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：三张留置表由 expand27 留置清单直接定位、补足三表
由 Faculty 索引未用清单按 IC/EE 相关性选定，逐页亲自打开核
措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组
找线索（实际模型/token：无）。
