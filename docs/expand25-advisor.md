# 扩批25 师承边（+112 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand25.csv`（112 边，列同
`advisor_edges_expand24.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行批次文件未触碰。

口径：沿用 expand7–24——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Sanjit A. Seshia、
Laura Waller、John D. Kubiatowicz、Robert Wilensky、Marti Hearst、
Doug Tygar、Paul N. Hilfinger、Bin Yu、Shafi Goldwasser、
Jonathan Shewchuk、Martin Vetterli（十一位此前在全部批次中作导师
均为 0 边）。页上原文照引未改：Seshia 整表 Sahil Bhatia 2026 条目
题中「Transformation to   Domain-Specific」三空格。

取表说明：自 expand24「留后续」清单取全部十一张整表整表全入：
Sanjit A. Seshia 23 条（形式化方法/验证）、Laura Waller 15 条
（计算成像）、John D. Kubiatowicz 13 条（计算机系统）、Robert
Wilensky 13 条（自然语言/AI）、Marti Hearst 11 条（信息可视化/
HCI）、Doug Tygar 10 条（安全/密码学）、Paul N. Hilfinger 9 条
（编程语言）、Bin Yu 6 条（统计机器学习）、Shafi Goldwasser 4 条
（密码学/理论）、Jonathan Shewchuk 4 条（计算几何）、Martin
Vetterli 4 条（信号处理），条目数与 expand24 留置数字逐一相符，
合计 112 条，查重剔除 0，实际入边 112 条（目标 +100 已达）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Sanjit A. Seshia」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/seshia.html | 23 条（2011–2026） | 23 | expand24 留置表；此前作导师 0 边；含 Dorsa Sadigh、Daniel J. Fremont、Ankush Desai |
| UC Berkeley EECS「Ph.D. Dissertations - Laura Waller」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/waller.html | 15 条（2018–2026） | 15 | expand24 留置表；此前 0 边；含 Grace Kuo、Stuart Sherwin |
| UC Berkeley EECS「Ph.D. Dissertations - John D. Kubiatowicz」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/kubiatowicz.html | 13 条（1998–2026） | 13 | expand24 留置表；此前 0 边；含 Hakim Weatherspoon、Byung-Gon Chun、Martin Maas |
| UC Berkeley EECS「Ph.D. Dissertations - Robert Wilensky」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/wilensky.html | 13 条（1985–2004） | 13 | expand24 留置表；此前 0 边；含 Peter Norvig、Daniel Jurafsky、Marti A. Hearst |
| UC Berkeley EECS「Ph.D. Dissertations - Marti Hearst」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hearst.html | 11 条（2001–2022） | 11 | expand24 留置表；此前 0 边；含 Preslav Ivanov Nakov、Cecilia R. Aragon、Sara Alspaugh |
| UC Berkeley EECS「Ph.D. Dissertations - Doug Tygar」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/tygar.html | 10 条（2002–2017） | 10 | expand24 留置表；此前 0 边；含 Xiaodong Dawn Song、David Fifield |
| UC Berkeley EECS「Ph.D. Dissertations - Paul N. Hilfinger」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hilfinger.html | 9 条（1989–2002） | 9 | expand24 留置表；此前 0 边；含 James Richard Larus、Benjamin G. Zorn、Allen B. Downey |
| UC Berkeley EECS「Ph.D. Dissertations - Bin Yu」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/binyu.html | 6 条（2018–2026） | 6 | expand24 留置表；此前作导师 0 边（作学生已有 Chenming Hu 1997 边）；含 Raaz Dwivedi、Chandan Singh |
| UC Berkeley EECS「Ph.D. Dissertations - Shafi Goldwasser」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/goldwasser.html | 4 条（2020–2025） | 4 | expand24 留置表；此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Jonathan Shewchuk」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/shewchuk.html | 4 条（2005–2020） | 4 | expand24 留置表；此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Martin Vetterli」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/vetterli.html | 4 条（1995–1998） | 4 | expand24 留置表；此前 0 边；含 Vivek K. Goyal、Steven Ray McCanne |

合计整表 112 条、入边 112 条，全部 phd，年份 1985–2026，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–24 已覆盖的 Berkeley 导师整表（含
expand24 的 Graham/Séquin/Wainwright/Ren Ng/Paxson/Yi Ma/Kahan/
Berlekamp/Barsky 九表）及 Michigan、Texas A&M AMSC、Pileggi、
EPFL Enz、Steyaert、刘深渊、HKUST ICDC、Caltech Hajimiri/Emami
等均未再用；本批十一张整表此前均未整表入过（十一位作导师既有
边均为 0，已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,546 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 112 条整表条目与既有
  边重复 0；内部重复 0，查重剔除 0，入边 112。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：20 名——Niklas Lauffer（既有 Stuart J.
  Russell，2026）、Shaokai Lin（既有 Edward A. Lee，2026）、
  Victoria Tuck（既有 S. Shankar Sastry，2025）、Edward Kim
  （既有 Alberto L. Sangiovanni-Vincentelli，2023）、Gil
  Lederman（既有 Edward A. Lee，2021）、Eric Kim（既有 Murat
  Arcak，2019）、Shromona Ghosh（既有 Alberto L.
  Sangiovanni-Vincentelli，2019）、Dorsa Sadigh（既有 S.
  Shankar Sastry，2017）、Stuart Sherwin（既有 Andrew R.
  Neureuther，2021）、Grace Kuo（既有 Ren Ng，2020）、Martin
  Maas（既有 Krste Asanović，2017）、Kirsten W. Hildrum（既有
  Satish Rao，2004）、Philippe Laban（既有 John F. Canny，
  2021）、Sara Alspaugh（既有 Randy H. Katz，2017）、Aditi
  Shrikumar（既有 Dan Klein，2013）、Ka-Ping Yee（既有 David
  Wagner，2007）、Cecilia R. Aragon（既有 S. Shankar Sastry，
  2004）、Chris K. Karlof（既有 David Wagner，2009）、James
  Richard Larus（既有 Richard J. Fateman，1989）、Raaz Dwivedi
  （既有 Martin Wainwright，2021）。另 Justin Wong（本批 Seshia
  2026）与既有 Justin Wong（Sayeef Salahuddin，2018）同名异年，
  不作共同指导、合并时勿凭姓名并为同一人，须按学位记录分开核。
  其余 91 名学生此前无任何既有导师边（归一化精确匹配）。
- 十一位导师中仅 Bin Yu 此前有作学生的既有边（Chenming Hu，
  1997）；其余十位此前无作学生的既有边（归一化精确匹配）。
  姓名变体合并时须复核：本批导师 Shafi Goldwasser 与既有学生
  Shafrira Goldwasser（Manuel Blum，1984）、本批 Wilensky 整表
  学生 Marti A. Hearst（1994）与本批导师 Marti Hearst，疑同一人
  的不同姓名形，合并时核身份后并节点、勿建两个。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：上述 20 名共同指导学生及 Justin Wong 图内均已有同名
  stub 节点（paper_count 0；Justin Wong 合并时按上条同名异年
  caution 处理），合并时并该节点、勿新建；导师 Laura Waller
  图内已有同名节点（paper_count 2）、Bin Yu 图内已有同名 stub
  节点（paper_count 0），合并时并该节点；其余九位导师图内无
  同名记录。名-姓宽松近名（勿直并）：Michael Chen ~ Michael
  Gang Chen（paper_count 0）、James H. Martin ~ James Martin
  （paper_count 0）、David Ngi Chin ~ David K. Chin
  （paper_count 0）、Paul Schafran Jacobs ~ Paul E. Jacobs
  （paper_count 0）、Edward Y.-B. Wang ~ Edward Wang
  （paper_count 1），均疑同一人须复核。
- 其余学生图内无同名记录。Eric Chen、Michael Chen、Edward Kim、
  Eric Kim、Grace Kuo、Yaping Li 等常见名合并时仍按本批
  Berkeley 学位记录处理、勿凭姓名并入他校同名者。

## 抽检说明

- 11 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（23+15+13+13+11+10+9+6+4+4+4=112
  条）；每页标题行后条目段题名/姓名年份严格交替、无未解析
  条目段落。
- Faculty 索引页（https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/）
  亲自打开核：索引 216 张，其中 evidence_url 已用 slug 101 张、
  本批 11 张、未用 104 张（脚本核）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（本轮自 Faculty 索引候选核查、
  标题行与条目数已 curl 核、此前作导师均为 0 边，留 expand26
  起按整表取）：Chittoor V. Ramamoorthy 49 条
  （ramamoorthy.html）、George L. Turin 29 条（turin.html）、
  Joseph Gonzalez 19 条（jegonzal.html）、Michael A. Harrison
  17 条（harrison.html）、Anca Dragan 13 条（anca.html）、
  Jerome R. Singer 13 条（singer.html）、Armando Fox 10 条
  （fox.html）、Thomas F. Budinger 9 条（budinger.html）、
  Edwin R. Lewis 9 条（lewis.html）、Angjoo Kanazawa 7 条
  （kanazawa.html）、Avishay Tal 4 条（atal.html）、Edward L.
  Keller 4 条（keller.html）、Stella Yu 4 条（stellayu.html）、
  Jack Gallant 3 条（gallant.html）。索引未用 104 张中尚有
  数十张未逐张核条目数，后续批次可继续自索引定位（注意
  Eric Brewer 27 条、William G. Oldham 30 条、John R. Whinnery
  36 条、Thomas A. Henzinger 11 条此前各有 2 条散边，及 Elad
  Alon、Bernhard Boser、Clark Nguyen、Borivoje Nikolic、
  Rikky Muller 等索引内导师此前已有散边，整表取时须逐对
  查重）。
- **Roger Howe（Berkeley）**（expand10–24 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：十一张整表由 expand24 留置清单直接定位、留后续
候选自 Faculty 索引定位，逐页亲自打开核措辞已达标，事实逐页核、
模型线索不作证据，故无需 research 组找线索（实际模型/token：
无）。
