# 扩批16 师承边（+107 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand16.csv`（107 边，列同
`advisor_edges_expand15.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动未触碰。

口径：沿用 expand7–15——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名：整表标题作「Kristofer Pister」，
advisor 按图内 canonical 记 Kristofer S. J. Pister，evidence_note 引
整表标题原文；Laurent El Ghaoui、Ken Goldberg、Richard M. White、
Katherine A. Yelick 按整表页名入（图内此前无记录）。Pister 整表
Brian S. Leibowitz 2004 条目题作「CMOS Imaginng Receivers for
Free-Space Optical Communication」（Imaginng 为页上原文拼写），
evidence_note 按页原文引，未改。Pister 整表 Mauricio Bustamante
Eguiguren 2024 同题条目在页上重复出现两次，同一学生-导师对合并
为 1 边（见下）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Laurent El Ghaoui」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/elghaoui.html | 20 条（2004–2026） | 20 | expand15 留置表，本批先取；此前 0 边；凸优化/机器学习，含 Mert Pilanci、Gert R. G. Lanckriet |
| UC Berkeley EECS「Ph.D. Dissertations - Ken Goldberg」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/goldberg.html | 14 条（2009–2026） | 14 | expand14/15 留置，本批定位整表页；此前 0 边；机器人学习/操作，含 Jeffrey Mahler、Daniel Seita |
| UC Berkeley EECS「Ph.D. Dissertations - Kristofer Pister」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/pister.html | 34 条（1999–2024） | 33 | expand15 留置，本批定位整表页；此前 0 边（作导师）；MEMS/微机器人/低功耗无线，含 Brett A. Warneke、Alyosha Christopher Molnar。Mauricio Bustamante Eguiguren 2024 同题条目页上重复两次，合并为 1 边，故入边比整表少 1 |
| UC Berkeley EECS「Ph.D. Dissertations - Richard M. White」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/white.html | 21 条（1966–2006） | 21 | 此前 0 边；MEMS/声波器件，含 Amit Lal、Jonathan J. Bernstein |
| UC Berkeley EECS「Ph.D. Dissertations - Katherine A. Yelick」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/yelick.html | 19 条（1995–2025） | 19 | 此前 0 边；高性能计算/并行编程，含 Arvind Krishnamurthy、Soumen Chakrabarti |

合计整表 108 条、入边 107 条（差额为 Pister 整表内重复条目合并
1 条），全部 phd，年份 1966–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5–15 已覆盖的 Berkeley 导师整表（清单见
expand10/14/15 文档，含 Gray/Brodersen/Newton/Keutzer/Rabaey/
King Liu/Sangiovanni-Vincentelli/Hu/Brayton/Wawrzynek/Asanović/
Sanders/Meyer/Pilawa/Niknejad/Chang-Hasnain/Yablonovitch/
Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/Nikolic/Alon/Boser/
Muller/Clark Nguyen/Kuh/Subramanian/Patterson/Javey/Lee/Bokor/
Varaiya/Shenker/Tse/Ramchandran/Sahai/Fearing/Sastry/Katz/
Papadimitriou/Russell/Jordan/Malik/Darrell/Stoica/Culler/Chua/
Spanos/Abbeel/Efros/Levine/Song/Tomlin/Anantharam/Walrand/
Vazirani/Bajcsy/Bartlett/Arcak）及 Michigan、Texas A&M AMSC、
Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST ICDC、Caltech
Hajimiri/Emami 等均未再用；本批五张整表此前均未整表入过，五位
导师此前在全部批次中均为 0 边（作导师）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件，
  归一化后既有学生-导师对 4,565 个）按学生-导师对（归一化去标点/
  大小写/重音）去重：本批 107 边重复 0，内部重复 0（Pister 整表
  重复条目已按上合并为 1 边）；五张整表除该合并外全入、无剔除。
- 本批内共同指导：无同一学生在两张整表重复出现。
- 本批 6 名学生图内已有同名记录且已有其他导师边（按姓名归一化
  精确匹配 graph persons 与全部师承批次核对；图内均为 paper_count 0
  的 stub 节点），既有边均为同题+同年份的另一张 Berkeley 整表
  （Alex Moreno 既有边为 Berkeley 2023 年份页明文共同指导标注），
  可确认同一人、共同指导的另一导师边，合并时并同一节点：
  **Alejandro Escontrela Dieguez**（Goldberg / 既有 Pieter Abbeel，
  均 2026 Berkeley）、**Mauricio Bustamante Eguiguren**（Pister /
  既有 Michel Maharbiz，均 2024 Berkeley）、**Alex Moreno**
  （Pister / 既有 Ali M. Niknejad，均 2023 Berkeley）、**Oliver Chen**
  （Pister / 既有 Michel Maharbiz，均 2022 Berkeley）、
  **Nishita Deka**（Pister / 既有 Vivek Subramanian，均 2019
  Berkeley）、**Travis Massey**（Pister / 既有 Michel Maharbiz，
  均 2018 Berkeley）。无同名消歧警告条目。
- **Filip Maksimovic**（Pister，2018）图内已有同名节点
  （paper_count 1）且无既有导师边，合并时并该节点。
- 其余学生图内无同名记录。Zihao Chen、Huang Huang、Lydia Lee、
  Oliver Chen 等常见名合并时仍按本批 Berkeley 学位记录处理、
  勿凭姓名并入他校同名者。导师侧：Kristofer S. J. Pister 图内
  已有节点（paper_count 1），其余四位导师图内无记录。

## 抽检说明

- 5 张整表逐页亲自打开（curl 抓页），标题行「Ph.D. Dissertations -
  <导师>」均已核；条目数、论文题、学生名、年份与 CSV 逐条对照
  转录（20+14+34+21+19=108 条，合并 Pister 重复条目后 107 边）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **David A. Hodges（Berkeley）**：本批定位 Faculty 整表页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hodges.html
  （标题「Ph.D. Dissertations - David A. Hodges」，28 条），但其作
  导师此前已有 4 边，不合本批「此前 0 边导师」口径，未打开核条目
  入边，留后续批次整表取并与既有边查重。
- **Roger Howe（Berkeley）**（expand10–15 留置）：本批试
  Faculty/howe.html 返回 404，仍未定位其整表页，未单独收边，
  留后续整表确认。
- **Berkeley 其余已定位整表**（本批已达标未取，标题行与条目数已
  curl 核）：Lotfi A. Zadeh 46 条、Andrew R. Neureuther 40 条、
  Ming C. Wu 32 条、Joseph M. Hellerstein 25 条、James Demmel
  24 条、Satish Rao 19 条、Alexandre Bayen 15 条、Alistair
  Sinclair 14 条、Sylvia Ratnasamy 10 条、Luca Trevisan 9 条、
  Nathan W. Cheung 9 条、Kameshwar Poolla 8 条、Richard J.
  Fateman 7 条，留 expand17 起按整表取（取前仍须核此前 0 边）。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：五张整表由 expand15 留置清单与公开整表页直接定位，
逐页亲自打开核措辞已达标，模型线索不作证据，故无需 research 组
找线索（实际模型/token：无）。
