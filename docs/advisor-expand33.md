# 扩批33 师承边（+107 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand33.csv`（107 边，列同
`advisor_edges_expand32.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD e443ca1，工作区干净。

口径：沿用 expand7–32——每条须公开整表明文，evidence_url 均亲自打开核
措辞（curl 抓页逐条核对标题行、论文题、姓名、年份），evidence_note 逐条
引原文；合著不作证据；争议/存疑不入（本批争议隐藏 0 条）。Berkeley
导师页与 Caltech Alumni 表均不区分共同指导，relation_type 一律记 phd
（不主张唯一导师）。

取表说明：按 expand32 建议，取 Berkeley 未用整表余部全部 36 张
（101 条、去页内重复 3 条后入 98 条），不足 +100，故并入 Caltech EE
Alumni 整表（818 行）中 Advisors='Cuk' 的整组 9 条，合计入边 107 条
（目标 +100 已达）。Berkeley Faculty 索引 216 张 slug 中，未被既有边
evidence_url 引用的共 41 张 = 本批 36 张 + expand32 已确认逐对全重复的
5 张（elad/boser/ctnguyen/nikolic/rikky，本批未再取）；本批后 Berkeley
整表来源耗尽，后续批次转 Caltech 等其他整表。

## 来源整表

Berkeley URL 均为
`https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/<slug>.html`，
页题「Ph.D. Dissertations - <导师>」，学位机构均为
University of California, Berkeley。

| 导师 | slug | 入边 | 年份 |
|---|---|---|---|
| Eric Paulos | paulos | 7 | 2016–2024 |
| Sanjam Garg | sanjam | 7 | 2019–2026 |
| Aram J. Thomasian | thomasian | 6 | 1959–1969 |
| Charles Susskind | susskind | 6 | 1961–1972 |
| Alessandro Chiesa | alexch | 5 | 2020–2023 |
| Aydin Buluç | aydin | 5 | 2022–2026 |
| Bruno Olshausen | baolshausen | 5 | 2009–2023 |
| Gopala Krishna Anumanchipalli | gopala | 5 | 2024–2026 |
| Jonathan Bachrach | bachrach | 5 | 2017–2021 |
| Somayeh Sojoudi | sojoudi | 5 | 2020–2025 |
| Jelani Nelson | minilek | 4 | 2024–2026 |
| Jennifer Listgarten | listgarten | 4 | 2023–2026 |
| Aditya Parameswaran | adityagp | 3 | 2021–2026 |
| Jonathan Ragan-Kelley | jrk | 3 | 2020–2022 |
| Nika Haghtalab | nika | 3 | 2023–2026 |
| Aditi Krishnapriyan | aditik | 2 | 2023–2026 |
| Nilah Ioannidis | nilah | 2 | 2025–2026 |
| Rediet Abebe | rabebe | 2 | 2025–2026 |
| Stavros Tripakis | stavros | 2 | 2016–2021 |
| Abhay Parekh / Adam Yala / Ali Ghodsi / Bernd Sturmfels / Christian Borgs / Christopher Fletcher / Emma Pierson / Grigory Tikhomirov / Hany Farid / Jason Lee / Jerrold Marsden / John DeNero / Natacha Crooks / Phillip Colella / Sarah Chasins / Stephen E. Derenzo / Venkatesan Guruswami | parekh / yala / aligh / sturmfels / borgs / cwfletcher / emmapierson / grisha / hfarid / jasondlee / marsden / denero / ncrooks / colella / schasins / derenzo / venkatg | 各 1，共 17 | 1995–2026 |

Berkeley 小计：36 张表、整表 101 条、入边 98 条（页内重复剔 3，见下）。

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表 Advisors='Cuk' 整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本组 9 行（1983–2000） | 9 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；9 行 Thesis Type 均为 phd、Institution 均为 California Institute of Technology |

Caltech 表 Advisors 只给姓氏 'Cuk'：全名核为 Slobodan Ćuk——Caltech
CHIC 官方页（https://chic.caltech.edu/group/caltech-peg-cuk/ ）明文
其为 Caltech 电气工程教授（至 2000-01-01）、电力电子方向，与本组
9 篇论文题（开关电源/功率因数校正/磁性元件等）及年份（1983–2000）
吻合，图内无其他 Cuk。学生 Robert Warren Erickson, Jr. 在表中
First Name='Robert Warren, Jr.'、Last Name='Erickson'，CSV 记
「Robert Warren Erickson, Jr.」，evidence_note 已标注表内原样。

合计入边 107 条，全部 phd，年份 1959–2026，导师 37 位。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件，
  归一化后既有学生-导师对 6,409 个）按学生-导师对（归一化去标点/
  大小写/重音）去重：重复既有边 0 条；本批内部重复 0 条。
- 页内重复剔除 3 条（同一学生-导师-题名-年份在同一整表出现两次）：
  Gopala Krishna Anumanchipalli 表 Cheol Jun Cho 2026、
  Jennifer Listgarten 表 Chloe Hsu 2023、
  Nilah Ioannidis 表 Ruchir Rastogi 2026，各剔 1 条后入边。
- 本批内共同指导（同一学生本批两张整表同年）：1 名——Lynn Chua
  （Chiesa + Sturmfels，2020），两边均入。
- 本批学生此前已有另一导师边：44 名，其中 43 名为同年共同指导另一半边
  （年份与本批一致）：Bhaskar Roberts（Garg/既有 Vazirani）、
  Yuncong Hu、Pratyush Mishra（Chiesa/Popa）、Tianyu Liang、
  Vivek Bharadwaj（Buluç/Demmel）、Alok Tripathy、Giulia Guidi、
  Benjamin Brock（Buluç/Yelick）、Jasmine Collins、Culpepper
  （Olshausen/Malik）、Spencer Kent（Olshausen/Efros）、Yubei Chen
  （Olshausen/Abbeel）、Garrigues（Olshausen/El Ghaoui）、
  Cheol Jun Cho（Anumanchipalli/Gallant）、Biancolin、Magyar、
  Donggyu Kim、Izraelevitz（Bachrach/Asanović）、Jingqi Li
  （Sojoudi/Tomlin）、Hongxun Wu、Xin Lyu（Nelson/Tal）、
  Ishaq Aden-Ali（Nelson/Bartlett）、Bear Xiong（Listgarten/Song）、
  Chloe Hsu（Listgarten/Hardt）、Akosua Busia、Clara Wong-Fannjiang
  （Listgarten/Jordan）、Samantha Robertson（Parameswaran/Salehi）、
  Karl Krauth（Ragan-Kelley/Jordan）、Vaishaal Shankar
  （Ragan-Kelley/Recht）、Alexander Wei（Haghtalab/Jordan+
  Steinhardt）、Daniel Rothchild（Krishnapriyan/Gonzalez）、
  Ruchir Rastogi（Ioannidis/Yosef）、Eve Fleisig（Abebe/Klein）、
  Ali Shirali（Abebe/Hardt）、Benjamin Caulfield（Tripakis/Seshia）、
  Christopher Shaver（Tripakis/Lee）、Raul Hernan Etkin
  （Parekh/Tse）、Long Lian（Yala/Darrell）、Peter Bailis
  （Ghodsi/Stoica+Hellerstein）、Geng Zhao（Borgs/Jiao）、Druv Pai
  （Jason Lee/Yi Ma+Jiao）、Audrey Cheng（Crooks/Stoica）、
  Hellina Hailu Nigatu（Chasins/Canny）。其余学生此前无既有导师边
  （归一化精确匹配）。
- **同名异人存疑 1 名（边入、合并须分开建节点）**：Zhe Zhang
  （Ćuk 表，Caltech 1987，电力电子论文）与图内既有 Zhe Zhang
  （RF 收发方向、既有导师边 Gabriel Rebeiz 2021）年份差 34 年、
  方向不同，判定为同名异人；边本身证据确凿故入，但合并时**不得**
  并入既有 Zhe Zhang 节点，须另建节点或加消歧标识。
- 图内同名核查（graph persons 18,263 人按姓名归一化精确匹配）：
  上述 44 名学生图内各有 1 个同名节点（含 Zhe Zhang 的异人节点）；
  导师中 Jonathan Bachrach、Jonathan Ragan-Kelley、Sarah Chasins
  图内已有同名节点（后者为 stub），其余 34 位导师图内无同名记录。

## 抽检说明

- 36 张 Berkeley 整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核，条目数与 expand32 留置数字逐一
  相符（合计 101 条）；每页条目段题名/姓名年份严格交替、无未解析
  条目段落。Caltech Alumni 表整表抓取解析 818 行，Cuk 组 9 行逐行核
  Year/姓名/Thesis Type/Institution/Advisors。
- 脚本逐条回核：107/107 条 evidence_note 所引论文题、学生名、[年份]
  与整表标题（Caltech 为论文题）均在对应来源页原文（HTML 反转义后）
  中逐字命中。抽检准确率自查：107/107 无误。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 整表来源耗尽**：216 张 Faculty 表中 175 张已被既有边
  引用、36 张本批取完、5 张逐对全重复（elad/boser/ctnguyen/
  nikolic/rikky，勿再取）。Roger Howe 仍无整表页（expand10–32
  留置），未单独收边。
- **Caltech EE Alumni 余部**：全表 818 行中 phd 且未入既有边的约
  757 行（按姓氏匹配估算），可按导师整组续取，如 Tai 43、Papas 39、
  Yariv 34、Psaltis 29、Scherer 27、Vaidyanathan 27、Rutledge 26、
  McEliece 25、Hassibi 23、Yang 22（姓氏有歧义须先核全名）、
  'Cuk, Middlebrook' 15（共同指导组，与本批 Cuk 单独组不重叠）、
  Middlebrook 13、Effros 10 等；Advisors='Unknown' 39 行与空值
  12 行不可入。姓氏→全名须逐组核官方页后才可入边（本批 Cuk 已核）。

## Magpie 使用

未用 Magpie：Berkeley 36 表由 expand32 留置清单直接定位、Caltech
整表为既有来源续取，逐页亲自打开核措辞已达标，事实逐页核、模型线索
不作证据，故无需 research 组找线索（实际模型/token：无）。
