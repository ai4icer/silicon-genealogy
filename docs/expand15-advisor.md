# 扩批15 师承边（+108 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand15.csv`（108 边，列同
`advisor_edges_expand14.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行改动未触碰。

口径：沿用 expand7–14——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞，evidence_note 逐条引原文（整表标题 +
论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏
0 条，无条目因争议剔除）。Berkeley 导师页不区分共同指导，
relation_type 一律记 phd（不主张唯一导师）。导师名：整表标题作
「Jean Walrand」，advisor 按图内 canonical 记 Jean C. Walrand，
evidence_note 引整表标题原文；Venkat Anantharam、Umesh Vazirani、
Ruzena Bajcsy、Peter Bartlett、Murat Arcak 按整表页名入（图内此前
无记录）。Walrand 整表 Ivy P.-S. Hsu 1995 条目题作「Admission Control
and Resource Management for Multi-Service ATM Netowrks」（Netowrks
为页上原文拼写）、Vazirani 整表 Anupam Prakash 2014 条目题尾带句点，
evidence_note 均按页原文引，未改。Vazirani 整表 Iordanis Kerenidis
2004 与 Andris Ambainis 2001 两条在页上同题「Quantum Entanglement,
Quantum Communication and the Limits of Quantum Computing」，按页
原文分别入边，未合并（学生不同）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Venkat Anantharam」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/anantharam.html | 14 条（2000–2026） | 14 | 此前 0 边；信息论/网络，含 Pramod Viswanath、Lara Dolecek |
| UC Berkeley EECS「Ph.D. Dissertations - Jean Walrand」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/walrand.html | 26 条（1985–2015） | 26 | 此前 0 边（作导师）；通信网络/排队，含 Nicholas W. McKeown、Gustavo A. de Veciana |
| UC Berkeley EECS「Ph.D. Dissertations - Umesh Vazirani」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/vazirani.html | 29 条（1991–2026） | 29 | 此前 0 边；量子计算/理论 CS，含 Scott J. Aaronson、Sanjeev Arora、Madhu Sudan、Urmila Mahadev |
| UC Berkeley EECS「Ph.D. Dissertations - Ruzena Bajcsy」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bajcsy.html | 14 条（2008–2023） | 14 | 此前 0 边；机器人/人机交互，含 Katherine Driggs Campbell、Ram Vasudevan |
| UC Berkeley EECS「Ph.D. Dissertations - Peter Bartlett」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/bartlett.html | 13 条（2007–2026） | 13 | 此前 0 边；统计学习理论，含 Alekh Agarwal、Jacob Abernethy |
| UC Berkeley EECS「Ph.D. Dissertations - Murat Arcak」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/arcak.html | 12 条（2012–2026） | 12 | 此前 0 边；非线性/网络化控制，含 Samuel Coogan |

合计整表 108 条、入边 108 条（无合并、无剔除，整表规模与入边
差额 0），全部 phd，年份 1985–2026，学位机构均为
University of California, Berkeley。

避开已覆盖整表：expand5–14 已覆盖的 Berkeley 导师整表（清单见
expand10/14 文档，含 Gray/Brodersen/Newton/Keutzer/Rabaey/King Liu/
Sangiovanni-Vincentelli/Hu/Brayton/Wawrzynek/Asanović/Sanders/Meyer/
Pilawa/Niknejad/Chang-Hasnain/Yablonovitch/Salahuddin/Arias/Maharbiz/
Pisano/Stojanovic/Nikolic/Alon/Boser/Muller/Clark Nguyen/Kuh/
Subramanian/Patterson/Javey/Lee/Bokor/Varaiya/Shenker/Tse/Ramchandran/
Sahai/Fearing/Sastry/Katz/Papadimitriou/Russell/Jordan/Malik/Darrell/
Stoica/Culler/Chua/Spanos/Abbeel/Efros/Levine/Song/Tomlin）及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、刘深渊、
HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批六张整表此前
均未整表入过，六位导师此前在全部批次中均为 0 边（作导师）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批文件，
  归一化后既有学生-导师对 4,457 个）按学生-导师对（归一化去标点/
  大小写/重音）去重：本批 108 边重复 0，内部重复 0；六张整表
  全入、无剔除。
- 本批内共同指导：Libin Jiang 2009 同题「Optimization and Incentives
  in Communication Networks」同时列于 Anantharam 与 Walrand 两张
  整表，两条边均入（导师对不同、非重复）。
- 本批 3 名学生图内已有同名记录且已有其他导师边（按姓名归一化
  精确匹配 graph persons 与全部师承批次核对；图内均为 paper_count 0
  的 stub 节点），均为同年同校共同指导的另一导师边，合并时并
  同一节点：**Sudeep Kamath**（Anantharam / 既有 David Tse，
  均 2013 Berkeley）、**Aldo Pacchiano**（Bartlett / 既有
  Michael I. Jordan，均 2021 Berkeley）、**Cheng Xiang**
  （Bartlett / 既有 Michael I. Jordan，均 2020 Berkeley）。
  无同名消歧警告条目；Jin Wang、Zeyu Li、Eric Kim 等常见名图内
  无同名记录，合并时仍按新节点处理、勿凭姓名并入他校同名者。
- 其余学生图内无同名记录。导师侧：Jean C. Walrand 图内已有节点，
  其余五位导师图内无记录。

## 抽检说明

- 6 张整表逐页亲自打开，标题行「Ph.D. Dissertations - <导师>」
  均已核；条目数、论文题、学生名、年份与 CSV 逐条对照转录
  （14+26+29+14+13+12=108 条）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Laurent El Ghaoui（Berkeley）**：检索定位 Faculty 整表页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/elghaoui.html
  （标题「Ph.D. Dissertations - Laurent El Ghaoui」），本批已达标
  未打开核条目，留 expand16 整表取。
- **Ken Goldberg / Roger Howe（Berkeley）**（expand14 留置）：本轮
  未再定位其整表页（Howe 检索仅年份页条目），未单独收边，
  留后续整表确认。
- **David A. Hodges / Kristofer Pister（Berkeley）**：本轮检索未
  定位其 Faculty 整表页（仅年份页 advisor 标注），未入，
  留后续整表确认后再取。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。
- Berkeley EECS Faculty 整表其余导师本批未检索定位，留后续批次
  按整表取。

## Magpie 使用

用了一次 Magpie research 组做整表候选第二意见：实际命中
auto/deepseek-v4-pro，3,195 tokens（prompt 310 + completion 2,885，
含 reasoning 2,690），耗时 71.75s。模型建议的 Zadeh/White/Plummer/
Edward A. Lee/Hodges/Niknejad 中，Lee、Niknejad 为已覆盖整表、
Plummer 非 Berkeley，均未采；Hodges 经检索未定位整表页（见上）。
本批六张整表由公开检索直接定位并逐页亲自打开核措辞，模型线索
不作证据。
