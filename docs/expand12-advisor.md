# 扩批12 师承边（+144 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand12.csv`（144 边，列同
`advisor_edges_expand11.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动（bios_expand12 等）未触碰。

口径：沿用 expand7–11——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（整表标题 +
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏
0 条，无条目因争议剔除）。Berkeley 导师页不区分共同指导，
relation_type 一律记 phd（不主张唯一导师）。三位导师按整表页名入：
Jitendra Malik、Trevor Darrell、Ion Stoica。Darrell 整表
「SETH PARK」全大写，学生名记 Seth Park、evidence_note 按页原文引。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Jitendra Malik」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/malik.html | 55 条（1988–2026，含 1 条重复条目） | 54 | 此前 0 边；计算机视觉，含 Alexei A. Efros、Pietro Perona、Georgia Gkioxari |
| UC Berkeley EECS「Ph.D. Dissertations - Trevor Darrell」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/darrell.html | 40 条（2010–2026） | 40 | 此前 0 边；视觉/多模态学习，含 Yangqing Jia、Deepak Pathak、Ronghang Hu |
| UC Berkeley EECS「Ph.D. Dissertations - Ion Stoica」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/stoica.html | 50 条（2002–2026） | 50 | 此前 0 边；分布式系统，含 Matei Zaharia、Sylvia P. Ratnasamy、Woosuk Kwon |

合计 144 边，全部 phd，年份 1988–2026，学位机构均为
University of California, Berkeley。

Malik 整表页上 Zhe Cao 2021 条目（「Perceiving 3D Humans and Objects
in Motion」）重复出现两次，入边只计 1 条。Jerome Quenum 2025 同题
论文同时列于 Malik 与 Darrell 两张整表、Ashley Michelle Eden 2010
同题论文亦然（共同指导），两组边均入（导师对不同、非重复）。

避开已覆盖整表：expand5–11 已覆盖的 Berkeley 导师整表（清单见
expand10/11 文档，含 Papadimitriou/Russell/Jordan）及 Michigan、
Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST ICDC、
Caltech Hajimiri/Emami 等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件）
  按学生-导师对（归一化去标点/大小写/重音）去重：本批 144 边重复 0，
  内部重复 0（Malik 页内重复条目已去重，见上）；三位导师此前在全部
  批次中均为 0 边（Malik/Darrell/Stoica 仅在既有边的 evidence_note
  或学生名中出现，如 Ameer Haj Ali 的 Asanović 边注、Sheng Shen 与
  Colorado Reed 的 Keutzer 边注、Sharad Malik 学生名），整表全入、
  无剔除。
- 本批 19 名学生图内已有同名/变体记录（按姓名归一化精确匹配 graph
  persons 与全部师承批次核对），分三类：
  - 既有边 evidence_note 已明文提及本批导师、可确认同一人（共同
    指导的另一导师边，合并时并同一节点）：**Sheng Shen**（Darrell
    2024，既有 Keutzer 边）、**Colorado Reed**（Darrell 2023，既有
    Keutzer 边）、**Ameer Haj Ali**（Stoica 2020，既有 Asanović 边
    注明共同指导；图内作 Ameer Haj-Ali）。
  - 图内已有其他导师边、合并前须核是否共同指导或同名异人（边本身
    为整表明文成立，勿未经核对直接并节点）：Anastasios Angelopoulos
    （Malik 2024 / 既有 Michael I. Jordan）、Hao Zhang（Malik 2007 /
    既有 Kannan Ramchandran）、David Royal Martin（Malik 2002 / 既有
    David A. Patterson）、Ritwik Gupta（Darrell 2025 / 既有
    S. Shankar Sastry）、Yang Gao（Darrell 2019 / 既有 Howard Cam
    Luong）、Ning Zhang（Darrell 2015 / 既有 Robert W. Brodersen）、
    Huseyin Elibol（Stoica 2022 / 既有 Michael I. Jordan）、
    Philipp Moritz（Stoica 2019 / 既有 Michael I. Jordan）、
    Haoyuan Li（Stoica 2018 / 既有 Scott Shenker、Wenjian Yu）、
    Matei Zaharia（Stoica 2013 / 既有 Scott Shenker）、
    Andrey Ermolinskiy（Stoica 2011 / 既有 Scott Shenker）、
    Sylvia P. Ratnasamy（Stoica 2002 / 既有 Scott Shenker）。
  - 仅图内同名记录、无既有师承边，**同名消歧警告**：Ashish Kumar
    （Malik 2023；图内同名者为 2025 年 imec-Netherlands 署名论文
    作者）、Ke Li（Malik 2019；图内同名者 2022–2025 年 7 篇）、
    Xin Wang（Darrell 2020；图内同名者 2024–2026 年 5 篇）、
    Guanhua Wang（Stoica 2022；图内同名者 2022 年 1 篇）。
- 其余学生图内无同名记录。导师侧：Ion Stoica 图内已有节点
  （paper_count 1），Jitendra Malik、Trevor Darrell 图内无记录。

## 抽检说明

- 3 张整表逐页亲自打开，标题行「Ph.D. Dissertations - <导师>」
  均已核；条目数、论文题、学生名、年份与 CSV 逐条对照转录
  （54+40+50=144，Malik 页 55 条含 1 条页内重复）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Roger Howe**（expand10/11 留置）：本批仍未定位其整表页，
  未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。
- Berkeley EECS Faculty 整表其余导师（CS 方向如系统/PL/理论等）
  本批未检索定位，留后续批次按整表取。

## Magpie 使用

未用 Magpie：三张整表由公开检索直接定位 Berkeley EECS Faculty
学位论文页，逐页亲自打开核措辞已达标，模型线索不作证据，
故无需 research 组找线索（实际模型/token：无）。
