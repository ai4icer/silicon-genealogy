# h-index Expand52（2027-01-02）

基线 HEAD `b84807e`。口径全沿用 `docs/hindex-expand51.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- 初报暂填 10 人，二次复核剔除 1 人（#71 Alireza Modirshanechi：exaly h=7 为 2025-02-01 旧版，现产出/引用已远超该快照且无较新来源确认现值，改留空），**最终填上 9 人，留空 101 人，限流未检索 0 人，填充率 9/110≈8.2%**。
- 候选构成：61 人有战力分（score 33.0 → 0.6，战力排名 1,004 → 14,603）+ 49 人 score 空（姓名序 Adam Julian Richardson → Baris Can Efe，多为 EPFL/Caltech/UC Berkeley 导师端点，排名/score 记「—」），无 Top1000 候选（最高战力排名 #1004）。
- 未尝试且无 h 池 2,054 人（有战力分 61、score 空 1,993）；本批已取尽有分者，下一轮候选将全部为 score 空者。
- 基线 graph persons 21,593，图内已有 `h_index` 3,002 人；`data/hindex.csv` 主表 3,001 行（graph 比主表多 1 人，沿 Expand49–51 披露，原因未在本子任务追查）。本批并入后主表应为 3,001+9=3,010 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 451/1000（45.1%），本批无 Top1000 候选，并入后仍 451/1000。
- 来源分布（9 条）：exaly 5、AD Scientific Index 1、Epsilon Impact Atlas 1、本人 CV（Google Scholar 口径）1、alphaXiv 1。
- 输出 `data/hindex_expand52.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，9 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 9 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 7 | Hussein M. E. Hussein | 7 | exaly | 24 篇、189 citations（2026-12-22 版），档内含 CMOS parametric frequency divider、instrumentation amplifier 输入阻抗校准、reflective parametric frequency-selective limiter 锚点论文，Northeastern PhD、导师 Cristian Cassella 一致；复核确认 Northeastern/Cassella 身份、无冲突 h |
| 29 | Xuefei Li | 30 | AD Scientific Index | Huazhong University of Science and Technology、二维材料方向、3,753 citations、i10=54，黑磷光电探测/范德华异质结构/纳米级 ITO 代表作与图内锚点一致，生物医学同名 exaly h=13 已排除；复核再现总 h=30（页面锁定「H-index +1 30→31」为估计提示、非公开总值） |
| 39 | Sydney S. Cash | 75 | exaly | 330 篇、22,773 citations（2026-12-28 版），Harvard Medical School/Massachusetts General Hospital 神经学、癫痫、BrainGate 锚点一致，代表作 Reach and Grasp by People With Tetraplegia；复核再现 330/22,773/h=75（2026-12-03 旧快照 h=73 已被新版取代；alphaXiv 560 papers 为不同收录口径） |
| 47 | Lining Zhang | 26 | exaly | 295 篇、2,799 citations，档内 FTJ 紧凑模型等铁电论文与图内 Peking University 锚点一致，alphaXiv 确认 PKU Shenzhen 副教授、249 papers 为不同收录口径；复核再现 295/2,799/h=26 |
| 81 | Arto V. Nurmikko | 74 | Epsilon Impact Atlas | OpenAlex 口径，Brown University Applied Physics，485 papers、22,083 citations、h-index 74（ε-index 47 另列、未混用）；Brown 神经工程/光子学教授、UC Berkeley 1971 博士锚点一致；复核再现 485/22,083/h=74 |
| 92 | Austin J. Minnich | 46 | exaly | 110 publications、14,406 citations，档内含 High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys（Science 2008）与 Coherent Phonon Heat Conduction in Superlattices，Caltech 教授锚点一致；复核再现 110/14,406/h=46 |
| 96 | Aydin Buluç | 49 | 本人 CV（Google Scholar 口径） | CV 写明 Google Scholar 10,350 citations、h-index 49、i10-index 112，指标核查日 2026-09-12；LBNL Senior Scientist、UC Berkeley EECS Adjunct、稀疏线性代数方向锚点一致；复核确认 LBNL/UC Berkeley 身份、无冲突 h |
| 100 | Babak Hassibi | 57 | exaly | 350 publications、17.4K citations，Caltech Bohn Professor、信息论/信号处理/控制方向锚点一致；复核再现 350/17.4K/h=57 |
| 105 | Bala Thoravi Kumaravel | 12 | alphaXiv | 32 papers、721 citations、i10-index 12，档内含 Loki、TransceiVR、TutoriVR，UC Berkeley、导师 Björn Hartmann、2022 博士锚点一致；复核再现 32/721/h=12/i10=12 |

## 留空

以下 101 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Xiong Xiong | 1004 | 33.0 | Bohrium 显示 Peking University、876 citations、h=14，但仅 11 papers，h 大于论文数自相矛盾/碎片；ResearchGate 为 46 publications、1,531 citations，口径冲突 |
| 2 | Tianyue Fu | 1379 | 26.0 | ITO/FeFET 论文锚点在，无 h 记录 |
| 3 | Keng Chen | 1496 | 24.0 | Northeastern bandgap 锚点确认，仅 ORCID 等记录，无 h |
| 4 | Mengting Yan | 2019 | 18.6 | Northeastern parametric frequency divider PhD 锚点确认，无 h；Scopus h=6 为武汉同名者 |
| 5 | Safaa Abdelfattah | 2424 | 15.6 | Northeastern instrumentation amplifier 锚点确认，无 h |
| 6 | Shiyuan Liu | 2560 | 15.0 | 常见名；exaly「S Y Liu」h=17 仅首字母存疑，「Shi Liu」h=47 为他人，无锚点一致 h |
| 8 | Min Zeng | 2804 | 13.6 | 常见名，CAS/SJTU/NJU 等同名者干扰，无锚点一致 h |
| 9 | Nikita Mirchandani | 2964 | 13.0 | 无 h 记录 |
| 10 | Shenwu Zhu | 2971 | 13.0 | PKU IGZO/2T0C DRAM 锚点确认，无 h |
| 11 | Aatmesh Shrivastava | 3068 | 12.3 | Northeastern 锚点两边一致但数值冲突：exaly 71 篇/1,900 citations/h=19 vs alphaXiv 124 papers/2,969 citations/h=23 |
| 12 | Mahmoud A. A. Ibrahim | 3551 | 10.5 | Northeastern/MediaTek BF-PSK receiver 锚点确认；同名计算化学者占主导，无锚点一致 h |
| 13 | Ziyue Xu | 3938 | 10.0 | Northeastern RF rectifier 锚点确认，无 h |
| 14 | Chengru Gu | 4349 | 8.5 | IGZO DRAM/GaN HEMT 图内论文锚点在，无 h 记录 |
| 15 | Luca Petruzzi | 4393 | 8.5 | Northeastern bandgap 锚点确认，无 h |
| 16 | Yuqing Zhang | 4444 | 8.5 | 常见名，无可锚定 h |
| 17 | Ronald Hulfachor | 4856 | 7.2 | Northeastern bandgap 锚点确认，无 h |
| 18 | Xiaobao Zhu | 5433 | 7.0 | PKU Shenzhen FTJ synapse 锚点确认，无 h |
| 19 | Cristian Cassella | 5558 | 6.6 | Northeastern MEMS/parametric 锚点确认，约 100 篇，无可见 h |
| 20 | Qijun Li | 5667 | 6.5 | HUST/PKU IGZO 2T0C DRAM 锚点确认，无 h |
| 21 | Diptashree Das | 5816 | 6.0 | Northeastern PhD、RF rectifier/mixer 锚点确认，无 h |
| 22 | Matteo Rinaldi | 6478 | 5.1 | alphaXiv 328 papers、Northeastern MEMS/NEMS 锚点一致，但主检索与 Metrics 定向补充查询均未显示 h 数值；环境科学同名者已排除 |
| 23 | Adam Khalifa | 6677 | 5.0 | alphaXiv 70 papers、University of Florida/Harvard/MGH 神经接口锚点一致，但主检索与 Metrics 定向补充查询均未显示 h 数值 |
| 24 | Anyu Tong | 6704 | 5.0 | PKU MoS2 GAA-FET/IGZO 锚点确认，无 h |
| 25 | Ting Ge | 7076 | 5.0 | Virginia Tech resonant switched-capacitor converter 锚点确认，无 h |
| 26 | Xinhang Shi | 7125 | 5.0 | HUST/PKU WS2/WSe2 晶体管锚点确认，无 h |
| 27 | Yunfan Gao | 7194 | 5.0 | Northeastern PhD candidate、CMOS LNA/power detector 锚点确认，无 h |
| 28 | Honggang Liu | 7299 | 4.5 | PKU research professor，ResearchGate 136 publications/1,133 citations 但无 h；exaly h=16 与 h=5 两档案均为其他领域同名者 |
| 30 | Minghan Liu | 7691 | 4.0 | Northeastern LNA 锚点确认，无 h |
| 31 | Shiwei Yan | 7697 | 4.0 | 无本人 h；Yan Shi exaly 档案为他人 |
| 32 | James Garrett | 8139 | 3.5 | James H. Garrett（CMU）h=32 为他人，本人无 h |
| 33 | Ning Feng | 8284 | 3.5 | PKU FTJ 锚点确认，无 h |
| 34 | Thomas Gourousis | 8392 | 3.5 | 无相关 h 记录 |
| 35 | Ankit Mittal | 8608 | 3.0 | 无相关 h 记录 |
| 36 | Francesco Restuccia | 8877 | 3.0 | Northeastern 无线安全锚点确认；仅 Bologna 讲座简介称 h=36、cited 4000+ 且称 Assistant Professor 为旧职称，现已 Associate Professor、ResearchGate 现 211 篇/5,847 citations，数值疑过时且无第二源确认；alphaXiv 同名者为 UCSD 硬件安全他人 |
| 37 | Jin Luo | 9104 | 3.0 | PKU 锚点确认，无 h |
| 38 | Mehdi Nasrollahpourmotlaghzanjani | 9315 | 3.0 | Northeastern PhD 锚点确认，无 h |
| 40 | Yuhang Chen | 9951 | 3.0 | 无本人 h |
| 41 | Yuzhe Zhu | 9977 | 3.0 | 无本人 h |
| 42 | Haoran Wei | 10126 | 2.5 | 无本人 h |
| 43 | Yutian Lei | 10324 | 2.5 | UIUC PhD 2017、飞电容变换器锚点确认，无 h |
| 44 | Jiajun Qiu | 11152 | 2.1 | 无本人 h |
| 45 | Junyi Yang | 11297 | 2.1 | 同名者干扰，无锚点一致 h |
| 46 | Kang Peng | 11318 | 2.1 | 无本人 h |
| 48 | Ruyi Ding | 11852 | 2.1 | Northeastern PhD’25 锚点确认，无 h |
| 49 | Xianyu Wang | 12292 | 2.1 | 无本人 h |
| 50 | Dan Zhan | 12918 | 1.5 | 无本人 h |
| 51 | Guan-Hua Chen | 13027 | 1.5 | NTU FeFET 锚点在；alphaXiv 为港大理论化学同名者，无本人 h |
| 52 | Miriam Leeser | 13399 | 1.5 | 数值冲突：exaly 221 篇/3,049 citations/h=27（另快照 202 篇/2,757 citations/h=26）vs 本人旧 CV h index 33、180+ 篇，跨源冲突 |
| 53 | Rachit Dobhal | 13501 | 1.5 | NTU FeFET 锚点在，无 h |
| 54 | Ranhui Liu | 13507 | 1.5 | 无本人 h；Ran Liu、Runhui Liu 均为他人 |
| 55 | Wenjie Zhao | 13731 | 1.5 | HUST IGZO 锚点确认，无 h |
| 56 | Mohammad Abdi | 14297 | 0.9 | alphaXiv 18 papers、Northeastern/Restuccia 组锚点一致，主检索与 Metrics 补充查询均未显示 h |
| 57 | Mahshid Alamdar | 14566 | 0.6 | DW-MTJ 锚点确认，无 h |
| 58 | Naoki Hase | 14573 | 0.6 | 无本人 h |
| 59 | Sandip Ray | 14584 | 0.6 | University of Florida 讲席教授、硬件安全锚点确认，主检索与 Metrics 补充查询均未显示 h |
| 60 | Thomas Leonard | 14596 | 0.6 | UT Austin DW-MTJ 锚点确认，无 h |
| 61 | Wenjin Wang | 14603 | 0.6 | alphaXiv 244 papers、东南大学无线通信锚点一致，主检索与 Metrics 补充查询均未显示 h；AD Scientific Index h=9 为 HUST 同名者（239 citations），与东南大学本人 ResearchGate 244 篇/4,670 citations 不符，已排除 |
| 62 | Adam Julian Richardson | — | — | 无相关 h 记录 |
| 63 | Adam Klaptocz | — | — | EPFL LIS 锚点确认，无 h |
| 64 | Adrian Daniel Popescu | — | — | EPFL DIAS/Ailamaki 组锚点确认，无 h |
| 65 | Adrian Petcu | — | — | EPFL LIA/Faltings 组锚点确认，无 h |
| 66 | Adrien Briod | — | — | EPFL LIS/Floreano 组锚点确认，无 h |
| 67 | Albrecht Johannes Lindner | — | — | EPFL IVRG/Süsstrunk PhD 2012、Qualcomm Imaging 锚点确认，无 h |
| 68 | Aleksei Triastcyn | — | — | EPFL LIA/Faltings、Bayesian Differential Privacy 锚点确认，无 h |
| 69 | Alex Seeholzer | — | — | alphaXiv Alexander Seeholzer 20 papers、EPFL 计算神经科学锚点一致，未显示 h |
| 70 | Alexandru Eugen Ichim | — | — | EPFL Pauly PhD 2017、数字人重建锚点确认，无 h |
| 71 | Alireza Modirshanechi | — | — | 复核剔除改留空：exaly h=7 为 2025-02-01 版（12 documents/272 citations），此后已有 PNAS 2025、Nature 2025 等新作，ResearchGate 现 42 publications/848 citations，旧值过时且无较新来源确认现值 |
| 72 | Alix Herrmann Scheurer | — | — | EPFL MANTRA/Gerstner 博士生、spiking neurons 锚点确认，无 h |
| 73 | Ana Stanojevic | — | — | EPFL/IBM Zurich SNN、Gerstner 锚点确认，无 h |
| 74 | Anastasia Ailamaki | — | — | EPFL DIAS 数据库、ACM Fellow 锚点确认；AD Scientific Index 学科排名页抓取约 306 天前显示 Total H-Index 71，但为学科排名页旧抓取、无个人页现值复核，Research.com 页未显示 h，旧值不填 |
| 75 | Anastasia Tkach | — | — | EPFL LGG/Pauly 锚点确认，无 h |
| 76 | Andrea Maesani | — | — | EPFL LIS/Floreano 进化机器人锚点确认，无 h |
| 77 | Andreas Margelisch | — | — | EPFL Faltings 1999 博士锚点确认，无 h |
| 78 | Angelo Arleo | — | — | EPFL Gerstner 海马位置细胞、现 Sorbonne 锚点确认，无 h |
| 79 | Antoine Beyeler | — | — | EPFL LIS/Floreano 2009 博士、senseFly 锚点确认，无 h |
| 80 | Arthur Trew Biehl | — | — | 无相关 h 记录（图内锚点 Caltech、导师 Henry Victor Neher 与 William Hayward Pickering、1949） |
| 82 | Arttu Tuomiranta | — | — | 无相关 h 记录 |
| 83 | Arvind Sridhar | — | — | EPFL ESL/Atienza、3D-ICE 锚点确认，无 h |
| 84 | Aslan Tchamkerten | — | — | EPFL Telatar 2005 博士、现 Télécom Paris 信息论教授锚点确认，无可见 h |
| 85 | Ata Golparvar | — | — | EPFL Carrara 2024 博士、Raman 生物传感锚点确认，无 h |
| 86 | Athanasios Sideris | — | — | Caltech/UC Irvine 鲁棒控制锚点确认，无可见 h；考古学同名者已排除 |
| 87 | Athanassios Demetrius Varvatsis | — | — | 无相关 h 记录 |
| 88 | Atri Bhattacharyya | — | — | EPFL Falsafi/Payer 2024 博士、微架构安全锚点确认，无 h |
| 89 | Atul Jain | — | — | 气候学 Atul Jain h=78（IIT Delhi/UIUC）与肿瘤学 exaly h=1 均为同名他人，本人无 h |
| 90 | Aubrey Michael Shapero | — | — | Caltech Tai MEMS 2019 博士锚点确认，无 h |
| 91 | Aunn Raza | — | — | alphaXiv 11 papers、EPFL DIAS/Ailamaki 锚点一致，未显示 h |
| 93 | Axel Scherer | — | — | Caltech Neches 教授、纳米光子/VCSEL 锚点确认；仅 Research.com 学科 D-index=104（EE 口径、非全域 h）且其 840 篇与 CaltechAUTHORS 389 项口径不符，不冒充总 h 填入 |
| 94 | Aya Mohamed Naguib Ahmed Ibrahim | — | — | EPFL De Micheli 超声成像锚点确认，无 h；化学 Aya Ibrahim h=3 为他人 |
| 95 | Ayatallah Elakhras | — | — | EPFL Ienne 博士候选、dataflow circuits 锚点确认，无 h |
| 97 | Ayfer Özgür Aydin | — | — | alphaXiv 172 papers、Stanford EE 教授/EPFL 2009 博士锚点一致，主检索与 Metrics 定向补充查询均未显示 h |
| 98 | Ayça Akkaya | — | — | EPFL SAR ADC 硕士论文锚点确认，无 h；Scopus h=39 为土耳其同名者 |
| 99 | Babak Falsafi | — | — | exaly 档案碎片：PR 35 篇/392 citations/h=10 与 documents 72/4,481/h=17 自相矛盾且远低于其真实产出（EPFL PARSA/ACM Fellow），碎片留空 |
| 101 | Babak Rahmani | — | — | EPFL Moser/Psaltis 2022 博士锚点确认，无 h |
| 102 | Bahar Aydemir | — | — | EPFL Süsstrunk 2024 博士、视觉显著性锚点确认，无 h |
| 103 | Bahar Haghighat | — | — | EPFL Martinoli 2018 博士、群体机器人锚点确认，无 h |
| 104 | Bakul Vinchhi | — | — | EPFL Dehollain 2019 博士、光学生物传感锚点确认，无 h |
| 106 | Ban Wang | — | — | exaly Ban Wang 71 篇/1,482 citations/h=20 未显示 EPFL Farine 锚点论文，常见名同名/合并存疑；Stanford 汉学 Ban Wang 为他人 |
| 107 | Baptiste Ghislain Emmanuel Hériard-Dubreuil | — | — | EPFL Thiran 超声成像锚点确认，无 h |
| 108 | Baran Gözcü | — | — | EPFL Cevher 2019 博士、压缩感知 MRI 锚点确认，无 h |
| 109 | Barbara J. Grosz | — | — | Harvard Higgins 教授、NLP/多智能体锚点确认；数值冲突：OpenAlex 口径 h=43（252 works/13,252 citations）vs 另一源 h=42，跨源冲突不填 |
| 110 | Baris Can Efe | — | — | EPFL AQUA/Charbon 博士后锚点确认，无 h |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 9 人全部完成二次独立检索复核，补充/定向查询（alphaXiv Metrics 等）亦全部完成，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 9 + 留空 101 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand52.csv` 9 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
