# h-index Expand60（2027-01-02）

基线 HEAD `aed3eb1`。口径全沿用 `docs/hindex-expand59.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（共 160 次检索：四子批 149 次、汇总复查 11 次；`browser.open` 打开核对 18 次不计入检索次数），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 11 人，留空 99 人，限流未检索 0 人，填充率 11/110=10.0%**（上轮 4/110=3.6%；本轮候选以 2D 材料新论文作者与 JKU 信号处理作者为主，其中多位资深学者，判据未降）。汇总复查 11 人全部再现原值（Kah-Wee Ang 52、Stefan Baumgartner 4、Guoyun Gao 23、Heng Xiang 13、Oliver Ploder 7、Sean Li 92、Xuanyao Fong 34、Chuanhong Jin 74、Gergő Bognár 8、David Mcgloin 41、Jianru Xue 37），无剔除。
- 候选构成：102 人有 score（最高 Oliver Lang 20.5、战力第 1,829 名，本批无 Top1000 候选；最低有分 score 0.6、战力第 15,121 名），score 空 8 人为 EPFL 师承端点（导师/学位机构/年份为锚点）。
- 未尝试且无 h 池 2,450 人（有 score 102 人、score 空 2,348 人）；本批后余 2,340 人（有 score 0 人、score 空 2,340 人）。注：池较 Expand59 汇报的批后 2,274 人多 176 人，系 Expand59 论文入图新增学者（graph persons 22,694→22,871）所致。
- 基线 graph persons 22,871，图内已有 `h_index` 3,064 人；`data/hindex.csv` 主表 3,063 行（graph 比主表多 1 人，沿历批披露，原因未在本子任务追查）。本批已备份主表后追加 11 行，主表 3,063+11=3,074 行（备份在 hidden 目录 `expand60-hindex/hindex.csv.bak-expand60`）。
- Top1000 覆盖：当前 graph 450/1000（45.0%，与 Expand59 并入后一致），本批无 Top1000 候选，并入后仍 450/1000，距 80% 判据还差 350 人。
- 来源分布（11 条）：exaly 5、alphaXiv 6。
- 输出 `data/hindex_expand60.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，11 行）；已追加 `data/hindex.csv`。
- 未改 graph/stats/README/STATE，未 build，未 commit/push，未碰并行批次文件（advisor/bios/papers/corresponding 等）。

## 填上 11 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 8 | Kah-Wee Ang | 52 | exaly | exaly caution: NUS ECE教授,清单含图内三锚点(Wafer-Scale Two-Channel MoS2 FETs/Spiking SNN-in-Logic/Wafer-Scale Low-Power 2D CFET),打开核对234篇h52,二次检索复现52(旧快照50已过时)；汇总复查再现 h=52。 |
| 10 | Stefan Baumgartner | 4 | alphaXiv | alphaXiv caution: JKU信号处理/ML通信,档案含图内两锚点(Efficient Majority Voting/Neural Network UW-OFDM),打开核对12篇h4,二次检索复现h4；汇总复查再现 h=4。 |
| 20 | Guoyun Gao | 23 | alphaXiv | alphaXiv caution: HKU EEE,2D材料存储/神经形态方向与图内MoS2 eDRAM/RRAM锚点一致,档案含MoS2 Flash CAM等作,打开核对h23,二次检索复现h23；汇总复查再现 h=23。 |
| 33 | Heng Xiang | 13 | exaly | exaly caution: 自动聚合口径；20篇/384引，列表含锚点Nature Electronics 2026 spiking-in-logic及多篇NUS铁电/MoS2代表作，方向与锚点一致，二次检索同值13；汇总复查再现 h=13。 |
| 40 | Oliver Ploder | 7 | alphaXiv | alphaXiv caution: 自动聚合口径；JKU Linz信号处理研究所，4G/5G收发机自干扰/非线性失真抵消方向与锚点一致，17篇/92引，二次检索同值7；汇总复查再现 h=7。 |
| 44 | Sean Li | 92 | alphaXiv | alphaXiv caution: 自动聚合口径；UNSW材料科学与工程、电子陶瓷/纳米材料方向与锚点2D CFET作者单位一致，580篇/32753引，二次检索同值92；汇总复查再现 h=92。 |
| 47 | Xuanyao Fong | 34 | alphaXiv | alphaXiv caution: 自动聚合口径；NUS助理教授，自旋电子/STT-MRAM/VLSI方向与锚点一致，160篇/4535引，二次检索同值34；汇总复查再现 h=34。 |
| 52 | Chuanhong Jin | 74 | exaly | exaly caution: 自动聚合口径；浙江大学2D材料方向，274篇/30638引，列表第11条即锚点VLSI 2026 MoS2 nanosheet FET，二次检索同值74；汇总复查再现 h=74。 |
| 62 | Gergő Bognár | 8 | alphaXiv | alphaXiv caution: ELTE numerical analysis / ex-JKU Institute of Signal Processing, profile lists anchor paper Neural Network Approaches for Data Estimation in Unique Word OFDM Systems, h=8 opened and verified, second search reproduced h=8；汇总复查再现 h=8。 |
| 88 | David Mcgloin | 41 | exaly | exaly 作者页，caution：单一公开来源，二次独立检索复核一致、无冲突值；锚点匹配说明：档案含 2021 TAP 锚点论文《3-D Printed All-Dielectric Dual-Band Broadband Reflectarray With a Large Frequency Ratio》，164 篇/8170 引用，机构 University of Aberdeen、光学/THz 波束成形方向与图内锚点一致，已打开来源页核对 h=41；汇总复查再现 h=41。 |
| 90 | Jianru Xue | 37 | exaly | exaly 作者出版物清单 PDF（版本 2027-01-01，数据库快照 2026-12-18），caution：单一公开来源，二次独立检索确认西安交通大学人工智能与机器人研究所身份、无冲突 h 值；锚点匹配说明：220 篇/6507 引用，代表作含 DADA、交通意外检测与预测、自动驾驶轨迹预测，与图内自动驾驶感知锚点方向一致，已打开来源页核对 h=37；汇总复查再现 h=37。 |

## 留空

以下 99 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Oliver Lang | 1829 | 20.5 | JKU Linz雷达锚点一致,但无可见h的本人档案 |
| 2 | Lingqi Li | 2374 | 16.5 | NUS博士生锚点一致,无h档案 |
| 3 | Ni Yang | 3036 | 13.0 | 常见名,无锚点一致h档案 |
| 4 | Haofei Zheng | 3271 | 12.0 | 无锚点一致h档案 |
| 5 | Thomas Paireder | 3552 | 10.9 | JKU锚点一致,无h档案 |
| 6 | Matthias Wagner | 3740 | 10.1 | 常见名,无锚点一致h档案 |
| 7 | Rui Qiu | 3949 | 10.0 | 无本人h档案,同名干扰 |
| 9 | Wanqing Meng | 4676 | 8.1 | NUS锚点一致,无本人h档案 |
| 11 | Fei Xue | 5215 | 7.0 | 可见h为同名他人(相场/催化方向),与KAUST锚点不符 |
| 12 | Jing Chen | 5292 | 7.0 | 极常见名,无锚点一致h档案 |
| 13 | Michael Gerstmair | 5392 | 7.0 | 无本人h档案 |
| 14 | Stefan Trampitsch | 5522 | 7.0 | JKU/Intel锚点一致,无h档案 |
| 15 | Christian Motz | 5770 | 6.5 | exaly PDF同页h5/h7双口径且为2025-02旧版,冲突留空 |
| 16 | Fangyuan Zheng | 5976 | 6.0 | 可见h7为环境工程同名者,与HKU锚点不符 |
| 17 | Yi Wan | 6179 | 6.0 | 无本人h档案,Bohrium同名混杂 |
| 18 | Dongzhi Chi | 6505 | 5.1 | Research.com页无h数值可见,exaly无本人档案 |
| 19 | Mingxi Chen | 6650 | 5.1 | A*STAR锚点一致,无h档案 |
| 21 | Christian Hofbauer | 7407 | 4.8 | alphaXiv档案锚点一致但检索结果无h数值可见 |
| 22 | Michael Lunglmayr | 8065 | 3.6 | JKU锚点一致,无h档案 |
| 23 | Alexander Melzer | 8191 | 3.5 | 仅见合作者h,无本人h档案 |
| 24 | Michael Kalcher | 8475 | 3.5 | Intel/Graz锚点一致,无h档案 |
| 25 | Tingting Gao | 8614 | 3.5 | Bohrium h6为长春应化所同名者,与PolyU WSe2锚点不符 |
| 26 | Chengdong Yao | 8949 | 3.0 | NUS锚点一致,无h档案 |
| 27 | Dong-Keun Ki | 9060 | 3.0 | 数值冲突:机构页WoS h22 vs AD Scientific Index h25 |
| 28 | Dongsheng Zuo | 9065 | 3.0 | 可见档案为EDA方向同名者,无锚点一致h |
| 29 | Geng-Chiau Liang | 9131 | 3.0 | h数值仅见于AD合作者列表片段，打开来源页不可见，无法核对 |
| 30 | Hangming Zhang | 9190 | 3.0 | 未检索到可锚定本人的h数值 |
| 31 | Hao Jiang | 9198 | 3.0 | 常见名多机构同名，未检索到与锚点一致的h数值 |
| 32 | Haomin Liu | 9201 | 3.0 | 未检索到可锚定本人的h数值，同名混杂 |
| 34 | Ji Zhang | 9333 | 3.0 | 常见名同名众多，检索到的h属其他领域同名者 |
| 35 | Jiali Huo | 9342 | 3.0 | 未检索到h数值 |
| 36 | Jianze Wang | 9356 | 3.0 | Bohrium仅10引/h=1，与其代表作引用明显不符，疑碎片档案 |
| 37 | Jing Gao | 9374 | 3.0 | Bohrium档案机构为南开医学院，与NUS锚点不符，疑合并档案 |
| 38 | Jing-Kai Huang | 9375 | 3.0 | Bohrium h=35与CityUHK Scopus h=37数值冲突 |
| 39 | Mayeul Jeannin | 9594 | 3.0 | 未检索到h数值 |
| 41 | Pak San Yip | 9721 | 3.0 | 未检索到h数值 |
| 42 | Peiyi He | 9744 | 3.0 | 未检索到可锚定本人的h数值 |
| 43 | Pengfei Yang | 9747 | 3.0 | 常见名，未检索到与NUS锚点一致的h数值 |
| 45 | Vita Pi-Ho Hu | 10092 | 3.0 | exaly仅42篇/670引，与其100+篇自述不符，疑碎片档案 |
| 46 | Wanying Li | 10105 | 3.0 | 未检索到可锚定本人的h数值 |
| 48 | Yu-Chieh Chien | 10263 | 3.0 | 未检索到h数值 |
| 49 | Yu-Ming Chang | 10266 | 3.0 | 常见名同名混杂，未检索到可锚定的h数值 |
| 50 | Yunwei Tong | 10294 | 3.0 | 未检索到h数值 |
| 51 | Zhiyuan Du | 10338 | 3.0 | 未检索到可锚定本人的h数值 |
| 53 | Daniel Gruber | 11076 | 2.1 | 常见名，未检索到与RF-DAC锚点一致的h数值 |
| 54 | Dharmaraj Periyanagounder | 11109 | 2.1 | 未检索到h数值 |
| 55 | Gengchiau Liang | 11242 | 2.1 | 与#29同一人不同拼写；h数值仅见合作者列表片段，打开页不可见 |
| 56 | Harald Enzinger | 11324 | 2.1 | exaly两份清单数值冲突（11篇h8与2篇碎片h2），且未含锚点论文，碎片留空 |
| 57 | Jr-Hau He | 11630 | 2.1 | 锚点一致但数值冲突：exaly h94、CityU Scopus h99、AD h108，冲突留空 |
| 58 | Sujuan Ding | 12430 | 2.1 | 仅见MoS2相关论文记录，无本人h档案 |
| 59 | Yang Chai | 12767 | 2.1 | PolyU Scholars Hub打开未渲染h数值；可见h72为2024年奖项页过时数值，另见h71，冲突/过时留空 |
| 60 | Yi-Hsin Tu | 12799 | 2.1 | 仅见TMD/拓扑材料论文记录，无本人h档案 |
| 61 | Ziming Fu | 13032 | 2.1 | 未检出与锚点一致的本人h档案 |
| 63 | Silvester Sadjina | 14057 | 1.5 | JKU/Intel LTE锚点一致，但无显示h的本人档案 |
| 64 | Yuntao Du | 14455 | 1.0 | 同名多人（Purdue/Shandong等），哈工大SAR锚点本人无h档案 |
| 65 | Abduelkadir Eryildirim | 14461 | 0.9 | 仅见汽车雷达论文/专利记录，无h档案 |
| 66 | Andre Roger | 14475 | 0.9 | Infineon雷达锚点一致，但无h档案 |
| 67 | Andreas Schwarz | 14478 | 0.9 | 常见名，Infineon Linz ADC锚点本人无h档案 |
| 68 | Chenchen Yan | 14518 | 0.9 | 未检出与SNN锚点一致的本人h档案 |
| 69 | Christina Auer | 14531 | 0.9 | JKU LTE锚点一致，但无本人h档案（可见h为合作者） |
| 70 | Dian Nugraha | 14551 | 0.9 | 可见h29为地震学同名者，Infineon雷达锚点本人无h档案 |
| 71 | Esmaeil K. Ghafi | 14570 | 0.9 | JKU ADC/雷达锚点一致，但无本人h档案 |
| 72 | Farhan Bin Khalid | 14579 | 0.9 | Infineon雷达锚点一致，但无h档案 |
| 73 | Harald Pretl | 14613 | 0.9 | JKU教授锚点一致，但两轮检索无显示h的本人档案 |
| 74 | Jie Lu | 14654 | 0.9 | 常见名，spike transformer锚点未锁定可核h档案 |
| 75 | Lijun Guo | 14705 | 0.9 | 宁波大学SNN锚点一致，但无本人h档案 |
| 76 | Longrun Xu | 14711 | 0.9 | 未检出与锚点一致的本人h档案 |
| 77 | Luca Marcaccioli | 14715 | 0.9 | Perugia微波锚点一致，但无本人h档案 |
| 78 | Moritz Tockner | 14768 | 0.9 | JKU OFDM锚点一致，但无h档案 |
| 79 | Pengjiang Qian | 14788 | 0.9 | 江南大学锚点一致，但无显示h的本人档案（exaly为Peng-Cheng Qian不同人） |
| 80 | Roberto Sorrentino | 14815 | 0.9 | 锚点一致但数值冲突：exaly h36与Research.com h43，冲突留空 |
| 81 | Simon Achatz | 14861 | 0.9 | Infineon雷达锚点一致，但无h档案 |
| 82 | Simon Dorrer | 14862 | 0.9 | JKU线性度监测锚点一致，但无h档案 |
| 83 | Simone Montori | 14865 | 0.9 | 两次检索未找到与锚点匹配的 h 来源（Simone Montano 为不同人） |
| 84 | Thomas Wagner | 14889 | 0.9 | 同名档案多为他人（大气化学等），与 JKU 雷达信号处理锚点不符，无匹配 h 来源 |
| 85 | Xiaochen Bo | 14916 | 0.9 | 两次检索未找到可见 h 值的匹配档案 |
| 86 | Zhao-Xu Yang | 14979 | 0.9 | 确认西安交大航天学院身份但未找到匹配 h 来源，其余同名为不同人 |
| 87 | Changyun Wen | 15011 | 0.6 | 多源数值冲突（91/92/99/103）且 exaly 值过时，留空 |
| 89 | Guorui Cheng | 15030 | 0.6 | 两次检索确认哈工大身份但未找到 h 来源 |
| 91 | Jianwu Fang | 15038 | 0.6 | 两次检索未找到可见 h 值（alphaXiv 档案无 h 数值） |
| 92 | Jin Long | 15040 | 0.6 | 常见名，两次检索未找到与天线锚点匹配的 h 档案 |
| 93 | Lingzhong Meng | 15053 | 0.6 | Bohrium 档案引用碎片化（34 篇仅 23 引用、h=2 明显低估），留空 |
| 94 | Shufang Li | 15083 | 0.6 | exaly 档案疑合并/碎片且过时（2025-02 版），锚点论文未确认 |
| 95 | Wen-An Zhang | 15096 | 0.6 | exaly 检索值 h=30 与打开页 h=49 冲突且含无关学科，疑合并档案 |
| 96 | Xinmin Lian | 15104 | 0.6 | Scopus h=6 档案打开后无姓名显示，身份无法确认 |
| 97 | Yifang Chen | 15109 | 0.6 | 未找到匹配 h 来源 |
| 98 | Yunzhi Xue | 15114 | 0.6 | 未找到匹配 h 来源 |
| 99 | Yushi Chen | 15115 | 0.6 | 两次检索确认哈工大教授身份但无可见 h 值，近名档案为不同人 |
| 100 | Zepeng Wu | 15116 | 0.6 | 未找到匹配 h 来源 |
| 101 | Zhili Zhang | 15120 | 0.6 | 未找到匹配 h 来源（Zhi-Hui Zhang 为不同人） |
| 102 | Zhiming Ding | 15121 | 0.6 | 未找到匹配 h 来源 |
| 103 | Achille Nicoletti | 15213 | — | 确认 EPFL/Karimi 2018 身份但未找到 h 来源 |
| 104 | Adrian Benjamin Chaplin | 15250 | — | 确认 EPFL/Dyson 2007 身份但未找到本人 h 来源 |
| 105 | Adriana Budura | 15259 | — | Bohrium 档案内部不一致（6 篇却 h=7），碎片/合并存疑 |
| 106 | Afsaneh Asaei | 15267 | — | 确认 EPFL/Bourlard 2013 身份但未找到 h 来源 |
| 107 | Agnès Just | 15268 | — | 确认 EPFL/Bourlard 2006 名单但未找到 h 来源 |
| 108 | Ajay Tanwani | 15295 | — | 确认 EPFL/Bourlard 2018 身份但未找到 h 来源 |
| 109 | Akshath Raghu Shetty | 15302 | — | 确认 EPFL/Forró 2012 身份但未找到 h 来源 |
| 110 | Aleksandar Dragojevic | 15344 | — | 确认 EPFL/Guerraoui 2012 身份但未找到 h 来源 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 11 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 11 + 留空 99 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand60.csv` 11 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- `data/hindex.csv` 追加前已备份至 hidden 目录 `expand60-hindex/hindex.csv.bak-expand60`；追加后数据行 3,074=3,063+11，全表姓名无重复。
- 未改 graph/stats/README/STATE，未 build，未 commit/push，未碰并行批次文件。
