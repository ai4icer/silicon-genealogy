# 扩批11 师承边（+122 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand11.csv`（122 边，列同
`advisor_edges_expand10.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动未触碰。

口径：沿用 expand7/8/9/10——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（整表标题 +
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入。Berkeley 导师页
不区分共同指导，relation_type 一律记 phd（不主张唯一导师）。本批取
expand10 文档「查核未入 / 留后续批次」留置的三张整表。导师名：
Christos Papadimitriou、Stuart J. Russell 按整表页名入；整表标题作
「Michael Jordan」，图内已有 canonical 节点「Michael I. Jordan」，
advisor 记 Michael I. Jordan、evidence_note 引整表标题原文
「Ph.D. Dissertations - Michael Jordan」。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Christos Papadimitriou」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/papadimitriou.html | 20 条（1997–2018） | 20 | 此前 0 边；理论 CS/算法博弈，含 Constantinos Daskalakis、Gregory Valiant、Kamalika Chaudhuri |
| UC Berkeley EECS「Ph.D. Dissertations - Stuart J. Russell」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/russell.html | 39 条（1992–2026） | 39 | 此前 0 边；AI/概率推理，含 Kevin P. Murphy、Eric Poe Xing |
| UC Berkeley EECS「Ph.D. Dissertations - Michael Jordan」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jordan.html | 64 条（2003–2026，含 1 条重复条目） | 63 | 此前 0 边（Michael Jordan / Michael I. Jordan 两写法均核）；ML/统计，含 Andrew Y. Ng、David M. Blei、Percy Shuo Liang |

合计 122 边，全部 phd，年份 1992–2026，学位机构均为
University of California, Berkeley。

Jordan 整表页上 Ezinne Nwankwo 2026 条目（「Grounding What Matters:
Reliable Causal Machine Learning for Public-Sector Decisions」）重复
出现两次，入边只计 1 条。Eric Poe Xing 2004 同题论文同时列于
Russell 与 Jordan 两张整表（共同指导），两条边均入（导师对不同、
非重复）。

避开已覆盖整表：expand5–10 已覆盖的 Berkeley 导师整表及 Michigan、
Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST ICDC、
Caltech Hajimiri/Emami 等均未再用（清单见 expand10 文档）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件）
  按学生-导师对（归一化去标点/大小写/重音）去重：本批 122 边重复 0，
  内部重复 0；三位导师此前在全部批次中均为 0 边（含 Michael Jordan /
  Michael I. Jordan、Stuart Russell 等变体写法核查），整表全入、
  无剔除（Jordan 页内重复条目已去重，见上）。
- 本批 5 名学生图内已有同名记录，全部为**同名消歧警告**（边本身为
  整表明文成立，但合并入图时须先消歧、勿直接并到图内同名节点）：
  - **Andrew Y. Ng**（本批：Michael I. Jordan，2003，强化学习）：
    图内「Andrew Ng」为 2026 年 RF 收发方向论文作者（paper_count 1，
    2026）。几乎必为两人；学生名按整表原文记 Andrew Y. Ng，
    未并图内 canonical。
  - **Yi Wu**（本批：Stuart J. Russell，2019，学习型智能体）：
    图内同名 stub（paper_count 0），无法确认同一人。
  - **David Moore**（本批：Stuart J. Russell，2016，地震监测）：
    图内同名 stub（paper_count 0），常见名、无法确认同一人。
  - **Eric Mazumdar**（本批：Michael I. Jordan，2021，社会系统
    学习算法）：图内同名 stub（paper_count 0），姓名较独特、很可能
    同一人，合并前仍须核机构再并。
  - **Peter Bodik**（本批：Michael I. Jordan，2010，数据中心运维
    ML）：图内同名 stub（paper_count 0），同上。
- 其余 117 名学生图内无同名记录（按姓名归一化精确匹配 graph
  persons 与全部师承批次核对）。

## 抽检说明

- 3 张整表逐页亲自打开，标题行「Ph.D. Dissertations - <导师>」
  均已核；条目数、论文题、学生名、年份与 CSV 逐条对照转录
  （20+39+63=122，Jordan 页 64 条含 1 条页内重复）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上；导师 3 人在既有批次中均为 0 边，
  Michael I. Jordan 图内有节点、Papadimitriou 与 Russell 图内
  无记录。

## 查核未入 / 留后续批次（不凑数）

- **Roger Howe**（expand10 留置）：Pister 1992 年年份页标其为共同
  advisor，本批仍未定位其整表页，未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。
- Berkeley EECS Faculty 整表其余导师（CS 方向如算法/系统/PL 等）
  本批未检索定位，留后续批次按整表取。

## Magpie 使用

未用 Magpie：三张整表由 expand10 文档留置清单直接定位，逐页亲自
打开核措辞已达标，模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
