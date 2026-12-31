# 扩批17 师承边（+116 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand17.csv`（116 边，列同
`advisor_edges_expand16.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动未触碰。

口径：沿用 expand7–16——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Lotfi A. Zadeh、
Andrew R. Neureuther、Ming C. Wu（三位此前在全部批次中作导师均为
0 边，图内亦无记录）。页上原文拼写照引未改：Neureuther 整表
Richard A. Ferguson 1991 条目题中「Lithograpy」、Fredereick M. Tesche
1971（姓名拼写）；Wu 整表 Ming-Chun Tien 2009 条目题首「SIlicon」。
Wu 整表 Philip Jacobson 2024 与 Jianheng Luo 2024 两条目各在页上
同题重复出现两次（不同 TechRpt 编号），同一学生-导师对各合并为
1 边（见下）。

取表说明：expand16 留置清单 14 张整表本批全部 curl 核标题行与条目数，
与留置数字逐一相符（见「留后续」）；按清单顺序取前三张整表
（46+40+32=118 条，合并 Wu 整表内重复 2 条后入边 116 ≥100），
整表全入不挑拣，其余留后续批次。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Lotfi A. Zadeh」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/zadeh.html | 46 条（1963–1998） | 46 | expand16 留置表，本批先取；此前 0 边；模糊逻辑/系统理论，含 Pravin P. Varaiya、Jyh-Shing Jang、John Yen |
| UC Berkeley EECS「Ph.D. Dissertations - Andrew R. Neureuther」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/neureuther.html | 40 条（1969–2021） | 40 | expand16 留置表；此前 0 边；光刻建模/TCAD，含 Alfred K.-K. Wong、Kawthar A. El Hamid Zaki |
| UC Berkeley EECS「Ph.D. Dissertations - Ming C. Wu」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/wu.html | 32 条（2005–2025） | 30 | expand16 留置表；此前 0 边；硅光/MEMS 光子学，含 Tae Joon Seok、Pei-Yu Chiou。Philip Jacobson 2024、Jianheng Luo 2024 同题条目页上各重复两次，合并为各 1 边，故入边比整表少 2 |

合计整表 118 条、入边 116 条（差额为 Wu 整表内重复条目合并
2 条），全部 phd，年份 1963–2025，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5–16 已覆盖的 Berkeley 导师整表（清单见
expand10/14/15/16 文档，含 Gray/Brodersen/Newton/Keutzer/Rabaey/
King Liu/Sangiovanni-Vincentelli/Hu/Brayton/Wawrzynek/Asanović/
Sanders/Meyer/Pilawa/Niknejad/Chang-Hasnain/Yablonovitch/
Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/Nikolic/Alon/Boser/
Muller/Clark Nguyen/Kuh/Subramanian/Patterson/Javey/Lee/Bokor/
Varaiya/Shenker/Tse/Ramchandran/Sahai/Fearing/Sastry/Katz/
Papadimitriou/Russell/Jordan/Malik/Darrell/Stoica/Culler/Chua/
Spanos/Abbeel/Efros/Levine/Song/Tomlin/Anantharam/Walrand/
Vazirani/Bajcsy/Bartlett/Arcak/El Ghaoui/Goldberg/Pister/White/
Yelick）及 Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、
刘深渊、HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批三张
整表此前均未整表入过。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件，
  归一化后既有学生-导师对 4,672 个）按学生-导师对（归一化去标点/
  大小写/重音）去重：本批 116 边重复 0，内部重复 0（Wu 整表
  重复条目已按上合并）；三张整表除该合并外全入、无剔除。
- 本批内共同指导：无同一学生在两张整表重复出现；116 名学生此前
  均无任何既有导师边（归一化精确匹配），故本批无共同指导另一
  导师边待并。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松匹配）：
  **Pravin P. Varaiya**（Zadeh，1966）图内已有同名节点
  「Pravin Varaiya」（paper_count 0 的 stub，已作导师入边，
  其整表 expand 早期已入），合并时并该节点、勿新建。
  以下为同名/近名但**非同一人**，合并时勿并：**Edward T.-Z. Lee**
  （Zadeh，1972）≠ 图内 Edward Lee（paper_count 3）/Edward A. Lee/
  Edward Kihyen Lee（既有边 Randy H. Katz 1993）；**Albert Chang**
  （Zadeh，1964）≠ Albert Hsu Ting Chang（既有边 Hae-Seung Lee
  2013）；**Michael V. Williamson**（Neureuther，2003）≠
  Michael C. Williamson（既有边 Edward A. Lee 1998）。
- 其余学生图内无同名记录。Michael H. Smith、John Yen、Eric Chin、
  Kevin Han、Jeffrey Chou、Jin Yao 等常见名合并时仍按本批 Berkeley
  学位记录处理、勿凭姓名并入他校同名者。导师侧三位图内均无记录。

## 抽检说明

- 3 张整表逐页亲自打开（curl 抓页），标题行「Ph.D. Dissertations -
  <导师>」均已核；条目数、论文题、学生名、年份与 CSV 逐条对照
  转录（46+40+32=118 条，合并 Wu 重复条目后 116 边）。
- expand16 留置的其余 11 张整表本批亦 curl 核标题行与条目数
  （数字见下，与留置清单一致），未打开核条目入边。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 其余已定位整表**（本批已达标未取，标题行与条目数已
  curl 核、与 expand16 留置数字一致，此前作导师均为 0 边）：
  Joseph M. Hellerstein 25 条、James Demmel 24 条、Satish Rao
  19 条、Alexandre Bayen 15 条、Alistair Sinclair 14 条、Sylvia
  Ratnasamy 10 条、Luca Trevisan 9 条、Nathan W. Cheung 9 条、
  Kameshwar Poolla 8 条、Richard J. Fateman 7 条，合计 140 条，
  留 expand18 起按整表取（取前仍须核此前 0 边）。
- **David A. Hodges（Berkeley）**：整表页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hodges.html
  （标题「Ph.D. Dissertations - David A. Hodges」，28 条，本批
  curl 复核条目数），但其作导师此前已有 4 边，整表取时须与既有
  边逐对查重（预期净增 ≤24），留后续批次。
- **Roger Howe（Berkeley）**（expand10–16 留置）：Faculty/howe.html
  此前返回 404，仍未定位其整表页，未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：三张整表由 expand16 留置清单直接定位，逐页亲自打开
核措辞已达标，模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
