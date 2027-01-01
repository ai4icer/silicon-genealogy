# 扩批34 师承边（+116 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand34.csv`（116 边，列同
`advisor_edges_expand33.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 6d8b73c；并行批次文件
（bios/name_zh/institutions 的 expand34 产出）未触碰。

口径：沿用 expand7–33——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批争议
隐藏 0 条）。Caltech Alumni 表不区分共同指导，relation_type 按 Thesis
Type 记（本批 116 条均为 phd，不主张唯一导师）。

取表说明：按 expand33 留置建议，Berkeley 整表已耗尽，转 Caltech EE
Alumni 整表按导师整组续取 Tai 43 + Papas 39 + Yariv 34 = 116 条
（目标 +100 已达，无需再补 Psaltis 等组）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表 Advisors='Tai' / 'Papas' / 'Yariv' 三整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批三组 116 行 | 116 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；116 行 Thesis Type 均为 phd、Institution 均为 California Institute of Technology |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Yu-Chong Tai（Tai） | 43 | 1995–2022 | Caltech EE 官方页 https://www.ee.caltech.edu/people/yctai 明文「Yu-Chong Tai, Anna L. Rosen Professor of Electrical Engineering and Medical Engineering; Assistant Professor, Caltech, 1989-95; Associate Professor, 1995-2000; Professor, 2000-13」；MEMS/BioMEMS 方向与本组 43 篇论文题（parylene/MEMS/植入器件等）及年份吻合 |
| Charles Herach Papas（Papas） | 39 | 1957–1988 | CaltechTHESIS 官方导师页 https://thesis.caltech.edu/view/advisor/Papas-C-H.html 明文「Papas, Charles Herach — Advisor — 43 thesises」；电磁理论/天线方向与本组 39 篇论文题（电磁散射/天线/等离子体等）及年份吻合 |
| Amnon Yariv（Yariv） | 34 | 1969–2018 | Caltech EAS 官方页 https://www.eas.caltech.edu/people/ayariv 明文「Amnon Yariv, Martin and Eileen Summerfield Professor of Applied Physics and Electrical Engineering; Associate Professor, Caltech, 1964-66; Professor, 1966-79」；光电子/光子学方向与本组 34 篇论文题（半导体激光/光波导等）及年份吻合 |

三组姓氏在 Caltech EE 语境均无歧义（图内与既有边均无其他同姓导师），
Yang 等歧义姓氏本批未取。学生 Adolph Vincent Mrstik, Jr. 在表中
First Name='Adolph Vincent, Jr.'、Last Name='Mrstik'，CSV 记
「Adolph Vincent Mrstik, Jr.」，evidence_note 已标注表内原样（同
expand33 Erickson 先例）。Wendian (Leo) Shi、Shell Xiaoxiao Zhang
按表内原样入边。

合计入边 116 条，全部 phd，年份 1957–2022，导师 3 位。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 6,516 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。Papas 另按「Charles H. Papas」变体查，亦 0 重复；三位导师
  此前均无既有导师边。
- 本批学生此前已有另一导师边：2 名，均为同名异人（见下），非共同
  指导：Yu Zhao（既有 Behzad Razavi 2022）、Wen Li（既有
  Jan M. Rabaey 2017）。其余 114 名此前无既有导师边（归一化精确
  匹配）。
- **同名异人存疑 4 名（边入、合并须分开建节点）**：
  - Yu Zhao（Tai 组，Caltech 2014，柔性微植入论文）与图内既有
    Yu Zhao（UCLA、RF/PLL 方向、既有导师边 Razavi 2022）方向与
    年份不合，判定同名异人；
  - Wen Li（Tai 组，Caltech 2009，集成视网膜植入论文）与既有
    Wen Li（导师边 Rabaey 2017，图内 stub）年份差 8 年、方向
    不同，判定同名异人；
  - Chang Liu（Tai 组，Caltech 1996，硅微加工传感器论文）与图内
    Chang Liu 节点（论文 2022–2026、wireline/RF 方向）疑为年轻
    一代同名作者；
  - Yang Liu（Tai 组，Caltech 2016，parylene 滤波器论文）与图内
    Yang Liu 节点（论文 2021–2026、power/wireline 方向）方向
    不合。
  四边证据本身确凿故入，但合并时**不得**并入上述既有节点，须另建
  节点或加消歧标识（同 expand33 Zhe Zhang 先例）。
- 图内同名核查（graph persons 18,464 人按姓名归一化精确匹配）：
  学生中 5 名有同名节点——上述 4 名存疑 + Gert Cauwenberghs
  （Yariv 组 1994，模拟 VLSI 论文，姓名独特，判定同一人可合并）；
  导师 Yu-Chong Tai、Amnon Yariv 图内已有 stub 节点，Charles
  Herach Papas 图内无同名记录（合并时新建）。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200）解析 818 行，表头
  Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/
  Option/Advisors 逐字核对；Tai/Papas/Yariv 三组 116 行逐行核
  Year/姓名/Thesis Type/Title/Institution/Advisors。
- 脚本逐条回核：116/116 条 evidence_note 所引论文题、First Name、
  Last Name、年份、Advisors 姓氏与 Institution 均在来源页原文
  （HTML 反转义后）中逐字命中。抽检准确率自查：116/116 无误。

## 查核未入 / 留后续批次（不凑数）

- **Caltech EE Alumni 余部**：全表 818 行除本批三组与 expand33 的
  Cuk 组（9 行）外余 693 行、158 个 Advisors 取值。可按导师整组
  续取（行数 / 年份）：Psaltis 29（1983–2011）、Scherer 27
  （1998–2026）、Vaidyanathan 27（1989–2025）、Rutledge 26
  （1985–2006）、McEliece 25（1986–2008）、Hassibi 23
  （2006–2025）、Yang 22（2008–2026，姓氏有歧义须先核全名）、
  Goodman 19（1989–2001）、Mead 15（1964–1997）、
  'Cuk, Middlebrook' 15（1980–1997，共同指导组，取时两边都入
  并标注，与 expand33 Cuk 单独组不重叠）、Bruck 14、Perona 14、
  Doyle 14、Middlebrook 13（1962–1988）、George 13
  （1964–1975，姓氏须核全名）、Pickering 12、Gould 11、
  Posner 11、McCann 11、Effros 10、Martel 10、Low 8、
  Bridges 8、Faraon 7、Nicolet 7 等；姓氏→全名须逐组核官方页后
  才可入边。
- 已大部入既有边、勿整组重取：Hajimiri 35 行中 34 行学生已有同姓
  导师边、Emami 12 行全部已有（按学生名+导师姓氏匹配估算，续取
  前逐对查重）。
- Advisors='Unknown' 39 行（phd 29 + masters 10）与空值 12 行
  不可入。全表 masters 共 14 行，后续取组时 relation_type 记 ms。

## Magpie 使用

未用 Magpie：取表顺序由 expand33 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名逐组核 Caltech 官方页、逐行亲自核措辞已达标，
事实逐页核、模型线索不作证据，故无需 research 组找线索（实际
模型/token：无）。
