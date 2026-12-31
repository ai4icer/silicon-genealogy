# 扩批8 师承边（+117 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand8.csv`（117 边，列同
`advisor_edges_expand7.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。

口径：沿用 expand7——每条须公开整表明文（学位论文库导师页），evidence_url
均亲自打开核措辞，evidence_note 逐条引原文（页标题「Ph.D. Dissertations -
<导师>」+ 论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入。Berkeley
导师页不区分共同指导，relation_type 一律记 phd（不主张唯一导师），与既有
Faculty 页证据同口径。三位导师图内此前均无记录、按整表页名入
（Edward A. Lee、Jeffrey Bokor、Pravin Varaiya）；117 名学生中 5 名图内
已有同名记录（见查重，含同名消歧警告），其余为新人物、证据为整表明文。
Varaiya 整表一题在页上即拼作「Competitve Growth Models」，evidence_note
按页原文引，未改正。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Edward A. Lee」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/lee.html | 43 条（1990–2026） | 43 | expand7 留置表，本批先取；嵌入式/信息物理系统/DSP，含 Stephen A. Edwards、Shuvra S. Bhattacharyya、Soonhoi Ha |
| UC Berkeley EECS「Ph.D. Dissertations - Jeffrey Bokor」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bokor.html | 18 条（1997–2025） | 18 | expand7 留置表，本批先取；纳米磁学/自旋器件/EUV 光刻 |
| UC Berkeley EECS「Ph.D. Dissertations - Pravin Varaiya」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/varaiya.html | 56 条（1967–2015） | 56 | 此前 0 边；控制/通信网络/智能交通，含 Andrea J. Goldsmith、Steven H. Low、Jean C. Walrand、Vivek S. Borkar |

合计 117 边，全部 phd，年份 1967–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5/6/7 已覆盖的 Berkeley
Gray/Brodersen/Newton/Keutzer/Rabaey/King Liu/Sangiovanni-Vincentelli/
Hu/Brayton/Wawrzynek/Asanović/Sanders/Meyer/Pilawa/Niknejad/
Chang-Hasnain/Yablonovitch/Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/
Nikolic/Alon/Boser/Muller/Clark Nguyen/Kuh/Subramanian/Patterson/Javey，
以及 Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 117 边重复 0，内部重复 0；
  三位导师此前在全部批次中均为 0 边，整表全入、无剔除。
- 本批 5 名学生图内已有同名记录，**均为同名消歧警告**——边本身为
  整表明文成立，但合并入图时须先消歧、勿直接并到图内同名节点：
  - **Ye Zhou**（本批：Edward A. Lee，2007，actor 网络接口理论）：
    图内 stub 已有师承边 Constance Chang-Hasnain（2008，高对比度光栅
    光电子器件）。同校 EECS 相隔一年两个无关方向博士，几乎必为两人。
  - **Chao Chen**（本批：Pravin Varaiya，2002，高速公路 PeMS）：
    图内 Chao Chen（陈超）为射频/ADPLL 方向论文作者（2015–2025），
    已有师承边 Jianhui Wu（东南大学）。几乎必为两人。
  - **Jie Liu**（本批：Edward A. Lee，2001，嵌入式系统建模）：
    图内 Jie Liu（刘杰）为清华 2022 年硕士（导师 Wenhua Chen）、
    器件/RF 方向。几乎必为两人。
  - **Yang Zhao**（本批：Edward A. Lee，2009，并发实时系统）：
    图内 Yang Zhao（赵阳）为上海交大副研究员、生物医学传感/AI 加速
    方向（论文 2017–2026）。很可能非同一人，合并前须核学位年份。
  - **Yan Wang**（本批：Jeffrey Bokor，2005，按需喷墨光刻）：
    图内 Yan Wang（王燕）为清华集成电路学院教授、器件建模/EDA/
    宽禁带方向。很可能非同一人，合并前须核学位年份与方向。
- 其余 112 名学生图内无同名记录（按姓名精确匹配 graph persons 与
  全部师承批次核对）。

## 查核未入 / 留后续批次（不凑数）

- **Scott Shenker（Berkeley）**：整表 25 条（2002–2026，网络/分布式
  系统，含 Matei Zaharia、Sylvia P. Ratnasamy）已打开核措辞，
  本批已达标未入，留 expand9 整表取：
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/shenker.html
- **David Tse（Berkeley）**：整表 11 条（2002–2013，无线通信/信息论）
  已检索核标题与条目，同上留后续：
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/tse.html
- **Jaijeet Roychowdhury（Berkeley）**：Faculty 页存在但为空表
  （仅页标题、0 条），未入：
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jr.html
- **S. Shankar Sastry（Berkeley）**：本轮检索未定位到带导师措辞的
  Faculty 整表页，未入（与 expand7 Ming Wu/Costas Spanos 同类情况）。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：整表线索由公开检索直接定位 Berkeley EECS Faculty
学位论文页，逐页亲自打开核措辞已达标，模型线索不作证据，
故无需 research 组找线索（实际模型/token：无）。
