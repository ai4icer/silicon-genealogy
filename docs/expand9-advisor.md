# 扩批9 师承边（+105 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand9.csv`（105 边，列同
`advisor_edges_expand8.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库中并行的 bios_expand9 等文件未触碰。

口径：沿用 expand7/8——每条须公开整表明文（学位论文库导师页），evidence_url
均亲自打开核措辞，evidence_note 逐条引原文（页标题「Ph.D. Dissertations -
<导师>」+ 论文题 + 姓名 [年份]）；合著不作证据；争议/存疑不入。Berkeley
导师页不区分共同指导，relation_type 一律记 phd（不主张唯一导师），与既有
Faculty 页证据同口径。五位导师图内此前均无记录、按整表页名入
（Scott Shenker、David Tse、Kannan Ramchandran、Anant Sahai、
Ronald S. Fearing）；104 名学生中 9 名图内已有同名记录（见查重，含同名
消歧警告与 2 名可确认同一人），其余为新人物、证据为整表明文。
Kristofer Pister 一条学生名按图内 canonical 写作「Kristofer S. J. Pister」，
evidence_note 保留整表页原文「Kristofer S.J. Pister」。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Scott Shenker」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/shenker.html | 25 条（2002–2026） | 25 | expand8 留置表，本批先取；网络/分布式系统，含 Matei Zaharia、Sylvia P. Ratnasamy |
| UC Berkeley EECS「Ph.D. Dissertations - David Tse」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/tse.html | 11 条（2002–2013） | 11 | expand8 留置表；无线通信/信息论，含 Amir Salman Avestimehr、Lizhong Zheng |
| UC Berkeley EECS「Ph.D. Dissertations - Kannan Ramchandran」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/ramchandran.html | 34 条（2000–2026） | 34 | 此前 0 边；信号处理/编码/学习，含 Giulia Fanti、Georgios Alexandros Dimakis |
| UC Berkeley EECS「Ph.D. Dissertations - Anant Sahai」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sahai.html | 14 条（2007–2026） | 14 | 此前 0 边；信息论/认知无线电，含 Pulkit Grover、Vidya Muthukumar |
| UC Berkeley EECS「Ph.D. Dissertations - Ronald S. Fearing」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/fearing.html | 21 条（1992–2020） | 21 | 此前 0 边；微机器人/MEMS，含 Robert J. Wood、Kristofer S. J. Pister、Carmel Majidi |

合计 105 边，全部 phd，年份 1992–2026，学位机构均为
University of California, Berkeley。

Vinod Prabhakaran 同一论文（2007）同时出现在 Tse 与 Ramchandran 两张
整表上，两条边均入（共同指导的整表证据，不主张唯一导师）；同理
Shridhar Mubaraq Mishra 本批 Sahai 边与既有 Robert W. Brodersen 边并存。

避开已覆盖整表：expand5/6/7/8 已覆盖的 Berkeley 导师整表
（Gray/Brodersen/Newton/Keutzer/Rabaey/King Liu/Sangiovanni-Vincentelli/
Hu/Brayton/Wawrzynek/Asanović/Sanders/Meyer/Pilawa/Niknejad/
Chang-Hasnain/Yablonovitch/Salahuddin/Arias/Maharbiz/Pisano/Stojanovic/
Nikolic/Alon/Boser/Muller/Clark Nguyen/Kuh/Subramanian/Patterson/Javey/
Lee/Bokor/Varaiya），以及 Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、
Steyaert、刘深渊、HKUST ICDC、Caltech Hajimiri/Emami 等均未再用。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 105 边重复 0，内部重复 0；
  五位导师此前在全部批次中均为 0 边，整表全入、无剔除。
- 本批 9 名学生图内已有同名记录，其中 2 名可确认同一人、7 名为
  **同名消歧警告**（边本身为整表明文成立，但合并入图时须先消歧、
  勿直接并到图内同名节点）：
  - 同一人：**Shridhar Mubaraq Mishra**（本批：Anant Sahai，2009，
    认知无线电频谱）图内已有师承边 Robert W. Brodersen，系共同指导
    的第二导师边，合并时并同一节点。
  - 同一人：**Kristofer S. J. Pister**（本批：Ronald S. Fearing，1992，
    CMOS 薄膜晶体管铰链多晶硅结构）即图内同名节点（2011 年标准单元
    ADPLL 论文作者），合并时并同一节点；其博士另有共同导师，phd
    口径不主张唯一。
  - **Zhihong Luo**（本批：Scott Shenker，2025，极端系统设计）：
    图内同名者为 2018 年 DPLL 论文作者。方向无关，很可能非同一人。
  - **Haoyuan Li**（本批：Scott Shenker，2018，Alluxio 分布式文件
    系统）：图内 Haoyuan Li（李浩源）已有师承边 Wenjian Yu（清华
    EDA 方向）。几乎必为两人。
  - **Xiang Gao**（本批：Scott Shenker，2018，数据中心架构）：
    图内 Xiang Gao（高翔，浙江大学/Marvell，PLL 方向）已有师承边
    Bram Nauta 与 Eric A. M. Klumperink。几乎必为两人。
  - **I-Hsiang Wang**（本批：David Tse，2011，无线网络协作干扰
    管理）：图内同名者为 2024 年锗量子点器件论文作者。方向无关，
    很可能非同一人。
  - **Hao Zhang**（本批：Kannan Ramchandran，2012，视频点播系统）：
    图内同名者为 2021–2026 年模拟/RF/EDA 方向 22 篇论文作者。
    很可能非同一人，合并前须核学位年份。
  - **Wei Wang**（本批：Kannan Ramchandran，2009，稀疏信号恢复）：
    图内同名者已有师承边 James F. Buckwalter、2022–2025 年模拟/
    ADC 方向论文。几乎必为两人。
  - **Cheng Chang**（本批：Anant Sahai，2007，流式信源编码）：
    图内同名者为 2026 年模拟版图 EDA 论文作者。很可能非同一人。
- 其余 95 名学生图内无同名记录（按姓名精确匹配 graph persons 与
  全部师承批次核对；104 名学生去重口径，Vinod Prabhakaran 两条边
  计 1 人）。

## 抽检说明

- 5 张整表逐页亲自打开，页标题导师名、条目数、论文题、学生名、年份
  与 CSV 逐条对照转录（25+11+34+14+21=105）；evidence_note 引文与
  页原文一致，未改正页上拼写。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json` persons
  做归一化匹配，结果如上；导师 5 人在既有批次与 graph 中均为 0 记录。

## 查核未入 / 留后续批次（不凑数）

- **Kristofer Pister（Berkeley）**：本轮检索未定位到其 Faculty 整表页
  （仅年份页条目带 advisor 措辞），未入，留后续整表确认后再取。
- **S. Shankar Sastry（Berkeley）**：检索到 Faculty 页
  https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sastry.html
  （expand8 未定位），本批已达标未打开核条目，留 expand10 整表取。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：整表线索由 expand8 留置表与公开检索直接定位 Berkeley
EECS Faculty 学位论文页，逐页亲自打开核措辞已达标，模型线索不作
证据，故无需 research 组找线索（实际模型/token：无）。
