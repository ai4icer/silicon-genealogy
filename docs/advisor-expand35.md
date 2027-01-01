# 扩批35 师承边（+109 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand35.csv`（109 边，列同
`advisor_edges_expand34.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD cec600b；并行批次文件未触碰。

口径：沿用 expand7–34——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批争议
隐藏 0 条）。Caltech Alumni 表不区分共同指导，relation_type 按 Thesis
Type 记（本批 109 条均为 phd，不主张唯一导师）。

取表说明：按 expand34 留置清单顺序，续取 Caltech EE Alumni 整表
Psaltis 29 + Scherer 27 + Vaidyanathan 27 + Rutledge 26 = 109 条
（整表实测行数与留置清单一致，目标 +100 已达，无需顺延 McEliece 组；
四组姓氏均无歧义、全名均核实，无整组跳过）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表 Advisors='Psaltis' / 'Scherer' / 'Vaidyanathan' / 'Rutledge' 四整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批四组 109 行 | 109 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；109 行 Thesis Type 均为 phd、Institution 均为 California Institute of Technology |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Demetri Psaltis（Psaltis） | 29 | 1983–2011 | Caltech 官方新闻页 https://www.caltech.edu/about/news/new-caltech-center-receives-8-million-research-new-types-optical-devices-868 明文「founding director Demetri Psaltis ... Psaltis, who is the Myers Professor of Electrical Engineering and an expert in advanced optical devices」；光学/全息/光流体方向与本组 29 篇论文题（holographic/optofluidic 等）及年份吻合 |
| Axel Scherer（Scherer） | 27 | 1998–2026 | Caltech EE 官方页 https://www.ee.caltech.edu/people/etcher?back_url=%2Fpeople 明文「Axel Scherer, Bernard Neches Professor of Electrical Engineering, Applied Physics and Physics; Merkin Institute Professor; Associate Professor, Caltech, 1993-95; Professor, 1995-2000; Neches Professor, 2000-」；纳米光子/微纳加工方向与本组 27 篇论文题（photonic crystal/nanophotonic 等）及年份吻合 |
| Palghat P. Vaidyanathan（Vaidyanathan） | 27 | 1989–2025 | Caltech 官方页 https://cce.caltech.edu/news-and-events/news/caltech-celebrates-newest-cohort-named-professors 明文「Palghat P. Vaidyanathan, Kiyo and Eiko Tomiyasu Professor of Electrical Engineering ... P. P. Vaidyanathan studies digital signal processing ... He joined the Caltech faculty in 1983」，EE 官方页 https://www.ee.caltech.edu/people/ppvnath 亦作「P. P. Vaidyanathan」；数字信号处理/多速率滤波器组方向与本组 27 篇论文题（filter banks/signal processing 等）及年份吻合。CSV 导师名记全名 Palghat P. Vaidyanathan，合并时注意与「P. P. Vaidyanathan」为同一人、勿建双节点 |
| David B. Rutledge（Rutledge） | 26 | 1985–2006 | Caltech 官方页 https://www.admissions.caltech.edu/explore-more/news/david-rutledge-named-chair-caltechs-division-engineering-and-applied-science-1032 明文「David Rutledge ... Rutledge is currently the Kiyo and Eiko Tomiyasu Professor of Electrical Engineering at Caltech, where he has been a faculty member since 1980 ... joined the Caltech faculty as an assistant professor in 1980」；微波/毫米波电路、准光学与功率放大器方向与本组 26 篇论文题（grid amplifiers/quasi-optical 等）及年份吻合。CSV 导师名记 David B. Rutledge，与既有导师边（Aydin Babakhani 共同指导边）同名同人；图内另有学生身份 stub「David Boyden Rutledge」（其本人博士师承记录），合并时两 stub 应为同一人 |

四组姓氏在 Caltech EE 语境均无歧义（图内与既有边均无其他同姓导师），
Yang 等歧义姓氏本批未取。学生 Lawrence Cary Gunn, III 在表中
First Name='Lawrence Cary, III'、Last Name='Gunn'，CSV 记
「Lawrence Cary Gunn, III」，evidence_note 已标注表内原样（同
expand34 Mrstik 先例）。

合计入边 109 条，全部 phd，年份 1983–2026，导师 4 位。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 6,632 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。Demetri Psaltis、Axel Scherer、Palghat P. Vaidyanathan
  此前均无既有导师边；David B. Rutledge 此前有 1 名学生既有边
  （Aydin Babakhani 2008 共同指导，主表与批次文件各一份），与本批
  26 名学生无重叠。
- 本批学生此前已有另一导师边：0 名（归一化精确匹配）。其余同名情况
  见下。
- **同名异人存疑 4 名（边入、合并须分开建节点）**：
  - Zhenyu Li（Psaltis 组，Caltech 2008，光流体染料激光论文）与
    图内 Zhenyu Li 节点（论文 2024–2025、digital/EDA 与
    analog/mixed-signal 方向）年份差 16 年以上，判定同名异人；
  - Xu Wang（Psaltis 组，Caltech 2000，光电存储器件论文）与图内
    Xu Wang 节点（论文 2023–2026、PLL/device 方向）方向与年份
    不合，判定同名异人；
  - Zhaoyu Zhang（Scherer 组，Caltech 2007，微型化激光论文）与
    图内 Zhaoyu Zhang 节点（论文 2023–2026、wireline/PLL 方向）
    方向不合，判定同名异人；
  - Shijie Li（Rutledge 组，Caltech 1999，Class-E 放大器论文）与
    图内 Shijie Li 节点（论文 2025、APLL 方向）年份差 26 年，
    判定同名异人。
  四边证据本身确凿故入，但合并时**不得**并入上述既有节点，须另建
  节点或加消歧标识（同 expand34 先例）。
- 图内同名核查（graph persons 18,635 人按姓名归一化精确匹配）：
  学生中 4 名有同名节点，即上述 4 名存疑；其余 105 名无同名节点。
  导师中 David B. Rutledge 图内已有 stub 节点（另有学生身份 stub
  David Boyden Rutledge，见上表注），Demetri Psaltis、Axel
  Scherer、Palghat P. Vaidyanathan（含 P. P. Vaidyanathan 变体）
  图内均无同名记录（合并时新建）。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200）解析 818 行，表头
  Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/
  Option/Advisors 逐字核对；Psaltis/Scherer/Vaidyanathan/Rutledge
  四组 109 行逐行核 Year/姓名/Thesis Type/Title/Institution/
  Advisors。
- 脚本逐条回核：109/109 条 evidence_note 所引论文题、First Name、
  Last Name、年份、Advisors 姓氏与 Institution 均在来源页原文
  （HTML 反转义后）中逐字命中；写出 CSV 后独立复核一遍，论文题
  逐字命中 109/109、与既有边重叠 0。抽检准确率自查：109/109 无误。

## 查核未入 / 留后续批次（不凑数）

- **Caltech EE Alumni 余部**：全表 818 行除 expand33 的 Cuk 组
  （9 行）、expand34 三组（116 行）与本批四组（109 行）外余 584
  行、154 个 Advisors 取值（含 Unknown 与空值）。可按导师整组续取
  （行数 / 年份）：McEliece 25（1986–2008）、Hassibi 23
  （2006–2025）、Yang 22（2008–2026，姓氏有歧义须先核全名）、
  Goodman 19（1989–2001）、Mead 15（1964–1997）、
  'Cuk, Middlebrook' 15（1980–1997，共同指导组，取时两边都入
  并标注，与 expand33 Cuk 单独组不重叠）、Bruck 14（1999–2024）、
  Perona 14（1997–2022）、Doyle 14（1987–2015）、Middlebrook 13
  （1962–1988）、George 13（1964–1975，姓氏须核全名）、
  Pickering 12（1949–1960）、Gould 11（1960–1995）、Posner 11
  （1978–1993）、McCann 11（1950–1964）、Effros 10
  （2002–2026）、Martel 10（1962–1988）、Low 8（2006–2022）、
  Bridges 8（1982–2005）、Faraon 7（2018–2022）、Nicolet 7
  （1964–1996）、Marandi 6、Sridhar 6、Grettenberg 6、Atwater 5、
  Abu-Mostafa 5 等；姓氏→全名须逐组核官方页后才可入边。
- 已大部入既有边、勿整组重取：Hajimiri 35 行中 34 行学生已有同姓
  导师边、Emami 12 行全部已有（按学生名+导师姓氏匹配实测，续取前
  逐对查重）。
- Advisors='Unknown' 39 行与空值 12 行不可入。全表 masters 共 14
  行，后续取组时 relation_type 记 ms。

## Magpie 使用

未用 Magpie：取表顺序由 expand34 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名逐组核 Caltech 官方页、逐行亲自核措辞已达标，
事实逐页核、模型线索不作证据，故无需 research 组找线索（实际
模型/token：无）。
