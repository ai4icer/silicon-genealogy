# TRX 批次A 核查日志（美国无线/毫米波 TRX 活跃组）

日期：2026-12-30。基线 commit `3e6139b`（5317 学者 / 2305 师承边）。
纪律：每条边公开页核措辞（advisor/supervisor/chair/alumni 名单），`evidence_url` 必填，
`confidence=L1`、`status=verified`；合著推断不入边；争议即隐藏；
与 `data/advisor_edges.csv` 按 student+advisor+relation 查重（120 候选，0 重复）。
只写批次文件，未合并、未改主数据、未推送。

产出：`data/advisor_edges_trx_batchA.csv` 120 边；`data/bios_trx_batchA.csv` 12 条；
`data/name_zh_trx_batchA.csv` 0 条（见下）；`data/field_tags_trx_batchA.csv` 138 人标 `trx`。
新边端点 131 人，其中估计新学者 114 人（端点不在现有边/bios/field_tags 名单中；
个别可能与库内异名条目同人，如 Timothy Gathman，合并时再核）。

## 各组活跃证据与入边数

| 组 | 活跃证据（venue/年份） | 新增边 | 证据形态 |
|---|---|---|---|
| Michigan WICS / David D. Wentzloff | Alumni 至 MS 2025 / PhD 2024；ISSCC TPC 2020–2022、RFIC TPC 2013–2022 | 26 | 实验室 Alumni 整表（wics.engin.umich.edu/people） |
| Michigan UNIC / Ehsan Afshari | JSSC 2017 170 GHz FMCW 成像雷达、220 GHz ASK TX；RFIC/ISSCC TPC | 19 | UNIC People 页 alumni + MIT News / UC Davis 页 advisor 措辞 |
| UCSD→UCSB / James F. Buckwalter | 280+ 论文、毕业 30+ PhD；2026 IEEE 报告 >100 GHz PA；CICC 2019/2021 全双工收发机 | 39 | UCSB RFIC 实验室 Alumni 整表（年份/学位齐全）+ 旧 HSIC 名单 4 人 |
| UCSD / Drew Hall | CICC 2024 Outstanding Student Paper；JSSC 2026 GMR 生物传感器 ASIC（invited） | 3 | 论文 Chair 措辞（eScholarship） |
| Georgia Tech→ETH / Hua Wang | ISSCC 2026（IDEAS lab-on-a-chip）；RFIC/IMS 2021 Best Student Paper（as advisor）；2025 IEEE Microwave Prize | 1 | 硕士论文 Advisor 措辞（GT repository） |
| UCLA SPACE / Sudhakar Pamarti | ISSCC 2021 高性能收发 session（Shi Bu）；JSSC 2021/2022 filtering-by-aliasing 接收机 | 7 | 论文 Chair 措辞 + UCLA 毕业典礼名册 |
| UCLA HSEL / Mau-Chung Frank Chang | (sub)-mmWave SoC；500+ 论文；指导 60+ PhD / 100+ MS | 4 | 论文 Chair/Co-chair 措辞（eScholarship） |
| USC / Mike Shuo-Wei Chen | ISSCC 2022 Jack Kilby Outstanding Student Paper；ISSCC 2024 非均匀采样接收机 | 1 | 实验室 Alumni 整表余者（11/12 已在库） |
| UT Dallas / Kenneth O | SSCS President 2020–2021；THz/毫米波 CMOS；2025-06 UT Dallas 报告 | 7 | 校方 Doctoral Degrees Awarded 名单（Supervising Professor） |
| Purdue SPARC / Shreyas Sen | CICC 2026 Outstanding Student Paper；JSSC 2022 EQS Res-HBC；2026 升正教授 | 10 | SPARC Team 页 Graduated Ph.D. Students 整表 |
| Cornell / Alyssa Apsel | RFIC 2016 FDD transceiver；2023 IBM Professor、ECE Director；Nature 2024 真时延 | 3 | Cornell 官方页 adviser/lab 措辞 |
| UCSD / Gabriel Rebeiz | 自述毕业约 130 PhD，库内 32 | 0 | 查无 alumni 整表；近年 Chair 论文作者（2021–2024）全部已在库 |
| Columbia / Peter R. Kinget | 2025 Columbia Presidential Award for Outstanding Teaching；雷达方向在读生 | 0 | CISL PhD Alumni 14 人全部已在库（27 人） |
| Stanford / Amin Arbabian | TBioCAS 2025 无线植入论文 | 0 | Previous Students 名单与库内 30 人基本一致 |
| UIUC / Pavan Kumar Hanumolu | JSSC 前主编；2024-04 SerDes PLL 报告 | 0 | 查无 alumni 整表；库内 18 人，本轮无新增候选 |
| Georgia Tech / Joy Laskar、Manos M. Tentzeris | — | 0 | 库内 21 / 43 人已较全，本轮未深挖余者，留后续批次 |
| Michigan / Michael P. Flynn | JSSC 主编 2013–2016；2024 SIA University Researcher Award；指导 26 篇博士论文 | 0 | 查无 alumni 整表；2 条 Chair 候选见排除项 |

## 查无整表组（靠论文/校方名单逐条核）

Hall、Apsel、Flynn、Hanumolu、Rebeiz、Pamarti、Frank Chang、Kenneth O、Hua Wang
均无公开 alumni/毕业生整表，改用学位论文 Chair 页、校方学位授予名单、官方新闻措辞逐条入边，
因此覆盖不完整（尤其 Frank Chang 60+ PhD、Rebeiz 约 130 PhD，库内仍只是子集）。

## 排除项（争议/证据不足，不入边）

- **Edgar Garay、Sanghoon Lee（Hua Wang 名下传闻）**：Sanghoon Lee 2021 硕士论文 Advisor 为
  John D. Cressler；Edgar Garay 列 Cressler 组在读名单。与「Hua Wang advised」说法冲突，争议即隐藏。
  Moez Karim Aziz 毕业与导师措辞未核，暂缓。
- **Michael P. Flynn 两名学生**（Mohammad Mahdi Ghahramani、Jeffrey Alan Fredenburg，Michigan PhD 2015，
  Committee Chair: Flynn）：证据仅见 docslib 转载的论文前置页，未找到 Michigan Deep Blue 原始记录，暂缓。
- **Mostafa Ayesh 博士学位**：USC 页 Alumni 栏 + M.Sc. 2022 + Advisor: Mike Chen 坐实，
  但 PhD 完成未核实，只以 ms 2022 入边并在 note 注明。
- **在读生**：Kinget 组 Hongzhe Jiang、Petar Barac；Hanumolu 组 Sujay Patel、Mohamed Badr Younis；
  ETH IDEAS 在读博士生；Buckwalter 组在读生——均不入边。
- **身份/学位不明**：Buckwalter 旧名单 Po-Han Wang、Najme Ebrahimi（无 Dr. 标记）；
  Sen 名单外 Abhishek Srivastava、Josef Danial、Shreeya Sriram、Shitij Avlani、Yi Xie；
  Afshari 组 Morteza Sheikhsofla、Ali Sadeghi（postdoc 年份不明）；Soheil Saadat（Visiting PhD，非本校学位）。
- **合著推断**：Apsel 合著者 Xiao Wang、Dong Yang（PhD'15，与 Molnar 共同指导关系不明）、
  Changhyuk Lee（PhD'14）无导师措辞，不入边。
- **URL 未取到而暂缓**：Pamarti 组 Samyak Chakrabarty、Jun Sang Lee（MS 2026）；
  Frank Chang 组 Ying-Ying Hsieh、Xu Chen、Long Kong（MS）；Kenneth O 组 Behnam Pouya（2022）、
  Goutham Kumarasamy Murugesan、Yijie Tang（Fall 2026，校方页未复核）；Hall 组 Tyler Hack（2026 答辩，年份/URL 未核）。
- **Afshari 2017–2018 届 4 人**（Hamid Khatibi、Somayyeh Khiabani、Vahnood Pourahmad、Ali Mostajeran）：
  Afshari 2016 秋 Cornell→Michigan，学位授予机构未逐个核实，`degree_institution` 留空并在 note 注明。
- **年份留空 11 条**：Ruonan Han、Yahya Tousi、Jun Li、Saeid Daneshgar、Donghyun Seo、Arunashish Datta、
  Md Faizul Bari、David Yang、Yudhajit Ray、Rajeev Dokania、Olalekan Afuye——来源页未标年份，不编造。

## 简介与中文名

- 简介 12 条（Buckwalter、Hall、Pamarti 已有者跳过等）：只写 `bios.csv` 缺失者，
  中英 1–2 句带 evidence_url；Pamarti、Mike Chen、Omeed Momeni、Ruonan Han 库内已有简介，未重复写。
- 中文名 0 条新增：唯一核实到的 Mau-Chung Frank Chang = 張懋中（Wikipedia 明载）
  库内 `name_zh.csv` 已有两条（M. C. Frank Chang / Mau-Chung Frank Chang），不重复；
  Hua Wang、Mike Shuo-Wei Chen 等未找到公开中文名证据，不猜汉字。

## trx 标记

`field_tags_trx_batchA.csv` 138 人 = 新边全部端点 131 人 + 核查到但本轮无新增边的 TRX 学者 7 人
（Gabriel Rebeiz、Peter R. Kinget、Amin Arbabian、Pavan Kumar Hanumolu、Joy Laskar、
Manos M. Tentzeris、Michael P. Flynn）。库内此前无 `trx` 标签，本批次新建。
