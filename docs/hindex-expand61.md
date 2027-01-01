# h-index Expand61（2027-01-02）

基线 HEAD `4209c3b`（Expand60 已并入）。口径沿用 `docs/hindex-expand60.md`：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名/存根名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（四子批实际检索 147 次：A38+B39+C38+D32，C 子批另有 3 次多人合并检索按人归属计 searches 合计 44；汇总复查 7 次；`browser.open` 打开核对实际 7 次），限流未检索 0 人，全程未遇 429。
- **最终填上 6 人，留空 104 人，填充率 6/110=5.5%**（上轮 11/110=10.0%）。本批候选以 Expand60 新入图的 PLL 存根名/缩写名/单篇作者为主，多数无法锚定或无可见 h 档案，判据未降。汇总复查剔除 1 人：#18 Sim, JY exaly h=32 与 ScienceDirect/Scopus h=37 数值冲突，改留空；其余填上者再现原值（Jussi 26、Çağil/Çağıl Köroğlu 11、Renat 22、Mario Stipčević 41；Miloš A. Popović 汇总检索未再现 exaly 数值页但 BU 身份/锚点方向确认、无冲突值，保留子批打开核对的 h=37，同名 Milos R. Popovic 为 Toronto 康复方向不同人、exaly 档案 id 不同）。
- 候选构成：110 人全有 score（最高 Jiaxin Liu (UT Austin) 47.1、战力第 593 名，为本批唯一 Top1000 候选，留空；最低 score 见留空表末行）。
- 未尝试且无 h 池 2,630 人（有 score 152 人、score 空 2,478 人）；本批后余 2,520 人（有 score 42 人、score 空 2,478 人）。注：池较 Expand60 汇报的批后 2,340 人多，系 Expand60 论文入图新增学者（persons 22,871→23,012）及新入图存根名带 score 所致。
- 基线 graph persons 23,012，图内已有 `h_index` 3,075 人；`data/hindex.csv` 主表 3,074 行数据（graph 比主表多 1 人，沿历批披露）。本子任务只读 repo，未追加主表、未改 graph/stats，未 build，未 commit/push。
- Top1000 覆盖：当前 graph 450/1000（45.0%），本批唯一 Top1000 候选未填，并入后仍 450/1000，距 80% 判据还差 350 人；Top1000 增量 0。
- 来源分布（6 条）：exaly 5、alphaXiv 1。其中 #20/#21 为同一人拼写变体重复节点同源填充，建议主线后续合并两节点。
- 输出 `hindex_expand61.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，6 行），存 hidden 目录待主线并入。

## 填上 6 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 3 | Jussi | 26 | exaly | caution: graph name is stub 'Jussi' only; identified as Jussi Ryynänen (Aalto) by exact representative-paper anchors in opened exaly list (1.2-6.4GHz clock generator, 0.3-8.5GHz digital period synthesis, all-digital PLL frequency synthesizer, 65nm wideband RF synthesizers, 2.4GHz all-digital PLL); exaly 219 pubs/3143 citations, h=26, reproduced in second independent search; caution: exaly-derived metric, not Google Scholar.；汇总复查再现/确认 h=26。 |
| 20 | Çağil Köroğlu | 11 | exaly | caution: duplicate spelling node of #21 (same person, Cagil/Çağıl Köroğlu, Eric Pop cluster); opened exaly publication list (snapshot 2026-12-18, 17 articles/1287 citations, h=11) contains both graph anchors (AI-accelerated atoms-to-circuits thermal simulation IEDM2024; high thermal conductivity insulators EDL2023); second search reproduced h=11; caution: older 2025-02 snapshot h=6 is outdated and not used.；汇总复查再现/确认 h=11。 |
| 21 | Çağıl Köroğlu | 11 | exaly | caution: duplicate spelling node of #20 (same person, Cagil/Çağıl Köroğlu, Eric Pop cluster); same opened exaly publication list (snapshot 2026-12-18, 17 articles/1287 citations, h=11) contains both graph anchors (CMOS-compatible strain engineering, Nature Electronics 2024; high-performance flexible nanoscale TMD transistors, Nature Electronics 2021); h=11 reproduced via same-person profile in second search; caution: older 2025-02 snapshot h=6 outdated, not used.；汇总复查再现/确认 h=11。 |
| 50 | Miloš A. Popović | 37 | exaly | exaly caution: 自动聚合口径;223篇/10273引,清单含图内两锚点(A Monolithically Integrated Electronic-Photonic Front-End Utilizing Micro-Ring Modulators for Large-Scale Mm-Wave Sensing;Electronic-Photonic Cryogenic Egress Link),Boston University硅光/电子-光子集成方向与锚点一致,打开核对h=37,二次及三次检索复现h=37；汇总复查确认BU身份/锚点方向、无冲突值（未再现exaly数值页）。 |
| 52 | Renat | 22 | alphaXiv | alphaXiv caution: 自动聚合口径;图内单名Renat经锚点论文Hold-In, Pull-In, and Lock-In Ranges of PLL Circuits及Kuznetsov合著圈锚定为Renat Yuldashev,档案含该锚点论文,91篇/1808引,打开核对锚点,二次检索复现h=22；汇总复查再现/确认 h=22。 |
| 78 | Mario Stipčević | 41 | exaly | exaly caution: 自动聚合口径；Ruđer Bošković Institute量子光学/随机数方向，清单含图内锚点A 3.3-Gb/s SPAD-Based Quantum Random Number Generator (JSSC 2023)，180篇/5605引，打开核对h=41，二次独立检索复现h=41且机构页确认身份、无冲突值；汇总复查再现/确认 h=41。 |

## 留空

以下 104 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、不完整姓名无法锚定均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Jiaxin Liu (UT Austin) | 593 | 47.1 | Anchors confirmed (Tsinghua Sun Group/UESTC NS-SAR ADC, computing-in-memory) but no anchored public profile with visible h found; common name, leave blank. |
| 2 | Atharav | 1210 | 29.0 | UCLA/Razavi wireline-receiver anchor confirmed; mononym author, no h profile found. |
| 4 | Jiaxin Liu (UESTC) | 1578 | 23.1 | Common name; search results mostly unrelated same-name people, no anchored h profile. |
| 5 | Jun Yin (KU Leuven) | 1732 | 21.5 | KU Leuven/Marian Verhelst PhD anchor confirmed, no h profile found. |
| 6 | Zhaonian Yang | 1794 | 21.0 | ESD power-clamp anchor confirmed, no h profile found. |
| 7 | Hikmet Seha Ozturk | 1881 | 20.0 | Georgia Tech PsyLab/Visvesh Sathe temperature-sensor anchor confirmed, no h profile; visible exaly h=24 belongs to Mehmet Cevdet Ozturk, different person. |
| 8 | Nenad Pavlović | 2309 | 17.0 | NXP DTC fractional-N PLL anchor confirmed, no h profile; same-name agriculture researcher is a different person. |
| 9 | Park, DM Park, Dong-Min | 2625 | 15.0 | KAIST/Qualcomm cascaded-PLL anchor confirmed, no visible h profile. |
| 10 | Yuan Yang | 3079 | 12.9 | Very common name; no anchored h profile matching ESD/bandgap/filter anchors. |
| 11 | Yunjae Suh, | 3257 | 12.1 | POSTECH FIR-embedded phase-interpolator PLL anchor confirmed, no h profile. |
| 12 | Truman Jian | 3675 | 10.5 | No anchored h profile; Scopus h=6 result belonged to unrelated Wuhan author. |
| 13 | Chan, W.L. (author) | 3798 | 10.0 | Identified as Wei L./Wei Liat Chan (TU Delft) via 56-65GHz tripler anchor, but no h profile found. |
| 14 | Heragu, A. | 3851 | 10.0 | Identified as Aravind Heragu (EPFL) via MEMS/BAW receiver anchors, but no h profile found. |
| 15 | Park, PW Park, Pyoung-Won | 3941 | 10.0 | KAIST nested-PLL anchor confirmed, no h profile. |
| 16 | Praveen Mosalikanti | 3951 | 10.0 | Intel clock-generator/PLL anchor confirmed via papers/patents, no h profile. |
| 17 | Rapinoja, Tapio | 3956 | 10.0 | TDK Nordic/Aalto digital-period-synthesis anchor confirmed, no h profile. |
| 18 | Sim, JY | 4120 | 9.6 | 汇总复查发现数值冲突：exaly h=32（242篇/4387引，锚点一致）vs ScienceDirect/Scopus作者页 h=37，冲突留空（Research.com D-index 31为学科口径不计） |
| 19 | Qiang Li (Macau/UESTC oscillator circle) | 4414 | 8.7 | Identity anchored (UESTC/Macau oscillator work, now Hamburg Univ. of Technology) but visible exaly Qiang Li h=55 profile is photonics/merged, does not match anchors; do not fill. |
| 22 | Dian Tian | 4778 | 7.9 | No anchored h profile for algae-monitor/approximate-computing anchors. |
| 23 | Ali, Ehsan | 5131 | 7.0 | QUEST/Aix-Marseille charge-pump PLL modeling anchor confirmed, no h profile. |
| 24 | Chabloz, J. | 5161 | 7.0 | EPFL BAW/relaxation-oscillator frequency-synthesis anchor found, but incomplete name and no h profile. |
| 25 | Cheema, Hammad M. | 5168 | 7.0 | Identity strongly anchored (TU Eindhoven/KAUST/NUST, 60GHz PLL book/papers, 80+ publications) but no visible h value/profile found. |
| 26 | Choi, KH | 5178 | 7.0 | Initials only; POSTECH interpolating-DCO anchor with Sim/Park confirmed, full identity/h profile not established. |
| 27 | De Luca, G. | 5200 | 7.0 | Identified as Giovanni De Luca (TU Eindhoven) via integer-N PLL simulation anchor, but no h profile found. |
| 28 | Deng, P.-Y. | 5204 | 7.0 | Identified as Ping-Yuan Deng (National Taiwan University) via 5GHz synthesizer anchor, but no h profile found. |
| 29 | Gong, J. (author) | 5252 | 7.0 | 锚点确认Jiang Gong/TU Delft charge-sampling PLL,无可见h的本人档案 |
| 30 | Huang, Ping-Chen | 5279 | 7.0 | alphaXiv h10与exaly旧版碎片档案(7篇)数值/篇数冲突,冲突留空 |
| 31 | Liu, Gang | 5383 | 7.0 | 常见名,无锚点一致h档案 |
| 32 | Maaz Khurram | 5396 | 7.0 | U Toronto/Voinigescu锚点一致,无h档案 |
| 33 | Ngoya, Edouard | 5436 | 7.0 | XLIM Limoges锚点一致,无可见h的本人档案 |
| 34 | Ru, Z. | 5486 | 7.0 | 姓名不完整(Ru, Z.),无法可靠锚定h档案 |
| 35 | Ruiming Xu | 5487 | 7.0 | Xi'an Univ of Technology CIS锚点一致,无h档案 |
| 36 | Shi, Xintian | 5528 | 7.0 | Neuchatel PLL锚点一致,无h档案 |
| 37 | Zhang, C. (author) | 5661 | 7.0 | Cheng Zhang常见名,可见h均为同名他人,无锚点一致h |
| 38 | Lindfors, Saska | 6344 | 5.6 | Helsinki/Aalto ADPLL锚点一致,无h档案 |
| 39 | Scheir, Karen | 6361 | 5.6 | IMEC/VUB锚点一致,无h档案 |
| 40 | CUSMAI, MARCO | 6506 | 5.1 | Pavia ADPLL锚点一致,无h档案 |
| 41 | Chithra | 6926 | 5.0 | 单名Chithra/IIT锚点一致,无h档案 |
| 42 | Ho, Y.-H | 6997 | 5.0 | Yung-Hsiang Ho锚点一致,无h档案 |
| 43 | Hong, S | 6999 | 5.0 | Seunghwan Hong/POSTECH锚点一致,无h档案 |
| 44 | Jee, DW | 7025 | 5.0 | 姓名缩写Jee, DW,检索无结果,无法锚定 |
| 45 | Kai Jing | 7071 | 5.0 | Xi'an Univ of Technology锚点一致,无h档案 |
| 46 | Srirup Bagchi | 7252 | 5.0 | U Toronto/Voinigescu锚点一致,无h档案 |
| 47 | Vladimir Pešić | 7280 | 5.0 | 无锚点一致h档案 |
| 48 | Yang, J Yang, Jaehyeok | 7334 | 5.0 | 检索无结果,无锚点一致h档案 |
| 49 | Yidong Chen | 7351 | 5.0 | 常见名,U Washington锚点本人无h档案 |
| 51 | Qiang Li (Nan Sun circle) | 7750 | 4.2 | 极常见名,无锚点一致h档案,同名混杂 |
| 53 | Yan Li | 8161 | 3.6 | 极常见名,无锚点一致h档案 |
| 54 | Bolcato, P. | 8239 | 3.5 | Pascal Bolcato/Mentor锚点一致,无h档案 |
| 55 | Chuanhong Sun | 8274 | 3.5 | 无锚点一致h档案 |
| 56 | Dehan, M. | 8291 | 3.5 | 姓名仅首字母存根(M. Dehan, IMEC/VUB 60GHz VCO锚点)，未检出可锚定本人的h档案 |
| 57 | Dongmu Tan | 8301 | 3.5 | 未检出与ESD power clamp锚点一致的本人h档案 |
| 58 | Gagan | 8324 | 3.5 | 单名存根(Gagan)，ORCID仅2作且无h数值，无法锚定h档案 |
| 59 | Geraedts, P. | 8328 | 3.5 | 姓名仅首字母存根(P. Geraedts, Twente SSPLL锚点)，未检出本人h档案 |
| 60 | Hangmann, Christian | 8338 | 3.5 | Paderborn/Fraunhofer CP-PLL锚点一致，但无显示h的本人档案 |
| 61 | Ickes, Nathan | 8363 | 3.5 | MIT低功耗PLL锚点一致，但无显示h的本人档案 |
| 62 | Imfeld, Kilian | 8364 | 3.5 | Neuchatel PLL锚点一致，但无显示h的本人档案 |
| 63 | Jinghao Xu | 8405 | 3.5 | 可见h档案为材料方向同名者(Linkoping)等，与ESD锚点不符，本人无h档案 |
| 64 | Kiang, J.-F. | 8443 | 3.5 | NTU Jean-Fu Kiang身份确认，但三轮检索无可见h数值的本人档案 |
| 65 | Lee, Yuan-Jiang | 8463 | 3.5 | NTU LTPS TFT RF锚点一致，但无本人h档案 |
| 66 | Liyao Wei | 8470 | 3.5 | 未检出与ESD power clamp锚点一致的本人h档案 |
| 67 | Mahmoudi, Reza | 8480 | 3.5 | TU/e 40GHz PLL锚点一致，但可见exaly同名为医学方向他人，本人无h档案 |
| 68 | Shin, JB | 8599 | 3.5 | 存根名(JB Shin=Jung-Bum Shin, POSTECH DCO锚点)，未检出本人h档案 |
| 69 | Trasser, Andreas | 8654 | 3.5 | Ulm SiGe PLL锚点一致，但无显示h的本人档案 |
| 70 | Wang, Bo | 8667 | 3.5 | 常见名(Bo Wang)，未检出与Integer-N PLL verification锚点一致的h档案 |
| 71 | Wei Wang (UCSD) | 8671 | 3.5 | 常见名，可见alphaXiv h32/h6为SDSU/Bristol同名者，与UCSD/Rebeiz phased-array lens锚点不符 |
| 72 | Zhongjie Guo | 8758 | 3.5 | 西安理工CMOS image sensor锚点一致，但无显示h的本人档案 |
| 73 | Aleksandra Marković | 8813 | 3.0 | LAAS-CNRS MEMS锚点一致，但无显示h的本人档案 |
| 74 | Aurangozeb | 8884 | 3.0 | 单名存根(Aurangozeb)，未检出可锚定本人的h档案 |
| 75 | Chang, K | 8945 | 3.0 | 存根名(K Chang=Kapseok Chang, POSTECH ADPLL锚点)，未检出本人h档案 |
| 76 | Haiyang Wu | 9207 | 3.0 | 可见alphaXiv h9为遥感方向同名者，与西安交大graphene gas sensor锚点不符，本人无h档案 |
| 77 | Hsiu-Ming (Sherman) Chang | 9272 | 3.0 | UCSB/MediaTek fractional-N PLL锚点一致，但无显示h的本人档案 |
| 79 | Meuleman, G. | 9634 | 3.0 | 存根名(G. Meuleman, TU/e ADPLL锚点)，未检出本人h档案 |
| 80 | Miloš Grubor | 9648 | 3.0 | TU Delft温度传感器锚点一致，但无显示h的本人档案 |
| 81 | Na Yan (uncertain) | 9703 | 3.0 | 姓名本身标注uncertain且常见名(Na Yan)，RC oscillator锚点无法锁定h档案 |
| 82 | Vaughn Grossnickle | 10106 | 3.0 | Intel clock generator锚点一致，但无显示h的本人档案 |
| 83 | Yumin Liao | 10315 | 3.0 | 未找到与藻类监测锚点一致且h可见的本人档案，同名医学等干扰 |
| 84 | Bisiaux, Pierre | 10426 | 2.5 | UCD ADPLL锚点一致，但无显示h的本人档案 |
| 85 | Lee, JY Lee, Joon-Yeong | 10545 | 2.5 | 存根名/常见名，KAIST ADPLL锚点一致但无本人h档案 |
| 86 | Marcin Ł. Motycki | 10555 | 2.5 | 2025 FDSOI PIN二极管新作者，无h档案 |
| 87 | Yangpeng Jia | 10661 | 2.5 | 西安理工带隙基准锚点一致，无本人h档案 |
| 88 | Yao, C.-Y. | 10664 | 2.5 | 不完整姓名C.-Y. Yao无法锚定，无可核h档案 |
| 89 | Ansorge, Michael | 10865 | 2.1 | 2006 CMOS PLL锚点，无显示h的本人档案 |
| 90 | Biyun Wang | 10938 | 2.1 | 可见exaly h31/h29为复旦肿瘤同名者，与ESD锚点不符 |
| 91 | Boi, Giovanni | 10943 | 2.1 | 2024 DPLL新作者，无h档案 |
| 92 | Chang, Chia-Long | 10978 | 2.1 | 2005 VCO锚点，无本人h档案，可见h为近名他人 |
| 93 | Dongbing Fu | 11151 | 2.1 | ESD/ADC锚点一致，无显示h的本人档案 |
| 94 | Farine, Pierre-André | 11228 | 2.1 | EPFL/Neuchatel教授锚点一致，两次检索无显示h的本人档案（exaly无结果） |
| 95 | Gaoxiang Kai | 11264 | 2.1 | ESD锚点，无本人h档案 |
| 96 | GEROSA, ANDREA | 11275 | 2.1 | Padova教授锚点一致，两次检索无显示h的本人档案（exaly无结果） |
| 97 | Haddad, Fayrouz | 11312 | 2.1 | IM2NP CP-PLL锚点一致，无h档案 |
| 98 | Hao Xu (uncertain) | 11338 | 2.1 | 不确定姓名Hao Xu(uncertain)，常见名无法锚定h档案 |
| 99 | He, X. | 11360 | 2.1 | 不完整姓名He, X.无法锚定 |
| 100 | Hedayat, Christian | 11361 | 2.1 | Paderborn/Fraunhofer CP-PLL锚点一致，无显示h的本人档案 |
| 101 | Hilleringmann, Ulrich | 11373 | 2.1 | exaly碎片/冲突且过时（2025-02版：全名h9/41篇 vs Hilleringmann U h4-h5/8-10篇），冲突留空 |
| 102 | HyojunKim | 11436 | 2.1 | 存根名HyojunKim，UCIe锚点无本人h档案，同名干扰 |
| 103 | Jesús Ureña | 11532 | 2.1 | 数值冲突：CV载Google Scholar h35 vs Scopus h29 vs CORE h34，冲突留空 |
| 104 | Jiahao Tang | 11539 | 2.1 | 近似计算锚点一致，无本人h档案 |
| 105 | Kaunisto, Risto | 11722 | 2.1 | Nokia认知无线电锚点一致，无h档案 |
| 106 | Koltsov, Heorhii | 11765 | 2.1 | 2024 DPLL新作者，无h档案 |
| 107 | Larcheveque, R. | 11796 | 2.1 | 不完整姓名Larcheveque, R.（Remi），无显示h的本人档案 |
| 108 | Lei, Ming-Fong | 11806 | 2.1 | NTU mmWave锚点一致，无本人h档案 |
| 109 | Mert Hidayetoğlu | 11952 | 2.1 | SSDTrain锚点一致，两次检索无显示h的本人档案（alphaXiv无档案页） |
| 110 | Minghui Xie | 11990 | 2.1 | 可见AD h2为天津大学NLP同名者，与近似计算锚点不符 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 6 + 留空 104 + 限流未检索 0 = 110，与候选一一对应。
- `hindex_expand61.csv` 6 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只读 repo：未改 repo 任何文件，未追加 `data/hindex.csv`，产出只写 hidden 目录 `expand61-hindex/`。
