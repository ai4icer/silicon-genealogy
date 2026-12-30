# 第六切片批次A核查日志 — 候选第 1–44 条（2026-12-30）

范围：`data/advisor_candidates.csv` 第 1–44 条数据行（不含表头，按文件顺序）。
先与 `data/advisor_edges.csv` 现有 470 条按学生+导师比对（忽略 dblp 编号后缀），
已在库记 `already_verified` 不重复入。其余逐条查公开页面：措辞明确支持导师关系
（advisor / supervisor / promotor / 指导的博士生 / 毕业生名单等）才记证实；
仅合著、同实验室、同机构不算。找到真实导师为不同人记证伪，真实边按同样标准入边。
学位机构与年份无公开证据时留空，不推测。

产出：`data/advisor_edges_slice6_batchA.csv`，新增 **7 条**，confidence 全 L1、status 全 verified。
与现有 470 条按学生+导师去重：交集 **0**。未改 `data/advisor_edges.csv` 本体，未 commit/push。

## 分布计数

| 判定 | 条数 |
|---|---|
| already_verified | 18 |
| 证实 | 4 |
| 证伪 | 3 |
| 无法证实 | 19 |
| 合计 | 44 |

新增边 7 条：Xinlin Geng → Zheng Wang；Pratap Tumkur Renukaswamy → Jan Craninckx、
Piet Wambacq（co-advised）；Suneui Park → Jaehyouk Choi；Nam-Seog Kim → Jan M. Rabaey；
Jaehong Jung → Ruonan Han、Anantha P. Chandrakasan（co-advised，证伪后真实边）。

## 逐条判定

| # | 学生 | 候选导师 | 判定 | 理由 | 查过来源 |
|---|---|---|---|---|---|
| 1 | Ahmed Elkholy | Pavan Kumar Hanumolu | already_verified | 同一学生+导师边已在库（phd, UIUC, 2016） | https://ideals.illinois.edu/items/98689 |
| 2 | Hongzhuo Liu | Baoyong Chi | 无法证实 | 清华同机构合著多篇；池保勇指导学位论文列表（2021–2025 共 16 篇）未见刘宏卓，未见明确导师措辞 | https://thurid.lib.tsinghua.edu.cn/scholar/dissertation/653324 |
| 3 | Simone Mattia Dartizio | Salvatore Levantino | already_verified | 已在库（phd, Politecnico di Milano, 2023） | https://www.deib.polimi.it/eng/events/details/2635 |
| 4 | Cheng-Ru Ho | Mike Shuo-Wei Chen | already_verified | 已在库（phd, USC, 2017） | https://sites.usc.edu/swchen/people |
| 5 | Zhao Zhang 0004 | Nanjian Wu | 无法证实 | 中科院半导体所背景、与吴南健等合著，未见明确导师措辞；与第 19 条同一学生，两条均未证实 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 6 | Sho Ikeda | Kazuya Masu | already_verified | 已在库（phd, Tokyo Institute of Technology, 2017） | https://t2r2.star.titech.ac.jp/rrws/file/CTT100736293/ATD100000413/ |
| 7 | Mark A. Ferriss | Daniel J. Friedman | 无法证实 | Ph.D. 于 University of Michigan（2008），其后在 IBM 与 Friedman 共事合著；Michigan 期间属 Flynn 组并与 Flynn 合著，但未找到写明导师的公开页面，故既不证实也不证伪 | https://eecs.engin.umich.edu/event/a-14mw-fractional-n-pll-modulator-with-an-enhanced-digital-phase-detector-and-frequency-switching-scheme/ |
| 8 | I-Ting Lee | Shen-Iuan Liu | already_verified | 已在库（phd, National Taiwan University, 2013） | https://tdr.lib.ntu.edu.tw/handle/123456789/15611?mode=simple |
| 9 | Depeng Sun | Zhangming Zhu | 无法证实 | 西电博士毕业、现为朱樟明团队成员，仅同团队证据；丁瑞雪主页学生信息页列孙德鹏硕士在校，未明写导师关系，未入边 | https://faculty.xidian.edu.cn/DRX/zh_CN/xsxx/348067/content/120330.htm ; https://faculty.xidian.edu.cn/SUNDEPENG/zh_CN/index.htm |
| 10 | Xinyu Shen | Liyuan Liu | 无法证实 | 中科院半导体所同机构合著，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 11 | Haoming Zhang | Tetsuya Iizuka | 无法证实 | 东京大学新闻称其为 Iizuka 教授所领导研究组的研究生，属同实验室表述，未写明学位导师 | https://www.t.u-tokyo.ac.jp/en/press/pr2026-02-14-001 |
| 12 | Weichen Tao | Yizhe Hu | 无法证实 | ORCID 自述 Ph.D. 于 USTC（2025），与胡亦哲合著，未见导师措辞 | https://orcid.org/0009-0007-3769-8181 |
| 13 | Juyeop Kim | Jaehyouk Choi | already_verified | 已在库（phd, KAIST, 2023） | https://ee.kaist.ac.kr/en/presses/22886/ |
| 14 | Yu Zhao 0056 | Behzad Razavi | already_verified | 已在库（phd, UCLA, 2022） | https://escholarship.org/content/qt4t69s8z1/qt4t69s8z1.pdf?v=lg |
| 15 | Jiang Gong | Masoud Babaie | already_verified | 已在库（co-advised, TU Delft, 2023） | https://repository.tudelft.nl/file/File_9ea6486f-5352-4a25-91c6-b7ad67791367 |
| 16 | Xinlin Geng | Zheng Wang 0050 | 证实 | 电子科技大学新闻明写「王政教授指导的博士生耿新林为第一作者」；学位年份页面未载，留空 | https://news.uestc.edu.cn/info/1005/7479.htm |
| 17 | Yizhe Hu | Robert Bogdan Staszewski | already_verified | 已在库（phd, University College Dublin, 2019） | https://researchrepository.ucd.ie/server/api/core/bitstreams/9a1c6e6f-9f16-44ca-a1dc-29abf4a45ea6/content |
| 18 | Wanghua Wu | Thomas Byunghak Cho | 证伪 | TU Delft 个人页写明博士论文 promotor 为 John Long 与 Bogdan Staszewski（2013），两条真实边均已在库，无新增 | https://microelectronics.tudelft.nl/People/bio.php?id=271 |
| 19 | Zhao Zhang 0004 | C. Patrick Yue | 无法证实 | 与 Yue 合著，未见明确导师措辞；与第 5 条同一学生，两条均未证实 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 20 | Dongyi Liao | Fa Foster Dai | 无法证实 | Auburn University 学生论文多篇、与 Dai 合著，未找到学位论文或导师字段页面 | http://ieee-cicc.org/wp-content/uploads/2020/02/CICC-2020-Schedule-V2.pdf |
| 21 | Chao-Chieh Li | Robert Bogdan Staszewski | 无法证实 | TSMC 与 University College Dublin 双署名、与 Staszewski 合著，未找到学位论文导师记录 | https://repository.tudelft.nl/record/uuid:c61a1e6a-7760-457f-b79f-638bd2f3baf7 |
| 22 | Taeho Seong | Jaehyouk Choi | 无法证实 | B.S./Ph.D. 于 UNIST（2015/2022），与 Choi 合著，未见导师措辞或实验室毕业生名单 | https://jicas.idec.or.kr/index.php/JICAS/article/view/213 |
| 23 | Cheng-Hsueh Tsai | Piet Wambacq | 无法证实 | VUB/imec 背景、与 Wambacq 合著；同组他人学位论文 promotor 为 Wambacq 不能替代本人记录，本人论文未找到 | https://researchportal.vub.be/en/publications/a-225-277-ghz-fast-lock-bang-bang-digital-pll-in-28-nm-cmos-for-m/projects/?status=RUNNING&ordering=endDate&descending=true |
| 24 | Chun-Yu Lin 0002 | Tsung-Hsien Lin 0001 | already_verified | 已在库（phd, National Taiwan University, 2022） | https://tdr.lib.ntu.edu.tw/handle/123456789/79247?locale=en |
| 25 | Akihide Sai | Tetsuro Itakura | 无法证实 | 两人均在企业研究中心，未见学位或导师信息 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 26 | Zule Xu | Akira Matsuzawa | already_verified | 已在库（co-advised, Tokyo Institute of Technology, 2015） | https://t2r2.star.titech.ac.jp/rrws/file/CTT100682827/ATD100000413/ |
| 27 | Teerachot Siriburanon | Akira Matsuzawa | already_verified | 已在库（co-advised, Tokyo Institute of Technology, 2016） | http://t2r2.star.titech.ac.jp/rrws/file/CTT100701490/ATD100000413/outline_12D51264_Teerachot_Siriburanon_v2.pdf |
| 28 | Wei Deng 0001 | Akira Matsuzawa | 无法证实 | Ph.D. 于 Tokyo Institute of Technology（2013），论文均 Okada 与 Matsuzawa 署名；同实验室他人论文的 supervised 表述不能替代本人记录 | https://www.sic.tsinghua.edu.cn/en/info/1064/1436.htm |
| 29 | Minyoung Song | Chulwoo Kim | 无法证实 | Korea University 背景、与 Kim 合著，现 DGIST 任教，未见导师措辞 | https://scholar.dgist.ac.kr/browse-researcher?query=Spin+Nano-Devices&starts_with=&page=3&offset=24 |
| 30 | Amr Elshazly | Pavan Kumar Hanumolu | already_verified | 已在库（phd, Oregon State University, 2012） | https://docslib.org/download/9254583/performance-enhancement-techniques-for-low-power-digital-phase-locked-loops |
| 31 | Pietro Salvi | Salvatore Levantino | 无法证实 | Politecnico di Milano 在读博士、ARPLab 成员，该实验室有多位教授，未确认具体导师 | https://arplab.deib.polimi.it/?page_id=7 |
| 32 | Yanchao Liu | Ronghua Ni | 无法证实 | 复旦大学背景、与倪荣华合著，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 33 | Pratap Tumkur Renukaswamy | Jan Craninckx | 证实 | VUB 公开答辩邀请列 PROMOTORS 为 Piet Wambacq 与 Jan Craninckx 两人，入 co-advised 两条 | https://www.vub.be/sites/default/files/2023-01/2023_Uitnodiging_Pratap_Renukaswamy.pdf |
| 34 | Zhong Gao | Masoud Babaie | already_verified | 已在库（co-advised, TU Delft, 2023） | https://repository.tudelft.nl/file/File_73b00997-d7fa-4c18-aa1f-43ce3c44389a?preview=1 |
| 35 | Suneui Park | Jaehyouk Choi | 证实 | KAIST 新闻称其为 Choi 教授所运行实验室的博士候选人，并记录对 Choi 教授指导研究的感谢；学位年份未载，留空 | https://www.kaist.ac.kr/site/newsen/html/news/?skey=keyword&sval=ultra-low+noise+signal |
| 36 | Jaehong Jung | Jongwoo Lee | 证伪 | 本人 B.S./M.S. 于 Sungkyunkwan University（2015/2017），其后在 Samsung Electronics 工作，Jongwoo Lee 为其工作期间合著者；现 MIT EECS 在读博士，Han 组页面写明 co-advised by Prof. Anantha Chandrakasan，入真实边两条（Ruonan Han、Anantha P. Chandrakasan），年份留空 | https://hangroup.mit.edu/people/jaehong-jung/ |
| 37 | Zunsong Yang | Rui Paulo Martins | 证伪 | University of Macau 答辩公告列 Supervisor 为 Yong Chen、Co-Supervisor 为 Pui-In Mak（2021），两条真实边均已在库，无新增 | https://um2.umac.mo/apps/com/bulletin.nsf/nrsview/CEDE87ECEB7C5E15482586D8002D1674 |
| 38 | Yongsun Lee | Jaehyouk Choi | already_verified | 已在库（phd, UNIST, 2020） | https://www.unist.ac.kr/unist/center/community-en.do?mode=view&articleNo=234026&article.offset=366&articleLimit=9 |
| 39 | Xiaolong Liu | Howard C. Luong | already_verified | 已在库为 Howard Cam Luong（同一人姓名变体，phd, HKUST, 2020），不重复入边 | https://icdc.hkust.edu.hk/alumni |
| 40 | Jingcheng Tao | Chun-Huat Heng | 无法证实 | NUS 背景、与 Heng 合著多篇，未找到学位论文导师字段 | https://oar.a-star.edu.sg/storage/z/z07z5mzogo/post-print-a-5-pj-bit-ook-transmitter-using-mems-based-rf-oscillator-for-iot-application-in-180-nm-cmos.pdf |
| 41 | Nam-Seog Kim | Jan M. Rabaey | 证实 | Berkeley EECS 学位论文记录明列 Advisors: Jan M. Rabaey，年份取页面所载 2016 | https://www2.eecs.berkeley.edu/Pubs/TechRpts/2016/EECS-2016-25.html |
| 42 | Johannes Rimmelspacher | Vadim Issakov | 无法证实 | FAU Erlangen LTE 教研室背景、与 Infineon 的 Issakov 合著，未找到学位论文导师记录 | https://cris.fau.de/publications/203768203/?lang=de_DE/ |
| 43 | Long Kong | Behzad Razavi | already_verified | 已在库（phd, UCLA, 2016） | https://www.ee.ucla.edu/2014-annual-research-review/ |
| 44 | Zuow-Zun Chen | Mau-Chung Frank Chang | already_verified | 已在库（phd, UCLA, 2017） | https://grad.ucla.edu/gasaa/hooding/hoodingbooklet2017.pdf |

## 说明

- 第 39 条候选导师写作 Howard C. Luong，在库边写作 Howard Cam Luong，为同一人姓名变体，
  计 already_verified，避免重复边。
- 第 35 条证据为大学新闻的实验室归属加指导研究表述，原文措辞已写入 CSV 的 evidence_note，
  便于后续复核时按学位论文记录再确认。
- 第 36 条真实边中 Ruonan Han 一条依据其研究组页面归属与页面 co-advised 表述入边，
  原文措辞同样写入 evidence_note。
- 无法证实条目均只见合著、同机构或同实验室证据，未入边；后续如出现学位论文库、
  实验室毕业生名单等明确措辞来源，可再核。
