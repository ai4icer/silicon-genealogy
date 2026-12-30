# 芯谱二期第一批 批次C 核查日志（RF：Georgia Tech / UCSD / UT Dallas / Caltech Hajimiri 补漏）

日期：2026-12-30。基线 `data/advisor_edges.csv` 492 边（493 行含表头）。
产出：`data/advisor_edges_phase2_batchC.csv` **56 边**（与基线逐对查重 0 重复、批内 0 重复）、
`data/name_zh_phase2_batchC.csv` 1 条。未改动基线文件，待协调者合并。

## 入边构成（按导师）

| 导师 | 边数 | 学生（年份） |
|---|---|---|
| Ali Hajimiri (Caltech) | 10 | Hui Wu 2003、Xiang Guan 2006、James Franklin Buckwalter 2006、Florian Bohn 2012、Steven Michael Bowers 2014、Kaushik Dasgupta 2015、Alex Hao-Yu Pai 2015、Amirreza Safaripour Tabbalvandani 2017、Brian Daffern Hong 2019、Parham Porsandeh Khial 2022 |
| Ian Galton (UCSD) | 6 | Henrik Jensen 1997、Eric Fogleman 2000、Jared Welz 2002、Sudhakar Pamarti 2002、Sheng Ye 2003、Eric Siragusa 2004（即 STATE.md 所记「Galton 余 6 人」，至此 ISPG PhD alumni 整表 20 人中未入者清零；Bourhis co-advised 年份仍留空为既有边） |
| Gabriel Rebeiz (UCSD) | 13 | Jason W. May 2009、Yu-Chin Ou 2011、Alex Grichener 2011 (co)、Chirag D. Patel 2012、Hojr Sedaghat Pisheh 2013、Chih-Hsiang Ko 2014、Kevin Ming-Jiang Ho 2015、Ozan Dogan Gurbuz 2015、Abdullah J. Alazemi 2015、Yang Yang 2018、Zhe Zhang 2021、Amr Ahmed 2023、Sultan Awad Ali Alqarni 2024 |
| Peter Asbeck (UCSD) | 5 | Sataporn Pornpromlikit 2010、Paul Thomas Theilmann 2012、Paul J. Draxler 2013、Varish Diddi 2017、Bagher Rabet 2019 |
| Lawrence E. Larson (UCSD) | 4 | Jonathan C. Jensen 2005、Myoungbo Kwak 2011、Alex Grichener 2011 (co, Co-Chair)、Alireza Kheirkhahi 2013 |
| Joy Laskar (Georgia Tech) | 4 | Joshua Bergman 2004、Young Sik Hur 2005、Minsik Ahn 2007、Jongmin Park 2009 |
| Manos M. Tentzeris (Georgia Tech) | 5 | Sang Hyun Woo 2010、Sungho Beck 2011、Sangkil Kim 2014、Jo Bito 2017、Soyeon Jeong 2020（既有 Jaehyouk Choi 2010 不重复） |
| Maysam Ghovanloo (Georgia Tech) | 2 | Hyung-Min Lee 2014、Seung Bae Lee 2014 |
| Hua Wang (Georgia Tech) | 1 | Tso-Wei Li 2020 |
| Kenneth O (UT Dallas) | 3 | Shenggang Dong 2021、Ibukunoluwa Momson 2021、Pranith Reddy Byreddy 2022 |
| Rashaunda Henderson (UT Dallas) | 2 | Farhat Abbas 2024、Oscar Medina 2024 |
| Ifana Mahbub (UT Dallas) | 1 | Adnan Patwary 2025 |

field 分布：rf 44 / analog 12。relation_type：phd 54 / co-advised 2（Grichener 双边）。
confidence 全 L1，status 全 verified，年份全有据（无留空）。

## 源与措辞口径

- **CaltechTHESIS 学位库整表**（thesis.caltech.edu）：记录页明列
  `Author / Year / Degree: Dissertation (Ph.D.) / Advisor: Hajimiri, Ali`。
  既有 Hajimiri 学生 8 边（Ham、Babakhani、Keehr、Sengupta、Abiri、Aparicio Joo、
  Hua Wang、Afshari）已 grep 排除；本批 10 人为补漏。2026 年新论文
  （Ayling、Gurses、Nooshabadi、Wu、Mizrahi）未入：年份为当年且非补漏重点，留待下批复核。
- **UCSD ISPG alumni 整表**（ispg.ucsd.edu/group-alumni/，整页打开核对）：
  Galton 组 PhD alumni 逐条列姓名/Ph.D. 年份/论文题。余 6 人扫描版论文 PDF
  文本不可提取（Siragusa/Ye/Pamarti 仅版权页、Welz/Fogleman 无可提取文本），
  故以整表 + 组 PI 身份为据，与既有 Colin Weltin-Wu postdoc 边同口径，已在
  evidence_note 披露。合著未作证据。
- **UCSD eScholarship 学位论文**：题名页 `Committee in charge: Professor X, Chair`
  （Grichener 为 Rebeiz Chair + Larson Co-Chair，故双 co-advised 边），
  多数另有致谢 `my advisor, Prof. X` 互证，原文引于 evidence_note。
- **Georgia Tech 学位库**（repository.gatech.edu）：论文批准页
  `Approved by: Dr. X, Advisor` + 致谢 `my advisor` 互证。
  硕士论文（Huy Thong Nguyen、Mohamed Eleraky、Yuqi Liu 之于 Hua Wang；
  Saravanan T K 等之于 Laskar；Charles Lynch、Bijan Tehrani 之于 Tentzeris）不入，
  本批只收 PhD。Hua Wang 现已转 ETH Zürich，本批边为其 Georgia Tech 时期博士生。
- **UT Dallas 博士学位整表**（graduate.utdallas.edu doctoral degrees awarded）：
  逐行列 Semester/Year/Department/Degree/Supervising Professor/Dissertation Title，
  以 Supervising Professor 为导师据。任务提示的 Behbahani/Forghani/Bhatia：
  公开源核查未见其为 UT Dallas 模拟/RF 博士导师（Dinesh Bhatia 为系主任；
  Behbahani/Forghani 检索命中均为医学等无关同名），故按公开源改收
  Kenneth O / Henderson / Mahbub 三位 RF 核心导师，不臆造。
  Fall 2026 LinkedIn 毕业生名单（Goutham Kumarasamy Murugesan、Yijie Tang 之于
  Kenneth K. O，Rafsan Mahin 之于 Mahbub）为社交媒体源，未入，待学位整表更新后复核。

## 未入 / 留待下批

- Laskar 自述指导约 41 名 Georgia Tech 博士生、Tentzeris 已毕业 28 名博士生、
  Rebeiz 指导逾 100 名研究生/博士后：本批为学位库可逐条核措辞者，非全量；
  Academic Tree 等未验证名单只作线索，未作证据（争议/未证即不入）。
- Chengzhou Wang → Larson（2003）仅见第三方镜像 PDF，未找到 eScholarship 原件，未入。
- Ramadan A. Alhalabi → Rebeiz（2010）仅见第三方镜像，未入。
- Benjamin S. Cook → Tentzeris（2014）：检索结果为两篇论文合并文本、批准页归属
  不清，未入（Jo Bito 同文件部分措辞清晰，已入）。
- 中文名：仅 Hua Wang 王华有中文报道明证（见 name_zh_phase2_batchC.csv）；
  Sheng Ye、Yang Yang、Zhe Zhang、Xiang Guan、Hui Wu 等未找到可确证中文写法，
  不按拼音猜，留空。
