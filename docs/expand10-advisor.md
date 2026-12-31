# 扩批10 师承边（+127 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand10.csv`（127 边，列同
`advisor_edges_expand9.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行的 bios_expand10 等文件未触碰。

口径：沿用 expand7/8/9——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入。Berkeley 导师页不区分
共同指导，relation_type 一律记 phd（不主张唯一导师），与既有 Faculty
页证据同口径。两位导师图内此前均无记录、按整表页名入
（S. Shankar Sastry、Randy H. Katz）；127 名学生中 9 名图内已有同名/
变体记录（见查重，含同名消歧警告），其余为新人物、证据为整表明文。
Kristofer Pister、Dawn Tilbury 两条学生名按图内 canonical 写作
「Kristofer S. J. Pister」「Dawn Tilbury」，evidence_note 保留整表页
原文「Kristofer S.J. Pister」「Dawn M. Tilbury」；Katz 整表
「KALYANARAMAN SHANKARI」全大写，学生名记 Kalyanaraman Shankari、
evidence_note 按页原文引。Katz 整表题「A Languge-Based Approach」
在页上即拼作 Languge，evidence_note 按页原文引，未改正。

Sastry 整表页抓取文本未呈现「Ph.D. Dissertations - <导师>」标题行
（Katz 页有该标题行、已核），故 Sastry 各条 evidence_note 只写
「Faculty dissertation page for S. Shankar Sastry lists …」、不引标题
措辞；整表身份另以 Berkeley 年份页 advisor 标注抽核佐证（2000 年页
Yi Ma / Takkuen John Koo / M. Cenk Cavusoglu 均标
[advisor: S. Shankar Sastry]，1992 年页 Raja R. Kadiyala /
Andrew R. Teel 标 [advisor: S. Shankar Sastry]、Kristofer S.J. Pister
标 [advisor: Shankar Sastry, Roger Howe and Ronald Fearing]）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS Faculty 学位论文页（S. Shankar Sastry） | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sastry.html | 74 条（1984–2026） | 74 | expand9 留置表，本批先取；控制/混合系统/机器人，含 Claire J. Tomlin、George J. Pappas、Richard M. Murray、Kristofer S. J. Pister、Yi Ma |
| UC Berkeley EECS「Ph.D. Dissertations - Randy H. Katz」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/katz.html | 53 条（1988–2022） | 53 | 此前 0 边；存储/网络/分布式系统，含 Hari Balakrishnan、Srinivasan Seshan、Susan J. Eggers、Gaetano Borriello |

合计 127 边，全部 phd，年份 1984–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5/6/7/8/9 已覆盖的 Berkeley 导师整表
（Gray/Brodersen/Newton/Keutzer/Rabaey/King Liu/Sangiovanni-Vincentelli/
Hu/Brayton/Wawrzynek/Asanović/Sanders/Meyer/Pilawa/Niknejad/
Chang-Hasnain/Yablonovitch/Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/
Nikolic/Alon/Boser/Muller/Clark Nguyen/Kuh/Subramanian/Patterson/Javey/
Lee/Bokor/Varaiya/Shenker/Tse/Ramchandran/Sahai/Fearing），以及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件）
  按学生-导师对（归一化去标点/大小写/重音）去重：本批 127 边重复 0，
  内部重复 0；两位导师此前在全部批次中均为 0 边（含 Shankar Sastry /
  Randy Katz 等变体写法核查），整表全入、无剔除。
- 本批 9 名学生图内已有同名/变体记录，其中 5 名可确认同一人
  （共同指导的另一导师边或图内 stub）、1 名很可能同一人、3 名为
  **同名消歧警告**（边本身为整表明文成立，但合并入图时须先消歧、
  勿直接并到图内同名节点）：
  - 同一人：**Lillian Ratliff**（本批：S. Shankar Sastry，2015）图内
    已有师承边 Pravin Varaiya，系共同指导的第二导师边，合并时并
    同一节点。
  - 同一人：**James Adam Cataldo**（本批：S. Shankar Sastry，2006）
    图内已有师承边 Edward A. Lee，同上。
  - 同一人：**Kristofer S. J. Pister**（本批：S. Shankar Sastry，
    1992）图内已有师承边 Ronald S. Fearing（expand9），Berkeley
    1992 年份页标三位 advisor（Shankar Sastry、Roger Howe、
    Ronald Fearing），合并时并同一节点；Roger Howe 边本批未收
    （无整表页核到，留后续）。
  - 同一人：**Dawn Tilbury**（本批整表作 Dawn M. Tilbury，
    S. Shankar Sastry，1994）即图内同名 stub（Michigan 博士生
    Richard Hill 的导师之一），合并时并同一节点。
  - 同一人：**Lakshminarayanan Subramanian**（本批：Randy H. Katz，
    2005）图内已有师承边 Scott Shenker（expand9），Berkeley 年份页
    标 [advisor: Randy H. Katz and Scott Shenker]，合并时并同一节点。
  - 很可能同一人：**Howard Mao**（本批：Randy H. Katz，2020，
    数据中心内存系统）图内同名者为 2021 年 DAC Gemmini 论文作者，
    同为 Berkeley 体系结构方向、年份衔接，合并前核机构再并。
  - **Richard M. Murray**（本批：S. Shankar Sastry，1991，机器人
    控制）：图内同名者为 2023 年 JSSC CMOS 荧光传感器论文作者。
    方向与年代跨度大，合并前须核身份，勿直接并。
  - **Zexiang Li**（本批：S. Shankar Sastry，1989，机器人手运动学）：
    图内同名者为 2026 年 GaN HEMT 紧凑模型论文作者。几乎必为两人。
  - **Yan Chen**（本批：Randy H. Katz，2003，内容分发网络）：
    图内 Yan Chen 为 2023–2026 年 PLL/RF 方向 6 篇论文作者
    （Zhejiang University 署名）。几乎必为两人。
- 其余 118 名学生图内无同名记录（按姓名精确匹配 graph persons 与
  全部师承批次核对；首名+姓近名复核命中均为不同人，如
  Edward Kihyen Lee 与 Edward A. Lee、Chi Pang Lam 与 Chi-Seng Lam）。

## 抽检说明

- 2 张整表逐页亲自打开，条目数、论文题、学生名、年份与 CSV 逐条
  对照转录（74+53=127）；Katz 页标题行「Ph.D. Dissertations -
  Randy H. Katz」已核，Sastry 页标题行未呈现、已按上文降格措辞并
  以年份页 advisor 标注抽核 6 条佐证整表身份。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上；导师 2 人在既有批次与 graph 中均为 0 记录。

## 查核未入 / 留后续批次（不凑数）

- **Christos Papadimitriou（Berkeley）**：检索定位 Faculty 整表页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/papadimitriou.html
  （标题「Ph.D. Dissertations - Christos Papadimitriou」，含
  Constantinos Daskalakis、Gregory Valiant 等），本批已达标未打开
  核条目，留 expand11 整表取。
- **Stuart J. Russell（Berkeley）**：检索定位 Faculty 整表页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/russell.html
  （标题「Ph.D. Dissertations - Stuart J. Russell」），同上留后续。
- **Michael Jordan（Berkeley）**：检索定位 Faculty 整表页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/jordan.html
  （标题「Ph.D. Dissertations - Michael Jordan」），同上留后续；
  注意图内导师名口径（Michael I. Jordan）合并时统一。
- **Roger Howe**：Pister 1992 年年份页标其为共同 advisor，本批未
  定位其整表页，未单独收边，留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：整表线索由 expand9 留置表与公开检索直接定位 Berkeley
EECS Faculty 学位论文页，逐页亲自打开核措辞已达标，模型线索不作
证据，故无需 research 组找线索（实际模型/token：无）。
