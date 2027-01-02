# h-index Expand67（2027-01-02）

基线 HEAD `36bc33a`（Expand66 已并入）。口径沿用 `docs/hindex-expand66.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand66 并入后 persons 24,072、图内已有 `h_index` 3,122 人；按同一排除口径复算未尝试且无 h 池 2,954 人（有 score 60 人、score 空 2,894 人；历批留空已尝试名 17,888 个）。Expand66 论文/师承入图新增学者，故有 score 池再现 60 人，本轮候选 110 人 = 有 score 60 人（按 `weighted.score` 降序、同分姓名升序，最高 Francesco Fioranelli 12.2、战力第 3,289 名，含 Top1000 共 0 人）+ score 空 50 人（图内无论文的师承端点，按论文数降序、同数姓名升序，锚点为导师/学生关系与 bio 学位信息）。本批后余池 2,844 人（有 score 0 人、score 空 2,844 人）；下一轮候选将全部来自 score 空层（除非新论文入图再现有 score 者）。

## 结果总览

- 候选 110 人全部主检索完成（四子批检索合计 171 次；`browser.open` 打开核对 16 次；汇总复查检索 9 次），限流未检索 0 人，全程未遇 429。
- **最终填上 10 人，留空 100 人，填充率 10/110=9.1%**（上轮 5/110=4.5%）。汇总复查 10 人全部再现原值、无剔除。
- 基线 graph persons 24,072，图内已有 `h_index` 3,122 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand67.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 453/1000（45.3%）；本批 Top1000 候选 0 人（未尝试且无 h 池中已无 Top1000 学者，最高战力第 3,289 名），并入后仍 453/1000，Top1000 增量 0，距 80% 判据还差 347 人。
- 来源分布（10 条）：exaly 6、alphaxiv 2、topitalianscientists 1、bohrium 1。
- 输出 `data/hindex_expand67.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，10 行）。

## 填上 10 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 4 | Simon P. Hehenberger | 6 | exaly | caution: exaly 档案 24 篇/106 引用/h-index 6；档案内含图内锚点 Dielectric Rod Antenna With Third-Harmonic Suppression 与 Broadband Effective Permittivity Simulation and Measurement Techniques for 3-D-Printed Dielectric Crystals，方向为 DLR/TU Delft 介质天线与 GNSS 天线，与图内锚点一致；独立换词复核检索再次出现 24/106/h6 同值。汇总复查再现h=6。 |
| 13 | Stefano Caizzone | 16 | exaly | caution: exaly 档案 112 篇/1,133 引用/h-index 16（打开页表头 CITATIONS/ARTICLES 压扁排版，按最高引 168 判断 112 为篇数、1,133 为引用）；档案内含图内锚点 Dielectric Rod Antenna With Third-Harmonic Suppression 与 Broadband Effective Permittivity…Dielectric Crystals，其余以 DLR GNSS 天线为主，与图内锚点一致；独立换词复核检索再次出现 112/1,133/h16 同值。汇总复查再现h=16。 |
| 34 | Nehir Berk Onat | 3 | exaly | caution: exaly档案11篇/27引用/h=3（文档版2026-12-30，快照2026-12-18）；档案内含锚点论文《Constrained Infinitesimal Dipole Modeling-Assisted Ensemble Prediction of Embedded Element Patterns via Machine Learning》（2024 TAP），TU Delft相控阵方向一致；独立换词检索同值h=3再现。汇总复查再现h=3。 |
| 44 | Nicolas C. Kruse | 6 | exaly | caution: exaly档案10篇/187引用/h=6（快照2026-12-18）；档案内含锚点论文《Multipath Exploitation for Human Activity Recognition Using a Radar Network》（2024 TGRS），TU Delft雷达人体活动识别方向一致；独立换词检索同值h=6再现。汇总复查再现h=6。 |
| 46 | Vincenzo Carotenuto | 28 | alphaxiv | caution: alphaXiv档案107篇/引用2,451（打开页2,481）/h=28/i10=42；档案载明那不勒斯Federico II大学博士、雷达波形设计与检测方向，与锚点2024年TAES的PARSAX频谱共存论文（与Aubry、De Maio合作）机构方向一致，打开页未直接列出锚点题名；独立换词检索同值h=28再现。汇总复查再现h=28。 |
| 49 | Nicolas Christian Kruse | 6 | exaly | caution: 与idx44为同一人（TU Delft研究门户N.C. Kruse条目含本条目锚点论文，作者署名Christian Kruse, N.）；同一exaly档案10篇/187引用/h=6，档案内含锚点论文《Classification Strategies for Radar-Based Continuous Human Activity Recognition With Multiple Inputs and Multilabel Output》（2024 IEEE Sensors Journal）；换词检索确认同一人身份且档案h=6再现。汇总复查再现h=6。 |
| 53 | Anthony F. Martone | 22 | exaly | caution: exaly档案155篇/2,250引用/h=22；档案内第87条为锚点论文《A Bayesian Network for the Classification of Human Motion as Observed by Distributed Radar》（2022 TAES），其余以认知雷达/谐波雷达/频谱共享为主，与美国陆军研究实验室身份一致；独立换词检索同值h=22再现。汇总复查再现h=22。 |
| 55 | Antonio De Maio | 78 | topitalianscientists | caution: Top Italian Scientists工程榜第57名，篇数未载/18,872引用/h=78，机构为那不勒斯Federico II大学、领域信号处理，与锚点2024年TAES的PARSAX频谱共存论文作者身份一致（榜单页本身未列锚点题名）；独立换词检索同值h=78再现。汇总复查再现h=78。 |
| 86 | Christos Dimitrakakis | 29 | bohrium | caution: Bohrium 档案 86 篇/引用 3256/h=29，现职 University of Neuchatel，教育栏载 EPFL 机器学习博士 2001.10-2006.08，与图内师从 Hervé Bourlard（EPFL，2006）锚点一致；打开来源页核对同值，二次换词检索再现 h=29/86篇/3256引用。汇总复查再现h=29。 |
| 103 | Damian Vizár | 17 | alphaxiv | caution: alphaXiv 档案打开页 43 篇/引用 855/h=17（摘要 42篇/849引用，h 同值），CSEM Switzerland 数据安全科学家、认证加密方向，含与导师 Serge Vaudenay 合著的同态加密密码分析，与图内师从 Vaudenay（EPFL，2018）锚点一致；二次换词检索再现 h=17。汇总复查再现h=17。 |

## 留空

以下 100 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。score 空者战力排名/score 记「—」。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Francesco Fioranelli | 3289 | 12.2 | 锚点为 TU Delft MS3 汽车雷达与雷达人体活动识别，公开档案摘要未给出可核对的 h 数值（仅篇数/引用或口径不清的数字），故留空。 |
| 2 | Ruoman Yang | 3793 | 10.5 | 锚点为 UC San Diego 单光子到达时间/TDC 方向，未检索到带 h 数值的作者档案，故留空。 |
| 3 | Arash Ardakani | 3912 | 10.0 | 锚点为 UC Berkeley DEMOTIC/CircuitSAT 方向，本人无带 h 数值的档案，检索到的 Scopus h39 属伊斯坦布尔同名他人，故留空。 |
| 5 | Tolen Nelson | 5738 | 7.0 | 锚点为垂直 GaN 器件（Hybrid Edge Termination in Vertical GaN），检索到的部门表数字列义不清、无可认定为 h 的数值，故留空。 |
| 6 | Ronny Gerhard Guendel | 6309 | 6.0 | 锚点为 TU Delft 分布式雷达人体活动识别，未检索到带 h 数值的档案，且不与图内另一条目 Ronny G. Guendel 混填，故留空。 |
| 7 | Sen Yuan | 6316 | 6.0 | 锚点为 TU Delft 前视 MIMO/汽车雷达 DOA，姓名常见且无锚定到该方向的 h 档案，故留空。 |
| 8 | Tworit Dash | 6349 | 6.0 | 锚点为 TU Delft 天气雷达 Doppler 矩估计，未检索到带 h 数值的作者档案，故留空。 |
| 9 | Duy T. Nguyen | 7158 | 5.0 | 锚点为 UT Austin 同步开关主动 EMI 滤波器，本人无带 h 数值的档案，检索到的 Scopus h6 属武汉同名他人，故留空。 |
| 10 | Michael Solomentsev | 7349 | 5.0 | 锚点为 UT Austin 高频空芯磁性元件，未检索到带 h 数值的作者档案，故留空。 |
| 11 | Minwoo Kang | 7358 | 5.0 | 锚点为 UC Berkeley DEMOTIC/SAT sampling，作者页疑似混入同名记录且无 h 数值，故留空。 |
| 12 | Min Ding | 7757 | 4.5 | 锚点为 TU Delft FMCW 雷达干扰抑制，姓名常见且存在 Ming Ding 变体写法存疑，无锚定 h 档案，故留空。 |
| 14 | Ignacio Roldan | 8135 | 4.0 | 锚点为 TU Delft 汽车 MIMO 雷达角分辨率学习，未检索到带 h 数值的作者档案，故留空。 |
| 15 | Prakash Pandey | 8799 | 3.5 | 锚点为垂直 GaN 器件，检索到的 h20/h3/h51 等数值均属其他同名 Pandey，本人无锚定 h 档案，故留空。 |
| 16 | Ingrid Ullmann | 9565 | 3.0 | 锚点为雷达连续人体活动识别分类策略，exaly 档案虽含锚点论文且显示 h14，但混入超声磁性纳米粒子等异质主题簇，合并档案嫌疑无法排除，故留空。 |
| 17 | Mujtaba Hassan | 9978 | 3.0 | 锚点为 TU Delft/NXP 汽车雷达目标速度估计，未检索到带 h 数值的作者档案，故留空。 |
| 18 | Yubin Zhao | 10596 | 3.0 | 锚点为 TU Delft 4D 成像雷达人体动作识别，另有 Beihang 同名记录，无锚定到该方向的 h 档案，故留空。 |
| 19 | Elijah Maximus Macias | 10752 | 2.5 | 锚点为 UT Austin 同步开关主动 EMI 滤波器，未检索到本人带 h 数值的档案（Scopus h6 为他人），故留空。 |
| 20 | Hyunwoo Park | 10792 | 2.5 | 锚点为 Inha University StreamNTT 加速器，作者页混入其他主题且无 h 数值，故留空。 |
| 21 | Shaokang Luan | 10907 | 2.5 | 锚点为 Aalborg University 电感寄生电容建模，未检索到带 h 数值的作者档案，故留空。 |
| 22 | Andrew D. Koehler | 11163 | 2.1 | 锚点为美国海军研究实验室 GaN 器件，仅有期刊/合作者碎片表，无个人 h 数值，故留空。 |
| 23 | Daniel G. Georgiev | 11415 | 2.1 | 锚点为 University of Toledo 宽禁带半导体，仅找到 2014 年 3 月的 h18 过时快照，属过时数值不予采用，故留空。 |
| 24 | Karl D. Hobart | 12047 | 2.1 | 锚点为美国海军研究实验室 GaN 器件，档案摘要无 h 数值且另有 K D Hobart 碎片档案，不能拼填，故留空。 |
| 25 | Michael R. Hontz | 12289 | 2.1 | 锚点为 University of Toledo/NSWC GaN 器件，部门表仅有篇数/引用、无 h 数值，故留空。 |
| 26 | Oleg Krasnov | 12430 | 2.1 | 锚点为 TU Delft MS3 PARSAX 极化雷达与汽车雷达自校准，未检索到带 h 数值的档案，且不与 Oleg A. Krasnov 等图内变体混填，故留空。 |
| 27 | Raghav Khanna | 12538 | 2.1 | 锚点为垂直 GaN 边缘终端，exaly 档案虽含锚点论文且显示 h15，但高引条目含 UAV 取证、核电-可再生能源深度强化学习等异质主题，合并档案嫌疑无法排除，故留空。 |
| 28 | Stefan Thurner | 12787 | 2.1 | 图内锚点为 DLR 介质晶体/微波方向，检索主导的 h47 等数值属维也纳复杂系统同名学者，DLR 本人无锚定 h 档案，故留空。 |
| 29 | Travis J. Anderson | 12921 | 2.1 | 锚点为2022年TED垂直GaN边缘终端论文，身份可锚定至NRL/佛罗里达大学GaN功率器件方向，但两轮检索均未见可核对的h-index数值，故留空。 |
| 30 | Augusto Aubry | 13459 | 2.0 | 锚点为2024年TAES的PARSAX频谱共存论文，Research.com档案机构与雷达方向匹配，但检索摘要与打开页均抽不到h-index数值，故留空。 |
| 31 | Feza Turgay Celik | 13472 | 2.0 | 锚点为2026年TAP有源天线热模型论文（TU Delft天线冷却方向），未检索到含h-index数值的本人档案，故留空。 |
| 32 | Hans Driessen | 13478 | 2.0 | 锚点为2024年TGRS两篇多普勒天气雷达论文（Thales/TU Delft），未检索到含h-index数值的本人档案，故留空。 |
| 33 | Jan Puskely | 13484 | 2.0 | 锚点为2022年TAP的5G SIW相控阵论文，exaly存在两个碎片档案（33篇/625引用/h=12与15篇/250引用/h=7）数值冲突，故留空。 |
| 35 | Peter Svenningsson | 13493 | 2.0 | 锚点为2022年TAES分布式雷达人体运动分类论文（TU Delft），检索到的Research.com档案为Karolinska的Per Svenningsson系不同人，未见本人h-index，故留空。 |
| 36 | Simin Zhu | 13503 | 2.0 | 锚点为2022年TGRS分布式雷达人体活动识别论文（TU Delft），姓名常见且未见含锚点论文可消歧的h-index档案，故留空。 |
| 37 | Xinyu Li | 13511 | 2.0 | 锚点为2021年TGRS雷达微多普勒人体运动识别论文（BUPT），姓名极常见且未见含锚点论文的h-index档案，故留空。 |
| 38 | Yanki Aslan | 13558 | 1.8 | 锚点为TU Delft有源天线/嵌入单元方向图/5G SIW三篇论文，exaly院系列表仅见50篇/380引用未给个人h-index，故留空。 |
| 39 | Dipen Narendra Dalal | 13778 | 1.5 | 锚点为2022年TPEL电感寄生电容建模论文（Aalborg电力电子方向），未检索到含h-index数值的本人档案，故留空。 |
| 40 | Pascal Aubry | 14315 | 1.5 | 锚点为2022年IEEE Sensors Journal前视MIMO雷达多普勒波束锐化论文（TU Delft），未见h-index数值且其页面混列Augusto Aubry论文不可借用，故留空。 |
| 41 | Ronny G. Guendel | 14396 | 1.5 | 锚点为2024年IEEE Sensors Journal雷达连续人体活动识别分类策略论文（TU Delft），未检索到含h-index数值的本人档案，故留空。 |
| 42 | Shuhan Zhou | 14491 | 1.5 | 锚点为2022年TPEL电感寄生电容建模论文（四川大学），姓名常见且未见含锚点论文可消歧的h-index档案，故留空。 |
| 43 | Stig Munk-Nielsen | 14525 | 1.5 | 锚点为2022年TPEL电感寄生电容建模论文（Aalborg教授），仅旧IEEE活动简介见h=39且换词复核未再现当前同值，属过时快照，故留空。 |
| 45 | Tomas Mikulasek | 14907 | 1.0 | 锚点为2022年TAP的5G SIW相控阵论文（Brno理工大学天线方向），alphaXiv仅见103篇未给h-index，故留空。 |
| 47 | Yuan He | 14921 | 1.0 | 锚点为2021年TGRS雷达微多普勒人体运动识别论文（BUPT/TU Delft），姓名极常见且未见可消歧的h-index档案，故留空。 |
| 48 | Luihi Chen | 15205 | 0.9 | 锚点为2025年IEEE Sensors Journal车载雷达目标速度估计论文，作者拼写Luihi与外部材料Lihui Chen并存、身份存疑且未见h-index档案，故留空。 |
| 50 | Satish Ravindran | 15332 | 0.9 | 锚点为2025年IEEE Sensors Journal车载雷达目标速度估计论文（NXP），未检索到含h-index数值的本人档案，故留空。 |
| 51 | Yeshaiahu Fainman | 15438 | 0.9 | 锚点为2025年OJ-SSCS面板级可重构光子互连论文（UCSD光子学），exaly的Y Fainman仅25篇/391引用/h=9系碎片档案且Research.com打开页抽不到数值，故留空。 |
| 52 | Zijun Chen | 15498 | 0.9 | 锚点为2025年OJ-SSCS面板级可重构光子互连论文（UCSD），检索到的exaly h=29属量子计算方向的同名Zijun Chen、与锚点不一致，故留空。 |
| 54 | Antoine Roederer | 15508 | 0.6 | 锚点为2022年TAP的5G SIW相控阵论文（ESA/TU Delft天线方向），未检索到含h-index数值的本人档案，故留空。 |
| 56 | Fred van der Zwan | 15532 | 0.6 | 锚点为 TU Delft 雷达 PARSAX 2024 论文，检索仅见该校出版物页与单篇引用数、摘要无本人 h 数值，故留空。 |
| 57 | Jonas Heylen | 15554 | 0.6 | 锚点为 TU Delft/Robin Radar 相控阵雷达与 2026 TGRS 论文，检索仅见博士生简介与论文、摘要无 h 数值，故留空。 |
| 58 | O. A. Krasnov | 15582 | 0.6 | 锚点为 TU Delft 天气雷达 Counter-Aliasing 2024 论文，多次检索仅见出版物列表、摘要无本人 h 数值，故留空。 |
| 59 | Oleg A. Krasnov | 15583 | 0.6 | 锚点为 TU Delft 天气雷达 Doppler Spectrum 2024 论文，多次检索仅见出版物列表、摘要无本人 h 数值，故留空。 |
| 60 | Xiaojun Jing | 15623 | 0.6 | 锚点为北邮雷达 micro-Doppler 论文，检索见同名医学等他人及合作者指标、未见本人锚点一致的 h 数值，故留空。 |
| 61 | Adrian Dan Tarniceriu | — | — | 锚点为 EPFL 2015 年师从 Bixio Rimoldi，检索仅见 EPFL 论文与学位信息、摘要无本人 h 数值，故留空。 |
| 62 | Adrien Thabuis | — | — | 锚点为 EPFL 2023 年师从 Yves Perriard，检索仅见电机绕组论文与 ORCID、摘要无本人 h 数值，故留空。 |
| 63 | Alessandro Danisi | — | — | 锚点为 EPFL 2013 年师从 Yves Perriard，检索仅见感应位置传感器论文、摘要无本人 h 数值，故留空。 |
| 64 | Alexandre Poulin | — | — | 锚点为 EPFL 2016 年师从 Herbert Shea，检索出现的 h=54/64 属同页他人 Tobias Kippenberg、非本人，故留空。 |
| 65 | Alexis Pierre Henri Marette | — | — | 锚点为 EPFL 2018 年师从 Herbert Shea，检索仅见 EPFL 项目联系人信息、摘要无本人 h 数值，故留空。 |
| 66 | Andrey Denisov | — | — | 锚点为 EPFL 2015 年师从 Luc Thévenaz 做 Brillouin 光纤传感，检索 h=10 属白俄罗斯同名生物学者、非本人，故留空。 |
| 67 | Bekir Aksoy | — | — | 锚点为 EPFL 2021 年师从 Herbert Shea，ResearchGate 摘要仅见 23 篇/525 引用未见 h 且另有土耳其同名者 h=3，故留空。 |
| 68 | Bixio Rimoldi | — | — | 锚点为 EPFL 通信教授及多名学生导师，AD 排名摘要未明确本人 h、打开页为 306 天前快照且二次检索未再现同值，故留空。 |
| 69 | Camilo Hernandez Mejia | — | — | 锚点为 EPFL 2023 年师从 Yves Perriard，检索仅见触觉反馈论文与 ORCID、摘要无本人 h 数值，故留空。 |
| 70 | Carmen Mas | — | — | 锚点为 EPFL 2000 年师从 Patrick Thiran，检索仅见导师页学生名单、摘要无本人 h 数值，故留空。 |
| 71 | Catherine Clavel | — | — | 锚点为 EPFL 2014 年师从 Paul Dyson，检索 h>110 属导师 Dyson 本人、非其学生，故留空。 |
| 72 | Chafic Abu Antoun | — | — | 锚点为 EPFL 2017 年师从 Yves Perriard，检索仅见导师页学生名单、摘要无本人 h 数值，故留空。 |
| 73 | Cheol Yeon Cheon | — | — | 锚点为 EPFL 2022 年师从 Andras Kis，检索仅见二维材料论文、摘要无本人 h 数值，故留空。 |
| 74 | Chi Thang Duong | — | — | 锚点为 EPFL 2022 年师从 Karl Aberer，检索仅见图嵌入论文、摘要无本人 h 数值，故留空。 |
| 75 | Chien-Chih Yu | — | — | 锚点为密歇根大学 2012 年师从 John P. Hayes，检索仅见学位与电路论文及导师档案、摘要无本人 h 数值，故留空。 |
| 76 | Chihui Zheng | — | — | 锚点为 EPFL 2025 年师从 Francesco Stellacci，检索仅见可回收聚合物论文、摘要无本人 h 数值，故留空。 |
| 77 | Christina Vlachou | — | — | 锚点为 EPFL 2016 年师从 Patrick Thiran，检索仅见电力线通信论文、摘要无本人 h 数值，故留空。 |
| 78 | Christoph Heinz | — | — | 锚点为 EPFL 2016 年师从 Nicolai Cramer，AD 档案摘要 h 字段为空且机构标 Princeton 与锚点不符、另有 Heinze 同近名 h=42，故留空。 |
| 79 | Christoph Manuel Kammer | — | — | 锚点为 EPFL 2018 年师从 Alireza Karimi，检索仅见鲁棒控制论文、摘要无本人 h 数值，故留空。 |
| 80 | Christoph Max Strössner | — | — | 锚点为 EPFL 2023 年师从 Daniel Kressner，检索指标均属导师或他人、摘要无本人 h 数值，故留空。 |
| 81 | Christophe Bruno Auvigne | — | — | 锚点为 EPFL 2015 年师从 Yves Perriard，检索 h 数值均属 Christophe 同名他人、摘要无本人 h，故留空。 |
| 82 | Christophe Salzmann | — | — | 锚点为 EPFL 2005 年师从 Denis Gillet，检索 h=54/64、38、105 均属同页他人、摘要无本人 h 数值，故留空。 |
| 83 | Christophe Winter | — | — | 锚点为 EPFL 师从 Yves Perriard（2014），检索仅见触觉执行器论文与 EPFL 页面，未见本人 h-index 数值，故留空。 |
| 84 | Christopher Matthew Bandeli Kourra | — | — | 锚点为 EPFL 师从 Nicolai Cramer（2016），检索仅见金催化相关报道，未见本人 h-index 数值，故留空。 |
| 85 | Christopher Ming-Yee Iu | — | — | 锚点为 EPFL 师从 Willy Zwaenepoel（2010），检索无本人档案与 h-index 数值，故留空。 |
| 87 | Chuen-Ru Li | — | — | 锚点为 EPFL 师从 Esther Amstad（2023），检索仅见微胶囊论文与导师档案的 h，未见本人 h-index 数值，故留空。 |
| 88 | Claude Barral | — | — | 锚点为 EPFL 师从 Serge Vaudenay（2010），检索仅见生物识别/密码学论文与博士记录，未见本人 h-index 数值，故留空。 |
| 89 | Claudia Giuseppina Fatuzzo | — | — | 锚点为 EPFL 师从 Henrik M. Rønnow（2017），检索仅见杯氧化物/石墨烯工作，未见本人 h-index 数值，故留空。 |
| 90 | Claudine Scolaro | — | — | 锚点为 EPFL 师从 Paul Dyson（2007），检索仅见钌芳烃 RAPTA 论文，未见本人 h-index 数值，故留空。 |
| 91 | Clémence Corminboeuf | — | — | 锚点为 EPFL 计算分子设计教授、指导 19 名学生，exaly 同一档案两快照冲突（270篇/19.9K引用/h=67 与 233篇/11.0K引用/h=55），数值冲突故留空。 |
| 92 | Colin Jeanguenat | — | — | 锚点为 EPFL 师从 Kevin Sivula（2025），检索仅见钙钛矿/有机半导体纳米颗粒论文，未见本人 h-index 数值，故留空。 |
| 93 | Colin Jones | — | — | 锚点为 EPFL 自动控制教授、指导 23 名学生，AD Scientific Index 摘要见 h=63 但打开来源页抽不到数值，按口径留空。 |
| 94 | Connor Robert Firth | — | — | 锚点为 EPFL 师从 Kevin Sivula（2024），检索仅见有机半导体纳米颗粒光催化论文，未见本人 h-index 数值，故留空。 |
| 95 | Conradin Von Planta | — | — | 锚点为 EPFL 师从 Michael Graetzel（1996），检索仅见染料敏化电池博士论文引用，未见本人 h-index 数值，故留空。 |
| 96 | Coralie Duchemin | — | — | 锚点为 EPFL 师从 Nicolai Cramer（2020），检索仅见手性环戊二烯催化论文，未见本人 h-index 数值，故留空。 |
| 97 | Corinne Daguenet | — | — | 锚点为 EPFL 师从 Paul Dyson（2006），检索仅见离子液体论文且同页 h 为导师 Dyson 的，未见本人 h-index 数值，故留空。 |
| 98 | Cosmin Atanasoaei | — | — | 锚点为 EPFL 师从 Hervé Bourlard（2012），检索仅见人脸处理 boosting 博士论文，未见本人 h-index 数值，故留空。 |
| 99 | Csilla Mikó | — | — | 锚点为 EPFL 师从 László Forró（2005），检索仅见碳纳米管合作论文且同页 h 为导师 Forró 的，未见本人 h-index 数值，故留空。 |
| 100 | Cédric Paroz | — | — | 锚点为 EPFL 师从 Yves Perriard（2003），检索无本人学术档案与 h-index 数值，故留空。 |
| 101 | Céline Fellay | — | — | 锚点为 EPFL 师从 Paul Dyson（2008），检索仅见双相催化论文与工业任职介绍，未见本人 h-index 数值，故留空。 |
| 102 | Céline Jasmin Prange | — | — | 锚点为 EPFL 师从 Xile Hu（2023），检索仅见前药/催化相关论文，未见本人 h-index 数值，故留空。 |
| 104 | Damien Perritaz | — | — | 锚点为 EPFL 师从 Denis Gillet（2010），检索仅见导师页面提及，未见本人 h-index 数值，故留空。 |
| 105 | Dan Alistarh | — | — | 锚点为 EPFL 师从 Rachid Guerraoui（2012）、现 ISTA 教授，三次检索摘要均未见本人 h-index 数值（alphaXiv 仅见 312 篇），故留空。 |
| 106 | Danick Reynard | — | — | 锚点为 EPFL 师从 Hubert Girault（2022），检索仅见氧化还原液流电池/电催化论文，未见本人 h-index 数值，故留空。 |
| 107 | Daniel Andreas Merki | — | — | 锚点为 EPFL 师从 Xile Hu（2012），检索仅见非晶硫化钼析氢催化论文，未见本人 h-index 数值，故留空。 |
| 108 | Daniel Filipe Jana | — | — | 锚点为 EPFL 师从 Clémence Corminboeuf（2012）、现 EPFL SCITAS，检索未见本人 h-index 数值，故留空。 |
| 109 | Daniel Garcia | — | — | 锚点为 EPFL 师从 Alireza Karimi（2006），姓名常见且检索仅见 PID 整定论文，未见可锚定本人的 h-index 数值，故留空。 |
| 110 | Daniel Grivon | — | — | 锚点为 EPFL 师从 Yves Perriard（2017），检索仅见磁流变器件博士论文，未见本人 h-index 数值，故留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 10 + 留空 100 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand67.csv` 10 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand67.csv` 与 `docs/hindex-expand67.md` 两文件，未改既有文件，未 build/commit/push。
