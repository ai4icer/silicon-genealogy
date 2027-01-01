# h-index Expand54（2027-01-02）

基线 HEAD `6749cb0`。口径全沿用 `docs/hindex-expand53.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批，共 167 次检索，含填上者二次复核），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 4 人，留空 106 人，限流未检索 0 人，填充率 4/110=3.6%**。汇总复查 4 人全部再现原值、无冲突，无剔除。
- 候选构成：20 人有 score（Uisub Shin 20.0、Bingzhao Zhu/Yashwanth Vyza 各 6.0、Laxmeesha Somappa 5.0、S.M. Hossein Naghavi 4.6，其余 15 人各 2.1，为 Expand53 新入图论文作者，战力排名均在 Top1000 之外）+ 90 人 score 空（姓名序 Adrien Ghosn → Chufan Zhou，多为 Expand53 新入图 EPFL/Caltech/UC Berkeley 导师边端点，排名/score 记「—」），无 Top1000 候选。
- 未尝试且无 h 池 2,053 人（有 score 20 人、score 空 2,033 人）；本批后余 1,943 人。
- 基线 graph persons 21,813，图内已有 `h_index` 3,022 人；`data/hindex.csv` 主表 3,021 行（graph 比主表多 1 人，沿 Expand49–53 披露，原因未在本子任务追查）。本批并入后主表应为 3,021+4=3,025 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 451/1000（45.1%），本批无 Top1000 候选，并入后仍 451/1000。
- 来源分布（4 条）：alphaXiv 4。
- 输出 `data/hindex_expand54.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，4 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 4 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 1 | Uisub Shin | 9 | alphaXiv | alphaXiv 15 篇、499 citations，档内 NeuralTree 256 通道神经调制 SoC 与 EPFL/Cornell 博士训练锚点一致；批次二次检索与汇总复查均再现 h=9 |
| 8 | Andrea Belano | 3 | alphaXiv | alphaXiv 54 citations，Bologna 博士生、硬件加速器/数字 ASIC，档内 MEGATRON PCM SoC 与图内代表作一致；批次二次检索与汇总复查均再现 h=3 |
| 56 | Cheng Shen | 17 | alphaXiv | alphaXiv 36 篇、1,418 citations，Apple 计算成像、Fourier ptychography 综述与胚胎极性论文，与 Caltech 2023、导师 Changhuei Yang 锚点一致；批次二次检索与汇总复查均再现 h=17 |
| 108 | Chuanyi Ji | 36 | alphaXiv | alphaXiv 139 篇、6,012 citations，Georgia Tech ECE 副教授、Caltech EE 博士、大数据分析/能源网络韧性方向与图内 Psaltis 学生（1992）锚点一致；批次复核与汇总复查均再现 h=36，无冲突值 |

## 留空

以下 106 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 2 | Bingzhao Zhu | 5807 | 6.0 | 锚点确认：NeuralTree JSSC 2022 作者，EPFL/Cornell；AD Scientific Index 页虽列 NeuralTree 但机构标 Hubei Minzu University 与锚点不符且 h 数值不可见（-），疑合并/错配，留空。 |
| 3 | Yashwanth Vyza | 6030 | 6.0 | 锚点确认：NeuralTree 作者，EPFL；检索结果无任何可见 h 数值，留空。 |
| 4 | Laxmeesha Somappa | 6905 | 5.0 | 锚点确认：ISSCC 2022 神经调控 SoC 作者，EPFL Neuroprosthetics 后转 IIT Bombay 助理教授，方向一致；但 exaly 两快照数值冲突（54篇/h=11 vs 69 documents/h=9、PR h=6），跨源/口径冲突，严格留空。 |
| 5 | S.M. Hossein Naghavi | 7268 | 4.6 | 锚点确认：与 Ehsan Afshari 合著 100GHz FMCW 雷达（IMS 2022/TMTT 2023），Michigan；检索无可见 h 数值，留空。 |
| 6 | Alessandro Cabrini | 10448 | 2.1 | 锚点确认：Megatron 作者，University of Pavia，PCM 方向；检索无可见 h 数值，留空。 |
| 7 | Alessio Antolini | 10452 | 2.1 | 锚点确认：Megatron 作者，University of Bologna，PCM/AIMC；检索无可见 h 数值，留空。 |
| 9 | Andrea Lico | 10489 | 2.1 | 锚点确认：Megatron 作者，University of Bologna，PCM/AIMC；检索无可见 h 数值，留空。 |
| 10 | Ari Kulmala | 10525 | 2.1 | 锚点确认：RISC-V nano-UAV SoC 作者，Technology Innovation Institute；检索无可见 h 数值，留空。 |
| 11 | Asif Hussain Chiralil Veeran | 10533 | 2.1 | 锚点确认：RISC-V nano-UAV SoC 作者（Asif Veeran），Khalifa University；检索无可见 h 数值，留空。 |
| 12 | Baker Mohammad | 10553 | 2.1 | 锚点确认：RISC-V nano-UAV SoC 作者，Khalifa University 教授，exaly 列该文；但 exaly 仅81篇/h=24（旧快照73篇/h=23），与 IEEE CASS 载明 >200 篇期刊+会议明显不符，属碎片记录且数值跨快照冲突，严格留空。 |
| 13 | Eleonora Franchi Scarselli | 10812 | 2.1 | 锚点确认：Megatron 作者，University of Bologna 副教授，PCM/AIMC；检索无可见 h 数值，留空。 |
| 14 | Emanuela Calvetti | 10818 | 2.1 | 锚点确认：Megatron 作者，STMicroelectronics Agrate Brianza，PCM；检索无可见 h 数值，留空。 |
| 15 | Francesco Zavalloni | 10876 | 2.1 | 锚点确认：Megatron 作者，University of Bologna，PCM/AIMC；检索无可见 h 数值，留空。 |
| 16 | Lorenzo Greco | 11464 | 2.1 | 锚点确认：Megatron 作者，University of Bologna 博士生，PCM；检索无可见 h 数值（同名结果混杂），留空。 |
| 17 | Luigi Croce | 11473 | 2.1 | 锚点确认：Megatron 作者，STMicroelectronics；检索无可见 h 数值且同名混杂（运动员/医学等），留空。 |
| 18 | Marco Pasotti | 11507 | 2.1 | 锚点确认：Megatron 作者，STMicroelectronics Agrate Brianza，eNVM/PCM；检索无可见 h 数值，留空。 |
| 19 | Rafail Psiakis | 11811 | 2.1 | 锚点确认：RISC-V nano-UAV SoC 作者，Technology Innovation Institute Secure Systems；检索无可见 h 数值，留空。 |
| 20 | Riccardo Zurla | 11839 | 2.1 | 锚点确认：Megatron PCM CiM 共同作者、STMicroelectronics Pavia、PCM/AiMC 方向一致。exaly 镜像仅 7 篇、版本 2025-02-01，明显少于已知记录（2024 TED、2026 JSSC 等未全含），属碎片/过时，数值亦排版含混，留空。 |
| 21 | Adrien Ghosn | — | — | 锚点确认：EPFL PhD、导师含 James R. Larus，Enclosure/GOTEE 与现 Microsoft Azure Research 一致。两次检索均未见其本人 h 数值原文（仅合作者 alphaXiv 指标），留空。 |
| 22 | Ahmet Caner Yüzügüler | — | — | 锚点确认：EPFL LTS4、与 Pascal Frossard 合著 Scale-out Systolic Arrays/U-Boost NAS 一致。未见 h 数值原文，留空。 |
| 23 | Alberto Beccari | — | — | 锚点确认：Kippenberg 组 EPFL PhD、纳米机械谐振器代表作一致。exaly 仅 9 篇 h=8、版本 2025-02-01，漏 Nature 2024 室温量子光力学等已知论文，属碎片/过时，留空。 |
| 24 | Alberto Nardi | — | — | 锚点确认：EPFL/IBM Zurich、Kippenberg 组 GaP 光子学、Nature 2025 参数放大器一致。未见 h 数值原文，留空。 |
| 25 | Aleksandar Vitorovic | — | — | 锚点确认：EPFL、Christoph Koch 2016 届 PhD、Squall 代表作一致。未见其本人 h 数值原文，留空。 |
| 26 | Aleksandr Tusnin | — | — | 锚点确认：EPFL、Kippenberg 指导 2024 博士论文、微梳方向一致。未见 h 数值原文，留空。 |
| 27 | Alessandro Favero | — | — | 锚点确认：EPFL 2025 PhD、导师 Wyart/Frossard、扩散模型方向一致。本人 CV 仅写 h-index 10+（非精确值、1000+ 引），另一源 h=11/15 篇/515 引与 CV 引用量冲突疑碎片，exaly 同名者为医学方向；跨源冲突，留空。 |
| 28 | Alhussein Fawzi | — | — | 锚点确认：EPFL LTS4、Frossard 指导 2016 PhD、DeepFool/对抗鲁棒性一致，后 DeepMind。未见其本人 h 数值原文（检索中 h 为合作者/他人），留空。 |
| 29 | Alisa Davydova | — | — | 锚点确认：EPFL、Kippenberg 指导、Nature 2025 参数放大器/锂钽酸盐光子学一致。未见 h 数值原文，留空。 |
| 30 | Amir Hossein Ghadimi | — | — | 锚点确认：EPFL、Kippenberg 2018 届、Science 2018 应变工程一致。检索中 h 数值属导师 Kippenberg 本人，未见其本人 h 原文，留空。 |
| 31 | Amir Shaikhha | — | — | 锚点确认：EPFL 2018 PhD、Christoph Koch 组、数据库/PL 方向及现 TU Darmstadt 一致。ScholarFeed 称 h=17/71 篇，但 exaly 仅 11 文档 h=7（2025-02-01 碎片），跨源冲突且无第二独立源复核 17，留空。 |
| 32 | Amir Youssefi | — | — | 锚点确认：EPFL Kippenberg 组、超导电路光力学 Nature/Nature Physics 代表作一致。未见 h 数值原文，留空。 |
| 33 | Amirali Arabmoheghi | — | — | 锚点确认：EPFL、Kippenberg 指导 2026、纳米机械谐振器一致。exaly 仅 2 篇 h=2、版本 2025-02-01，明显少于已知记录，属碎片/过时，留空。 |
| 34 | Ana Karina De Abreu Goes | — | — | 锚点确认：EPFL/IST 双学位、Frossard 与 Pereira 共同指导 2015、多视角视频编码一致。exaly（Ana De Abreu）5 篇 h=5/73 引，AD Scientific Index 同名 eBay 档案 h=7/425 引，跨源冲突且 exaly 篇数少于已知会议论文，留空。 |
| 35 | Anat Siddharth | — | — | 锚点确认：EPFL LPQM、Kippenberg 组、Pockels E-DBR 激光 Nature Photonics 2025 一致。未见 h 数值原文，留空。 |
| 36 | Angelos Katharopoulos | — | — | 锚点确认：EPFL、Fleuret/Frossard 共同指导 2022、Transformers are RNNs 一致。检索中 h 数值属 Frossard/Idiap 他人，未见其本人 h 原文，留空。 |
| 37 | Annina Irina Riedhauser | — | — | 锚点确认：IBM Zurich/EPFL Kippenberg 组、铌酸锂集成光子学 Nature 2023 一致。未见 h 数值原文，留空。 |
| 38 | Anton Lukashchuk | — | — | 锚点确认：EPFL、Kippenberg 组、混沌微梳并行测距 Nature Photonics 2023 一致。未见 h 数值原文，留空。 |
| 39 | Apostolos Modas | — | — | 锚点确认：EPFL、Frossard组、SparseFool/PRIME等代表作一致，2022年PhD；但检索结果未见本人h数值（alphaXiv页片段未显示metrics），故留空。 |
| 40 | Arnaud Pannatier | — | — | 锚点部分确认：EPFL与Frossard组学生名单一致；AD Scientific Index页未显示h数值（字段为-），无可见h，故留空。 |
| 41 | Arslan Sajid Raja | — | — | 锚点确认：EPFL Kippenberg组、soliton microcomb代表作一致；两次检索均未见本人h数值，故留空。 |
| 42 | Beril Besbinar | — | — | 锚点确认：EPFL LTS4、与Frossard合著一致；检索结果中h数值仅属导师Frossard，本人h未见，故留空。 |
| 43 | Cem Bilaloglu | — | — | 锚点确认：EPFL Frossard组在读PhD名单一致；本人h数值未见（结果中h属导师），故留空。 |
| 44 | Charles Harold Wilts | — | — | 锚点确认：Caltech EE教授、1948年Caltech PhD一致；未检索到本人h数值，故留空。 |
| 45 | Charles Herach Papas | — | — | 锚点确认：Caltech EE教授、电磁理论与Theory of Electromagnetic Wave Propagation一致；两次检索均未见本人h数值，故留空。 |
| 46 | Charles Hong | — | — | 锚点确认：UC Berkeley、导师Sophia Shao、DOSA代表作一致；两次检索均未见本人h数值，常见名亦有同名风险，故留空。 |
| 47 | Charles Marion Higgins | — | — | 锚点确认：Caltech 1993 PhD、与Goodman合著、现University of Arizona一致；两次检索均未见本人h数值，故留空。 |
| 48 | Charles Meno Theodore DeBoer | — | — | 锚点确认：Caltech MEMS Lab 2012 EE PhD、Yu-Chong Tai组、仿生人工晶状体一致；两次检索均未见本人h数值，故留空。 |
| 49 | Charles Susskind | — | — | 锚点确认：UC Berkeley EE教授、生物工程共同创办人一致；未检索到本人h数值，故留空。 |
| 50 | Charles V. Shank | — | — | 锚点确认：UC Berkeley 1969 PhD、导师Steven E. Schwarz、Bell Labs/LBNL与超快激光一致；两次检索仅见论文/引用量级信息，未见明确本人h数值，故留空。 |
| 51 | Charles W. Hartman | — | — | 锚点确认：UC Berkeley 1961论文、导师Allan J. Lichtenberg、LLNL等离子体方向一致；未检索到本人h数值，故留空。 |
| 52 | Charles W. Slayman | — | — | 锚点确认：UC Berkeley 1980、导师T. Kenneth Gustafson、毫米波结论文一致；检索到的exaly h属Clifford/Carolyn Slayman等同姓他人，本人h未见，故留空。 |
| 53 | Cheh-Ming Jeff Liu | — | — | 锚点确认：Caltech、与Rutledge合著monolithic grid amplifier一致；检索到的h属MIT Lincoln Lab的Jeffrey Liu等同名他人，本人h未见，故留空。 |
| 54 | Chen Shen | — | — | 锚点确认：UC Berkeley、导师James O'Brien、SIGGRAPH implicit surfaces一致；检索到的Bohrium h=23属George Washington University同名者且论文数16与h矛盾，本人h未见，故留空。 |
| 55 | Chen-Ching Liu | — | — | 锚点确认：UC Berkeley 1983电力系统论文、Virginia Tech/Washington State电力方向一致；但跨源冲突：Scopus/ScienceDirect显示279篇h=58，exaly显示276篇h=57，且另有Virginia Tech碎片档案，按严格规则留空。 |
| 57 | Chenggong Charles Fan | — | — | 锚点确认：Caltech EE、与Jehoshua Bruck合著互连网络/RAIN一致；未检索到本人h数值，故留空。 |
| 58 | Chenjie Gu | — | — | 锚点确认：UC Berkeley DMA校友页载2011 PhD、导师Roychowdhury，后Intel/Google；alphaXiv载49篇但检索原文未显示h数值，且同名宁波大学教授混杂，故留空。 |
| 59 | Chi-Shain Hong | — | — | 锚点部分确认：与Yeh、Yariv 1977 JOSA周期分层介质论文一致；检索未见其本人h数值，故留空。 |
| 60 | Chi-chao Chao | — | — | 锚点确认：NTHU主页载Caltech 1989 PhD、现NTHU特聘教授、方向纠错码/信息论，与McEliece合著；检索未见其本人h数值，同名神经科Chi-Chao Chao混杂，故留空。 |
| 61 | Chia-Lung Hsieh | — | — | 锚点确认：Caltech 2011博士论文及与Psaltis的SHG纳米粒子成像论文一致，现Academia Sinica；检索未见其本人h数值（h18为同页他人），故留空。 |
| 62 | Chia-chuen Hung | — | — | 锚点确认：Berkeley EECS载1971 PhD、导师Kenneth K. Mei、等离子体偶极天线论文；检索未见h数值，故留空。 |
| 63 | Chiara Bonati | — | — | 锚点确认：EPFL载Moser指导2022 PhD、差分相衬成像论文；检索未见h数值，故留空。 |
| 64 | Chiara Ercolani | — | — | 锚点确认：EPFL DISAL载Martinoli指导2024 PhD、气体传感机器人论文；检索未见h数值，故留空。 |
| 65 | Chiara Gastaldi | — | — | 锚点确认：EPFL与Gerstner的记忆engram论文一致；检索到的AD Scientific Index h20为Politecnico di Torino土木工程同名异人，锚点不符，故留空。 |
| 66 | Chieh-Feng Chang | — | — | 锚点确认：Caltech 2015 EE博士、与Scherer的等离激元/无线植入论文专利一致；检索未见h数值，故留空。 |
| 67 | Chien-Yi Wang | — | — | 锚点确认：EPFL与Gastpar的信息论缓存/两跳网络论文一致；检索未见h数值，故留空。 |
| 68 | Chih-Hao Liu | — | — | 锚点确认：Caltech 2013博士论文致谢导师Vaidyanathan、MIMO收发机论文一致，后Qualcomm；检索未见h数值且同名众多，故留空。 |
| 69 | Chih-Kai Ko | — | — | 锚点确认：Caltech 2010博士论文致谢导师Schulman、有限时间平均一致性论文一致；检索未见h数值，故留空。 |
| 70 | Ching H. Lin | — | — | 锚点确认：Berkeley EECS载1971 PhD、导师Gustafson、光致双折射论文；检索未见h数值且姓名常见，故留空。 |
| 71 | Ching-Chih Weng | — | — | 锚点确认：Caltech与Vaidyanathan的GTD/MIMO论文、2011 PhD后Facebook一致；检索未见其本人h数值（h89为导师），故留空。 |
| 72 | Ching-Lin Jiang | — | — | 锚点弱确认：仅见Caltech EE与后续Dallas Semiconductor专利线索，未能与Papas导师锚点在检索中闭环，且未见h数值，故留空。 |
| 73 | Chingchi Yao | — | — | 锚点确认：Berkeley EECS载1981 PhD、导师Schwarz、毫米波天线混频二极管论文；检索未见h数值，故留空。 |
| 74 | Chloe Hsu | — | — | 锚点确认：Berkeley博士论文及alphaXiv均载导师Hardt/Listgarten、蛋白工程方向、15篇；检索原文未显示h数值，故留空。 |
| 75 | Christian Antonio Pozzorini | — | — | 锚点确认：EPFL LCN与Gerstner的spiking模型论文一致；唯一h9来自AD Scientific Index且抓取约269天前过时，同一片段又混入h42证书表，数值不可靠/冲突，故留空。 |
| 76 | Christian Borgs | — | — | 锚点确认：Berkeley EECS教授、图极限/graphon方向一致，约140-150篇；h跨源冲突（54/47/45，exaly仅133篇疑不全），按严格规则留空。 |
| 77 | Christian Frei | — | — | 锚点确认：EPFL Faltings指导2000 PhD、与Faltings合著约束满足/网络资源分配一致；检索到的exaly h=6/7属Christian W Frei（生物医学/金融合并档案），与锚点不符，本人h未见，留空。 |
| 78 | Christian Kauth | — | — | 锚点确认：EPFL Electronics Lab、与Kayal/Pastre合著CNT-NEMS传感器前端一致；检索未见本人h数值（h属他人），留空。 |
| 79 | Christian Robert Abbet | — | — | 锚点确认：EPFL Thiran指导2023 PhD、计算病理自监督学习一致；检索未见本人h数值，留空。 |
| 80 | Christian Tomm | — | — | 锚点确认：EPFL Gerstner组、与Gerstner合著小鼠桶状皮层微环路一致；检索未见本人h数值，留空。 |
| 81 | Christine Alépée | — | — | 锚点未闭环：检索未见EPFL Renaud组2000 PhD对应记录，h结果属Christine Alewell等他人；本人h未见，留空。 |
| 82 | Christine Dierk | — | — | 锚点确认：UC Berkeley 2020 PhD、导师Eric Paulos、AlterWear/Mypart一致；但跨源冲突：alphaXiv与AD Scientific Index h=7，Bohrium仅7篇碎片h=6，按严格规则留空。 |
| 83 | Christine Neuberg | — | — | 锚点确认：EPFL与Urbanke合著移动通信安全（A Mobile World of Security）一致；检索未见本人h数值，留空。 |
| 84 | Christof Faller | — | — | 锚点确认：EPFL Vetterli指导2004 PhD、空间音频编码/Illusonic一致；exaly仅12 documents/h=5（2025-02快照），论文数明显少于已知记录属碎片且过时，留空。 |
| 85 | Christof Koch | — | — | 锚点确认：Caltech教授转Allen Institute、计算神经科学一致；但跨源冲突：exaly 637篇h=145，Google Scholar/AD口径h=181-183，严格留空。 |
| 86 | Christoph Koch | — | — | 锚点确认：EPFL计算机科学教授、数据管理方向一致；唯一h=45为2019年3月Google Scholar旧值，过时且二次检索无现值，留空。 |
| 87 | Christoph S. Harder | — | — | 锚点确认：Caltech与Yariv合著半导体激光锁模、后IBM 980nm泵浦激光一致；检索未见本人h数值，留空。 |
| 88 | Christoph Thomas Müller | — | — | 锚点部分确认：EPFL TCL/ESL技术人员名单一致，与Burg组关系未在检索中闭环；同名众多且未见本人h数值，留空。 |
| 89 | Christophe Ballif | — | — | 锚点确认：EPFL PV-Lab主任、光伏方向一致；h数值冲突/过时：旧简介49k引用h=105，另一简介称H-index>110，alphaXiv 989篇未显示h，无确切现值，留空。 |
| 90 | Christophe Caloz | — | — | 锚点确认：EPFL 2000 PhD、超材料方向、后KU Leuven一致；exaly 606篇/22,033引用h=70，明显少于本人简介850+篇/45,000+引用，属碎片/低估，留空。 |
| 91 | Christophe Jean-Michel Basset | — | — | 锚点确认：Caltech Perona指导2007 PhD、CMOS成像器一致；检索未见本人h数值，留空。 |
| 92 | Christophe Moser | — | — | 锚点确认：Caltech Psaltis组PhD、EPFL应用光子/体积制造一致；exaly两快照h=49与50冲突，alphaXiv 445篇未显示h，严格留空。 |
| 93 | Christophe René Joseph Ecabert | — | — | 锚点确认：EPFL LTS5 Thiran组、医学图像/人脸识别一致；检索未见本人h数值，留空。 |
| 94 | Christopher Assad | — | — | 锚点确认：Caltech 1997 EE PhD、与Bower合著弱电鱼电场模拟、后NASA JPL一致；检索未见本人h数值，留空。 |
| 95 | Christopher Cianci | — | — | 锚点确认：EPFL/Martinoli 2009 PhD、e-puck 机器人方向一致；检索未见 h 数值原文，留空。 |
| 96 | Christopher Fletcher | — | — | 锚点确认：UC Berkeley 计算机体系结构副教授、Path ORAM 一致；但跨源冲突（一源 h=35，exaly 75 篇 h=26，另有 2 篇碎片 h=1），按严格规则留空。 |
| 97 | Christopher Henry Bajorek | — | — | 锚点确认：Caltech 1972 PhD、IBM 磁记录方向一致（14 篇出版物）；检索未见 h 数值原文，留空。 |
| 98 | Christopher J. Diorio | — | — | 锚点确认：Caltech/Mead 硅突触、Impinj 创始人、UW 方向一致（69 篇学术出版物）；两次检索均未见 h 数值原文，留空。 |
| 99 | Christopher J. Hegarty | — | — | 锚点确认：UC Berkeley 1991、导师 Lawrence A. Rowe、半导体制造方向一致；检索未见 h 数值原文（GPS 同名者未采），留空。 |
| 100 | Christopher L. DeMarco | — | — | 锚点确认：UC Berkeley 1985 PhD、UW-Madison 电力系统方向一致；exaly 两碎片仅 11/46 篇、h 均为 9，论文数明显少于其 1985 年起的完整记录，属碎片留空。 |
| 101 | Christopher SungWook Chang | — | — | 锚点确认：Caltech 2012、导师 Effros/Ho、网络编码方向一致；检索未见 h 数值原文，留空。 |
| 102 | Christopher Walker | — | — | 锚点确认：Caltech 2010、导师 Axel Scherer、微流控/光学测试一致；exaly 仅 1 篇 h=1 碎片，其余同名（Christoph Walker 数学等）不匹配，留空。 |
| 103 | Christos Papapanos | — | — | 锚点确认：UC Berkeley、导师 Boubacar Kanté、BerkSEL 光子晶体激光一致；检索未见 h 数值原文，留空。 |
| 104 | Christos Sourmpis | — | — | 锚点确认：EPFL、导师 Wulfram Gerstner、脉冲神经网络一致；检索未见 h 数值原文，留空。 |
| 105 | Christos Theodoros Santis | — | — | 锚点确认：Caltech 2013、导师 Amnon Yariv、高相干半导体激光一致；检索未见 h 数值原文，留空。 |
| 106 | Christos Thrampoulidis | — | — | 锚点确认：Caltech 2016（导师 Hassibi）、UBC ECE、高维统计/ML 理论一致，alphaXiv 151 篇；两次检索均未见 h 数值原文，留空。 |
| 107 | Chuan-cheng Cheng | — | — | 锚点确认：Caltech、与 Axel Scherer 合作光子/III-V 方向一致；检索未见 h 数值原文，留空。 |
| 109 | Chuen-Der Lien | — | — | 锚点确认：Caltech、与 Nicolet 合作硅化物/材料方向、后 IDT CTO 一致；检索未见本人 h 数值（Der-Hsien Lien 为他人），留空。 |
| 110 | Chufan Zhou | — | — | 锚点确认：EPFL、导师 Edoardo Charbon、SPAD 多光谱成像一致；检索未见 h 数值原文，留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 4 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 4 + 留空 106 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand54.csv` 4 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
