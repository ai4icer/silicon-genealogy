# h-index Expand51（2027-01-01）

基线 HEAD `6dbbf61`。口径全沿用 `docs/hindex-expand50.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批），限流未检索 0 人；个别补充/定向复查查询遇 429 未完成（见「限流」），不影响主判定。
- 初报暂填 15 人，汇总复核剔除 1 人（#71 Aviral Shrivastava：ASU 官方 h=36 与 exaly h=26 跨库冲突，改留空），**最终填上 14 人，留空 96 人，限流未检索 0 人，填充率 14/110≈12.7%**。
- 候选 score 15.5 → 0.6（110 人全有战力分，源于 Expand50 新入图论文作者），战力排名 2,428 → 14,502，无 Top1000 候选。
- 未尝试且无 h 池 2,008 人（有战力分 115、score 空 1,893）。
- 基线 graph persons 21,436，图内已有 `h_index` 2,988 人；`data/hindex.csv` 主表 2,987 行（graph 比主表多 1 人，沿 Expand49/50 披露，原因未在本子任务追查）。本批并入后主表应为 2,987+14=3,001 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 450/1000（45.0%），本批无 Top1000 候选，并入后仍 450/1000。
- 来源分布（14 条）：exaly 9、alphaXiv 3、AD Scientific Index 1、Bohrium 1。
- 输出 `data/hindex_expand51.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-01`，按候选序，14 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件（advisor/bios/name_zh 等 Expand51 并行文件均未触碰）。

## 填上 14 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 2 | Gian Marti | 8 | exaly | 25 篇、270 citations（2027-01-01 版），档内含 TSP 2023 smart jammers、TSP 2025 jammer-resilient synchronization 锚点论文，ETH 背景一致；复核再现 25/270/h=8 |
| 3 | Wesley H. Brigner | 8 | AD Scientific Index | UT Dallas，326 citations、i10=6、h Total/Recent 均 8；UT Dallas 官方页确认 Friedman 组 spintronic neuromorphic 博士生、Domain Wall LIF 代表作；复核同一档案数值不变 |
| 13 | Emre Gonultas | 6 | exaly | 13 篇、413 citations（2026-12-26 版），档内含 Channel Charting 与 CSI-Based Multi-Antenna Indoor Positioning 两篇锚点论文，Cornell/ETH/Ericsson 无线定位身份一致；复核未见冲突 h（alphaXiv 18 篇为不同收录口径） |
| 14 | Can Cui | 8 | Bohrium | UT Austin，12 papers、284 citations；档内含 magnetic artificial synapses、domain-wall MTJ synapse，图内 Domain Wall LIF Neurons 中其机构正是 UT Austin；复核数值不变，同名医学者已排除 |
| 16 | Jordi Fornt | 8 | alphaXiv | 13 papers、539 citations、i10=8；档内明确列 GeMM convolution accelerator、HERMES-Core、Mix-GEMM 硬件加速锚点论文；复核再现 539/h=8/i10=8 |
| 33 | Felipe Garcia-Sanchez | 26 | exaly | Universidad de Salamanca 应用物理，94 篇、6,998 citations（2026-12-25 版），档内含图内 TED 2022 与 ISCAS 2022 锚点论文，磁畴壁/skyrmion 方向一致、无无线传感同名合并痕迹；复核多查询词均回同一档 h=26 |
| 50 | Jaesuk Kwon | 8 | exaly | UT Austin ECE 博士后、自旋电子/MTJ，30 篇、313 citations，档内含图内 Device Codesign Using Reinforcement Learning 2024 与 TNANO 2024 DW-MTJ analog CAM；复核再现 30/313/h=8 |
| 66 | Catherine D. Schuman | 26 | exaly | University of Tennessee EECS、神经形态计算，180 篇、4,346 citations，代表作 Nature Computational Science 2022（1,214 引）；复核再现 180/4,346/h=26（更早 174 篇/h=25 抓取为旧值） |
| 70 | Alexios Balatsoukas-Stimming | 30 | exaly | EPFL 2016 博士（导师 Andreas Burg，与图内一致）、现 TU Eindhoven EE，108 篇、3,269 citations，代表作 LLR-Based SCL Decoding of Polar Codes（628 引）；复核确认 TU/e 身份与 polar/deep-unfolding 方向、无冲突 h |
| 75 | Edward Andert | 8 | alphaXiv | ASU 计算机工程、网联自动驾驶感知融合/路口管理，18 篇、366 citations、i10=7；复核确认 ASU MPS-Lab 身份无冲突值（一次 alphaXiv 定向复查查询遇 429 未完成） |
| 78 | Hanan Al-Tous | 14 | alphaXiv | Aalto University Research Fellow、无线资源分配/channel charting beam 与 SNR 预测，88 篇、651 citations、i10=23，与 TVT 2023 锚点一致；复核再现 651/h=14/i10=23 |
| 84 | Martí Caro | 4 | exaly | BSC、节能 DNN 加速器/可靠 AI，13 篇、53 citations，档内最高引即图内 TVLSI 2023 GeMM 锚点论文（27 引）；复核再现 13/53/h=4 |
| 95 | Frances S. Chance | 11 | exaly | Sandia 计算神经科学/神经形态计算，57 篇、2,892 citations，档内含图内 ASP-DAC 2025 AI-Guided Codesign 锚点论文；复核再现 57/2,892/h=11 |
| 97 | Henk Wymeersch | 71 | exaly | Chalmers 电气工程教授、radio localization/sensing 与 TWC 2026 digital-twin positioning 锚点一致，597 篇、23,516 citations；复核再现 597/23,516/h=71（exaly 旧快照 h=61 过时，Research.com D-index=73 为学科口径非全域 h） |

## 留空

以下 96 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Darja Nonaca | 2428 | 15.5 | ETH Zurich D-ITET/IIS、LDPC/GRAND/MIMO ASIC 锚点确认，无可信聚合档案或可见 h |
| 4 | Xuan Hu | 3886 | 10.0 | UT Dallas ECE 博士后至 Apple、skyrmion/domain-wall 代表作确认，alphaXiv 63 papers 摘要未显示可归属本人的 h，常见名风险高 |
| 5 | Chuan Zhang | 4029 | 9.4 | Southeast University LEADS 教授、massive MIMO/ORBGRAND 确认；领域表 h=23 口径不清无独立复核，另有同名 control systems h=17，冲突/口径不足 |
| 6 | Flurin Arquint | 4574 | 8.0 | ETH Zurich、jammer-resilient synchronization ASIC 确认，无聚合档案或 h |
| 7 | Sueda Taner | 4690 | 7.6 | ETH Zurich 博士生、channel charting/CSI positioning 确认，alphaXiv 16 papers 摘要未显示 Metrics/h（检索中 h=14 属他人） |
| 8 | Florian Bucheli | 5069 | 7.0 | ETH Zurich D-ITET、VLSI 2024 jammer-mitigating MIMO receiver 确认，无本人聚合档案或 h |
| 9 | Jonas Elmiger | 5157 | 7.0 | ETH Zurich、ESSERC 2025 SIMO jammer mitigation ASIC 确认，无聚合档案或 h |
| 10 | Ming-Yu Chang | 5242 | 7.0 | National Cheng Kung University、CrossFET/TED 2025 确认，无锚点一致 h 档案，同名医学/专利记录不用 |
| 11 | Joseph S. Friedman | 5860 | 6.0 | UT Dallas ECE 副教授、NeuroSpinCompute 确认；唯一可见 exaly h=23（110 篇/1.6K 引）约 167 天前更新且与 alphaXiv 157 papers、ResearchGate 137/1,968 口径不一致，过时/不完整快照；同名医学 h=40 已排除 |
| 12 | Naimul Hassan | 6029 | 5.9 | UT Dallas ECE 博士（导师 Friedman）、spintronic neuromorphic 确认；alphaXiv「K. M. Naimul Hassan」h=5（82 citations）摘要无机构/方向/代表作锚点疑碎片，身份复核检索 429 未完成 |
| 15 | Chao Ji | 6691 | 5.0 | ETH Zurich 后至 Southeast University LEADS、TVLSI 2025 ORBGRAND 确认；exaly h=11 为材料化学同名者，无锚点一致 h |
| 17 | Shahriar Shahabuddin | 7005 | 5.0 | University of Oulu/Nokia 后至 Oklahoma State ECE、massive MIMO VLSI 确认；本人 CV（2024-08-08）h=17 过时，Scholar 镜像无字段标签疑 h=18，冲突/口径不足 |
| 18 | Shao-Ching Huang | 7006 | 5.0 | National Taiwan University、DATE 2023 RL job-shop scheduling 确认，无本人 h，UCLA HPC 同名者不用 |
| 19 | Victoria Palhares | 7317 | 4.5 | ETH Zurich 后至 Nokia Bell Labs Stuttgart、massive MU-MIMO/channel charting 确认；exaly 仅 2 篇早期论文 h=2（2025-02-01 版）未含后续代表作，碎片且过时 |
| 20 | Xiangguo Liu | 7663 | 4.0 | Northwestern University（导师 Qi Zhu）、混合交通规划与 ASP-DAC/DATE 2023 一致，无可见 h 聚合档，同名异领域作者干扰 |
| 21 | Christopher H. Bennett | 7682 | 3.9 | Sandia、DW-MTJ/自旋电子神经元确认，两轮检索无可见 h，exaly 定向复查 429 未完成 |
| 22 | Matthew J. Marinella | 7702 | 3.9 | Sandia 后至 Arizona State、存算/神经形态确认；数值冲突 ASU 页 h=41、OpenAlex h=39（368 works/8,532 引）、IEEE NPSS h=36、exaly 2025-02 版 h=28 |
| 23 | Adam Neale | 7932 | 3.5 | University of Waterloo 后至 Intel、SRAM sense amplifier 确认，无可见 h，exaly 定向复查 429 未完成 |
| 24 | Amy S. Abraham | 7950 | 3.5 | UT Dallas、ambipolar PTL 论文即图内 TCAS-I 2021 确认，无作者聚合档/h |
| 25 | Fabian Stuber | 8044 | 3.5 | ETH Zurich Studer 组、2025 ESSERC MAED ASIC 确认，无聚合档/h |
| 26 | Zachariah Boynton | 8448 | 3.5 | Cornell Molnar 组、ESSCIRC 2021 mmWave MU-MIMO ASIC 确认，无可见 h |
| 27 | Zhizhen Wu | 8466 | 3.5 | Southeast University 国家移动通信实验室、Gauss–Seidel massive MIMO 检测确认，无可见 h，exaly 定向复查 429 未完成 |
| 28 | Alexandra Gallyas-Sanhueza | 8541 | 3.0 | Cornell 后至 IBM T.J. Watson、beamspace/mmWave 确认；exaly h=6（14 篇/144 引）与 alphaXiv 22 篇单篇引用推得 h≥7 冲突 |
| 29 | Anzhong Hu | 8575 | 3.0 | Hangzhou Dianzi University、TCOM 2024 1-bit radio-over-fiber 确认，无可见 h，exaly 定向复查 429 未完成 |
| 30 | Chance Tarver | 8655 | 3.0 | Rice University Cavallaro 组、massive MIMO DPD 确认，无聚合档/h |
| 31 | Charles Jeon | 8668 | 3.0 | Cornell Studer 组、massive MU-MIMO 检测确认，无可见 h，exaly 定向复查 429 未完成 |
| 32 | Chia-Ching Fu | 8694 | 3.0 | National Taiwan University、ASP-DAC 2021 汽车软件选择确认，同名专利记录无法确认同一人，无可见 h |
| 34 | Filippo Christen | 8827 | 3.0 | ETH Zurich 学生、ISCAS 2025 GRAND FIFO 确认，无聚合档/h |
| 35 | Frederik Zumegen | 8838 | 3.0 | ETH Zurich Studer 组、channel charting/神经定位确认，无可见 h |
| 36 | Haochuan Song | 8910 | 3.0 | Southeast University、cell-free massive MU-MIMO 确认；alphaXiv h=6（8 篇/159 引）vs AD Scientific Index h=5（117 引，抓取较旧）冲突 |
| 37 | Jonas Roth | 9088 | 3.0 | ETH Zurich IIP 博士生 Studer 组、aliasing-free 合成器确认，无聚合档/h |
| 38 | Jose Miguel Mateos-Ramos | 9101 | 3.0 | Chalmers 后至 TU Vienna、ISAC/channel charting 确认；alphaXiv 18 篇未显示 h/i10，不以单篇引用推算 |
| 39 | Parham Kazemi | 9390 | 3.0 | Aalto University、TVT 2023 Beam SNR Prediction/channel charting 确认，无含 h 聚合档（exaly 无此人） |
| 40 | Pengzhi Huang | 9408 | 3.0 | TWC 2024 无线定位攻防与 2019 channel charting 确认，仅论文/arXiv 记录，无含 h 聚合档 |
| 41 | Reinhard Wiesmayr | 9456 | 3.0 | ETH Zurich、ESSCIRC 2025 LDPC 与 TWC 2026 neural positioning 在 alphaXiv 21 篇档内，检索未显示 h，补充 Metrics 查询 429 未完成 |
| 42 | Suma G. Cardwell | 9628 | 3.0 | Sandia Principal Member、ISCAS 2024 device codesign 确认；alphaXiv 以全名 Suma George Cardwell 建档 95 篇疑含预印本/重复计数且未显示 h，exaly 无此人，与 #43 同一人异名 |
| 43 | Suma George Cardwell | 9629 | 3.0 | 同 #42，Sandia、ASP-DAC 2025 AI-guided codesign、Georgia Tech PhD 2015 确认，无含 h 聚合档 |
| 44 | Till-Yannic Muller | 9689 | 3.0 | ETH Zurich MSc 学生、TWC 2026 Neural Positioning 确认，早期学生作者无 h 聚合档 |
| 45 | Ilkka Hautala | 10090 | 2.5 | Nokia Oulu、TVLSI 2021 ADMIN massive MIMO 确认，无含 h 聚合档 |
| 46 | Kai-En Lin | 10124 | 2.5 | National Taiwan University、DATE 2023 intersection scheduling 确认，学生作者常见名，无可锚定 h 聚合档 |
| 47 | Kai-Wei Liu | 10126 | 2.5 | National Taiwan University、DATE 2022 lane-changing compatibility 确认，常见名无可锚定 h 聚合档（Kai Liu 等档为他人） |
| 48 | Pau Fontova-Musté | 10171 | 2.5 | Barcelona Supercomputing Center、TVLSI 2023 GeMM 确认，ORCID 仅 7 项 works，无含 h 聚合档 |
| 49 | J. Darby Smith | 10314 | 2.4 | Sandia NERL Principal Member、ASP-DAC 2025/ISCAS 2024 codesign 与 Nature Electronics 2022 确认，exaly 无此人，无 h 数值 |
| 51 | Karan Patel | 10322 | 2.4 | University of Tennessee Knoxville EECS、MTJ device codesign 确认，常见名无可锚定 h 聚合档 |
| 52 | Alvaro Velasquez | 10410 | 2.1 | AFRL 后至 CU Boulder/DARPA、TED 2022 domain-wall LIF 在 CV 内确认；exaly h=9（73 篇/498 引）与 CV「100+篇」、alphaXiv 230 篇、exaly 院系表 40 篇/320 引冲突，碎片/口径冲突 |
| 53 | Derek Wright | 10707 | 2.1 | University of Waterloo ECE 副教授（Teaching Stream）、SRAM/TCAM 与 TCAS-I 2021 确认，常见名无含 h 聚合档 |
| 54 | Jamie C. Ye | 11062 | 2.1 | Cornell ECE 博士生（导师 Molnar、RF/mmWave）、ESSCIRC 2021 spatial equalizer 确认，无 h 聚合档 |
| 55 | Manoj Sachdev | 11431 | 2.1 | University of Waterloo ECE 教授、SRAM/VLSI test 确认；Research.com D-index 46 档混入他人奖项且 334 篇与主页「180+篇」冲突，合并档不用 |
| 56 | Nihat Engin Tunali | 11615 | 2.1 | 独立研究者（曾 Texas A&M 格码方向）、ESSCIRC 2025 LDPC 确认，无含 h 聚合档 |
| 57 | Shimin Huang | 11904 | 2.1 | Cornell ECE 博士 2024（导师 Molnar）、ESSCIRC 2021 spatial equalizer 确认，常见名无可锚定 h 聚合档 |
| 58 | Weiheng Shao | 12171 | 2.1 | CEPREI/华南理工微电子、EMC/近场探头确认，ORCID 74 项 works，无可见 h（exaly「Wei Shao」为医学影像异人） |
| 59 | Yiqiang Chen | 12371 | 2.1 | CEPREI、GaN HEMT 可靠性与 TED 2023 一致，常见名无锚定本人可见 h（中科院计算所同名者不用） |
| 60 | Zaichen Zhang | 12487 | 2.1 | 东南大学 massive MIMO 确认，alphaXiv 587 篇含图内 TCAS-I 论文、Research.com 有档案，但检索未显示 h 数值 |
| 61 | Zongqi Cai | 12586 | 2.1 | CEPREI、GaN HEMT/高功率微波确认，检索命中汉学学者同名者，无本人可见 h |
| 62 | Gangle Sun | 12623 | 2.0 | 河海大学讲师、东南大学博士/ETH 联培确认，alphaXiv 27 篇含图内 TSP 2025 论文，档案未显示 h/i10 |
| 63 | Ramina Ghods | 12636 | 2.0 | Cornell 博士 Studer 组后至 CMU/MIT Lincoln Lab、massive MIMO 检测确认，alphaXiv 25 篇无可见 h |
| 64 | Srivalli Boddupalli | 12643 | 2.0 | University of Florida ECE Sandip Ray 组、ReCAP/CACC 安全确认，无可见 h |
| 65 | Andrew Maicke | 12658 | 1.8 | UT Austin ECE、MTJ 器件/AI-guided codesign 确认，alphaXiv 18 篇无可见 h |
| 67 | Jared Arzate | 12668 | 1.8 | UT Austin ECE、MTJ codesign 与 ASP-DAC 2025/ISCAS 2024 一致，无个人档案可见 h |
| 68 | Olav Tirkkonen | 12673 | 1.8 | Aalto University 通信理论教授、约 300 篇、channel charting/massive MIMO 确认；Research.com 仅学科 D-index=48 非总 h，不冒充填入 |
| 69 | Arian Maleki | 12691 | 1.6 | Columbia University 统计系、压缩感知/AMP 确认；exaly h=24（82 篇/5,496 引）vs 课程页 h=31 冲突，第二次复核检索 429 未完成 |
| 71 | Aviral Shrivastava | 12753 | 1.5 | 复核剔除改留空：ASU 官方档案 h=36（>4,200 引、约 200 篇，SCAI 教授锚点一致）与 exaly h=26（190 篇/2,618 引）跨库数值冲突，按严格口径不填 |
| 72 | Ben-Hau Chia | 12763 | 1.5 | 台湾大学硕士（Chung-Wei Lin 组）后至 CMU SE 博士生、ASP-DAC 2021 确认，无可见 h |
| 73 | Cheng-Yen Kuo | 12813 | 1.5 | 台湾大学、DATE 2023 智能路口调度确认，同名医学作者为异人，无本人可见 h |
| 74 | Domenic Keller | 12891 | 1.5 | ETH Zurich 硕士生、ISCAS 2023 Best Live Demo 无混叠合成器确认，无可见 h |
| 76 | Eric Lei | 12919 | 1.5 | Cornell 本科、UPenn 博士后至 JPMorganChase 确认，alphaXiv 17 篇含图内 TWC CSI 定位论文，档案未显示 h/i10 |
| 77 | Francesc Moll | 12942 | 1.5 | UPC/BSC、IC 综合与物理设计确认，TVLSI 2023 GeMM 作者一致；alphaXiv 171 篇未见 h 且与公开简介「40 余篇」量级不符疑合并/膨胀 |
| 79 | Jaume Abella | 13082 | 1.5 | BSC 高级研究员、可靠/实时系统确认，TVLSI 2023 GeMM 作者一致；alphaXiv 411 篇（ACM 档 148 篇）疑合并且未见 h |
| 80 | Josep Altet | 13168 | 1.5 | UPC 副教授、硅面温度/RF 模拟 IC 热耦合确认，TVLSI 2023 GeMM 作者一致；alphaXiv 170 篇未见 h |
| 81 | Li-Heng Lin | 13241 | 1.5 | NTU 本科、Stanford MS 2022–2024 确认，DATE 2023 交叉口调度及后续机器人论文一致，无带 h 聚合档 |
| 82 | Lise Aabel | 13263 | 1.5 | Ericsson AB/Chalmers、1-bit radio-over-fiber 分布式 MIMO 确认，TCOM 2024 一致、Chalmers 档 12 篇，无 h 数值 |
| 83 | Markku Juntti | 13294 | 1.5 | University of Oulu 通信工程教授、无线信号处理确认，TVLSI 2021 massive MIMO 方向一致；exaly h=56（631 篇/12,295 引）vs AD Scientific Index 转引 h=67 冲突 |
| 85 | Muhammed O. Sayin | 13355 | 1.5 | Bilkent University EE 助理教授、多智能体学习确认，DATE 2023 机构一致；ScienceDirect/Scopus h=15（63 篇/823 引）vs alphaXiv h=18（83 篇/1,488 引/i10=29）冲突 |
| 86 | Otitoaleke G. Akinola | 13385 | 1.5 | UT Austin ECE、磁畴壁 MTJ 神经形态计算确认，ISCAS 2022 一致，无带 h 聚合档 |
| 87 | Sanggu Park | 13502 | 1.5 | Arizona State University 硕士、自动驾驶运动规划确认，DATE 2022 在 AD 档 2 篇代表作内，AD 档未显示 h（排名「-」） |
| 88 | Tom Goldstein | 13626 | 1.5 | University of Maryland CS 教授、优化/机器学习确认，TWC 2022 cell-free MIMO 作者一致；exaly 59 篇/h=22 碎片档，另一源 h=46 数据截至 2026-07-02，碎片/冲突/过时 |
| 89 | Zong-Lun Li | 13881 | 1.5 | National Taiwan University、DATE 2022 换道兼容性确认，无带 h 聚合档，同名噪声多 |
| 90 | Mengyao Cao | 13914 | 1.0 | Southeast University 国家移动通信重点实验室、TSP 2025 deep-unfolded grant-free 确认，无可区分同名 h 档 |
| 91 | Torben Kölle | 13934 | 1.0 | ETH Zurich D-ITET、TSP 2023 smart jammers 确认，无带 h 聚合档 |
| 92 | Christian Hager | 14015 | 0.9 | 实为 Christian Häger，Chalmers 电气工程副教授、通信系统确认，TWC 2026 channel charting 一致，Chalmers 档 91 篇/alphaXiv 93 篇，检索未见 h |
| 93 | Christopher R. Allemang | 14017 | 0.9 | Sandia、概率/新型计算 codesign 确认，ASP-DAC 2025 一致，无带 h 聚合档 |
| 94 | Douglas Cale Crowder | 14044 | 0.9 | Sandia 认知与新兴计算、神经形态 codesign 确认，ASP-DAC 2025 一致，无带 h 聚合档（同名生物医学记录存疑不用） |
| 96 | Giuseppe Durisi | 14077 | 0.9 | Chalmers 全职教授、信息论/massive MIMO 确认，alphaXiv 211 篇含 Throughput Analysis of Massive MIMO Uplink、ResearchGate 285 篇/11,266 引，多轮聚合检索未见 h |
| 98 | Jack Langerman | 14116 | 0.9 | Nokia Bell Labs Murray Hill 后至 Apple/HOVER、无线定位确认，alphaXiv 15 篇含 CSI-Based Indoor Positioning，摘要未见 h/引用指标 |
| 99 | Jakob Hoydis | 14117 | 0.9 | NVIDIA Distinguished Research Scientist、ML×无线通信确认，alphaXiv 199 篇含 Sionna，Research.com 档无 h 数值 |
| 100 | James Brad Aimone | 14118 | 0.9 | Sandia、神经形态计算确认，官方页 70+ 篇含 COINFLIPS，聚合检索未见 h |
| 101 | Joseph R. Cavallaro | 14147 | 0.9 | Rice University ECE/CS 教授、VLSI/无线架构确认；一源（demo 站 OpenAlex 口径）h=44 vs Research.com D-index=51（442 篇）冲突且前者为 demo 站 |
| 102 | K. Pavan Srinath | 14155 | 0.9 | Nokia Bell Labs France、MU-MIMO/定位确认，alphaXiv 56 篇含 Improving Channel Charting 等合著，摘要未见 h |
| 103 | Maximilian Arnold | 14218 | 0.9 | Nokia Bell Labs Stuttgart 后至 Qualcomm AI Research、massive MIMO 室内定位确认，alphaXiv 57 篇，摘要未见 h（同名足球运动员已排除） |
| 104 | Mikael Coldrey | 14225 | 0.9 | Ericsson Research Microwave Systems 经理、massive MIMO/1-bit 确认，ORCID 含 TCOM 2024 EVM Analysis 合著，未见 h |
| 105 | Samuel Liu | 14299 | 0.9 | UT Austin Incorvia 组后至 CU Boulder/NIST、自旋电子/神经形态确认；alphaXiv h=13（35 篇/676 引）vs exaly h=10（24 篇/474 引且混入 2006 年电机论文疑合并）冲突 |
| 106 | Shashank Misra | 14314 | 0.9 | Sandia、硅自旋量子比特/神经形态确认，alphaXiv 269 篇 vs ResearchGate 171 篇/3,381 引口径差异大，未见 h |
| 107 | Sven Jacobsson | 14340 | 0.9 | Ericsson Research/Chalmers、massive MIMO 低分辨率 ADC 确认，AD Scientific Index 有档但摘要无数值，未见 h |
| 108 | Tushara Ponnada | 14358 | 0.9 | Aalto University、channel charting/beam SNR 确认，门户列 TVT 2023 等 5 篇，未见 h |
| 109 | Jungsik Park | 14493 | 0.6 | TNANO 2024 DW-MTJ ACAM 作者身份确认（另有 UIUC 2018 artificial spin ice 博士论文同名同方向），聚合检索无可锚定 h |
| 110 | Kwangseok Kim | 14502 | 0.6 | TNANO 2024 DW-MTJ ACAM 作者身份确认，同名者多（Samsung MTJ 专利、海洋学、GIST 2006 MTJ 论文等无法确证同一人），同名存疑无可锚定 h |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 14 人全部完成二次独立检索复核（#75 Edward Andert 一次 alphaXiv 定向复查查询遇 429 未完成，但换词复核已确认 ASU MPS-Lab 身份且无冲突值）。补充/定向查询 429 未完成明细：#12 身份复核、#21/#23/#27/#29/#31 exaly 定向复查、#39–57 批次 alphaXiv Metrics 补充查询（#39/#41/#42/#43 涉及）、#69 第二次复核、#75 alphaXiv 定向复查；均非完全未检索，下轮按留空排除。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 14 + 留空 96 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand51.csv` 14 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-01`。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
