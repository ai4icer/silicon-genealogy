# 第七切片批次A核查日志 — 候选 idx 1–46（2026-12-30）

范围：`/tmp/candidates91.tsv` 前 46 行。判定口径同第六切片批次A：措辞明确支持导师关系
（advisor / supervisor / promotor / Gutachter / 指导的博士生 / 毕业生名单等）才记证实；
仅合著、同实验室、同机构不算；真实导师为不同人记证伪，真实边按同样标准入边；
争议即隐藏。名字消歧后缀（0004 等）入边时去掉。

注：名单 `already_verified` 标记共 20 条；另有 4 条未标记但同一学生+导师边已在
`data/advisor_edges.csv` 主库（idx 14、16、24、39，系第六切片批次A合并后标记未同步），
按 already_verified 记、不重复入边。下表已注明。

产出：`data/advisor_edges_slice7_batchA.csv`，新增 **1 条**
（Johannes Rimmelspacher → Robert Weigel，idx 42 证伪后真实边），
confidence L1、status verified，与主库 487 条按学生+导师去重交集 0。
未改 `data/advisor_edges.csv` 本体，未 commit/push。

## 分布汇总

| 判定 | 条数 |
|---|---|
| already_verified | 24（标记 20 + 未标记但已在主库 4） |
| 证实（新增） | 0 |
| 证伪 | 4（idx 18、36、37 真实边已在主库；idx 42 新增真实边 1 条） |
| 无法证实 | 18 |
| 合计 | 46 |

## 逐条判定

| idx | 学生 | 导师候选 | 判定 | 理由/证据 |
|---|---|---|---|---|
| 1 | Ahmed Elkholy | Pavan Kumar Hanumolu | already_verified | 已在主库（phd, UIUC, 2016）https://ideals.illinois.edu/items/98689 |
| 2 | Hongzhuo Liu | Baoyong Chi | 无法证实 | 清华同机构合著多篇；池保勇指导学位论文列表未见刘宏卓，无明确导师措辞 https://thurid.lib.tsinghua.edu.cn/scholar/dissertation/653324 |
| 3 | Simone Mattia Dartizio | Salvatore Levantino | already_verified | 已在主库（phd, Politecnico di Milano, 2023）https://www.deib.polimi.it/eng/events/details/2635 |
| 4 | Cheng-Ru Ho | Mike Shuo-Wei Chen | already_verified | 已在主库（phd, USC, 2017）https://sites.usc.edu/swchen/people |
| 5 | Zhao Zhang 0004 | Nanjian Wu | 无法证实 | 中科院半导体所背景、与吴南健合著，未见导师措辞；与 idx 19 同一学生 https://researchr.org/alias/zhao-zhang-0004 |
| 6 | Sho Ikeda | Kazuya Masu | already_verified | 已在主库（phd, Tokyo Institute of Technology, 2017）https://t2r2.star.titech.ac.jp/rrws/file/CTT100736293/ATD100000413/ |
| 7 | Mark A. Ferriss | Daniel J. Friedman | 无法证实 | Ph.D. 于 University of Michigan（2008），后在 IBM 与 Friedman 共事；Michigan 期间属 Flynn 组，本轮查 Sylvester CV 其名仅列于 Ph.D. committees served on，非 supervised，未找到写明导师页面，既不证实也不证伪 https://static.aminer.org/pdf/PDF/000/233/960/a_novel_buffer_circuit_for_energy_efficient_signaling_in_dual.pdf |
| 8 | I-Ting Lee | Shen-Iuan Liu | already_verified | 已在主库（phd, National Taiwan University, 2013）https://tdr.lib.ntu.edu.tw/handle/123456789/15611?mode=simple |
| 9 | Depeng Sun | Zhangming Zhu | 无法证实 | 西电博士毕业、现朱樟明团队成员，仅同团队证据，未明写导师关系 https://faculty.xidian.edu.cn/SUNDEPENG/zh_CN/index.htm |
| 10 | Xinyu Shen | Liyuan Liu | 无法证实 | 中科院半导体所同机构合著；刘力源 UCAS 主页未列学生名单，无导师措辞 https://people.ucas.ac.cn/~0022130 |
| 11 | Haoming Zhang | Tetsuya Iizuka | 无法证实 | 东京大学新闻称其为 Iizuka 教授所领导研究组研究生，属同实验室表述，未写明学位导师 https://www.t.u-tokyo.ac.jp/en/press/pr2026-02-14-001 |
| 12 | Weichen Tao | Yizhe Hu | 无法证实 | ORCID 自述 Ph.D. 于 USTC（2025），与胡亦哲合著，未见导师措辞 https://orcid.org/0009-0007-3769-8181 |
| 13 | Juyeop Kim | Jaehyouk Choi | already_verified | 已在主库（phd, KAIST, 2023）https://ee.kaist.ac.kr/en/presses/22886/ |
| 14 | Yu Zhao 0056 | Behzad Razavi | already_verified | 未标记但已在主库（phd, UCLA, 2022），不重复入 https://escholarship.org/content/qt4t69s8z1/qt4t69s8z1.pdf?v=lg |
| 15 | Jiang Gong | Masoud Babaie | already_verified | 已在主库（co-advised, TU Delft, 2023）https://repository.tudelft.nl/file/File_9ea6486f-5352-4a25-91c6-b7ad67791367 |
| 16 | Xinlin Geng | Zheng Wang 0050 | already_verified | 未标记但已在主库（phd, UESTC，年份空），电子科大新闻明写「王政教授指导的博士生耿新林」，不重复入 https://news.uestc.edu.cn/info/1005/7479.htm |
| 17 | Yizhe Hu | Robert Bogdan Staszewski | already_verified | 已在主库（phd, University College Dublin, 2019）https://researchrepository.ucd.ie/server/api/core/bitstreams/9a1c6e6f-9f16-44ca-a1dc-29abf4a45ea6/content |
| 18 | Wanghua Wu | Thomas Byunghak Cho | 证伪 | TU Delft 个人页写明博士论文 promotor 为 John Long 与 Bogdan Staszewski（2013），两条真实边均已在主库，无新增 https://microelectronics.tudelft.nl/People/bio.php?id=271 |
| 19 | Zhao Zhang 0004 | C. Patrick Yue | 无法证实 | 与 Yue 合著，未见导师措辞；与 idx 5 同一学生，两条均未证实 https://researchr.org/alias/zhao-zhang-0004 |
| 20 | Dongyi Liao | Fa Foster Dai | 无法证实 | Auburn 学生论文多篇、与 Dai 合著，未找到学位论文或导师字段页面 http://ieee-cicc.org/wp-content/uploads/2020/02/CICC-2020-Schedule-V2.pdf |
| 21 | Chao-Chieh Li | Robert Bogdan Staszewski | 无法证实 | TSMC 与 UCD 双署名、与 Staszewski 合著，未找到学位论文导师记录 https://repository.tudelft.nl/record/uuid:c61a1e6a-7760-457f-b79f-638bd2f3baf7 |
| 22 | Taeho Seong | Jaehyouk Choi | 无法证实 | B.S./Ph.D. 于 UNIST（2015/2022），与 Choi 合著，未见导师措辞或实验室毕业生名单 https://jicas.idec.or.kr/index.php/JICAS/article/view/213 |
| 23 | Cheng-Hsueh Tsai | Piet Wambacq | 无法证实 | VUB/imec 背景、与 Wambacq 合著；同组他人论文 promotor 为 Wambacq 不能替代本人记录，本人论文未找到（VUB CRIS 无记录）https://researchportal.vub.be/en/publications/a-5563-ghz-fundamental-quad-core-vco-with-nmos-only-stacked-oscillator-in-28-nm-cmos/fingerprints/?sortBy=alphabetically |
| 24 | Chun-Yu Lin 0002 | Tsung-Hsien Lin 0001 | already_verified | 未标记但已在主库（phd, National Taiwan University, 2022），不重复入 https://tdr.lib.ntu.edu.tw/handle/123456789/79247?locale=en |
| 25 | Akihide Sai | Tetsuro Itakura | 无法证实 | 两人均在 Toshiba 企业研究中心，未见学位或导师信息 https://www.computer.org/csdl/journal/si/2019/11/08760584/1bBAUM3Z4Uo |
| 26 | Zule Xu | Akira Matsuzawa | already_verified | 已在主库（co-advised, Tokyo Institute of Technology, 2015）https://t2r2.star.titech.ac.jp/rrws/file/CTT100682827/ATD100000413/ |
| 27 | Teerachot Siriburanon | Akira Matsuzawa | already_verified | 已在主库（co-advised, Tokyo Institute of Technology, 2016）http://t2r2.star.titech.ac.jp/rrws/file/CTT100701490/ATD100000413/outline_12D51264_Teerachot_Siriburanon_v2.pdf |
| 28 | Wei Deng 0001 | Akira Matsuzawa | 无法证实 | Ph.D. 于 Tokyo Institute of Technology（2013），论文均 Okada 与 Matsuzawa 署名；同实验室他人 supervised 表述不能替代本人记录 https://www.sic.tsinghua.edu.cn/en/info/1064/1436.htm |
| 29 | Minyoung Song | Chulwoo Kim | 无法证实 | Korea University 背景、与 Kim 合著，现 DGIST 任教，未见导师措辞 https://kilby2.korea.ac.kr/publications/journal |
| 30 | Amr Elshazly | Pavan Kumar Hanumolu | already_verified | 已在主库（phd, Oregon State University, 2012）https://docslib.org/download/9254583/performance-enhancement-techniques-for-low-power-digital-phase-locked-loops |
| 31 | Pietro Salvi | Salvatore Levantino | 无法证实 | Politecnico di Milano 在读博士、ARPLab 成员，该实验室有多位教授，未确认具体导师 https://arplab.deib.polimi.it/?page_id=7 |
| 32 | Yanchao Liu | Ronghua Ni | 无法证实 | 复旦博士生、与倪荣华合著，CRediT 中 Ni 为 Supervision 角色但系论文贡献声明、非学位导师措辞，未入边 https://www.sciencedirect.com/science/article/pii/S0925400522011765 |
| 33 | Pratap Tumkur Renukaswamy | Jan Craninckx | already_verified | 已在主库（co-advised, VUB, 2023）https://www.vub.be/sites/default/files/2023-01/2023_Uitnodiging_Pratap_Renukaswamy.pdf |
| 34 | Zhong Gao | Masoud Babaie | already_verified | 已在主库（co-advised, TU Delft, 2023）https://repository.tudelft.nl/file/File_73b00997-d7fa-4c18-aa1f-43ce3c44389a?preview=1 |
| 35 | Suneui Park | Jaehyouk Choi | already_verified | 已在主库（phd, KAIST，年份空）https://www.kaist.ac.kr/site/newsen/html/news/?skey=keyword&sval=ultra-low+noise+signal |
| 36 | Jaehong Jung | Jongwoo Lee | 证伪 | MIT Han 组页面写明 co-advised by Prof. Anantha Chandrakasan，真实边（Ruonan Han、Anantha P. Chandrakasan）均已在主库，无新增 https://hangroup.mit.edu/people/jaehong-jung/ |
| 37 | Zunsong Yang | Rui Paulo Martins | 证伪 | University of Macau 答辩公告列 Supervisor 为 Yong Chen、Co-Supervisor 为 Pui-In Mak（2021），两条真实边均已在主库，无新增 https://um2.umac.mo/apps/com/bulletin.nsf/nrsview/CEDE87ECEB7C5E15482586D8002D1674 |
| 38 | Yongsun Lee | Jaehyouk Choi | already_verified | 已在主库（phd, UNIST, 2020）https://www.unist.ac.kr/unist/center/community-en.do?mode=view&articleNo=234026&article.offset=366&articleLimit=9 |
| 39 | Xiaolong Liu | Howard C. Luong | already_verified | 未标记但已在主库为 Howard Cam Luong（同一人姓名变体，phd, HKUST, 2020），不重复入 https://icdc.hkust.edu.hk/alumni |
| 40 | Jingcheng Tao | Chun-Huat Heng | 无法证实 | NUS 背景、与 Heng 合著多篇，未找到学位论文导师字段 https://oar.a-star.edu.sg/storage/z/z07z5mzogo/post-print-a-5-pj-bit-ook-transmitter-using-mems-based-rf-oscillator-for-iot-application-in-180-nm-cmos.pdf |
| 41 | Nam-Seog Kim | Jan M. Rabaey | already_verified | 已在主库（phd, UC Berkeley, 2016）https://www2.eecs.berkeley.edu/Pubs/TechRpts/2016/EECS-2016-25.html |
| 42 | Johannes Rimmelspacher | Vadim Issakov | 证伪 | FAU 技术学院年报按 betreuende Lehrstuhl（指导教研室）列已完成博士：Rimmelspacher 属 LTE、考试 2019-07-30、Gutachter 为 Robert Weigel（LTE 主任）与 Nils Pohl，Issakov（Infineon）不在评审之列；真实边 Rimmelspacher → Robert Weigel 新增入 CSV https://www.apps.tf.fau.de/jahresbericht/2018-19/promotionen/liste.php |
| 43 | Long Kong | Behzad Razavi | already_verified | 已在主库（phd, UCLA, 2016）https://www.ee.ucla.edu/2014-annual-research-review/ |
| 44 | Zuow-Zun Chen | Mau-Chung Frank Chang | already_verified | 已在主库（phd, UCLA, 2017）https://grad.ucla.edu/gasaa/hooding/hoodingbooklet2017.pdf |
| 45 | Romesh Kumar Nandwana | Pavan Kumar Hanumolu | already_verified | 已在主库（phd, UIUC, 2017）https://www.ideals.illinois.edu/items/102771 |
| 46 | Dongseok Shin | Kwang-Jin Koh | already_verified | 已在主库（phd, Virginia Polytechnic Institute and State University, 2017）https://www.mics.ece.vt.edu/News/News20170.html |

## 说明

- 本批 1–44 与第六切片批次A范围重叠，本轮对上次无法证实的 19 条逐条复查了新来源
  （导师 CV 学生名单、学位论文库、实验室页、CRediT 声明等），其中 idx 42 新证伪并新增真实边 1 条，
  其余 18 条仍只有合著/同机构/同实验室证据，未入边。
- idx 42 真实边证据为 FAU 官方年报的指导教研室归属 + Gutachter 名单，原文措辞已写入
  CSV 的 evidence_note，便于后续按学位论文扉页再确认。
- idx 32 的 CRediT Supervision 角色不等于学位导师，按口径不入边。
- 无法证实条目后续如出现学位论文库、实验室毕业生名单等明确措辞来源，可再核。
