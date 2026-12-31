# 扩批5 师承边（+123 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand5.csv`（123 边，列同
`advisor_edges_expand4.csv`），只写新文件与本说明，未改主表/graph/site，未 build、未 commit。

口径：每条须公开整表明文（学位论文库导师页 / 毕业生整表 Advisors 列），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（页标题/表头/行内措辞）；
合著不作证据；争议/存疑不入。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 措辞 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Jan M. Rabaey」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/rabaey.html | 56 条（1990–2024） | 44 | 页标题即导师名，逐条「论文题 - 姓名 [年份]」 |
| UC Berkeley EECS「Ph.D. Dissertations - Tsu-Jae King Liu」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/king.html | 48 条（2000–2026，含 1 条重复） | 47 | 同上 |
| Caltech EE「Alumni」毕业生整表 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表（按年倒序，含各导师） | 32 | 表头 Year / First Name / Last Name / Thesis Type / Title / Institution / Doi / Option / **Advisors**，逐行明文；本批只取 Advisors 含 Hajimiri / Emami 的 IC 相关行 |

避开已覆盖整表：Berkeley Gray/Brodersen/Newton/Keutzer、Michigan、Texas A&M AMSC、
Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST ICDC 等均未再用；本批三张整表此前未整表入过
（Rabaey/Hajimiri 此前只有散点边，King Liu/Emami 此前 0 边）。

## 每导师条数

| 导师 | 边数 | 备注 |
|---|---|---|
| Tsu-Jae King Liu | 47 | 整表 48 条，Urmita Sikder（2021）同题重复出现 2 次只入 1 条；此前图内 0 边 |
| Jan M. Rabaey | 44 | 整表 56 条，剔除已入 12 条（见查重） |
| Ali Hajimiri | 18 | Caltech 整表 Advisors='Hajimiri' 共 36 行，剔除已入 17 行 + 姓名变体已入 1 行（见下） |
| Azita Emami | 13 | Advisors='Emami' 共 13 行全入，含 1 条 co-advised（Manuel Alejandro Monge Osorio，Advisors='Emami, Shapiro'；Shapiro 为生物工程方向，未另拆边）；此前图内 0 边 |
| David B. Rutledge | 1 | co-advised：Aydin Babakhani 行 Advisors='Hajimiri, Rutledge'，其论文致谢明写「my co-advisor, Professor David Rutledge」；其 Hajimiri 边图内已有 |
| **合计** | **123** | phd 121 + co-advised 2；年份 1990–2026 |

注：Berkeley 导师页不区分共同指导，relation_type 一律记 phd（不主张唯一导师），
共同导师边本批未另拆；Caltech 整表 Advisors 列多名时记 co-advised。
Caltech 表 Advisors 只写姓，Hajimiri→Ali Hajimiri、Emami→Azita Emami 全名经
Caltech EE Wilts Prize 页「Advisor: Ali Hajimiri / Advisor: Azita Emami」措辞核对。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（含主表与各批次，唯一学生-导师对 3,256）
  按学生-导师对去重：**重复 0**；本批内部重复 0。
- 整表内已入而剔除：Rabaey 12 条（Youbin Kim、Matthew Anderson、Sohum Datta、
  Alisha Menon、Nathan Narevsky、Andy Zhou、George Alexandrov、Ali Moin、
  Christopher Sutardja、Wen Li、Nam-Seog Kim、Yanmei Li）；
  Hajimiri 17 条（Parham Porsandeh Khial、Brian Daffern Hong、Behrooz Abiri、
  Amirreza Safaripour Tabbalvandani、Kaushik Dasgupta、Alex Hao-Yu Pai、
  Steven Michael Bowers、Florian Bohn、Kaushik Sengupta、Hua Wang、
  Aydin Babakhani、Ehsan Afshari、James Franklin Buckwalter、Xiang Guan、
  Roberto Aparicio Joo、Hui Wu、Donhee Ham）。
- 姓名变体已入而剔除 1 条：Edward Arthur Keehr（Caltech 表，2011）与图内
  Edward A. Keehr→Ali Hajimiri（2011）为同一人，未重复入。
- 新学生名与图内已有学生重名：仅 Aydin Babakhani（本人新增 Rutledge 共导边，
  非同名异人）；其余 122 名学生图内此前无同名记录，无同名待消歧暂缓项。

## 查无 / 暂缓清单（不凑数）

- **Bram Nauta（Twente）、Giovanni De Micheli（EPFL）**：expand4 已记查无带导师措辞整表，本批未重试。
- **Kaushik Roy（Purdue NRL）**：alumni 页逐条措辞不一（部分无 guidance/advised 明文），
  仍留后续逐条核，未整表入。
- **Caltech 整表其他导师**（Tai/Scherer/Yariv/Vaidyanathan/Hassibi 等）：非本批 IC 电路/器件主线，
  未入；如需扩 MEMS/光子方向可另批整表取。
- 年份口径差异备查：Kaushik Sengupta Caltech 表记 2012、图内已有边记 2013（Wilts Prize 页），
  本批未入该边，未改主表；Aydin Babakhani Caltech 表记 2008、图内 Hajimiri 边记 2009，
  本批 Rutledge 边按整表记 2008。
