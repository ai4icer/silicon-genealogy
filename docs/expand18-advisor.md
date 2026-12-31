# 扩批18 师承边（+106 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand18.csv`（106 边，列同
`advisor_edges_expand17.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动未触碰。

口径：沿用 expand7–17——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Joseph M.
Hellerstein、James Demmel、Satish Rao、Alexandre Bayen、Alistair
Sinclair、Sylvia Ratnasamy（六位此前在全部批次中作导师均为 0 边）。
页上原文拼写照引未改：Hellerstein 整表 Vikram Sreekanti 2020 条目
题中「Infastructure」、Sinclair 整表 Anupam Gupta 2000 条目题首
「Embedddings」、Bayen 整表 Timothy Hunter 2014 条目题中
「Cyber- physical」。Bayen 整表 Theophile Cabannes 2022 有两条目
（题名一为「The impact of information-aware routing on road
traffic」、一为同题加「, from case studies to game-theoretical
analysis and simulations」后缀，不同 TechRpt 编号），同一
学生-导师对合并为 1 边，evidence_note 引后者（全题）。

取表说明：expand17 留置清单 10 张整表本批全部 curl 核标题行与条目数，
与留置数字逐一相符（见「留后续」）；按清单顺序取前六张整表
（25+24+19+15+14+10=107 条，合并 Bayen 整表内 Cabannes 重复
1 条后入边 106 ≥100），整表全入不挑拣，其余留后续批次。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Joseph M. Hellerstein」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hellerstein.html | 25 条（1999–2025） | 25 | expand17 留置表，本批先取；此前 0 边；数据库/分布式系统，含 Peter Bailis、Boon Thau Loo |
| UC Berkeley EECS「Ph.D. Dissertations - James Demmel」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/demmel.html | 24 条（1996–2026） | 24 | expand17 留置表；此前 0 边；数值线性代数/HPC，含 Inderjit Singh Dhillon、Xiaoye S. Li |
| UC Berkeley EECS「Ph.D. Dissertations - Satish Rao」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/rao.html | 19 条（2003–2023） | 19 | expand17 留置表；此前 0 边；理论 CS/图算法，含 Kamalika Chaudhuri、Kunal Talwar |
| UC Berkeley EECS「Ph.D. Dissertations - Alexandre Bayen」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bayen.html | 15 条（2010–2025） | 14 | expand17 留置表；此前 0 边；交通控制/移动性，含 Cathy Wu。Theophile Cabannes 2022 同题变体条目页上重复两次，合并为 1 边，故入边比整表少 1 |
| UC Berkeley EECS「Ph.D. Dissertations - Alistair Sinclair」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sinclair.html | 14 条（1994–2023） | 14 | expand17 留置表；此前 0 边；随机算法/计数，含 Anupam Gupta、Michael D. Mitzenmacher、Dana J. Randall |
| UC Berkeley EECS「Ph.D. Dissertations - Sylvia Ratnasamy」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ratnasamy.html | 10 条（2016–2026） | 10 | expand17 留置表；此前 0 边；网络系统，含 Justine Sherry、Kay Ousterhout |

合计整表 107 条、入边 106 条（差额为 Bayen 整表内重复条目合并
1 条），全部 phd，年份 1994–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5–17 已覆盖的 Berkeley 导师整表（清单见
expand10/14/15/16/17 文档）及 Michigan、Texas A&M AMSC、Pileggi、
EPFL Enz、Steyaert、刘深渊、HKUST ICDC、Caltech Hajimiri/Emami
等均未再用；本批六张整表此前均未整表入过。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件，
  归一化后既有学生-导师对 4,788 个）按学生-导师对（归一化去标点/
  大小写/重音）去重：本批 106 边重复 0，内部重复 0（Bayen 整表
  重复条目已按上合并）；六张整表除该合并外全入、无剔除。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同指导
  另一半边）：15 名——Peter Bailis、Boon Thau Loo（既有 Ion
  Stoica）；William TC Kramer（既有 David E. Culler）；Henry Lin、
  Kamalika Chaudhuri、Kunal Talwar（既有 Christos
  Papadimitriou）；Timothy Hunter、Aude Hofleitner（既有 Pieter
  Abbeel）；Christian Claudel（既有 Claire J. Tomlin）；Sarah
  McClure、Sam Son、Zhihong Luo、Xiang Gao、Radhika Mittal、
  Aisha Mushtaq（既有 Scott Shenker）。其余 91 名学生此前无任何
  既有导师边（归一化精确匹配）。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松匹配）：
  上述共同指导学生中 13 名（Peter Bailis、Boon Thau Loo、William
  TC Kramer、Henry Lin、Kamalika Chaudhuri、Kunal Talwar、
  Timothy Hunter、Aude Hofleitner、Christian Claudel、Sarah
  McClure、Sam Son、Aisha Mushtaq、Radhika Mittal）图内已有同名
  stub 节点（paper_count 0），合并时并该节点、勿新建。导师侧
  **Sylvia Ratnasamy** 图内已有同名节点「Sylvia P. Ratnasamy」
  （paper_count 0 的 stub，既有边为其作学生 Scott Shenker / Ion
  Stoica 2002），合并时并该节点；其余五位导师图内无记录。
  以下为同名/近名但**非同一人**，合并时勿并：**Conor Power**
  （Hellerstein，2025，分布式系统）≠ 图内 Conor Power
  （paper_count 1，ISCAS 2025 环振低温电子）；**Yang You**
  （Demmel，2020，分布式 ML）≠ 图内 Yang You（paper_count 1，
  RFIC 2014 PLL）；**Di Wang**（Rao，2017，图算法）≠ 图内
  Di Wang（paper_count 2，2026 芯粒处理器）；**Zhihong Luo**
  （Ratnasamy，2025，网络系统，既有 Shenker 边同人）≠ 图内
  Zhihong Luo（paper_count 1，TCAS-II 2018 DPLL）；**Xiang Gao**
  （Ratnasamy，2018，数据中心网络，既有 Shenker 边同人）≠ 图内
  Xiang Gao（paper_count 19，PLL 方向，含既有 Twente 2010
  Bram Nauta / Eric A. M. Klumperink 边）；**Kevin C. Chen**
  （Rao，2005）≠ 图内 Kevin Chen（paper_count 1，TMTT 2014
  PLL）/Kevin Zhijie Chen（既有边 Dawn Song 2015）。
- 其余学生图内无同名记录。James Cook、Elizabeth Yang、Jingcheng
  Liu、Sam Son、Sarah McClure 等常见名合并时仍按本批 Berkeley
  学位记录处理、勿凭姓名并入他校同名者。

## 抽检说明

- 6 张整表逐页亲自打开（curl 抓页），标题行「Ph.D. Dissertations -
  <导师>」均已核；条目数、论文题、学生名、年份与 CSV 逐条对照
  转录（25+24+19+15+14+10=107 条，合并 Bayen 重复条目后 106 边）。
- expand17 留置的其余 4 张整表本批亦 curl 核标题行与条目数
  （数字见下，与留置清单一致），未打开核条目入边；四位导师此前
  作导师亦均为 0 边（查重脚本核）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 其余已定位整表**（本批已达标未取，标题行与条目数已
  curl 核、与 expand17 留置数字一致，此前作导师均为 0 边）：
  Luca Trevisan 9 条、Nathan W. Cheung 9 条、Kameshwar Poolla
  8 条、Richard J. Fateman 7 条，合计 33 条，留 expand19 起
  按整表取（取前仍须核此前 0 边；单靠此四表不足 100，须另定位
  新整表补足）。
- **David A. Hodges（Berkeley）**（expand17 留置，本批未复核）：
  整表 28 条，但其作导师此前已有 4 边，整表取时须与既有边逐对
  查重（预期净增 ≤24），留后续批次。
- **Roger Howe（Berkeley）**（expand10–17 留置）：Faculty/howe.html
  此前返回 404，仍未定位其整表页，未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：六张整表由 expand17 留置清单直接定位，逐页亲自打开
核措辞已达标，模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
