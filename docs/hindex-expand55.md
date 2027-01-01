# h-index Expand55（2027-01-02）

基线 HEAD `848d981`。口径全沿用 `docs/hindex-expand54.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批，共 169 次批次检索含填上者二次复核，汇总复查另 10 次检索+2 次档案页打开），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 8 人，留空 102 人，限流未检索 0 人，填充率 8/110=7.3%**。汇总复查 8 人中 6 人再现原值（Eddy Simoen 57、Wolfgang Goes 14、Charly Castes 5、Damien Loterie 20、Dan Jurca 16、Daniel Roggen 42）；Abdulkadir Akin、David Hasler 两人汇总检索片段未浮现 AD 档案数值、打开档案页仅见标题与机构方向锚点、无冲突值，批次两次独立检索均已复现原值，故保留，无剔除。
- 候选构成：19 人有 score（Jakob Michl 15.0、Danghui Wang 14.0、Tianhan Xu 5.6、Tien Dat Ngo 5.0、Ben Kaczer 4.8，Cor Claeys/Dimitri Linten/Dominic Waldhoer/Eddy Simoen/Michael Waltl/Wolfgang Goes 各 4.2，Junna Zheng 3.5、Lei Sun/Yang Chen 各 3.0、Xiangyu Wu 2.5、César Javier Lockhart de la Rosa/Kaustuv Banerjee/Zhecheng Yang 各 1.5、Gaspard Hiblot 0.6，战力排名均在 Top1000 之外，最高 Jakob Michl 第 2,545 名）+ 91 人 score 空（姓名序 Abdulkadir Akin → Davide Zappetti，多为 EPFL/Caltech/UC Berkeley 导师边端点，排名/score 记「—」），无 Top1000 候选。
- 未尝试且无 h 池 2,043 人（有 score 19 人、score 空 2,024 人）；本批后余 1,933 人。
- 基线 graph persons 21,913，图内已有 `h_index` 3,026 人；`data/hindex.csv` 主表 3,025 行（graph 比主表多 1 人，沿 Expand49–54 披露，原因未在本子任务追查）。本批并入后主表应为 3,025+8=3,033 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 451/1000（45.1%），本批无 Top1000 候选，并入后仍 451/1000，距 80% 判据还差 349 人。
- 来源分布（8 条）：exaly 3、alphaXiv 3、AD Scientific Index 2。
- 输出 `data/hindex_expand55.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，8 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 8 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 9 | Eddy Simoen | 57 | exaly | 锚点确认：imec资深研究员（1986年加入）、根特大学1985年博士、缺陷/低频噪声/低温器件物理，与图内2021 TED两篇一致。填h=57：exaly档案原文可见1395篇/17300引文/h=57，第二次、第三次换词检索均复现h=57；已在source_label标注exaly篇数低于简介>1800篇的覆盖 caution。 |
| 11 | Wolfgang Goes | 14 | exaly | 锚点确认：exaly档案标注TU Wien，档案内列出图内2021 TED低温电荷俘获Part I/II两篇及NBTI代表作。填h=14：原文可见82篇/1302引文/h=14，第二次、第三次换词检索均复现h=14。 |
| 20 | Abdulkadir Akin | 19 | AD Scientific Index | 锚点确认：EPFL 2015 博士论文共同导师 Alexandre Schmid/Yusuf Leblebici，方向实时深度图硬件；AD 档案机构 ETH Zurich、主题 FPGA/Video Processing，与 EPFL 往届成员页“2015 PhD, ETHZ”去向一致。第二次独立检索复现 h=19、引用 2,207，无冲突，填入。 |
| 32 | Charly Castes | 5 | alphaXiv | 锚点确认：EPFL DCSL 页确认 2026 年博士、导师 Edouard Bugnion，方向机密计算/虚拟化，alphaXiv 机构 EPFL、代表作 Tyche 一致。第二次独立检索复现 h=5、引用 74，无冲突，填入。 |
| 67 | Damien Loterie | 20 | alphaXiv | 锚点确认：EPFL、导师 Christophe Moser 实验室、体积生物打印/层析体积增材制造代表作与图内一致；alphaXiv 档案原文显示 20 h-index，第二次换词独立检索复现 h=20，无冲突，故填上。 |
| 69 | Dan Jurca | 16 | alphaXiv | 锚点确认：EPFL、导师 Pascal Frossard、多路径自适应媒体流方向及与 Frossard 合著代表作与图内一致；alphaXiv 档案原文显示 16 h-index，第二次换词独立检索复现 h=16，无冲突，故填上。 |
| 81 | Daniel Roggen | 42 | exaly | 锚点确认：EPFL 2005年博士、导师 Dario Floreano，后任 University of Sussex 传感器/可穿戴活动识别方向，代表作 Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition 与档案一致；主检索 exaly 2027-01-01 版显示 h=42，换词复核及 exaly 定向检索再次显示 University of Sussex 档案 h=42，旧版 40 与2019年 CV 的39为过时数值不采用，故填42。 |
| 96 | David Hasler | 14 | AD Scientific Index | 锚点确认：EPFL 官方页列 David Hasler 为 Martin Vetterli 与 Sabine Süsstrunk 2001 年博士生，AD 档案代表作含与二人方向一致的图像匹配/色彩论文且机构为瑞士 CSEM；主检索 h=14，换查询词第二次独立检索仍复现 h=14（总引用 2,638、i10=18），无冲突，填入。 |

## 留空

以下 102 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Jakob Michl | 2545 | 15.0 | 锚点确认：TU Wien Institute for Microelectronics 2019年加入、做低温电荷俘获，与图内2021 TED两篇及2023 TNANO cryo-CMOS一致。无可填h：两次检索仅见机构年报、Comphy/NUSOD论文与博士论文记录，未见任何h-index数值原文。 |
| 2 | Danghui Wang | 2727 | 14.0 | 锚点确认：检索命中图内2021 TED nMOSFET Al2O3/TiN论文（作者Wang/Xu/Simoen/Govoreanu/Claeys/Zhang），另见其在西安石油大学的同题后续与西北工业大学同名STT-MRAM作者，常见名同名风险高。无可填h：未见与该锚点绑定的h-index数值原文。 |
| 3 | Tianhan Xu | 6216 | 5.6 | 锚点确认：检索命中图内2021 TED nMOSFET论文作者列中的Tianhan Xu；同时出现东京大学计算机视觉方向同名者（RealX3D/ECCV），同名存疑。无可填h：未见器件方向本人的h-index数值原文。 |
| 4 | Tien Dat Ngo | 7092 | 5.0 | 锚点确认：SKKU做WSe2 pFET、后在imec（tien.dat.ngo@imec.be）做WSe2栅堆叠，与图内2025 EDL WSe2 pFET一致。无可填h：检索仅见论文与IEDM日程，未见h-index数值原文。 |
| 5 | Ben Kaczer | 7250 | 4.8 | 锚点确认：imec FEOL可靠性Scientific Director、1998年加入imec做高k/铁电与器件退化，与图内低温电荷俘获/cryo-CMOS论文一致。无可填h：数值跨源冲突——2022年CHIP会议简介称Google Scholar h=62（且已过时）、AD Scientific Index称总h=69（引文20603）、exaly称h=59（682篇/15662引文），按口径留空。 |
| 6 | Cor Claeys | 7428 | 4.2 | 锚点确认：KU Leuven教授、1984–2016年在imec，方向器件物理/低频噪声/缺陷工程，与图内2021 TED nMOSFET论文一致。无可填h：两次检索仅见简介与Research.com的D-index=51（非h-index）及exaly共著表未标注数字，未见明确h-index数值原文。 |
| 7 | Dimitri Linten | 7441 | 4.2 | 锚点确认：imec可靠性团队R&D manager、与Kaczer等合作器件可靠性，与图内2021 TED低温电荷俘获论文一致。无可填h：两次检索见Research.com共201篇（2002–2025）与ScienceDirect/Scopus档案，但摘要中未见h-index数值原文。 |
| 8 | Dominic Waldhoer | 7442 | 4.2 | 锚点确认：TU Wien Institute for Microelectronics、导师Tibor Grasser、2024年博士论文做缺陷相关可靠性多尺度建模，与图内2021 TED低温电荷俘获一致。无可填h：检索仅见博士论文与Comphy等论文，未见h-index数值原文。 |
| 10 | Michael Waltl | 7542 | 4.2 | 锚点确认：TU Wien Institute for Microelectronics教授、Christian Doppler单缺陷谱实验室主任、方向电荷俘获/BTI，与图内2021 TED低温电荷俘获一致。无可填h：两次检索见其>130篇论文与教程简介，未见h-index数值原文。 |
| 12 | Junna Zheng | 8212 | 3.5 | 锚点确认：图内锚点为2021 TED温度依赖nMOSFET论文，但检索结果未直接命中Junna Zheng本人记录，仅命中同组另一篇nMOSFET论文与无关Al2O3文献。无可填h：未见本人h-index数值原文，身份锚点亦未独立确认。 |
| 13 | Lei Sun | 9266 | 3.0 | 锚点确认：图内锚点为2022 IEDM双层WSe2 pFET，检索未直接确认该作者身份，仅见华中科技大学WSe2 pFET方向同名Lei Sun（2026 Nature Communications）等记录，常见名同名存疑。无可填h：未见与锚点绑定的h-index数值原文。 |
| 14 | Yang Chen | 9892 | 3.0 | 锚点确认：图内锚点为2022 IEDM WSe2/MoS2 CFET，检索未确认本人；结果中h=52者为香港理工大学Prof. Yang（姓名/机构均不符），另有南京大学等同名Yang Chen，常见名同名存疑。无可填h：无可归于锚点本人的h数值。 |
| 15 | Xiangyu Wu | 10314 | 2.5 | 锚点确认：imec Leuven作者列中与Ngo/Banerjee/Lockhart de la Rosa同做WSe2 pFET栅堆叠，与图内2025 EDL一致；另有钨辐照方向同名者。无可填h：未见imec本人的h-index数值原文。 |
| 16 | César Javier Lockhart de la Rosa | 12952 | 1.5 | 锚点确认：imec Leuven、2D材料/CFET与WSe2 pFET方向，与图内2025 EDL一致。无可填h：检索仅见论文与会议keynote记录，未见h-index数值原文。 |
| 17 | Kaustuv Banerjee | 13295 | 1.5 | 锚点确认：imec Leuven作者列中做WSe2/WS2器件（ORCID见于2025 Nanotechnology论文），与图内2025 EDL一致；须与UCSB的Kaustav Banerjee（拼写不同）区分，检索中其Research.com档案为他人。无可填h：未见imec本人的h-index数值原文。 |
| 18 | Zhecheng Yang | 13938 | 1.5 | 锚点确认：清华大学Zhihua Wang团队论文列中Hong Chen、Zhecheng Yang等2021 IEEE Sensors Journal髋臼假体IMU测量系统，与图内锚点一致。无可填h：未见本人h-index数值原文。 |
| 19 | Gaspard Hiblot | 14571 | 0.6 | 锚点确认：imec Leuven作者、ORCID档案列出图内2023 TNANO cryo-CMOS亚阈值摆幅论文（共32项works）。无可填h：检索未见h-index数值原文。 |
| 21 | Ahmed Bassam Sayed Ayoub Mohamed Ayoub | — | — | 锚点确认：EPFL Graph Search 列其为 Demetri Psaltis 往届博士生，alphaXiv 档案机构 EPFL、方向光学衍射断层/物理信息神经网络，与导师方向一致。无可填 h：两次检索均未在结果原文中出现其本人 h 数值（alphaXiv 摘要只列 45 篇论文与代表作，无 Metrics 行），按口径留空。 |
| 22 | Alexandre Goy | — | — | 锚点确认：EPFL 2013 博士论文《Imaging and microscopy in linear and nonlinear media using digital holography》导师 D. Psaltis，方向全息/光学断层一致。无可填 h：两次检索结果中出现的 h 数值均属他人（Kippenberg h54/64 等 EPFL 页面混排），未见 Goy 本人 h 数值原文，留空。 |
| 23 | Alexandre Schmid | — | — | 锚点确认：EPFL 副教授/高级科学家、Biomedical and Neuromorphic Microelectronic Systems 组负责人，与图内导师身份及学生名单一致。无可填 h：alphaXiv 给 h=29（引用 3,366），但 Exaly 同名同方向档案（160 篇、引用 1,749、含其代表作 Dynamic Probabilistic Pruning）给 h=20，跨源数值冲突；AD 档案未显示数值。按严格口径留空。 |
| 24 | Amirhossein Saba | — | — | 锚点确认：EPFL 列为 Psaltis 往届博士生，alphaXiv 档案机构 EPFL、方向计算成像/光学衍射断层/物理信息神经网络，代表作与 Psaltis 合作一致。无可填 h：两次检索 alphaXiv 摘要均未出现 Metrics/h 数值行（仅 18 篇论文列表），无数值原文可见，留空。 |
| 25 | Amirkeivan Mohtashami | — | — | 锚点确认：EPFL 博士论文导师 Martin Jaggi，代表作 Landmark Attention/QuaRot 与 Jaggi 合作，方向高效语言模型一致。无可填 h：两次检索未见其本人 h 数值原文（结果中 h=39 为导师 Jaggi、h=12 为合作者 Pagliardini），留空。 |
| 26 | Anas Mouti | — | — | 锚点确认：EPFL 2011 博士论文导师 Pierre Stadelmann 与 Nicolas Grandjean，方向 III 族氮化物/蓝光二极管材料，与 Grandjean 合作论文一致。无可填 h：检索结果未见其本人 h 数值（页面混排的 h54/64 属 Kippenberg），留空。 |
| 27 | Anastasiia Koloskova | — | — | 锚点确认：EPFL 博士师从 Martin Jaggi，现苏黎世大学助理教授，方向去中心化/分布式优化与隐私学习，代表作 A Unified Theory of Decentralized SGD 一致。无可填 h：两次检索均未出现其本人 h 数值原文，留空。 |
| 28 | Antoine Maxime Delgoffe | — | — | 锚点部分不一致：图内记导师 Nicolas Grandjean，但检索显示 EPFL 2020 博士、Eli Kapon 页面列其为往届博士生，方向量子点集成量子光子学；导师锚点存疑。无可填 h：检索未见其本人 h 数值原文，且导师锚点冲突，留空。 |
| 29 | Atli Kosson | — | — | 锚点确认：EPFL 博士师从 Martin Jaggi，alphaXiv 档案明示 EPFL PhD with Jaggi、代表作 Rotational Equilibrium，方向优化/训练动力学一致。无可填 h：两次检索 alphaXiv 摘要未出现 Metrics/h 数值行（仅 15 篇论文），定向检索只返回同名近似他人，留空。 |
| 30 | Baris Can Cengiz Kasikci | — | — | 锚点确认：EPFL 2015 博士师从 George Candea（Dependable Systems Lab），现华盛顿大学教授，方向可信/高效计算机系统，代表作 Failure Sketching/Foreshadow 一致。无可填 h：跨源冲突——AD Scientific Index（机构仍记 Michigan，过时）h=36/引用 7,685，PaperPulse h=35/引用 6,848，另一站点 h=22 明显过时；数值不一致，按严格口径留空。 |
| 31 | Camille Haller | — | — | 锚点确认：EPFL 与 Nicolas Grandjean 合作 InGaN/GaN LED 缺陷与可靠性研究，机构与方向一致。无可填 h：检索结果未见其本人 h 数值原文，留空。 |
| 33 | Chun Tung Cheung | — | — | 锚点确认：Caltech 2003 博士、与 David B. Rutledge 合作 grid amplifier，方向毫米波功率放大一致。无可填 h：检索未见其本人 h 数值；同名者为芝加哥大学量子传感方向 Chun Tung Cheung（arXiv 仅 2 条碎片记录），同名/碎片风险，留空。 |
| 34 | Chun-Lin Liu | — | — | 锚点确认：Caltech 2018 博士师从 P. P. Vaidyanathan，现台湾大学副教授，方向稀疏阵列信号处理，代表作 Super Nested Arrays 一致，ORCID 记录 34 项作品。无可填 h：两次检索未见其本人 h 数值原文，同名结果多为土木/神经外科等他人，留空。 |
| 35 | Chung C. Lin | — | — | 锚点确认：UC Berkeley EECS 1985 博士论文导师 Kenneth K. Mei，方向时域电磁散射数值建模一致。无可填 h：检索未见其本人 h 数值原文，其余结果为同名/近名他人（医学、海洋等），留空。 |
| 36 | Chung-Lih Hsieh | — | — | 锚点确认：UC Berkeley EECS 1972 博士论文导师 Michael A. Lieberman，方向等离子体，后在 General Atomics 做 tokamak 研究一致。无可填 h：检索未见其本人 h 数值原文，留空。 |
| 37 | Chung-en Zah | — | — | 锚点确认：Caltech 1986 博士，CHIC 学术谱系列于 David Rutledge 名下、去向 Corning，方向光电子/VCSEL 一致。无可填 h：检索未见其本人 h 数值原文，留空。 |
| 38 | Ciprian Seiculescu | — | — | 锚点确认：EPFL 2012 博士师从 Giovanni De Micheli，论文与代表作 SunFloor 3D 均为 NoC 设计方法，方向一致。无可填 h：检索未见其本人 h 数值原文，留空。 |
| 39 | Clad P. Christensen, Jr. | — | — | 锚点确认：Berkeley EECS 1973 博士论文 Dynamics of Saturable Infrared Absorbers，导师 Steven E. Schwarz，与图内一致。检索结果中无本人 h 数值可见（出现的 h 均为 Claus/Clayton Christensen 等他人），故留空。 |
| 40 | Clara-Fausta Moldovan | — | — | 锚点确认：EPFL Ionescu 指导博士名单含 Clara-Fausta Moldovan (2016)，且与 Ionescu 合著 graphene RF NEMS、VO2 开关等，与图内一致。检索结果无 h 数值可见，故留空。 |
| 41 | Clarence Rollins Gates | — | — | 锚点确认：CaltechTHESIS Pickering 导师名单含 Gates 1951 博士论文 Probability Distributions of the Zeros of Random Noise，与图内一致。检索结果无本人 h 数值可见，故留空。 |
| 42 | Clarissa Convertino | — | — | 锚点确认：EPFL Ionescu 指导名单含 Clarissa Convertino (2020)，论文方向 III-V MOSFET/Tunnel-FET，与图内一致。检索结果无 h 数值可见（仅导师 Ionescu 的 D-index），故留空。 |
| 43 | Claudia Clopath | — | — | 锚点确认：EPFL 博士导师 Wulfram Gerstner、2009 论文，现 Imperial College London 计算神经科学教授，与图内一致。三次检索（主检索+Imperial/alphaXiv+Research.com D-Index）均未在结果原文显示本人 h 数值（Research.com 档案存在但片段无数值），故留空。 |
| 44 | Claudio Favi | — | — | 锚点确认：EPFL Charbon 指导名单含 Claudio Favi (2011)，SPAD 方向与图内一致。主检索无 h；定向检索 exaly 显示 h=29/163 篇，但为 Parma 大学生态设计方向的同名他人（Design for Disassembly 等），与 SPAD 锚点不符，同名不可填，故留空。 |
| 45 | Claudio Lottaz | — | — | 锚点确认：EPFL Faltings 指导名单含 Claudio Lottaz (2000)，后转生物信息学（Regensburg），与图内一致。exaly 片段 h=9（同页另示文档口径 11）、仅 10 篇同行评议/1612 引用，明显少于其已知发表记录且版本为 2025-02-01，属碎片/过时记录，故留空。 |
| 46 | Claudio Mattiussi | — | — | 锚点确认：EPFL 与 Floreano 合著进化机器人/模拟遗传编码，2005 EPFL 博士论文，与图内一致。检索结果无 h 数值可见，故留空。 |
| 47 | Claudio Weidmann | — | — | 锚点确认：EPFL Vetterli 指导名单含 Claudio Weidmann (2000)，代表作 Rate Distortion Behavior of Sparse Sources 与导师合著。数值跨源冲突：exaly h=7/13 篇/134 引用，alphaXiv h=13/59 篇/541 引用且论文列表含疑似合并的无关条目；碎片与合并档案并存，冲突即留空。 |
| 48 | Clement Joseph Savant | — | — | 锚点部分确认：检索见 Clement Joseph Savant 在 North American Aviation 的早期电子计算机论文，但未见 Pickering/Caltech 1953 的直接确认。检索结果无本人 h 数值可见，故留空。 |
| 49 | Clément Christian Javerzac | — | — | 锚点确认：EPFL Kippenberg 指导名单含 Clément Christian Javerzac (2019)，量子光学方向，与图内一致。检索结果中 h 数值仅为导师 Kippenberg 本人，无本人 h 可见，故留空。 |
| 50 | Clément Vignac | — | — | 锚点确认：EPFL LTS4、与 Frossard 合著 DiGress/MiDi 等图扩散模型，与图内一致。三次检索均无本人 h 数值在结果原文可见（alphaXiv 仅论文页、无作者指标片段），故留空。 |
| 51 | Clémentine Léa Aguet | — | — | 锚点确认：EPFL 2023 论文 Data-driven approaches for non-invasive cuffless blood pressure monitoring，与图内年份一致。检索结果无 h 数值可见，故留空。 |
| 52 | Clémentine Sophie Sarah Lipp | — | — | 锚点确认：EPFL 与 Renaud/Bertsch 合著微流控黏附检测（2023），与图内一致。检索结果无 h 数值可见，故留空。 |
| 53 | Colin J. Parris | — | — | 锚点确认：Berkeley EECS 1994 博士论文，导师 Domenico Ferrari，后 GE Digital CTO，与图内一致。检索结果无 h 数值可见，故留空。 |
| 54 | Conner Kiley Ballew | — | — | 锚点确认：Caltech 与 Faraon 合著光子拓扑优化（ACS Photonics 2023），与图内一致。检索结果无 h 数值可见，故留空。 |
| 55 | Costin Anghel | — | — | 锚点确认：EPFL Ionescu 指导名单含 Costin Anghel (2004)，后 ISEP 教授、TFET 方向，与图内一致。唯一可见数值 CAS 2016 特邀报告人简介称 Hirsch index=22、约70篇，属 2016 年过时数值；后续定向检索无现行数值复现，故留空。 |
| 56 | Craig McClain Cheetham | — | — | 锚点确认：Caltech 1977 博士论文 Perception of Pitch in Pulse Wave Forms，致谢 Pierce 与 Martel，与图内一致。检索结果无本人 h 数值可见，故留空。 |
| 57 | Cristian Zamfir | — | — | 锚点确认：EPFL 博士 2008–2013、导师 George Candea、Execution Synthesis，后 Cyberhaven 联合创始人，与图内一致。三次检索均无本人 h 数值在结果原文可见，故留空。 |
| 58 | Cristiano Niclass | — | — | 锚点确认：检索见 EPFL 与导师 Edoardo Charbon 合著的 SPAD/单光子成像论文（如 128×128 single-photon imager），与图内 EPFL/Charbon 一致；但两次检索均无本人 h-index 数值可见，alphaXiv 定向检索只返回近名他人档案，故留空。 |
| 59 | Cristina Boero | — | — | 锚点确认：EPFL LSI 博士生、De Micheli 组、Carrara 指导，电化学生物传感器方向与图内双导师一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索无本人档案，故留空。 |
| 60 | Cynthia Evors Daniell | — | — | 锚点未确认：以 Caltech/Rodney Goodman 为锚点检索，未出现本人论文、学位或作者档案记录，结果均为无关页面；无任何可核 h-index 数值，故留空。 |
| 61 | Cyril Measson | — | — | 锚点确认：EPFL 与 Urbanke 合著稀疏图码/area theorem 等论文，与图内导师一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索只返回近名他人，故留空。 |
| 62 | Cyrill Baumann | — | — | 锚点确认：EPFL DISAL、Martinoli 2024 年博士生、多机器人系统方向与图内一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索无本人作者档案，故留空。 |
| 63 | Cédric Jean Paul Florens | — | — | 锚点确认：Caltech 电气工程博士生、与 McEliece 合作 ad hoc/传感网络，与图内导师一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索无本人档案，故留空。 |
| 64 | Cédric Robert Anen | — | — | 锚点确认：Caltech 2007 年博士论文、导师 Steve Quartz、神经经济学方向与图内一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索无本人档案，故留空。 |
| 65 | Dai Lu | — | — | 锚点确认：Caltech 2004 年博士论文致谢导师 David Rutledge，RF/微波与室内信道方向一致；检索中同名 Dai Lu 多为医学等无关领域作者，无本人 h-index 数值可见，同名风险高，故留空。 |
| 66 | Dalia Salem Hassan Fahmy El Badawy | — | — | 锚点确认：EPFL 博士生、与 Vetterli/Dokmanić 合著声学 DoA 等信号处理论文，与图内导师一致；两次检索均无本人 h-index 数值可见，alphaXiv 结果仅为引用其 AudioPaLM 工作的他人论文，无本人档案数值，故留空。 |
| 68 | Damon Stuart Russell | — | — | 锚点确认：Caltech 射电天文仪器、Weinreb 组背景、低温探针台与 LNA 论文与图内导师一致；检索无本人 h-index 数值可见，故留空。 |
| 70 | Dan Raphaeli | — | — | 锚点确认：后续 Tel Aviv University 电气工程、非相干编码调制等通信论文，Caltech 学位背景与图内 McEliece/Posner 一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索无本人档案，故留空。 |
| 71 | Dan W. Tsang | — | — | 锚点确认：UC Berkeley EECS 1979 年博士论文、导师 Steven E. Schwarz、Schottky 势垒高频整流方向与图内一致；检索中带 h 数值者均为同名 Daniel C. W. Tsang（港科大环境工程，h 约 152–167 且跨源冲突），与本人无关，故留空。 |
| 72 | Dane Sterling Corneil | — | — | 锚点确认：EPFL 与 Gerstner 合著 eligibility traces、model-based deep RL 等论文，与图内导师一致，alphaXiv 档案亦列该代表作（26 篇）；但三次检索片段均未显示本人 h-index 数值（仅论文/引用片段），按数值须在检索结果原文可见的口径留空。 |
| 73 | Danelys Rodríguez Avila | — | — | 锚点未确认：以 EPFL/Anja Skrivervik 为锚点检索，未出现本人论文、学位或作者档案记录，结果为无关页面；无任何可核 h-index 数值，故留空。 |
| 74 | Danica Porobic | — | — | 锚点确认：EPFL 2016 年博士、导师 Anastasia Ailamaki、非均匀硬件事务处理/OLTP 方向与图内一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索无本人档案，故留空。 |
| 75 | Danica Stefanovic | — | — | 锚点确认：与 Maher Kayal 合著 Structured Analog CMOS Design，EPFL 背景与图内导师一致；两次检索均无本人 h-index 数值可见，alphaXiv 定向检索只返回无关档案，故留空。 |
| 76 | Daniel G. Dow | — | — | 锚点确认：1958–1961 年 Caltech 电气工程助理教授、后至 Varian/University of Washington，与图内指导 Caltech 学生年代一致；检索无本人 h-index 数值可见，结果中数值均为无关排名/他人，故留空。 |
| 77 | Daniel Grogg | — | — | 锚点确认：EPFL NANOLAB、导师 Mihai Adrian Ionescu、2010年博士及 MEM 谐振器论文均与图内一致；检索结果未出现该人的 h-index 数值，只有论文与校友记录，故留空。 |
| 78 | Daniel Lupei | — | — | 锚点确认：EPFL、导师 Christoph Koch、2017年博士及 DBToaster/增量视图维护论文一致；检索结果无 h-index 数值可见，故留空。 |
| 79 | Daniel Marbach | — | — | 锚点确认：EPFL 2009年博士、导师 Dario Floreano、基因调控网络逆向工程论文一致；检索结果只有发表列表，无 h-index 数值可见，故留空。 |
| 80 | Daniel P.-W. Siu | — | — | 锚点确认：UC Berkeley EECS 1978年博士、导师 T. Kenneth Gustafson、论文 Surface Plasmon Effects in Metal-Barrier-Metal Structures 一致；检索结果无 h-index 数值，故留空。 |
| 82 | Danilo Jimenez Rezende | — | — | 锚点确认：EPFL 2013年博士、导师 Wulfram Gerstner、计算神经科学及后来的 DeepMind 生成模型工作一致；两次检索均无 h-index 数值可见，Research.com 摘要混入高能物理主题且未显示数值，alphaXiv 仅显示106篇论文，故留空。 |
| 83 | Danxuan Chen | — | — | 锚点确认：EPFL LASPE、导师 Nicolas Grandjean、GaN/MoS2 量子阱论文一致；检索结果无该人的 h-index 数值，出现的 h 数值属于导师档案，故留空。 |
| 84 | Dario Floreano | — | — | 锚点确认：EPFL 智能系统实验室主任、机器人与AI方向一致；仅 AD Scientific Index 在他人页面摘要中显示 H-index: 100，但该页抓取于278天前且属过时数值，换词复核与 exaly 定向检索均未独立复现当前数值，故按过时/未复核留空。 |
| 85 | Darya Kaviani | — | — | 锚点确认：UC Berkeley、导师 Raluca Ada Popa、应用密码学与系统安全及 Flock/Myco 论文一致；检索结果无 h-index 数值可见，故留空。 |
| 86 | Datong Chen | — | — | 锚点确认：EPFL 2003年博士、导师 Jean-Philippe Thiran、文本识别/信号处理论文一致；检索结果无 h-index 数值可见，且姓名常见、无可核对的完整作者档案，故留空。 |
| 87 | David A. Van Valen | — | — | 锚点确认：Caltech 生物与生物工程、计算生物学/单细胞深度学习及 DeepCell 方向一致；两次检索均无 h-index 数值可见，故留空。 |
| 88 | David Boyden Rutledge | — | — | 锚点确认：UC Berkeley 1980年博士、导师 Kenneth K. Mei 与 Steven E. Schwarz、亚毫米集成电路天线论文及后任 Caltech 教授一致；两次检索均无其 h-index 数值，出现的数值属于他人，故留空。 |
| 89 | David Bruns-Smith | — | — | 锚点确认：UC Berkeley 2024年博士、导师含 Jacob Steinhardt、因果机器学习与宏观经济方向一致；检索结果无 h-index 数值可见，故留空。 |
| 90 | David Buhl | — | — | 锚点确认：UC Berkeley EECS 1967年博士、导师 William J. Welch、论文 Radiation Anomalies on the Lunar Surface 一致；检索结果无 h-index 数值，且其余命中多为同名或无关记录，故留空。 |
| 91 | David Christopher Hall | — | — | 锚点确认：Caltech、导师 Pietro Perona、计算机视觉论文一致；检索结果无该人的 h-index 数值，出现的56/91等数值属于导师 Perona，且 David Hall 为常见名，故留空。 |
| 92 | David Forchelet | — | — | 锚点确认：EPFL LMIS4、导师 Philippe Renaud、微系统/血液微样本分离论文一致；检索结果无 h-index 数值可见，故留空。 |
| 93 | David Glenn Mehuys | — | — | 锚点确认：Caltech 1990年博士、导师 Amnon Yariv、(GaAl)As 半导体激光器论文一致；检索结果无该人的 h-index 数值，出现的数值均属于导师 Yariv 的多个档案，故留空。 |
| 94 | David H. Copp | — | — | 锚点确认：UC Berkeley EECS 1972年博士、导师 Domenico Ferrari、计算机性能分析论文一致；检索中 h=30 的 David Copp 为 UC Davis 哲学方向同名者，锚点不符，本人无数值可见，故留空。 |
| 95 | David Hagelbarger | — | — | 锚点确认：Caltech 电气工程、1947年博士论文及 Howard Baller 1946年论文致谢中出现，年代与机构锚点一致；检索结果无 h-index 数值可见，故留空。 |
| 97 | David J. Braverman | — | — | 锚点部分确认：检索见 D. Braverman 在 Caltech 的 1962 年 IEEE Trans. Information Theory 论文《Learning Filters for Optimum Pattern Recognition》，与图内 Caltech、指导 Robert Francis Pawula（1965）的年代相符；但无任何作者档案给出其 h 数值，其余命中为 John/Mark/Vladimir Braverman 等同姓他人，故无可填 h，留空。 |
| 98 | David Jordan Blakemore | — | — | 锚点未获检索确认：以全名+Caltech+导师 Hardy Cross Martel 检索无本人任何命中，结果均为无关页面（Caltech 目录、他人 h 榜单等）；无 h 数值可见，留空。 |
| 99 | David Nicholas Barsic | — | — | 锚点确认：Bohrium 档案列 David N. Barsic 与 Axel Scherer（Caltech）合著 2003 年论文，方向/导师吻合；但该档案自相矛盾——显示 h-index 5 却只有 Papers 4（h 不可能大于论文数），且总引用 390 与所列单篇引用量级不一致，属碎片/错误合并记录，按口径留空。 |
| 100 | David Philipp Taylor | — | — | 锚点部分确认：EPFL Graph Search 有其人物页（已离 EPFL，相关出版物 4 篇），代表作 2020 年可重构微流控论文与 Philippe Renaud 组方向相符；但检索结果无任何 h 数值可见，留空。 |
| 101 | David R. Haas | — | — | 锚点确认：UC Berkeley EECS 官方页列其 1985 年博士论文《Infra-red Detection and Mixing in Metal-Barrier-Metal Tunnel Junctions》，导师 T. Kenneth Gustafson，与图内完全一致；但无作者档案给出 h 数值，留空。 |
| 102 | David Romascano | — | — | 锚点确认：EPFL 官方页列 David Romascano 为 Jean-Philippe Thiran 2019 年博士生，扩散 MRI/轴突直径方向多篇论文吻合；但 alphaXiv 档案（69 篇）检索片段未显示 h 数值，ResearchGate 旧计数（55 篇/669 引用，2017 年上传）亦无 h 且过时，两次检索均无可填数值，留空。 |
| 103 | David S. Babcock | — | — | 锚点未获检索确认：以姓名+Caltech+导师 Rodney Goodman 检索无本人命中，结果全为 h-index 方法学论文等无关页面；无 h 数值可见，留空。 |
| 104 | David S. Lindsay | — | — | 锚点确认：UC Berkeley EECS 官方页列其 1975 年博士论文《A Study in Operating System Performance Measurement and Modeling》，导师 Domenico Ferrari，一致；但检索到的同名档案为寄生虫学 David S. Lindsay（Research.com 显示 496 篇、1950–2024，明显跨人合并），与操作系统方向本人无关，无可信 h，留空。 |
| 105 | David T. Tuma | — | — | 锚点确认：UC Berkeley EECS 官方页列其 1966 年博士论文《Emission and Absorption of Radiation by a Hot Plasma in a Magnetic Field》，导师 Allan J. Lichtenberg，且有与导师合著的等离子体论文；但无作者档案给出 h 数值，留空。 |
| 106 | David Teksen Aksun | — | — | 锚点确认：EPFL Systems 页列其为 2021 年博士校友，PIRL 2020 简介明示师从 James Larus、做持久内存，与图内一致；两次检索均无 h 数值可见，留空。 |
| 107 | David Vincent Bonzon | — | — | 锚点确认：EPFL 专利与论文（阻抗式单细胞移液等）显示其与 Philippe Renaud 合著、EPFL 为权利方，方向吻合；但检索结果无任何 h 数值可见，留空。 |
| 108 | Davide Cutaia | — | — | 锚点确认：EPFL 官方页列 Davide Cutaia 为 Mihai Adrian Ionescu 2016 年博士生，III-V 纳米线隧道 FET 方向与 IBM Zurich 记录吻合；exaly 显示 h=5，但仅收 8 篇，而 IBM Research 官方出版物页列 D. Cutaia 共 15 条，exaly 明显为碎片记录（缺会议论文可能改变 h），按口径留空。 |
| 109 | Davide Sacchetto | — | — | 锚点确认：EPFL 页列 Davide Sacchetto 2013 年博士（Giovanni De Micheli 共同指导）、后任 CSEM，忆阻器件/ReRAM 方向多篇论文吻合；检索片段中出现的 h-Index 54/64 为同页 Tobias Kippenberg 的数值、非本人，本人无 h 数值可见，留空。 |
| 110 | Davide Zappetti | — | — | 锚点确认：EPFL 页列 Davide Zappetti 为 Dario Floreano 博士生，张拉整体软体机器人方向多篇论文吻合；但 ORCID 仅登记 2 篇作品属碎片记录，两次检索均无 h 数值可见，留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 8 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 8 + 留空 102 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand55.csv` 8 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
