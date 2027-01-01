# h-index Expand62（2027-01-02）

基线 HEAD `5a70e56`（Expand61 已并入）。口径沿用 `docs/hindex-expand61.md`：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（四子批检索 A43+B39+C41+D40=163 次按人归属计，`browser.open` 子批合计 31 次；汇总复查检索 16 次、打开 1 次），限流未检索 0 人，全程未遇 429。
- **最终填上 15 人，留空 95 人，填充率 15/110=13.6%**（上轮 6/110=5.5%）。汇总复查剔除 1 人：#98 Jeremy Witzens 子批报 AD Scientific Index h=45，但 AD 页打开不显示 h 数值、汇总两次检索未再现该值，改留空；其余 14 人（#10/#18 同一人重复节点）汇总复查再现原值，#76 Justin P. Annes 汇总见 2026-11-16 旧版 h=20、已被子批打开的 2027-01-01 版 h=21 取代，无冲突保留。
- 候选构成：108 人有 score（最高 Mohamed Saeed 24.6、战力第 1485 名），2 人 score 空（#109/#110 图内存根、无论文锚点）；Top1000 候选 0 人。
- 未尝试且无 h 池 2,651 人（有 score 108 人、score 空 2,543 人）；本批后余 2,541 人（有 score 0 人、score 空 2,541 人）。
- 基线 graph persons 23,213，图内已有 `h_index` 3,081 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand62.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：当前 graph 450/1000（45.0%），本批无 Top1000 候选，并入后仍 450/1000，距 80% 判据还差 350 人；Top1000 增量 0。
- 来源分布（15 条）：exaly 10、alphaXiv 5。其中 #10/#18 为同一人重复节点同源填充，建议主线后续合并两节点。
- 输出 `data/hindex_expand62.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，15 行）。

## 填上 15 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 6 | Nathan C. Brooks | 15 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内 flying-capacitor/resonant SC TPEL 锚点，30篇/503引，含重复版本及1篇0引无关作；汇总复查再现 h=15。 |
| 10 | Nathan M. Ellis | 14 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内 GaN 48V-to-1V PoL/Switching Bus Converter 锚点，39篇/784引，含重复版本及1篇未核实归属高引作；汇总复查再现 h=14。 |
| 12 | Karthikeyan Nagarajan | 9 | alphaXiv | caution: alphaXiv 自动聚合口径，非 Google Scholar；alphaXiv About 为 emerging-memory 硬件安全，清单含图内 SCARE 与 fault-injection 锚点，22篇/247引，含1篇低引无关医学作；汇总复查再现 h=9。 |
| 18 | Nathan Miles Ellis | 14 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；与 #10 同一人重复节点同源填充，清单另含本节点 FCML shutdown dynamics/passive components 锚点；汇总复查再现 h=14，建议后续合并两节点。 |
| 37 | Mohammad Nasim Imtiaz Khan | 13 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内三锚点（fault injection SNN/SCARE/SecNVM），32篇/402引，Penn State EECS 身份一致；汇总复查再现 h=13。 |
| 40 | Andrew Stillwell | 16 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内两锚点（Six-Level FCML TPEL2022/FCML short-circuit TPEL2021），41篇/1274引，UIUC ECE 身份一致；汇总复查再现 h=16。 |
| 42 | Jingcheng Ma | 21 | alphaXiv | caution: alphaXiv 自动聚合口径，非 Google Scholar；Notre Dame 助理教授（界面热流体），身份链与图内 Nature Electronics 2022 铜冷却锚点一致，40篇/1706引；汇总复查再现 h=21。 |
| 58 | Nelson J. G. Fonseca | 44 | alphaXiv | caution: alphaXiv 自动聚合口径，非 Google Scholar；Anywaves Chief Innovation Officer，space antennas/beamforming 与图内 Nolen matrix 锚点一致，374篇/7236引；汇总复查再现 h=44。 |
| 67 | Álvaro Hernández | 30 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内 TCAS-I 2024 锚点，244篇/3449引，Univ. of Alcala/NILM 方向一致，旧快照 h=17 过时未用；汇总复查再现 h=30。 |
| 76 | Justin P. Annes | 21 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内 TBioCAS 2025 锚点，50篇/2807引（2027-01-01版），Stanford Endocrinology 身份一致；汇总复查见 2026-11-16 旧版 h=20 已被新版取代，无冲突。 |
| 85 | Saad Qayyum | 6 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内 IMS 2025 multiport junction receivers 锚点，17篇/88引；汇总复查再现 h=6。 |
| 89 | Seyedhamidreza Motaman | 9 | alphaXiv | caution: alphaXiv 自动聚合口径，非 Google Scholar；档案含图内 TVLSI 2022 in-memory floating point 锚点，19篇/253引，旧 exaly 碎片 h=3 未用；汇总复查再现 h=9。 |
| 93 | Sreejith Kochupurackal Rajan | 8 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；清单含图内 Sensors J. 2021 神经探针锚点（Georgia Tech Bakir Lab），16篇/178引，同名 h=18 为不同人未用；汇总复查再现 h=8。 |
| 103 | Oliver Brand | 31 | exaly | caution: exaly 自动聚合口径，非 Google Scholar；138篇/3.9K引，合作者圈与 Georgia Tech MEMS 身份一致，锚点同 #93；汇总复查再现 h=31。 |
| 104 | Ravi V. Bellamkonda | 83 | alphaXiv | caution: alphaXiv 自动聚合口径，非 Google Scholar；281篇/21955引，neural interfaces/biomaterials 与图内神经探针锚点一致，旧 exaly 碎片 h=1 未用；汇总复查再现 h=83。 |

## 留空

以下 95 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Mohamed Saeed | 1485 | 24.6 | 身份确认（RWTH Aachen/InCirT，graphene/SiGe parametric 锚点），可见 h 均为同名他人，本人无可见 h 档案 |
| 2 | Lukas Hüssen | 1569 | 23.5 | RWTH Aachen ASK transmitter 锚点确认，无本人 h 档案 |
| 3 | Xun Chen | 1655 | 22.5 | 常见名，RWTH SiGe 锚点旁证，无锚点一致 h 档案 |
| 4 | Oner Hanay | 1798 | 21.0 | RWTH Aachen FDDAC 锚点确认，无 h 档案 |
| 5 | Eyyub Baskent | 2389 | 16.5 | RWTH graphene-diode 锚点确认，无 h 档案 |
| 7 | Paula Palacios | 2400 | 16.5 | RWTH Aachen parametric converter 锚点确认，无 h 档案 |
| 8 | Sina Sayyah Ensan | 2402 | 16.5 | exaly 主档案 h=6 锚点全匹配，但另有同名碎片档案 h=2（早期作被拆分），碎片留空 |
| 9 | Jonas Winkelhake | 2630 | 15.0 | RWTH Aachen SiGe VGA/doubler 锚点确认，无 h 档案 |
| 11 | Peco Gjurovski | 2833 | 14.0 | RWTH Aachen GaN PA MMIC 锚点确认，无 h 档案 |
| 13 | Ahmed Hamed | 3392 | 11.7 | RWTH graphene/FDDAC 锚点确认，可见 h 均为同名他人 |
| 14 | Zhenxing Wang | 3437 | 11.6 | AMO graphene 锚点确认，alphaXiv 本人档案打开不显示 h，可见 h=59 为同名他人 |
| 15 | Mahabubul Alam | 3947 | 10.0 | Penn State/NVIDIA 锚点确认，alphaXiv 本人档案打开不显示 h |
| 16 | Tarek Gebrael | 4027 | 10.0 | UIUC 机械/Nature Electronics 2022 锚点确认，无 h 档案 |
| 17 | Burkay Uzlu | 4257 | 9.1 | AMO/RWTH graphene 锚点确认，无 h 档案 |
| 19 | Samantha Coday | 4786 | 8.0 | UC Berkeley Pilawa 组至 MIT 锚点确认，无显示 h 的本人档案 |
| 20 | Eduard Heidebrecht | 5089 | 7.1 | RWTH Doherty PA 锚点确认，仅见 exaly 旧版 h=1（2025-02）过时 |
| 21 | Chun-Yu Fan | 5222 | 7.0 | RWTH graphene rectifier 锚点确认，无 h 档案 |
| 22 | Erkan Bayram | 5262 | 7.0 | RWTH FDDAC 锚点确认，可见 alphaXiv 同名为 UIUC ML 他人 |
| 23 | Florian Dietrich | 5279 | 7.0 | RWTH Doherty PA 锚点仅见论文页，无 h 档案 |
| 24 | Jesus Argote-Aguilar | 5342 | 7.0 | RF energy harvester 锚点确认，无 h 档案 |
| 25 | Ludwig Schmid | 5430 | 7.0 | TUM 量子软件锚点确认，alphaXiv 本人档案打开不显示 h |
| 26 | Nebojsa Maletic | 5978 | 6.1 | IHP mmWave 锚点确认，alphaXiv 本人档案打开不显示 h |
| 27 | Corrado Carta | 6546 | 5.1 | TU Dresden/Berlin/IHP SiGe 锚点确认，无显示 h 的本人档案 |
| 28 | Enver Candan | 6987 | 5.0 | UIUC six-level FCML 锚点确认，无 h 档案 |
| 29 | Jiaqi Li | 7080 | 5.0 | Nature Electronics 2022 铜冷却锚点确认，h 档案为同名他人 |
| 30 | Jiarui Zou | 7081 | 5.0 | UC Berkeley switching bus converter 锚点确认，无可见 h 档案 |
| 31 | Lojain Syed | 7149 | 5.0 | PAF IAST IMS 2025 锚点确认，无 h 档案 |
| 32 | Mads Graungaard Taul | 7155 | 5.0 | Aalborg FCML 锚点确认，两次检索无 h 数值页 |
| 33 | Max L. Wang | 7166 | 5.0 | Stanford EE 超声植入锚点确认，无 h 档案 |
| 34 | Nathan Charles Brooks | 7191 | 5.0 | UC Berkeley Pilawa 组锚点确认，无本人 h（同组 Ellis 页非本人） |
| 35 | Stefan Mueller | 7299 | 5.0 | 常见名，未锚定到 Chireix/LINC 作者本人档案 |
| 36 | Yi-han Ou-yang | 7394 | 5.0 | TU Delft 神经植入 PMU 锚点确认，无 h 档案 |
| 38 | Margaret E. Blackwell | 7955 | 4.0 | UC Berkeley Dickson 混合开关电容锚点确认，无 h 档案 |
| 39 | Jiro Hirokawa | 8467 | 3.5 | Tokyo Tech 天线锚点确认，数值冲突：exaly h=42 vs alphaXiv/AD h=48，冲突留空 |
| 41 | Arielle R. Gamboa | 8924 | 3.0 | UIUC 机械电子液冷锚点确认，无 h 档案 |
| 43 | Joseph Schaadt | 9511 | 3.0 | 热管理方向锚点确认，无本人 h 档案 |
| 44 | Nenad Miljkovic | 9775 | 3.0 | UIUC MechSE 教授锚点确认，仅旧 exaly h=56（2025-02）过时，alphaXiv 打开无 h |
| 45 | Thomas V. P. Schut | 10112 | 3.0 | Univ. of Twente μ-Coriolis 锚点确认，无 h 档案 |
| 46 | Yanlu Wang | 10271 | 3.0 | RWTH Aachen CPFSK 锚点确认，无 h 档案 |
| 47 | Farid Uddin Ahmed | 10514 | 2.5 | UMKC SecNVM 锚点确认，h 档案为同名他人 |
| 48 | Giovanni Bonanno | 10526 | 2.5 | Univ. of Padova FCML 锚点确认，exaly/AD 同名为天体物理他人 |
| 49 | Khurram Khan | 10596 | 2.5 | PAF IAST 锚点，可见 exaly h=86 无法锚定为本人，同名存疑 |
| 50 | Ronald Wijermars | 10652 | 2.5 | TU Delft 植入 PMU 锚点确认，无 h 档案 |
| 51 | Congzhou M Sha | 11137 | 2.1 | Penn State 量子机器学习锚点确认，alphaXiv 打开无 h 数值 |
| 52 | Daniel Neumaier | 11165 | 2.1 | Univ. of Wuppertal 石墨烯锚点确认，AD 摘要 h=47 但打开页不显示 h 与锚点，alphaXiv 打开无 h |
| 53 | David Bierbüsse | 11170 | 2.1 | RWTH Aachen RF 放大器锚点确认，无 h 档案 |
| 54 | Elodie Richard | 11245 | 2.1 | 未锚定到 GaN PA MMIC 作者本人档案 |
| 55 | Florin-Doru Hutu | 11302 | 2.1 | INSA Lyon RF 能量采集锚点确认，无 h 数值页 |
| 56 | Guillaume Villemaud | 11356 | 2.1 | INSA Lyon/CITI RF energy harvesting 锚点确认，无显示 h 的本人档案 |
| 57 | Matthieu Gautier | 11993 | 2.1 | Univ. of Rennes/IRISA 锚点确认，无 h 档案 |
| 59 | Nikolay V. Dokholyan | 12144 | 2.1 | UVA/Penn State 锚点确认，alphaXiv 打开无 h，旧 exaly h=67/73 与 AD h=92 冲突且过时 |
| 60 | Olivier Berder | 12164 | 2.1 | Univ. of Rennes/IRISA 锚点确认，无显示 h 的本人档案 |
| 61 | Shi Pu | 12431 | 2.1 | 常见名，多个 Shi Pu 混杂，无与 ESD power clamp 锚点一致 h |
| 62 | Stefan Muller | 12510 | 2.1 | 常见名，无与 Fourier-domain DAC 锚点一致 h |
| 63 | Suiyang Liu | 12527 | 2.1 | Xi'an Univ. of Technology CMOS image sensor 锚点确认，无可见 h |
| 64 | Václav Valenta | 12685 | 2.1 | ESA ESTEC GaN PA 锚点确认，无可见 h |
| 65 | Zhengguang Yang | 13073 | 2.1 | 无与 ESD/surge power clamp 锚点一致档案 |
| 66 | Zhuang Feng | 13120 | 2.1 | 结果多为近名不同人，无锚点一致 h |
| 68 | Adam Wang | 13263 | 1.5 | Georgia Tech CMOS 细胞传感锚点确认，常见名无本人 h |
| 69 | Asmit De | 13318 | 1.5 | Penn State SecNVM 锚点确认，无 h 档案 |
| 70 | Avimita Chatterjee | 13323 | 1.5 | Penn State T-depth 锚点确认，无 h 档案 |
| 71 | Caroline Ajo-Franklin | 13365 | 1.5 | Rice/LBNL 生物电子锚点确认，Scopus h=36 vs OpenAlex 口径 h=37 数值冲突 |
| 72 | Christian Chamberlayne | 13412 | 1.5 | Stanford Chemistry 药物递送锚点确认，仅旧 exaly h=6/7 过时 |
| 73 | Derek Weast | 13461 | 1.5 | 仅确认 TVLSI 2022 论文，无 h 档案 |
| 74 | Haixia Xu | 13571 | 1.5 | Stanford Medicine 锚点确认，常见名无锚点一致 h |
| 75 | Johan Strydom | 13741 | 1.5 | EPC/TI GaN 锚点确认，无可见 h |
| 77 | Kun-Ta Wang | 13812 | 1.5 | 未找到与 graphene-diode phase shifter 锚点一致档案 |
| 78 | Martin Otto | 13893 | 1.5 | 常见名，无锚点一致 h |
| 79 | Masud H. Chowdhury | 13900 | 1.5 | exaly h=18（含锚点）vs Bohrium h=27 数值冲突 |
| 80 | Ming Xu | 13931 | 1.5 | 极常见名，可见 h 均未与 flexible filter 锚点匹配 |
| 81 | Mohammad Mofidfar | 13947 | 1.5 | Stanford Chemistry 药物递送锚点确认，仅旧 exaly h=14 过时 |
| 82 | Paolo Mattavelli | 13994 | 1.5 | Univ. of Padova power converters 锚点确认，exaly h=82 vs CPES 称 Google Scholar h=80 数值冲突 |
| 83 | Raya Mahony | 14055 | 1.5 | TPEL 2024 双电感混合变换器锚点未确认本人档案，无可见 h |
| 84 | Richard N. Zare | 14063 | 1.5 | Stanford Chemistry 身份确认，多源 h 严重冲突（138/17/160/147/136） |
| 86 | Sachhidh Kannan | 14100 | 1.5 | alphaXiv h=19 含锚点但混入 2010 年 text mining 论文，疑合并档案 |
| 87 | Sandra Grijalva | 14110 | 1.5 | TBioCAS 2021 细胞传感锚点确认，无显示 h 的本人档案 |
| 88 | Sara Tejedor-Sanz | 14115 | 1.5 | Rice/LBNL 身份确认，无显示 h 的本人档案 |
| 90 | Shaoxiong Yuan | 14144 | 1.5 | 西安理工大学 bandgap 锚点可见，无本人 h 档案 |
| 91 | Simone Buso | 14182 | 1.5 | UniPD/AD 称 Google Scholar h=36 vs exaly h=35 数值冲突 |
| 92 | Sorin Voinigescu | 14193 | 1.5 | Toronto 教授/132 GHz sampler 锚点确认，两次检索无可见 h |
| 94 | Sudhir S. Kudva | 14208 | 1.5 | TPEL 2026 bus converter 身份可确认，无显示 h 的本人档案 |
| 95 | Suyash Pati Tripathi | 14215 | 1.5 | Toronto/Voinigescu 组身份确认，无显示 h 的本人档案 |
| 96 | Arka Dipta Das | 14619 | 0.9 | RWTH Aachen 本人及 ISCAS 2026 锚点确认，无 h 档案 |
| 97 | Dennis Raffauf | 14681 | 0.9 | RWTH 背景确认，无本人 h 档案 |
| 98 | Jeremy Witzens | 14780 | 0.9 | 汇总复查剔除：子批报 AD h=45，但 AD 页打开不显示 h 数值、汇总两次检索未再现 45，按打开核对口径改留空 |
| 99 | Jessica Falcone | 14781 | 0.9 | Georgia Tech 神经工程背景确认，无显示 h 的本人档案 |
| 100 | Joe L. Gonzalez | 14800 | 0.9 | Georgia Tech Bakir Lab 身份确认，无显示 h 的本人档案 |
| 101 | Joost C. Lotters | 14807 | 0.9 | Twente/Bronkhorst μ-Coriolis 锚点确认，两次检索无可见 h |
| 102 | Muhannad S. Bakir | 14907 | 0.9 | Georgia Tech 教授身份确认，无 h 数值 |
| 105 | Shuaijun Li | 15000 | 0.9 | Sensors J. 2021 algae monitor 锚点，可见 AD 档案无法确认同一人且无 h |
| 106 | Weihua Liu | 15046 | 0.9 | 西安交大 graphene 气敏方向可确认，常见名无锚点一致 h |
| 107 | Yongchao Wang | 15093 | 0.9 | 可见 exaly h=13 为污水方向不同人，本人无锚点一致 h |
| 108 | Zhengpeng Li | 15127 | 0.9 | 可见同名/近名均不同人，无锚点一致 h |
| 109 | Aditya Vardhan Varre | — | — | 图内无 score 无论文锚点，无法绑定检索结果，无本人 h 档案 |
| 110 | Adriana Paracchino | — | — | 图内无锚点，exaly h=5 为 2025-02 过时碎片且无法锚定 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 15 + 留空 95 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand62.csv` 15 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand62.csv` 与 `docs/hindex-expand62.md` 两文件，未改既有文件，未 build/commit/push。
