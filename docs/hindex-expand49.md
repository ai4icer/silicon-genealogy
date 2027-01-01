# h-index Expand49（2027-01-01）

基线 HEAD `747cc93`。口径全沿用 `docs/hindex-expand48.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批），限流未检索 0 人。
- 初报暂填 21 人，二次独立检索复核后按严格冲突口径剔除 5 人改留空，**最终填上 16 人，留空 94 人，限流 0 人，填充率 16/110≈14.5%**。
- 候选 score 29.0 → 0.6，战力排名 1,187 → 14,399，无 Top1000 候选。
- 未尝试且无 h 池 1,906 人（有战力分 112、score 空 1,794）。
- 基线 graph persons 21,111，图内已有 `h_index` 2,964 人；`data/hindex.csv` 主表 2,963 行（graph 比主表多 1 人，原因未在本子任务追查，如实披露）。本批并入后主表应为 2,963+16=2,979 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 448/1000（44.4%），本批无 Top1000 候选，并入后仍 448/1000。
- 来源分布（16 条）：exaly 7、alphaXiv 4、AD Scientific Index 2、Bohrium 1、官方机构页 2（Université Saint-Joseph de Beyrouth 官方页、University of New Mexico ECE 官方 CV PDF）。
- 输出 `data/hindex_expand49.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-01`，按候选序，16 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 16 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 10 | Hao Lo | 2 | Bohrium | University of Minnesota，64 citations，7 papers，48-node Ising solver/COBI；复核再现 UMN/64/h=2/7 |
| 11 | Luke R. Everson | 9 | exaly | 19 articles/583 citations，CorNET、NAND flash compute-in-memory；复核再现 19/583/h=9 |
| 14 | Mohammad Abdullah Al Shohel | 3 | AD Scientific Index | University of Minnesota Twin Cities，H-Index Total 3，i10 2，65 citations，electromigration/Blech；复核确认身份无冲突 |
| 16 | Vincenzo Petrolo | 1 | exaly | 6 articles，5 citations，ARCANE/Politecnico di Torino；复核确认锚点无冲突 |
| 22 | Yuhao Ju | 6 | exaly | 12 articles/101 citations，Mobile-PBR/Northwestern；复核确认 Northwestern VLSI/Jie Gu 锚点无冲突 |
| 31 | David Mallasen | 9 | alphaXiv | EPFL Embedded Systems Laboratory，297 citations，i10=9，posit arithmetic/PHEE wearables（公开源多作 David Mallasén Quintana）；复核再现 297/h=9/i10=9 |
| 35 | Shitij Avlani | 8 | exaly | 8 articles，292 citations，Sub-μWRComm、electro-quasistatic human body communication/Purdue；复核确认 Purdue ECE 身份无冲突 |
| 47 | Henrique Kawakami | 6 | AD Scientific Index | Intel，hardware security side-channel attacks，H-Index Total 6，i10 5，152 citations；复核确认 Intel/DAC 2024 Apple M1/M2 无冲突 |
| 64 | Yiğit Ertuğrul | 5 | exaly | 12 articles，42 citations，irregular phased arrays、beyond-100 GHz MIMO、Domino-Tiled Phased Arrays；复核确认 UGent/imec 合著圈无冲突 |
| 67 | Brandon Zink | 12 | exaly | 记录名 Brandon R Zink，24 articles，308 citations，SC-CRAM/MTJ-based CRAM/University of Minnesota；复核确认 UMN CRAM 团队无冲突 |
| 76 | Suvadeep Banerjee | 10 | exaly | 47 articles，374 citations，systolic-array functional safety、FHE compiler；复核确认 Intel Labs（2018–）、Georgia Tech PhD、DNN accelerator/hardware security 无冲突 |
| 79 | Utsav Sharma | 5 | alphaXiv | NYU，generative AI/ML for EDA、OpenROAD-Assistant、EDA Corpus，129 citations，i10=4；复核再现 129/h=5/i10=4 |
| 81 | Yang Lv | 21 | alphaXiv | University of Minnesota visiting researcher、SkyWater process development engineer、UMN EE PhD，2,409 citations，i10=34，CRAM/MTJ；复核再现 2,409/21/34；exaly 肝癌蛋白组同名 h=24 明确不用 |
| 94 | Nassim Fares | 21 | Université Saint-Joseph de Beyrouth 官方页 | 官方 Metrics h-index 21、citations 1,184；Saint Joseph University 与 antenna/biosensing 合作圈一致；复核再现 h=21/1,184 |
| 98 | Palkesh Jain | 15 | alphaXiv | Qualcomm affiliation，thermal analysis/power delivery/reliability，67 papers，1,761 citations，i10=26，ThermEDGe/IREDGe；复核再现 67/1,761/15/26 |
| 104 | Christos G. Christodoulou | 52 | University of New Mexico ECE 官方 CV PDF | Distinguished Professor of ECE，Summary Statistics h-index 52、i10 227、citations 13,453（February 2026，Google Scholar search），smart/reconfigurable antennas；复核再现同一 CV 数值 |

## 复核剔除改留空 5 人（计入留空 94）

- #84 Alberto A. Del Barrio：复核剔除：exaly h=18（82 publications，1.1K citations，UCM computer architecture/arithmetic/quantum 锚点一致）vs ScienceDirect/Scopus h=17（Scopus ID 24758151800），数值冲突。
- #88 Enrico Maciiy：图内拼写变体，公开源 Enrico Macii，Politecnico di Torino full professor；Research.com 仅学科 D-Index 52 非普通 h 字段，另仅 2019 旧值 h=44 过时不用。
- #89 Fatima Asadallah：复核剔除：exaly 全量 24/391/h=8（AUB EMpact Lab、antenna/EM sensing/glucose 锚点一致）vs 同行评审子集 7/298/h=5，子集/全量冲突。
- #92 Manuel Prieto-Matias：复核剔除：exaly h=17（71/801，PERCIVAL posit RISC-V/UCM 锚点一致）vs UCM ArTeCS 页 Google Scholar h=24/i10=57/2,176 citations，冲突大。
- #102 Batoul Dia：复核剔除：exaly 9 peer-reviewed/361/h=7（AUB、diabetes/EM glucose monitoring 锚点一致）vs 另一 exaly 镜像/子集 8/378/h=8，数值冲突。

## 留空

以下 94 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Nibedita Karmokar | 1187 | 29.0 | UMN capacitor-array/DAC 锚点确认，无 h 可见 |
| 2 | Arvind K. Sharma | 1271 | 27.4 | UMN ALIGN/analog layout 确认，无 h |
| 3 | Jitesh Poojary | 1531 | 23.1 | UMN mixed-signal ML/ALIGN 确认，无 h |
| 4 | Ramprasath S | 2452 | 15.3 | alphaXiv IIT Madras 27 papers/COmPOSER，摘要无 h 数值 |
| 5 | William Moy | 2545 | 15.0 | UMN Ising 确认，无 h |
| 6 | Sudipta Mondal | 2726 | 14.0 | GNNIE/UMN 确认；alphaXiv 混入量子物理疑合并，无 h |
| 7 | Subhadip Ghosh | 3206 | 12.0 | UMN COmPOSER 仅会议索引；可见 exaly h=22/35 为植物修复/化学纳米机器人同名者 |
| 8 | Yishuang Lin | 3224 | 12.0 | Texas A&M analog placement 确认，无 h |
| 9 | Tonmoy Dhar | 3309 | 11.5 | UMN ALIGN 确认；alphaXiv 17 papers 无 h |
| 12 | Emad Haque | 3965 | 9.5 | ASU/UMN heterogeneous-integration EDA 确认，无 h |
| 13 | Farhana Sharmin Snigdha | 5028 | 7.0 | UMN SeFAct2 确认，无 h |
| 15 | Ran Krichman | 5264 | 7.0 | RFIC 2026 N-Path LNA 确认，无作者 h |
| 17 | Steven M. Burns | 5521 | 6.6 | Intel ALIGN/analog layout 确认，无 h |
| 18 | Hangyu Zhang | 6307 | 5.1 | UMN global placement 确认；可见 AD h=21 为大连理工大学生物材料同名者 |
| 19 | Ibrahim Ahmed | 6758 | 5.0 | UMN/Apple Ising 确认，常见名，无锚点匹配 h |
| 20 | Olympia Axelou | 6898 | 5.0 | University of Thessaly electromigration 确认；exaly 子集 h=1 与全文档 h=3 冲突 |
| 21 | Wenjing Jiang | 7030 | 5.0 | UMN AIG timing 确认；聚合记录混入其他方向同名者，无 h |
| 23 | Zamshed I. Chowdhury | 7125 | 5.0 | UMN computing-in-memory 确认；可见 h 属合著者 |
| 24 | Parijat Mukherjee | 7794 | 3.6 | Intel ALIGN 确认；alphaXiv 28 papers 无 h |
| 25 | Flavia Guella | 8002 | 3.5 | Politecnico di Torino ARCANE/RISC-V 确认，无 h |
| 26 | Pragnya Nalla | 8225 | 3.5 | UMN chiplet/HISIM 确认；alphaXiv 12 papers 无 h |
| 27 | Surya Srikar Peri | 8297 | 3.5 | UMN COmPOSER 确认，无 h |
| 28 | Yuji Gendai | 8405 | 3.5 | THine QPSK receiver 确认，无 h |
| 29 | Ali Akbari | 8494 | 3.0 | Texas A&M wearable/locomotion 确认；可见 h=18/16 为机器人 Aliakbar Akbari 同名者 |
| 30 | Cheng Guo | 8629 | 3.0 | ASU Chiplet-NAS 确认；可见 h=29/19/5 为云安全/ML 同名者 |
| 32 | Hanzhao Yu | 8851 | 3.0 | UMN Ising 确认；可见 h 只属合著者 Hao Lo |
| 33 | John Moy | 9026 | 3.0 | 1,968-node ring-oscillator Ising 确认，无 h |
| 34 | Po-wei Chiu | 9367 | 3.0 | UMN/Apple Ising 与 serial-link 确认，无 h |
| 36 | Endalk Y. Gebru | 9983 | 2.5 | UMN OTA/COmPOSER 确认，无 h |
| 37 | Hüsrev Cilasun | 10022 | 2.5 | UMN CRAM/Ising、Micron 确认；alphaXiv 35 papers 无 h 数值 |
| 38 | Jin Yan | 10042 | 2.5 | Google DeepMind AIG timing 确认；可见 h 属 Hao Yan、Yaochu Jin 等同名/近名者 |
| 39 | Nestor Evmorfopoulos | 10095 | 2.5 | University of Thessaly electromigration 确认，无 h |
| 40 | Yanqing Zhang | 10184 | 2.5 | NVIDIA MAVIREC/GRANNITE 确认；alphaXiv 35 papers 无 h |
| 41 | Abhishek Chakraborty | 10299 | 2.1 | Intel power side-channel 确认；alphaXiv 44 papers 混入 transmon/GaN 疑合并且无 h |
| 42 | Akifumi Kasarnatsu | 10311 | 2.1 | 图内拼写变体，公开源 Akifumi Kasamatsu；THine/NICT/Hiroshima 确认，无 h |
| 43 | Chetan Choppali Sudarshan | 10520 | 2.1 | ASU ECO-CHIP/CarbonPATH 确认，无 h |
| 44 | Divya Yogi | 10641 | 2.1 | ALIGN/heterogeneous-integration 确认，无本人 h |
| 45 | Endalk Y Gebru | 10680 | 2.1 | 与 #36 疑同一人变体节点，单独留空，无 h |
| 46 | Guido Masera | 10780 | 2.1 | Politecnico di Torino professor、ARCANE/NTT 确认，无 h 数值 |
| 48 | Igor Chervatyuk | 10937 | 2.1 | Intel security researcher、Apple M1/M2 side-channel 确认，无 h |
| 49 | Maurizio Martina | 11397 | 2.1 | Politecnico di Torino professor、ARCANE/NTT 确认，无 h 数值 |
| 50 | Michele Caon | 11428 | 2.1 | Politecnico di Torino/EPFL ARCANE 确认，无 h |
| 51 | Minoru Fujishlrna | 11470 | 2.1 | 图内拼写变体，公开源 Minoru Fujishima；Hiroshima terahertz CMOS 确认，无 h 数值 |
| 52 | Natan Ershengoren | 11519 | 2.1 | Tel Aviv University phase shifter/RFIC 2026 确认；可见 h 属合著者 Eran Socher |
| 53 | Nave Sharvit | 11522 | 2.1 | RFIC 2026 N-Path LNA 确认，无本人 h |
| 54 | Oded Tal | 11574 | 2.1 | RFIC 2026 确认；多为 CEO/医学/土地局同名者，无锚点匹配 h |
| 55 | Oren E. Avraham | 11581 | 2.1 | 公开源多作 Oren Avraham，RFIC 2026 确认，无 h |
| 56 | Sarit Zur | 11770 | 2.1 | RFIC 2026 N-Path LNA 确认，无 h |
| 57 | Satoshi Tanaka | 11772 | 2.1 | Hiroshima terahertz/phased-array 确认；alphaXiv h=78/2,115 papers 为 Ritsumeikan 文化遗产可视化同名合并，不用 |
| 58 | Shuhei Arnakawa | 11864 | 2.1 | 图内拼写变体，公开源 Shuhei Amakawa；Hiroshima terahertz CMOS 确认，无 h 数值 |
| 59 | Sosina A Berhan | 11896 | 2.1 | UMN COmPOSER 确认，无本人作者指标页/h |
| 60 | Thais Moreira Hamasaki | 11994 | 2.1 | Intel STORM/Apple M1/M2 side-channel 确认，无 h |
| 61 | Uri Grosglik | 12056 | 2.1 | 公开源 Uri Grosglick，RFIC 2026 确认，无 h |
| 62 | Wenbin Xu | 12122 | 2.1 | Texas A&M ALIGN 确认；聚合混入 CV/医学同名者，无锚点匹配 h |
| 63 | Qiliang Li | 12549 | 2.0 | 图内 erasure-coding/storage 合著圈；可见 h=29/44/40 为 Peking University/GMU 传感器与宽禁带半导体同名者，锚点不符 |
| 65 | S Ramprasath | 12585 | 1.8 | 与 #4 疑同一人变体节点；IIT Madras/UMN COmPOSER 确认，alphaXiv 27 papers 无 h，单独留空 |
| 66 | Austin Rovinski | 12659 | 1.5 | NYU ECE、OpenROAD/EDA 确认；alphaXiv 31 papers 无 h 数值 |
| 68 | Donghao Fang | 12799 | 1.5 | Texas A&M placement/SysMix 确认，无 h；医学同名者不用 |
| 69 | George Floros | 12863 | 1.5 | University of Thessaly/Trinity College Dublin electromigration 确认，无 h |
| 70 | George Stamoulis | 12864 | 1.5 | University of Thessaly 确认；exaly h=14（87/682）与官方页 over 250 papers/over 2,900 citations 严重不符，疑碎片/错配 |
| 71 | Jian-Ping Wang | 13009 | 1.5 | University of Minnesota spintronics/CRAM 确认，无 h 数值 |
| 72 | Masoud Zabihi | 13199 | 1.5 | UMN CRAM 确认，无 h |
| 73 | Ramesh Hajiani | 13341 | 1.5 | 图内拼写变体，公开源 Ramesh Harjani；UMN E. F. Johnson Professor、ALIGN 确认；仅 2020 旧报道 Google Scholar h=37/5,215 citations，过时不用 |
| 74 | Salonik Resch | 13388 | 1.5 | UMN CRAM/H-CRAM 确认，无 h |
| 75 | Steven Burns | 13474 | 1.5 | 与 #17 疑同一人变体节点；Intel ALIGN 确认，exaly 仅 1 article/3 citations/h=1 为碎片 |
| 77 | Thanh Viet Dinh | 13501 | 1.5 | 图内 NXP RF SOI/VLSI Symposium；exaly h=8 为越南电力系统/可再生能源同名者，锚点不符 |
| 78 | Ulya R. Karpuzcu | 13533 | 1.5 | University of Minnesota ECE professor、CRAM/Ising 确认，无 h 数值 |
| 80 | Vipul Ahuja | 13542 | 1.5 | Qualcomm Technologies India、ThermEDGe/IREDGe 确认，无本人 h |
| 82 | Yaotian Liu | 13635 | 1.5 | Arizona State University PhD、Arborist/MICRO 2026 确认，无 h；物理同名者不用 |
| 83 | Liangliang Xu | 13799 | 1.0 | USTC/Xidian erasure coding、SelectiveEC、MicroEC 确认，无 h；Auburn 同名者不用 |
| 84 | Alberto A. Del Barrio | 13842 | 0.9 | 复核剔除：exaly h=18（82 publications，1.1K citations，UCM computer architecture/arithmetic/quantum 锚点一致）vs ScienceDirect/Scopus h=17（Scopus ID 24758151800），数值冲突 |
| 85 | Anton A. Sorokin | 13858 | 0.9 | 无锚点匹配作者指标页，多同名者，无 h |
| 86 | Ashwath Prabhu | 13862 | 0.9 | Qualcomm Technologies India、thermal/IR drop 确认，无本人 h；可见 h=15 属合著者 Palkesh Jain |
| 87 | Dania Chelala | 13914 | 0.9 | 图内 Saint Joseph University antenna/biosensing 合作圈；检索主要返回黎巴嫩肾内科同名者，无锚点匹配 h |
| 88 | Enrico Maciiy | 13936 | 0.9 | 图内拼写变体，公开源 Enrico Macii，Politecnico di Torino full professor；Research.com 仅学科 D-Index 52 非普通 h 字段，另仅 2019 旧值 h=44 过时不用 |
| 89 | Fatima Asadallah | 13947 | 0.9 | 复核剔除：exaly 全量 24/391/h=8（AUB EMpact Lab、antenna/EM sensing/glucose 锚点一致）vs 同行评审子集 7/298/h=5，子集/全量冲突 |
| 90 | Luca Gandolfi | 14065 | 0.9 | STMicroelectronics digital HW designer、TinyML/sensor DSP 确认，无 h |
| 91 | Lung-Sheng Tsai | 14072 | 0.9 | MediaTek/HFI Innovation wireless patents 确认，无 h |
| 92 | Manuel Prieto-Matias | 14079 | 0.9 | 复核剔除：exaly h=17（71/801，PERCIVAL posit RISC-V/UCM 锚点一致）vs UCM ArTeCS 页 Google Scholar h=24/i10=57/2,176 citations，冲突大 |
| 93 | Min Jae Jung | 14103 | 0.9 | 图内 KAIST EV-drone hybrid delivery（TVT 2023）；exaly Minjae Jung h=6 为 140-GHz phased array，身份不符；另有 KAIST battery、AI 同名者不用 |
| 95 | Nikhil Kumar Cherukuri | 14119 | 0.9 | University of Minnesota doctoral student、HISIM 2.0 确认，无 h |
| 96 | Nikhil Patil | 14120 | 0.9 | Qualcomm Technologies India、thermal/IR drop 确认，无本人 h；可见 h=15 属合著者 Palkesh Jain |
| 97 | Nikos Deligiannis | 14122 | 0.9 | Vrije Universiteit Brussel/imec professor、signal processing/explainable AI 确认，无本人 h 数值；可见 h=7 属合著者 |
| 99 | Pei-Kai Liao | 14130 | 0.9 | MediaTek/HFI Innovation wireless patents 确认，无 h |
| 100 | Rui Xue | 14168 | 0.9 | 常见名；ScienceDirect h=20 为北京药理毒理、exaly h=24 等为其他方向同名者，无锚点匹配 h |
| 101 | Yu-Wei Tsai | 14288 | 0.9 | 多牙科、兽医、地热、光电同名者，无锚点匹配 h |
| 102 | Batoul Dia | 14333 | 0.6 | 复核剔除：exaly 9 peer-reviewed/361/h=7（AUB、diabetes/EM glucose monitoring 锚点一致）vs 另一 exaly 镜像/子集 8/378/h=8，数值冲突 |
| 103 | Chi-Hung Wu | 14341 | 0.6 | National Sun Yat-sen University RIS/MIMO-OFDM 确认，无本人 h；exaly h=46/30 为 Chih-Hsiung Wu、Chieh-Hsi Wu，非本人 |
| 105 | E. Ardelean | 14347 | 0.6 | 图内仅首字母；antenna 合作者提示 Emil Ardelean（University of New Mexico/AFRL 圈），无锚点匹配 h 数值 |
| 106 | Jingnan Jia | 14363 | 0.6 | 图内 Huazhong University of Science and Technology learned key-value store/FINEdex（TKDE 2024）；alphaXiv h=7 为 Leiden University Medical Center 医学影像同名者，身份不符 |
| 107 | Kai-Kit Wong | 14367 | 0.6 | University College London chair professor、wireless/6G/fluid antenna 确认；Research.com 摘要未显示数值，无 h |
| 108 | Maxim Rykunov | 14378 | 0.6 | imec radar/Newcastle asynchronous systems 确认，无 h |
| 109 | Min Lyu | 14380 | 0.6 | University of Science and Technology of China erasure coding、SelectiveEC 确认，无 h |
| 110 | Steven A. Lane | 14399 | 0.6 | U.S. Air Force Research Laboratory、reconfigurable antennas/spacecraft structures 确认，无 h |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 16 人全部完成二次独立检索复核。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 16 + 留空 94 + 限流 0 = 110，与候选一一对应。
- `data/hindex_expand49.csv` 16 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-01`。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

