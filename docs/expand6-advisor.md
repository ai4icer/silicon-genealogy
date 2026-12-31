# 扩批6 师承边（+108 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand6.csv`（108 边，列同
`advisor_edges_expand5.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。

口径：每条须公开整表明文（学位论文库导师页），evidence_url 均亲自打开核
措辞，evidence_note 逐条引原文（页标题「Ph.D. Dissertations - <导师>」+
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入。Berkeley 导师页
不区分共同指导，relation_type 一律记 phd（不主张唯一导师），与既有
Faculty 页证据同口径。student/advisor 尽量用图内 canonical 名
（查 `data/graph.json` persons）：advisor 中 Ali M. Niknejad、
Sayeef Salahuddin、Vladimir Stojanovic 为图内名，Michel Maharbiz、
Constance Chang-Hasnain、Eli Yablonovitch、Ana Claudia Arias、
Albert Pisano 图内暂无、按整表页名入；122 名候选学生中 34 名图内已有
同名记录（canonical 对齐），其余为新人物、证据为整表明文。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Ali Niknejad」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/niknejad.html | 49 条（2006–2026） | 23 | 此前图内已有 26 条（散点入），本批补齐整表余部；advisor 记图内名 Ali M. Niknejad |
| UC Berkeley EECS「Ph.D. Dissertations - Constance Chang-Hasnain」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/chang-hasnain.html | 25 条（2002–2019，含 Yi Rao 同题重复 1） | 24 | 此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Eli Yablonovitch」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/yablonovitch.html | 17 条（2011–2021） | 17 | 此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Sayeef Salahuddin」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/salahuddin.html | 16 条（2013–2025） | 16 | 此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Ana Claudia Arias」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/acarias.html | 12 条（2016–2026） | 12 | 此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Michel Maharbiz」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/maharbiz.html | 12 条（2010–2024，含 Mauricio Bustamante Eguiguren 同题重复 1） | 11 | 此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Albert Pisano」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/pisano.html | 3 条（2005–2014） | 3 | 此前 0 边 |
| UC Berkeley EECS「Ph.D. Dissertations - Vladimir Stojanovic」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/vlada.html | 22 条（2017–2026） | 2 | 此前已有 20 条，本批补 Wahid Rahman、Sunjin Choi（均 2026） |

合计 108 边，全部 phd，年份 2002–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：Berkeley Gray/Brodersen/Newton/Keutzer/Rabaey/King Liu/
Sangiovanni-Vincentelli/Hu/Brayton/Wawrzynek/Asanović/Sanders/Meyer/Pilawa、
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次）按学生-导师对
  （归一化去标点/大小写）去重：本批 108 边重复 0，内部重复 0。
- 整表核查中剔除已入整表 1 张：Clark Nguyen 整表 15 条（2011–2025，
  含 Robert Schneider 同题重复 1，唯一学生 14）经查重 14/14 已在主表，
  全表剔除、未入本批（查重剔除数 14）。
- Niknejad 整表已入 26 条未重复入（含姓名变体 Mounir Youssef Bohsali
  与图内 Mounir Bohsali 同人，未重复入）；Stojanovic 整表已入 20 条
  未重复入。
- 同名变体复核（同导师 + 姓名 token 重叠 ≥2 与主表比对）：0 命中。
- 本批 6 名学生图内已有其他导师边、本批为其另一导师边（整表明文，
  非同名异人）：Pramod Murali（已有 Bernhard Boser）、
  Axel Dominique Berny（已有 Robert G. Meyer）、Gang Liu（已有
  Tsu-Jae King Liu）、Yuen Hui Chee（已有 Jan M. Rabaey）、
  Wahid Rahman（已有 Ali Sheikholeslami，硕士）、Sunjin Choi
  （已有 Borivoje Nikolic）。

## 查无 / 暂缓清单（不凑数）

- **Borivoje Nikolic、Elad Alon、Bernhard Boser、Rikky Muller
  （Berkeley）**：整表逐名比对已全入主表（44/25/21/9 条），无新增。
- **Jaijeet Roychowdhury（Berkeley）**：Faculty 页存在但条目为空，未入。
- **Kristofer Pister、Kam Lau、Roger Howe、Liwei Lin（Berkeley）**：
  未检索到带导师措辞的 Faculty 整表页，未入。
- **Michigan ECE Alumni in Academia 2017 年前段**：本批抽查
  Blaauw/Sylvester/Wentzloff/Mortazawi 等 IC 导师命中稀疏，
  未整段展开，留后续批次。

## Magpie 使用

未用 Magpie：整表线索由公开检索直接定位 Berkeley EECS Faculty
学位论文页，逐页亲自打开核措辞已达标，模型线索不作证据，
故无需 research 组找线索（实际模型/token：无）。
