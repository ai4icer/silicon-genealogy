# 扩批13 师承边（+137 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand13.csv`（137 边，列同
`advisor_edges_expand12.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动（bios_expand13 等）未触碰。

口径：沿用 expand7–12——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（整表标题 +
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏
0 条，无条目因争议剔除）。Berkeley 导师页不区分共同指导，
relation_type 一律记 phd（不主张唯一导师）。四位导师按整表页名入：
David E. Culler、Leon O. Chua、Costas J. Spanos、Pieter Abbeel。
Culler 整表「KALYANARAMAN SHANKARI」全大写，学生名记
Kalyanaraman Shankari、evidence_note 按页原文引。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - David E. Culler」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/culler.html | 35 条（1993–2023） | 35 | 此前 0 边；传感器网络/系统，含 Philip A. Levis、Andrea Carol Arpaci-Dusseau、Seth Copen Goldstein |
| UC Berkeley EECS「Ph.D. Dissertations - Leon O. Chua」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/chua.html | 25 条（1973–2009） | 25 | 此前 0 边；非线性电路/细胞神经网络，含 Stephen P. Boyd、Sung M. Kang、Michael P. Kennedy |
| UC Berkeley EECS「Ph.D. Dissertations - Costas J. Spanos」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/spanos.html | 35 条（1990–2023） | 35 | 此前 0 边；半导体制造/统计建模，含 Gary S. May、Ruoxi Jia |
| UC Berkeley EECS「Ph.D. Dissertations - Pieter Abbeel」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/abbeel.html | 42 条（2013–2026） | 42 | 此前 0 边；机器人学习，含 Chelsea Finn、John Schulman、Jonathan Ho |

合计 137 边，全部 phd，年份 1973–2026，学位机构均为
University of California, Berkeley。整表内无重复条目。

避开已覆盖整表：expand5–12 已覆盖的 Berkeley 导师整表（清单见
expand10/11/12 文档，含 Malik/Darrell/Stoica/Papadimitriou/Russell/
Jordan）及 Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、
刘深渊、HKUST ICDC、Caltech Hajimiri/Emami 等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件）
  按学生-导师对（归一化去标点/大小写/重音）去重：本批 137 边重复 0，
  内部重复 0；四位导师此前在全部批次中均为 0 边，整表全入、无剔除。
- 本批 20 名学生图内已有同名/变体记录（按姓名归一化精确匹配 graph
  persons 与全部师承批次核对），分三类：
  - 既有边为同一论文题+年份的另一张 Berkeley 整表（或既有边注已
    明文共同指导），可确认同一人、共同指导的另一导师边，合并时并
    同一节点（14 名）：**John Kolb、Kalyanaraman Shankari、Kaifei
    Chen**（Culler / 既有 Randy H. Katz）、**Virginia Smith**
    （Culler / 既有 Michael I. Jordan）、**Xiaofan Fred Jiang**
    （Culler / 既有 Scott Shenker）、**Thorsten H. von Eicken**
    （Culler / 既有 John Wawrzynek，既有边注明文 co-advisor
    David E. Culler）、**Olivia Watkins、Coline Devin**（Abbeel /
    既有 Trevor Darrell）、**Joshua Achiam**（Abbeel / 既有
    S. Shankar Sastry）、**Thanard Kurutach、Dylan
    Hadfield-Menell、Rohin Shah**（Abbeel / 既有 Stuart J.
    Russell）、**Teodor Moldovan**（Abbeel / 既有 Michael I.
    Jordan）、**Kourosh Hakhamaneshi**（Abbeel / 既有 Vladimir
    Stojanovic，主表边注明文「advisor: Pieter Abbeel and Vladimir
    Stojanovic」）。
  - 图内已有其他导师边、年份/机构不衔接，**同名消歧警告**（边本身
    为整表明文成立，勿未经核对直接并节点）：Jing Xue（Spanos
    2009 / 既有 Hoi Lee 2016）、Arjun Singh（Abbeel 2016 / 既有
    William J. Dally、Stanford 2005）。
  - 仅图内同名记录、无既有师承边，**同名消歧警告**：Ming Jin
    （Spanos 2017；图内同名者为 2023 年硅光发射机论文作者）、
    Kun Qian（Spanos 2015；图内同名者 2025 年 1 篇）、Gary S. May
    （Spanos 1991；图内 stub，简介为 UC Davis 校长、半导体制造
    方向，与本批论文方向衔接、很可能同一人，合并前仍须核）、
    YuXuan Liu（Abbeel 2023；图内「Yuxuan Liu」为 2024–2026 年
    RF 收发方向 10 篇，几乎必为两人）。
- 其余 117 名学生图内无同名记录。导师侧：Pieter Abbeel 图内已有
  节点（paper_count 1），David E. Culler、Leon O. Chua、
  Costas J. Spanos 图内无记录。

## 抽检说明

- 4 张整表逐页亲自打开，标题行「Ph.D. Dissertations - <导师>」
  均已核；条目数、论文题、学生名、年份与 CSV 逐条对照转录
  （35+25+35+42=137）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Roger Howe**（expand10–12 留置）：本批仍未定位其整表页，
  未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。
- Berkeley EECS Faculty 整表其余导师：本轮检索已定位 Alexei
  (Alyosha) Efros（Faculty/efros.html）与 Sergey Levine
  （Faculty/svlevine.html）两张整表，未取、留后续批次按整表取；
  其余 CS/EE 方向导师未检索定位，留后续。

## Magpie 使用

未用 Magpie：四张整表由公开检索直接定位 Berkeley EECS Faculty
学位论文页，逐页亲自打开核措辞已达标，模型线索不作证据，
故无需 research 组找线索（实际模型/token：无）。
