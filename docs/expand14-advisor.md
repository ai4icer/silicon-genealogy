# 扩批14 师承边（+100 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand14.csv`（100 边，列同
`advisor_edges_expand13.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动（bios_expand14 等）未触碰。

口径：沿用 expand7–13——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（整表标题 +
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏
0 条，无条目因争议剔除）。Berkeley 导师页不区分共同指导，
relation_type 一律记 phd（不主张唯一导师）。导师名：整表标题作
「Alexei (Alyosha) Efros」「Claire Tomlin」，advisor 按图内 canonical
记 Alexei A. Efros、Claire J. Tomlin，evidence_note 引整表标题原文；
Sergey Levine、Dawn Song 按整表页名入。Levine 整表 Simon Zhai
2025 条目论文题在页上即作「Towards Vision-LanguageFoundationModels:
Limitations,Improvements, and Generalization」（缺空格），
evidence_note 按页原文引，未改。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Alexei (Alyosha) Efros」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/efros.html | 16 条（2017–2026） | 16 | expand13 留置表，本批先取；计算机视觉/生成模型，含 Jun-Yan Zhu、Deepak Pathak、Bill Peebles |
| UC Berkeley EECS「Ph.D. Dissertations - Sergey Levine」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/svlevine.html | 32 条（2018–2026） | 31 | expand13 留置表，本批先取；机器人学习/强化学习，含 Chelsea Finn、Aviral Kumar。Michael Chang 2023 在整表有两篇论文（「Infrastructure Support for Datacenter Applications」「Neural Software Abstractions」），同一学生-导师对合并为 1 边、evidence_note 并引两题，故入边比整表少 1 |
| UC Berkeley EECS「Ph.D. Dissertations - Dawn Song」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/song.html | 22 条（2011–2026） | 22 | 此前 0 边；安全/隐私/ML 安全，含 Daniel Hendrycks、Prateek Saxena |
| UC Berkeley EECS「Ph.D. Dissertations - Claire Tomlin」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/tomlin.html | 31 条（2010–2026） | 31 | 此前 0 边；混合系统/安全控制，含 Sylvia Herbert、Somil Bansal、Andrea Bajcsy |

合计整表 101 条、入边 100 条，全部 phd，年份 2010–2026，学位机构
均为 University of California, Berkeley。

避开已覆盖整表：expand5–13 已覆盖的 Berkeley 导师整表（清单见
expand10–13 文档，含 Rabaey/King Liu/Niknejad/Chang-Hasnain/
Yablonovitch/Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/Kuh/
Patterson/Subramanian/Javey/Lee/Bokor/Varaiya/Shenker/Tse/
Ramchandran/Sahai/Fearing/Sastry/Katz/Papadimitriou/Russell/Jordan/
Malik/Darrell/Stoica/Culler/Chua/Spanos/Abbeel，及更早的
Gray/Brodersen/Newton/Keutzer/Clark Nguyen）及 Michigan、
Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、HKUST ICDC、
Caltech Hajimiri/Emami 等均未再用；本批四张整表此前均未整表入过，
四位导师此前在全部批次中均为 0 边（作导师）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件，
  归一化后既有学生-导师对 4,357 个）按学生-导师对（归一化去标点/
  大小写/重音）去重：本批 100 边重复 0，内部重复 0（Michael Chang
  两篇论文已按上合并为 1 边）；四张整表除该合并外全入、无剔除。
- 本批内共同指导：Katie Kang 2025 同题「Steering How Deep Neural
  Networks Generalize」同时列于 Levine 与 Tomlin 两张整表，两条边
  均入（导师对不同、非重复）。
- 本批 17 名学生图内已有同名记录且已有其他导师边（按姓名归一化
  精确匹配 graph persons 与全部师承批次核对；图内均为 paper_count 0
  的 stub 节点），分三类：
  - 既有边为同一论文题+年份的另一张 Berkeley 整表，可确认同一人、
    共同指导的另一导师边，合并时并同一节点（15 名）：**Toru Lin**
    （Efros / 既有 Jitendra Malik）、**Deepak Pathak**（Efros / 既有
    Trevor Darrell）、**Kuba Grudzien、Xue Bin Peng、Abhishek
    Gupta、Coline Devin、Gregory Kahn、Alex Lee、Tuomas Haarnoja、
    Chelsea Finn**（Levine / 既有 Pieter Abbeel；Coline Devin 另有
    Trevor Darrell 边）、**Anusha Nagabandi**（Levine / 既有
    Ronald S. Fearing）、**Siyuan Zhuang**（Song / 既有 Ion
    Stoica）、**Marsalis Gibson、Jaime Fernandez-Fisac**（Tomlin /
    既有 S. Shankar Sastry）、**Anand Kumar Siththaranjan**
    （Tomlin / 既有 Stuart J. Russell）。
  - 同题但年份不衔接，**同名消歧警告**（边本身为整表明文成立，
    合并前须核年份口径、勿直接并节点并覆盖年份）：Michael Chang
    （Levine 整表记 2023、含「Infrastructure Support for Datacenter
    Applications」一题；既有 Scott Shenker 边同题但记 2021。
    同题指向同一人，但两页年份不一致，degree_year 以哪页为准
    待合并时核）。
  - 图内已有其他导师边、年份/机构不衔接，**同名消歧警告**：
    Richard Zhang（Efros 2018 / 既有 Fred C. Lee 1998、Virginia
    Tech 方向，几乎必为两人）。
- 其余学生图内无同名记录。导师侧：Alexei A. Efros、Claire J. Tomlin
  图内已有 stub 节点，Sergey Levine、Dawn Song 图内无记录。

## 抽检说明

- 4 张整表逐页亲自打开，标题行「Ph.D. Dissertations - <导师>」
  均已核；条目数、论文题、学生名、年份与 CSV 逐条对照转录
  （16+32+22+31=101 条，合并 Michael Chang 后 100 边）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Ken Goldberg（Berkeley）**：本轮检索未定位到其 Faculty 整表页
  （仅年份页条目带 advisor 措辞），未入，留后续整表确认后再取。
- **Roger Howe**（expand10–13 留置）：本批仍未定位其整表页，
  未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。
- Berkeley EECS Faculty 整表其余导师（CS/EE 其余方向）本批未检索
  定位，留后续批次按整表取。

## Magpie 使用

未用 Magpie：四张整表由 expand13 留置清单与公开检索直接定位
Berkeley EECS Faculty 学位论文页，逐页亲自打开核措辞已达标，
模型线索不作证据，故无需 research 组找线索（实际模型/token：无）。
