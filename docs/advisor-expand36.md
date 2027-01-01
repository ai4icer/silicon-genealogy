# 扩批36 师承边（+104 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand36.csv`（104 边，列同
`advisor_edges_expand35.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 3dae117；并行批次文件
（bios 等 expand36 产出）未触碰。

口径：沿用 expand7–35——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批争议
隐藏 0 条）。Caltech Alumni 表不区分共同指导，relation_type 按 Thesis
Type 记（本批 104 条均为 phd，不主张唯一导师）。

取表说明：按 expand35 留置清单顺序，续取 Caltech EE Alumni 整表
McEliece 25 + Hassibi 23 + Yang 22 + Goodman 19 + Mead 15 = 104 条
（整表实测行数与留置清单一致，目标 +100 已达，无需顺延
'Cuk, Middlebrook' 组）。Yang 姓氏有歧义，已先核全名（见下表）：
22 篇论文题全为光流体/计算显微方向、年份 2008–2026，与 Changhuei
Yang 的方向与在职年份唯一吻合，整组入边，未跳过。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表 Advisors='McEliece' / 'Hassibi' / 'Yang' / 'Goodman' / 'Mead' 五整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批五组 104 行 | 104 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；104 行 Thesis Type 均为 phd、Institution 均为 California Institute of Technology |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Robert McEliece（McEliece） | 25 | 1986–2008 | Caltech EE 官方页 https://www.ee.caltech.edu/news/robert-mceliece-wins-ieee-alexander-graham-bell-medal 明文「Robert McEliece , Allen E. Puckett Professor and Professor of Electrical Engineering, has won the IEEE Alexander Graham Bell Medal for exceptional contributions to the advancement of communications sciences and engineering」；纠错码/迭代译码/通信方向与本组 25 篇论文题（LDPC/turbo-like codes 等）吻合 |
| Babak Hassibi（Hassibi） | 23 | 2006–2025 | Caltech EE 官方页 https://www.ee.caltech.edu/people/hassibi 明文「Babak Hassibi Mose and Lillian S. Bohn Professor of Electrical Engineering and Computing and Mathematical Sciences ... Assistant Professor, Caltech, 2001-03; Associate Professor, 2003-2008; Professor, 2008-2013」；信息论/信号处理/无线方向及 2001 年起在职与本组 23 篇论文题及年份吻合 |
| Changhuei Yang（Yang） | 22 | 2008–2026 | Caltech EAS 官方页 https://www.eas.caltech.edu/people/chyang 明文「Changhuei Yang Thomas G. Myers Professor of Electrical Engineering, Bioengineering and Medical Engineering ... Assistant Professor, Caltech, 2003-09; Associate Professor, 2009-10; Professor, 2010-16; Myers Professor, 2016- ... Research interests: biophotonics, microscopy, wavefront shaping」。**姓氏消歧**：本组 22 篇论文题全为 optofluidic/computational microscopy 方向（2008 年 Xin Heng「Optofluidic Microscopy」至 2026 年散斑光学传感），与 Changhuei Yang 方向及 2003 年起在职年份唯一吻合，Caltech EE 无其他 Yang 能对应此方向与时段，故整组记 Changhuei Yang |
| Rodney Goodman（Goodman） | 19 | 1989–2001 | Caltech 图书馆官方刊物 https://calteches.library.caltech.edu/3651/1/Neural.pdf 明文「Smyth did his graduate work with Associate Professor of Electrical Engineering Rodney Goodman」；College of Charleston 官方页 https://charleston.edu/engineering/faculty-and-staff/rod-goodman.php 补「In 1985, he joined the faculty of the California Institute of Technology ( Caltech ), where he was Professor of Electrical Engineering until 2001」且为 NSF 神经形态工程中心创始主任。神经网络/神经形态 VLSI/模式识别方向与在职年份与本组 19 篇论文题（neural networks/electronic nose 等，1989–2001）吻合 |
| Carver A. Mead（Mead） | 15 | 1964–1997 | Caltech 官方页 https://carvermead.caltech.edu/biography 明文「Carver A. Mead Gordon and Betty Moore Professor of Engineering and Applied Science, Emeritus ... Professor Mead taught at Caltech for over 30 years before retiring in 1999 ... pioneering contributions include Electron Tunneling, Semiconductor Interface Energies, Invention of the MESFET, Scaling of VLSI Technology ... Neuromorphic VLSI Circuit Systems」；电子隧穿/半导体/VLSI/神经形态方向与 1999 年退休与本组 15 篇论文题及 1964–1997 年份吻合 |

合计入边 104 条，全部 phd，年份 1964–2026，导师 5 位。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 6,741 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。五位导师此前均无既有导师边。
- 本批学生此前已有另一导师边：1 名——Wei Mao（Hassibi 组，Caltech
  2015）与既有边 Wei Mao→T. Kenneth Gustafson（UC Berkeley 2005）
  同名；两人分属不同校、不同导师、年份差 10 年，判定同名异人
  （见下），本边证据确凿故入，合并须分节点。
- **同名异人存疑 3 名（边入、合并须分开建节点）**：
  - Hui Jin（McEliece 组，Caltech 2001，turbo-like codes 论文）与
    图内 Hui Jin 节点（论文 2026、transceiver/RF 方向）年份差
    25 年、方向不合，判定同名异人；
  - Wei Mao（Hassibi 组，Caltech 2015，网络信息论论文）与既有边
    学生 Wei Mao（UC Berkeley 2005，Gustafson 组）及图内 Wei Mao
    节点（论文 2025–2026、device/digital-EDA 方向）均不合，
    判定同名异人；
  - Chao Han（Yang 组，Caltech 2015，显微成像论文）与图内 Chao
    Han 节点（论文 2024、analog/mixed-signal 方向）方向不合，
    判定同名异人。
  三边证据本身确凿故入，但合并时**不得**并入上述既有节点，须另建
  节点或加消歧标识（同 expand34/35 先例）。
- 图内同名核查（graph persons 18,787 人按姓名归一化精确匹配）：
  学生中 4 名有同名节点，即上述 3 名存疑 + Kea-Tiong Tang
  （Goodman 组，Caltech 2001，电子鼻神经形态 VLSI 论文）；后者
  经 IEEE SSCS 官方页核实为同一人（「M.S. and Ph.D. degrees in
  electrical engineering from the California Institute of Technology
  in 1998 and 2001 ... research focuses on bio-inspired learning
  chips, electronic noses」，现 National Tsing Hua University
  教授，与图内 2022–2026 年 digital/analog 论文吻合），合并时
  可并入既有节点。其余 100 名无同名节点。五位导师图内均无同名
  记录（合并时新建；图内另有 Mahnaz Hassibi 与多位其他 Yang，
  均非本批导师，勿误并）。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200，1,290,022 字节）解析
  818 行，表头 Year/First Name/Last Name/Thesis Type/Title/
  Institution/Doi/Option/Advisors 逐字核对；McEliece/Hassibi/
  Yang/Goodman/Mead 五组 104 行逐行核 Year/姓名/Thesis Type/
  Title/Institution/Advisors。
- 脚本逐条回核：104/104 条 evidence_note 所引论文题、First Name、
  Last Name、年份、Advisors 姓氏与 Institution 均在来源页原文
  （HTML 反转义后）中逐字命中；写出 CSV 后独立复核一遍，论文题
  逐字命中 104/104、与既有边重叠 0。抽检准确率自查：104/104 无误。

## 查核未入 / 留后续批次（不凑数）

- **Caltech EE Alumni 余部**：全表 818 行除 expand33 的 Cuk 组
  （9 行）、expand34 三组（116 行）、expand35 四组（109 行）与
  本批五组（104 行）外余 480 行、149 个 Advisors 取值（含
  Unknown 与空值）。可按导师整组续取（行数 / 年份）：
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
- 已大部入既有边、勿整组重取：Hajimiri 35 行、Emami 12 行
  （expand35 实测学生大部已有同姓导师边，续取前逐对查重）。
- Advisors='Unknown' 39 行与空值 12 行不可入。全表 masters 共 14
  行，后续取组时 relation_type 记 ms。

## Magpie 使用

未用 Magpie：取表顺序由 expand35 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名（含 Yang 消歧）逐组核官方页、逐行亲自核
措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组找
线索（实际模型/token：无）。
