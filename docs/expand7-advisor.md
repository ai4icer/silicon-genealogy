# 扩批7 师承边（+118 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand7.csv`（118 边，列同
`advisor_edges_expand6.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。

口径：每条须公开整表明文（学位论文库导师页），evidence_url 均亲自打开核
措辞，evidence_note 逐条引原文（页标题「Ph.D. Dissertations - <导师>」+
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入。Berkeley 导师页
不区分共同指导，relation_type 一律记 phd（不主张唯一导师），与既有
Faculty 页证据同口径。四位导师图内此前均无记录、按整表页名入
（Ernest S. Kuh、Vivek Subramanian、David A. Patterson、Ali Javey）；
118 名学生中 10 名图内已有同名记录（见查重），其余为新人物、
证据为整表明文。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Ernest S. Kuh」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/kuh.html | 37 条（1960–2000） | 37 | 此前 0 边；EDA/版图与网络理论，含 Massoud Pedram、Kwang-Ting Cheng、Chung-Kuan Cheng、Sanjit K. Mitra |
| UC Berkeley EECS「Ph.D. Dissertations - David A. Patterson」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/patterson.html | 36 条（1983–2017） | 36 | 此前 0 边；计算机体系结构/RISC-V，含 Andrew Waterman、Christoforos Kozyrakis |
| UC Berkeley EECS「Ph.D. Dissertations - Vivek Subramanian」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/subramanian.html | 30 条（2005–2022） | 30 | 此前 0 边（图内 Vijay Subramanian 为另一人，未混）；印刷/柔性电子器件 |
| UC Berkeley EECS「Ph.D. Dissertations - Ali Javey」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/javey.html | 15 条（2013–2026） | 15 | 此前 0 边；纳米器件/二维半导体。末条 Rehan Kapadia 论文题在整表页上即截断为「Material Science and Device Physics of」，evidence_note 按页原文引，未补全 |

合计 118 边，全部 phd，年份 1960–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5/6 已覆盖的 Berkeley
Gray/Brodersen/Newton/Keutzer/Rabaey/King Liu/Sangiovanni-Vincentelli/
Hu/Brayton/Wawrzynek/Asanović/Sanders/Meyer/Pilawa/Niknejad/
Chang-Hasnain/Yablonovitch/Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/
Nikolic/Alon/Boser/Muller/Clark Nguyen，以及 Michigan、Texas A&M AMSC、
Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST ICDC、Caltech Hajimiri/Emami
等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次）按学生-导师对
  （归一化去标点/大小写）去重：本批 118 边重复 0，内部重复 0；
  四位导师此前在全部批次中均为 0 边，整表全入、无剔除。
- 本批 7 名学生图内已有其他导师边、本批为其另一导师边（整表明文，
  非同名异人）：Muhammed Karim（已有 Elad Alon）、
  Eung Seok Park（已有 Tsu-Jae King Liu）、Andrew Waterman / Henry Cook /
  Scott Beamer / Sarah Bird / Zhangxi Tan（均已有 Krste Asanović，
  Patterson 与 Asanović 共同指导 RISC-V 一代，与整表明文一致）。
- 图内已有同名记录但此前无师承边 3 名：Kwang-Ting Cheng、
  Chung-Kuan Cheng（图内为 EDA 方向论文作者，与 Kuh 整表方向一致）、
  Kevin Chen——**同名风险**：图内 Kevin Chen 为 2014 年 TMTT 注入锁定
  PLL 论文作者，本批 Kevin Chen 为 Javey 组材料/柔性衬底方向 2017 年
  博士，两者很可能非同一人；边本身为整表明文成立，但合并入图时须
  做同名消歧、勿直接并到图内 Kevin Chen 节点。
- 姓名 token 重叠 ≥2 的近名复核：其余命中均为常见名 token 巧合
  （如 Wei-Ming Dai 与 Wei-Ming Chen），无同导师变体重复。

## 查核未入 / 留后续批次（不凑数）

- **Edward A. Lee（Berkeley）**：整表 43 条（1990–2026，嵌入式/DSP）
  已打开核措辞，本批已达标未入，留 expand8 整表取：
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/lee.html
- **Jeffrey Bokor（Berkeley）**：整表 18 条（1997–2025，纳米磁学/器件）
  已打开核措辞，同上留后续：
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bokor.html
- **Ming Wu、Costas Spanos（Berkeley）**：本轮检索未定位到带导师措辞的
  Faculty 整表页，未入（与 expand6 Kristofer Pister 等同类情况）。
- **Caltech EE Alumni 整表余部**（Tai/Scherer/Yariv/Vaidyanathan/Hassibi
  等，expand5 留置）：本轮打开核了表头与 Advisors 列措辞，整表 2,549 行
  需逐段取，留后续专批，未入本批。

## Magpie 使用

未用 Magpie：整表线索由公开检索直接定位 Berkeley EECS Faculty
学位论文页，逐页亲自打开核措辞已达标，模型线索不作证据，
故无需 research 组找线索（实际模型/token：无）。
