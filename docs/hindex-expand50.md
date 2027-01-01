# h-index Expand50（2027-01-01）

基线 HEAD `b40d6a1`。口径全沿用 `docs/hindex-expand49.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批），限流未检索 0 人。
- 初报暂填 8 人，二次独立检索复核后无冲突剔除，**最终填上 8 人，留空 102 人，限流 0 人，填充率 8/110≈7.3%**。
- 候选 score 24.0 → 空（14 人有战力分、96 人 score 空按姓名升序），战力排名 1,496 → 15,034，无 Top1000 候选。
- 未尝试且无 h 池 1,906 人（有战力分 14、score 空 1,892）。
- 基线 graph persons 21,222，图内已有 `h_index` 2,980 人；`data/hindex.csv` 主表 2,979 行（graph 比主表多 1 人，沿 Expand49 披露，原因未在本子任务追查）。本批并入后主表应为 2,979+8=2,987 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 449/1000（44.9%），本批无 Top1000 候选，并入后仍 449/1000。
- 来源分布（8 条）：alphaXiv 3、exaly 2、AD Scientific Index 2、Bohrium 1。
- 输出 `data/hindex_expand50.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-01`，按候选序，8 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件（advisor/bios/name_zh/institutions 等 Expand50 并行文件均未触碰）。

## 填上 8 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 20 | Alessandra Griffa | 31 | exaly | EPFL·Lausanne University Hospital，81 publications，3.6K citations，brain connectivity/diffusion MRI 与图内 Thiran 指导锚点一致；复核再现 81/3.6K/h=31 |
| 22 | Alexander Unnervik | 10 | AD Scientific Index | Idiap Research Institute，523 citations，i10=10，17 scholarly works，biometrics/face-recognition backdoor 与 EPFL 2024 PhD 锚点一致；复核确认 Idiap/EPFL 身份无冲突 |
| 43 | Amy E. Wendt | 32 | AD Scientific Index | University of Wisconsin–Madison，3,411 citations，i10=51，低温等离子体与图内 Lieberman/UC Berkeley 1988 PhD 锚点一致；复核确认 UW-Madison plasma 身份无冲突 |
| 48 | Anamitra Makur | 21 | alphaXiv | Nanyang Technological University EE，141 papers，2,138 citations，i10=47，稀疏恢复/信号处理与 Caltech PhD 锚点一致；复核再现 141/2,138/h=21/i10=47 |
| 79 | Anil Yuce | 10 | alphaXiv | Roche，26 papers，957 citations，i10=10，与 Thiran 合著面部表情/驾驶压力论文与 EPFL 2016 锚点一致；复核再现 26/957/h=10/i10=10 |
| 82 | Anja Kunze | 14 | exaly | 28 publications，854 citations，EPFL 2012 Renaud 实验室微流控神经培养、现 Montana State 神经工程锚点一致；复核再现 28/854/h=14 |
| 93 | Anupama Arun | 8 | Bohrium | 机构含 EPFL/Stanford，21 papers，295 citations，与 Ionescu 合著 CNT FET/CNT 交叉结与 EPFL 锚点一致；复核再现 21/295/h=8 |
| 101 | Arman Iranfar | 14 | alphaXiv | 454 citations，i10=16，ReLearn 生理信号 ML 与 Atienza 合著、EPFL 锚点一致；复核再现 454/h=14/i10=16 |

## 留空

以下 102 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Wantong Li | 1496 | 24.0 | UC Riverside ECE、compute-in-memory/40-nm MLC-RRAM 锚点确认，无本人 h；可见 h=51 为数学方向同名 Wan-Tong Li |
| 2 | Shanshi Huang | 4292 | 8.6 | HKUST-GZ/Georgia Tech RRAM 锚点确认；exaly 2025-02-01 旧档同时 h=8 与 h=15，过时且冲突 |
| 3 | Hongwu Jiang | 4772 | 7.2 | HKUST(GZ)/Georgia Tech compute-in-memory 确认，无 h |
| 4 | Sixu Li | 5343 | 7.0 | Georgia Tech、导师 Yingyan Celine Lin、GauRast 确认，无 h；其余同名档不用 |
| 5 | Zhiye Song | 5478 | 7.0 | MIT、GalaxyDiT/Striped Attention 确认，无 h |
| 6 | Geraldo Pradipta | 5778 | 6.0 | NVIDIA EDA、TransSizer/gate sizing 确认，无 h |
| 7 | Corey Hu | 7706 | 3.6 | NVIDIA TransSizer 作者确认，无 h |
| 8 | Tian Yang | 7849 | 3.6 | NVIDIA TransSizer/placement 确认，常见名无锚点绑定 h |
| 9 | Ryuji Komabayashi | 9443 | 3.0 | Osaka Institute of Technology、VCO/PLL 确认，无 h（不由单篇引用推导） |
| 10 | Yingyan Celine Lin | 12316 | 2.1 | Georgia Tech 副教授、EIC Lab/GauRast 确认；PaperPulse h=43（6,903 citations/179 papers）vs exaly h=20（69 篇/1,341 citations），冲突 |
| 11 | Yin Chen | 13678 | 1.5 | GaN Doherty-like 功放/Songbai He 团队确认，常见名无锚点绑定 h |
| 12 | Zehua Xiao | 13747 | 1.5 | C-band Doherty PA/Songbai He 团队确认，无 h |
| 13 | Yinlong Xu | 14432 | 0.6 | USTC erasure coding/disaggregated memory 确认，无 h，多同名者 |
| 14 | Yongkun Li | 14433 | 0.6 | USTC erasure coding/KV storage 确认；exaly h=39 档混入数学/材料/医学，合并档不用 |
| 15 | Adrian Arfire | 14555 | 空 | EPFL、导师 Martinoli、2016 PhD、移动传感器网络确认，无 h |
| 16 | Adrian Jarret | 14558 | 空 | EPFL、导师 Vetterli、2025 PhD 确认，无 h |
| 17 | Adrien Georges Jean Besson | 14562 | 空 | EPFL、导师 Thiran、2019 PhD、ultrafast ultrasound 确认，无 h |
| 18 | Ahmet Alacaoglu | 14582 | 空 | 图内无锚点；Bohrium h=14（UBC/594 citations/21 papers）vs exaly 碎片 h=4（6 篇/89 citations），冲突 |
| 19 | Alejandro Borja Block | 14629 | 空 | EPFL PV-Lab/BIPV 确认，无 h；exaly Alejandro L Borja h=19 为微波/RFID/EEG 方向，非本人或合并档 |
| 21 | Alexander Mehdaoui | 14670 | 空 | 可见 h 54/64 属 EPFL Graph Search 页面污染的他人指标，无本人 h |
| 23 | Alexandru Rusu | 14690 | 空 | EPFL/Ionescu 2012 PhD、负电容 FeFET 确认；exaly h=2 为制造/工业方向 Alexandru-Nicolae Rusu，不符 |
| 24 | Ali Gilani | 14705 | 空 | EPFL Nanolab/Ionescu 确认；exaly h=4 为催化化学同名者，不符 |
| 25 | Ali Hormati | 14708 | 空 | EPFL/Vetterli、压缩感知确认，无 h；可见 h 属页面污染他人指标 |
| 26 | Ali Kavis | 14711 | 空 | EPFL 2023 PhD、随机优化/UniXGrad 确认，无 h |
| 27 | Ali Saeidi | 14715 | 空 | EPFL/Ionescu、Xsensio 确认，无 h |
| 28 | Alia Lemkaddem | 14721 | 空 | EPFL LTS5/Thiran、扩散 MRI tractography 确认，无 h |
| 29 | Alicja Barbara Roelofsen | 14725 | 空 | 图内 Martinoli 指导、2020 EPFL PhD 锚点无对应带 h 档案 |
| 30 | Alireza Ghasemi | 14729 | 空 | alphaXiv h=9（247 citations/23 papers）论文列表混入同名工作，疑合并 |
| 31 | Alp Oguz | 14748 | 空 | Dehollain 指导、2013 EPFL PhD 确认，无 h |
| 32 | Alp Yurtsever | 14750 | 空 | EPFL 2019 PhD、Cevher 指导、凸优化确认，无 h；可见 h 属合作者 |
| 33 | Alyssa Morrow | 14765 | 空 | UC Berkeley、Joseph/Yosef 双导师、2021 PhD 确认，无 h |
| 34 | Amanda Stella Markowska Prorok | 14767 | 空 | EPFL/Martinoli、Cambridge 多机器人确认；仅不可靠约 h≈10 估算，无佐证 |
| 35 | Amar Kapic | 14768 | 空 | EPFL/Carrara、2023 PhD、HEP 温湿度监测确认，无 h |
| 36 | Amar S. Chaudhary | 14769 | 空 | UC Berkeley/Rowe、2001 PhD 确认，无 h |
| 37 | Amedeo Roberto Esposito | 14771 | 空 | Bohrium h=8（233 citations/17 papers）vs ResearchGate 41 publications/326 citations，覆盖冲突疑碎片 |
| 38 | Amin Karbasi | 14775 | 空 | EPFL/Urbanke、2012 PhD、Yale ML 确认；ResearchGate 198 publications/4,542 citations 无 h 数值 |
| 39 | Amir Atiya | 14782 | 空 | 数值冲突：ScienceDirect/Scopus h=39（10,178 citations/160 documents，Cairo University）vs exaly h=36（8,758/130） |
| 40 | Amir Farajidana | 14783 | 空 | Caltech、导师 Hassibi、无线网络/Qualcomm-Apple 专利确认，无 h |
| 41 | Amish S. Desai | 14788 | 空 | Caltech MEMS Lab、Yu-Chong Tai、2000 PhD 确认，无 h；同名医学记录不用 |
| 42 | Amr Mohamed Mohsen | 14803 | 空 | exaly 缩写档 A M Mohsen h=8（377 citations/19 publications）含 CCD 论文但无全名/机构锚点，合并存疑 |
| 44 | Amy Pavel | 14808 | 空 | 数值冲突：PaperPulse h=31（3,382 citations/i10=46）vs AD Scientific Index h=33（3,645/i10=50），UC Berkeley EECS/HCI 锚点虽合 |
| 45 | Ana Dimitrijevic | 14813 | 空 | EPFL、导师 Vandergheynst（2005）、图像处理确认，无 h；同名医学作者不用 |
| 46 | Ana Martins | 14814 | 空 | 图内无锚点，常见名多同名（EPFL 光伏、Aveiro 医学等），无法唯一匹配 |
| 47 | Ana Petkovska | 14815 | 空 | EPFL、Paolo Ienne、逻辑综合/SAT 确认，无 h |
| 49 | Anand Bhaskar | 14819 | 空 | UC Berkeley、导师 Yun S. Song（2013）、群体遗传学确认，无 h；同名者不用 |
| 50 | Anand Soman | 14826 | 空 | Caltech、Vaidyanathan、1993 PhD、paraunitary filter banks 确认，无 h |
| 51 | Anastasios Kyrillidis | 14832 | 空 | 图内无锚点；仅弱来源 Rice CS 优化 h=19，无 citations/i10 佐证且可能过时 |
| 52 | Andrada Alexandra Muntean | 14835 | 空 | EPFL AQUA、导师 Charbon（2023）、SPAD/SiPM 确认，无 h |
| 53 | Andre J. Rault | 14837 | 空 | UC Berkeley EECS 1966、导师 Bergen 确认，无 h |
| 54 | Andre Tkacenko | 14838 | 空 | Caltech/JPL、导师 Vaidyanathan、filter banks 确认，无 h |
| 55 | Andrea Ajbl | 14841 | 空 | EPFL Electronics Laboratory、Maher Kayal、Hall sensor 确认，无 h |
| 56 | Andrea Bonetti | 14844 | 空 | EPFL 2019 PhD、导师 Burg、Sony AI 确认，无 h；同名肿瘤学作者不用 |
| 57 | Andrea Cavallini | 14847 | 空 | EPFL LSI、导师 De Micheli/Carrara（2013）、植入式生物传感器确认，无 h |
| 58 | Andrea Costamagna | 14848 | 空 | EPFL/De Micheli 逻辑综合确认，无 h；生物医学同名者干扰 |
| 59 | Andrea De Mari | 14849 | 空 | Caltech 1968 PhD 半导体器件数值解确认，无 h；可见 h=26 为 Andrea de Marcellis，非本人 |
| 60 | Andrea Franco | 14851 | 空 | 图内无锚点；EPFL PV-Lab/Ballif 仅候选，同名众多且无 h，无法确认 |
| 61 | Andrea Ridolfi | 14855 | 空 | Vetterli 共同指导 2005、Bern 信号处理教授确认，无 h |
| 62 | Andrea Tomasi | 14856 | 空 | 图内无锚点；EPFL/CSEM 硅异质结仅候选，exaly Andrea Tomassi h=16 拼写与人物均不同 |
| 63 | Andreas C. Cangellaris | 14858 | 空 | Berkeley 1985 PhD/UIUC 计算电磁学确认；exaly 碎片 h=5（10 篇/51 引）与 h=6（12 文档/79 引），与 alphaXiv 458 篇严重不符，碎片/冲突 |
| 64 | Andreas F. Neyer | 14859 | 空 | Berkeley 1989、导师 Felix F. Wu、电力系统确认，无 h；光学专利同名者身份未证 |
| 65 | Andreas Maggiori | 14862 | 空 | EPFL Urbanke/Svensson 2023、Columbia 博后确认；仅他人页合作者栏旧 h=6 无佐证，过时二手 |
| 66 | Andreas Schmocker | 14863 | 空 | 图内无锚点；EPFL 水凝胶/Odne CEO 仅候选，无 h |
| 67 | Andreas Toftegaard Kristensen | 14865 | 空 | EPFL Burg/TCL 无线通信与感知确认；alphaXiv 18 篇无 h 指标 |
| 68 | Andreas Walther | 14866 | 空 | EPFL Vetterli 2013、声学回波确认；exaly h=40/h=74 均为 Freiburg 化学同名者 |
| 69 | Andrei Faraon | 14868 | 空 | Caltech 纳米光子学确认；数值冲突 exaly h=58（261 篇/17,726 引）vs exaly h=69（329 篇/23,018 引）vs AD h=80（29,760 引/i10=156） |
| 70 | Andrei Giurgiu | 14869 | 空 | EPFL Urbanke 空间耦合信息论确认，无 h |
| 71 | Andrej Janchevski | 14871 | 空 | 图内无锚点；EPFL LIONS 2025 知识图谱 PhD 仅候选，无 h |
| 72 | Andrew Chan | 14874 | 空 | Berkeley Yun S. Song 组、2012 果蝇重组率论文确认，常见名无 h 档 |
| 73 | Andrew James Becker | 14884 | 空 | EPFL Ienne 组 FudgeFactor 确认，无 h |
| 74 | Andrew P. Homyk | 14890 | 空 | Caltech Scherer 组硅量子点/纳米线确认，无 h |
| 75 | André Mercanzini | 14902 | 空 | EPFL Renaud LMIS4、Aleva 深部脑刺激确认，无 h |
| 76 | Angela Colleen Tooker | 14909 | 空 | Caltech Tai/Pine、parylene 神经笼确认，无 h |
| 77 | Angela S.-W. Chuang | 14911 | 空 | Berkeley/Felix F. Wu/1999 电力市场 PhD 确认，无 h |
| 78 | Aniketh Janardhan Reddy | 14914 | 空 | Berkeley/Nilah Ioannidis/2025 基因表达 PhD 确认；alphaXiv 14 papers 无 h |
| 80 | Anima Anandkumar | 14918 | 空 | Caltech Bren Professor 确认；数值冲突 GS 聚合 h=106（78,229 citations/598 papers）vs Research.com h=75 vs exaly 碎片 h=39 vs 旧值 h=80 |
| 81 | Anindo Banerjea | 14920 | 空 | Berkeley/Domenico Ferrari/Tenet 实时网络确认；仅 exaly 碎片提示，无明确 h |
| 83 | Anja Skrivervik | 14925 | 空 | EPFL 微波天线组负责人、200+ 论文确认；检索页混入他人 photonics 指标（页面污染），无干净本人 h |
| 84 | Anna Auria | 14931 | 空 | EPFL/Thiran 2017、diffusion MRI 结构稀疏确认，无 h |
| 85 | Anna Llagostera Casanovas | 14933 | 空 | EPFL/Vandergheynst 2011、盲音视频源分离确认，无 h |
| 86 | Anna Mary Mc Cann | 14934 | 空 | EPFL/Vandergheynst 共导 2023、房颤 ECG 确认，无 h |
| 87 | Ansh Nagda | 14938 | 空 | Berkeley/Prasad Raghavendra 2026、Planted Clique 确认，无 h |
| 88 | Anthony C. S. Readhead | 14939 | 空 | Caltech Robinson Professor Emeritus、射电天文/CMB 确认，无 h |
| 89 | Anthony D. Joseph | 14941 | 空 | Berkeley Chancellor's Professor、Mesos/Tapestry 确认；Top2% Scopus 口径 h=44（19,642 citations/104 papers）vs Research.com 224 publications 覆盖冲突，h 源页未显机构 |
| 90 | Antoine H. El Kareh | 14946 | 空 | Berkeley/Ferrari 1978 印刷电路拓扑设计确认，无 h（余同名他人） |
| 91 | Antoine Jean Bruguier | 14947 | 空 | Caltech/Bossaerts+Quartz、Trader Intuition 确认，无 h |
| 92 | Anton Evgeniev Ivanov | 14948 | 空 | EPFL/Skrivervik 2017、微波腔/铷频标/CERN SRF 确认，无 h（余同名污染） |
| 94 | Anwar Ahmad Quraishi | 14972 | 空 | EPFL/Martinoli 2021、水下多机器人确认，无 h |
| 95 | Anxiao (Andrew) Jiang | 14973 | 空 | Caltech/Bruck 2004、Texas A&M 教授、Rank Modulation 确认，无 h |
| 96 | Ao (Kevin) Tang | 14975 | 空 | Caltech 2006 PhD、Cornell ECE、通信网络控制优化确认，无 h；同名金属所/液流电池者不用 |
| 97 | Aram J. Thomasian | 14977 | 空 | UC Berkeley Statistics/EE 教授、信息论确认，无 h |
| 98 | Arash Pourhabibi Zarandi | 14981 | 空 | EPFL 2021、导师 Falsafi、Cerebros/Optimus Prime 确认，无 h |
| 99 | Aristotelis Asimakopoulos | 15001 | 空 | Caltech EE 2015、John C. Doyle 组确认，无 h |
| 100 | Arkadev Roy | 15006 | 空 | Caltech、导师 Marandi、纳米光子 OPO/频率梳确认；alphaXiv 55 papers 无 h 数值 |
| 102 | Armeen Taeb | 15013 | 空 | Caltech、导师 Chandrasekaran、UW Statistics、潜变量/因果确认；alphaXiv 27 papers 无 h 数值 |
| 103 | Armin Jafari | 15015 | 空 | EPFL POWERlab、导师 Matioli 2021、GaN 功率电子确认；ResearchGate 33 publications/706 citations 无 h |
| 104 | Arnab Biswas | 15016 | 空 | EPFL 2015、导师 Ionescu、Tunnel FET 确认，无 h；同名经济学作者不用 |
| 105 | Arseniy Zaostrovnykh | 15025 | 空 | EPFL 2020、导师 Argyraki、Vigor/形式化验证确认，无 h |
| 106 | Arthur E. Sheiman | 15027 | 空 | 仅 Bridges 组/Intel FPGA 线索，无可核 h |
| 107 | Arthur Elliot Harrison | 15028 | 空 | Caltech 1940 PhD、Klystron Tubes 确认，无 h |
| 108 | Arthur Gill | 15029 | 空 | UC Berkeley 1959 PhD、导师 Thomasian、序贯机/系统理论确认；exaly 仅约 20 篇/194–201 引口径不一，无 h |
| 109 | Arthur R. Bergen | 15032 | 空 | UC Berkeley EECS、电力系统稳定性确认，无 h |
| 110 | Arthur Raymond Brown | 15034 | 空 | Caltech 1981、导师 Middlebrook/Ćuk、开关稳压器确认，无 h；同名 A. R. Brown 不用 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 8 人全部完成二次独立检索复核。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 8 + 留空 102 + 限流 0 = 110，与候选一一对应。
- `data/hindex_expand50.csv` 8 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-01`。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
