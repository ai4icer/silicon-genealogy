# h-index Expand63（2027-01-02）

基线 HEAD `df23669`（Expand62 已并入）。口径沿用 `docs/hindex-expand62.md`：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand62 汇报的批后余池 2,541 人（有 score 0 人）系 Expand62 并入前图（persons 23,213）口径；Expand62 论文入图后 persons 23,424，本轮按同一排除口径复算未尝试且无 h 池 2,750 人（有 score 113 人、score 空 2,637 人）。即有 score 未尝试池并未空——新增有分者主要为 Expand62 新入图学者——故本轮无需扩到 score 空下一层，候选 110 人全部有 score（最高 Bi Wu 41.9、战力第 720 名；最低 Leo Yu Zhang 0.6、战力第 15,310 名），未重复历批留空者（候选名在历批 hindex 文档中零出现，已核）。本批后余池 2,640 人（有 score 3 人、score 空 2,637 人）；下一轮有 score 者仅余 3 人，届时须扩到 score 空层（论文≥2/师承端点按论文数降序）凑批。

## 结果总览

- 候选 110 人全部主检索完成（四子批检索合计 176 次、`browser.open` 打开核对 24 次；汇总复查检索 10 次、打开 1 次），限流未检索 0 人，全程未遇 429。
- **最终填上 10 人，留空 100 人，填充率 10/110=9.1%**（上轮 15/110=13.6%）。汇总复查 10 人无剔除：9 人再现原值；#14 Yu Gong 汇总见旧抓取 h=10，已被子批打开的新版（61 篇/474 引/h=11）取代，无冲突保留；#110 Leo Yu Zhang 汇总检索未再现 exaly 数值页但 Griffith 身份确认、无冲突值，另打开 exaly 清单再现 217 篇/4,062 引/h=33。
- 基线 graph persons 23,424，图内已有 `h_index` 3,096 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand63.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph（Expand62 并入后 score 重排）复算 449/1000（44.9%，Expand62 汇报的 450/1000 为并入前图口径）；本批 Top1000 候选 2 人（#1 Bi Wu 第 720 名填上、#2 Ziying Ni 第 991 名留空），并入后 450/1000，Top1000 增量 +1，距 80% 判据还差 350 人。
- 来源分布（10 条）：alphaXiv 5、exaly 3、PaperPulse 1、Bohrium 1。
- 输出 `data/hindex_expand63.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，10 行）。

## 填上 10 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 1 | Bi Wu | 16 | exaly | exaly author profile (caution: 80 publications/825 citations vs 14 in-graph; list contains anchor works BIHDC 2026, BPF polar decoder, LAHDC, SOT-MRAM in-memory computing, matching NUAA hyperdimensional/MRAM cluster; second search reproduced same profile/h)；汇总复查再现h=16。 |
| 11 | Maria Vasilopoulou | 44 | exaly | exaly author profile (caution: 187 publications/7,300 citations; opened list contains anchor work 'Neuromorphic Computing Based on Halide Perovskites' Nature Electronics 2023 plus perovskite/Nature Electronics cluster; ResearchGate Demokritos profile 210 pubs/7,491 citations corroborates identity/scale without h; an older collaborator listing showing h=43 was crawled ~274 days ago, treated as stale snapshot)；汇总复查再现h=44。 |
| 14 | Yu Gong | 11 | alphaXiv | alphaXiv profile (caution: common name, but profile states Associate Research Fellow at Nanjing University of Aeronautics and Astronautics, approximate computing/reconfigurable VLSI/neural-network accelerators; opened page shows 61 papers/474 citations/h=11, superseding stale search snippet 48/439/h=10, and lists anchor-matching voice-activity-detector and STT-MRAM sense-amplifier works)；汇总复查见旧抓取h=10,已被打开的新版61篇/474引/h=11取代,无冲突。 |
| 26 | Xiaohang Li | 47 | PaperPulse | PaperPulse/Google-Scholar-derived profile (caution: 318 papers/7,197 citations vs 2 in-graph; opened page states Chair and Professor, Electrical and Computer Engineering, KAUST, verified @kaust.edu.sa, h=47/i10=144, coauthor list includes Saravanan Yuvaraja, matching Nature Electronics 2024/2025 anchor cluster; second search corroborated KAUST identity and anchor papers, ResearchGate 255 pubs/5,826 citations without h)；汇总复查再现h=47。 |
| 52 | Dipak Kumar Goswami | 29 | alphaXiv | caution: alphaXiv档案，IIT Kharagpur物理教授/有机电子与柔性传感器方向与图内锚点一致，检索摘要档案含锚点作'A robust organic hydrogen sensor...'，打开页168篇/3007引/i10=65/h=29；第二次独立检索(IIT Kharagpur citations)同得h=29(166篇/2994引，快照略旧)，无冲突；汇总复查再现h=29。 |
| 74 | Chongyan Gu | 27 | alphaXiv | caution: alphaXiv档案，Queen's University Belfast EEECS Senior Lecturer、PUF/硬件木马方向与图内RRAM PUF锚点一致，89篇/2224引，打开页核对h=27，二次独立检索再现27无冲突；汇总复查再现h=27。 |
| 97 | Lunyao Wang | 10 | Bohrium | caution: Bohrium聚合档案(2026-12-09抓取),宁波大学83篇/288引/h=10;锚点匹配:机构宁波大学,共著Yinshui Xia与锚点作BCD Adder(Chu/Xia/Wang/Liu,TCAS-II 2021)一致,方向逻辑综合/XMG一致;聚合源可能有归并误差；汇总复查再现h=10。 |
| 98 | Yun Wu | 8 | alphaXiv | caution: alphaXiv聚合档案,QUB 47篇/165引/h=8/i10=7;锚点匹配:QUB Pure页确认锚点作Efficient MIMO-OFDM Channel Estimation(TVLSI,2026-12-03接受)为QUB成果,档案方向reconfigurable accelerators/MIMO detection一致;常见名,靠机构+方向锚定；汇总复查再现h=8。 |
| 99 | Zhonghai Lu | 38 | alphaXiv | caution: alphaXiv聚合档案,HKUST(GZ)教授(前KTH教授)312篇/5769引/h=38/i10=143;锚点匹配:锚点作Binary/Decimal Logarithms(TVLSI 2025)共著Weiqiang Liu,方向NoC/设计自动化/计算机体系结构一致,姓名区分度高；汇总复查再现h=38。 |
| 110 | Leo Yu Zhang | 33 | exaly | caution: exaly聚合档案(文档2026-12-30版,数据库快照2026-12-18),217篇/4062引/h=33;锚点匹配:档案文献表含锚点作An Active Authorization Control Method for Deep Reinforcement Learning Model(TIFS 2025),Griffith University深度学习水印/IP保护方向一致;二次独立检索确认Griffith身份无数值冲突；汇总复查检索确认Griffith身份无冲突值,另打开exaly清单再现217篇/4062引/h=33。 |

## 留空

以下 100 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 2 | Ziying Ni | 991 | 34.0 | Two anchored searches (Queen's University Belfast CSIT, CRYSTALS-Kyber FPGA/HPKA/bitstream fault injection) found only papers/programme/IACR entries; no anchor-consistent profile with visible h-index. |
| 3 | Tianyang Yu | 1255 | 28.5 | Common name; two anchored searches (NUAA, LAHDC/hyperdimensional, sparse CNN accelerator, SAR imaging) found NUAA paper records plus same-name finance/chemistry/medicine results, no anchor-consistent h profile. |
| 4 | Yijun Cui | 1419 | 26.0 | Two anchored searches (NUAA, RRAM PUF, CRYSTALS/Dilithium NTT, hardware security) found only papers; no profile with visible h-index. |
| 5 | Yuqin Dou | 1420 | 26.0 | Two anchored searches (NUAA, FPAX/ENAP approximate-computing DSE, hardware Trojan defense) found ORCID/paper records only; no visible h-index. |
| 6 | Chenghua Wang | 1595 | 23.1 | Common name; two anchored searches (NUAA professor, approximate multipliers, RRAM PUF, PAxC) found bios/papers (>100 papers, 8 books) but no anchor-consistent profile with visible h. |
| 7 | Saravanan Yuvaraja | 1928 | 20.0 | Numeric conflict on second independent search: official KAUST profile states 43 journal papers/>1,100 citations/h=15, while OpenAlex-based Epsilon listing for same KAUST identity states 57 papers/1,608 citations/h=21; per strict conflict rule left blank. |
| 8 | Haroon Waris | 3227 | 12.2 | Two anchored searches (NUAA approximate computing, AxBMs, FPAX) found papers and a SciLit author page without visible h in snippets; no anchor-consistent h profile. |
| 9 | Jiansheng Chen | 3699 | 10.5 | Common name with merge risk (same-name computer-vision/remote-sensing researcher); ORCID shows NUAA Kyber/ML-KEM works but no h; two anchored searches found no anchor-consistent h profile. |
| 10 | Maire O'Neill | 3770 | 10.2 | Identity unambiguous (Queen's University Belfast CSIT/RISE, hardware security, post-quantum cryptography) but two anchored searches found only institution/biography pages, no visible h-index value. |
| 12 | Suman Mandal | 4042 | 10.0 | Two anchored searches (KAUST, Nature Electronics 2025 robust organic hydrogen sensor) found KAUST news/papers and same-name materials/physics researchers; no anchor-consistent profile with visible h, merge risk. |
| 13 | Xiaodong Meng | 4072 | 10.0 | Two anchored searches (HKUST, 13.56-MHz wireless-powered implantable devices JSSC 2024) found HKUST paper records and a same-name Shanghai Jiao Tong graph/parallelism researcher; no anchor-consistent h profile. |
| 15 | Ayesha Khalid | 4367 | 9.0 | Numeric conflict between two anchor-consistent profiles (Queen's University Belfast CSIT post-quantum cryptography, both containing Kyber/BRAM-free NTT/bitstream-fault-injection works): alphaXiv 124 papers/2,723 citations/h=24 vs exaly 65 publications/1,083 citations/h=18; left blank per strict conflict rule. |
| 16 | Dur-E-Shahwar Kundi | 4448 | 8.9 | Two anchored searches (Saber/SIKE/CRYSTALS-Kyber hardware, PQShield cryptography hardware engineer) found institution/paper records only; no visible h-index. |
| 17 | Erya Deng | 4925 | 7.5 | Two anchored searches (TCAM, TST/STT-MRAM, radiation-hardened TCAM) found MRAM papers and 2017 thesis records only; no profile with visible h. |
| 18 | Justin J. Kim | 5416 | 7.0 | Common name, early-career; two anchored searches (UCSB/PseudolithIC, Buckwalter team, 45-nm BiCMOS SOI distributed amplifier) found papers/UCSB bio only; no visible h. |
| 19 | Qiuming Zhu | 5534 | 7.0 | Two anchored searches (NUAA, 3D non-stationary U2V/MIMO channel model and hardware emulator) found anchor papers only; no profile with visible h. |
| 20 | Tian Yuan | 5631 | 7.0 | Very common name; two anchored searches (NUAA, CNN accelerator hardware/algorithm co-optimization) mixed in same-name economics/medicine/literature/environment researchers; no anchor-consistent h profile. |
| 21 | Weichuan Zuo | 5649 | 7.0 | Only one in-graph work (TCAD 2026 RLDALS approximate logic synthesis); two anchored searches found no author profile or h-index, second round mostly unrelated. |
| 22 | Ziying Cui | 5757 | 7.0 | Two anchored searches (NUAA, PreDAC, approximate multipliers) found papers/affiliations only (near-name Ziyao Cui avoided); no visible h. |
| 23 | Yanjing Zhang | 5933 | 6.5 | Common name; two anchored searches (BPF polar decoder NUAA cluster, MIMO-OFDM channel estimation) mixed in same-name materials/environment/medicine/entomology researchers and no profile confirmed both in-graph works as one identity; no anchor-consistent h. |
| 24 | Martin Heeney | 6164 | 6.0 | Identity unambiguous (KAUST/Imperial, organic semiconductors) but numeric conflict: UHasselt and UC Santa Barbara pages state >400 papers/>34,000 citations/h=97 while Wikipedia (Google Scholar) states h=98, plus older RSC blog h=86; left blank per strict conflict rule. |
| 25 | Na Xiao | 6174 | 6.0 | Common name; two anchored searches (KAUST, Xiaohang Li team, In2O3 TFT, Nature Electronics 2024/2025) found KAUST profile/papers and same-name medical researchers; no visible h. |
| 27 | Hui Chen | 6311 | 5.9 | Common name; two anchored searches (C2NoC neural-network accelerator, binary/decimal logarithms architecture) surfaced an NTU/Huawei Hui Chen (NoC/ArSMART/MARCO) without proving identity with the in-graph works and without visible h; identity chain unconfirmed, left blank. |
| 28 | Pengfei Huang | 6313 | 5.9 | Common name; two anchored searches (NUAA, DATE 2022 PAxC, ISCAS 2024 approximate multipliers for LLMs) confirmed NUAA affiliation on PAxC but mixed in same-name mathematics/medicine researchers; no anchor-consistent profile with visible h. |
| 29 | You Wang | 6317 | 5.9 | 常见名；锚点检索仅得NUAA的STT-MRAM/TCAM论文记录，无可见h-index的匹配档案 |
| 30 | Roger Woods | 6361 | 5.7 | QUB近似计算/FPGA锚点确认，但公开源无其本人可见h数值（检索中h=27属同页他人） |
| 31 | Gong Zhang | 6627 | 5.1 | ScienceDirect档案含LAHDC锚点作但混入雷达/SAR等异方向论文疑合并档案，且打开页无h数值 |
| 32 | Abd Rashid bin Mohd Yusoff | 6941 | 5.0 | 钙钛矿锚点与UTM/Swansea身份确认，但两轮检索无可见h数值的匹配档案 |
| 33 | Adam V. Marsh | 6948 | 5.0 | KAUST有机电子/氢传感器锚点确认，但无可见h数值的匹配档案 |
| 34 | Fen Ge | 7040 | 5.0 | E2CAP锚点检索无作者h档案，常见名无法消歧 |
| 35 | Mohamad Insan Nugraha | 7233 | 5.0 | AD Scientific Index检索摘要示KAUST h=30/5755引，但browser.open打开页不显示h数值，未能打开核对故留空 |
| 36 | Weihua Xiao | 7384 | 5.0 | GOMIL/SJTU锚点确认；唯一h=15档案为上海体育大学同名异人，无匹配h档案 |
| 37 | Zhufei Chu | 7511 | 5.0 | 宁波大学逻辑综合锚点确认，ScienceDirect打开页无h数值，其他源无可见h |
| 38 | Weikang Qian | 7566 | 4.6 | SJTU近似逻辑综合/GOMIL锚点确认，但公开源无可见h数值 |
| 39 | Changzhen Han | 7584 | 4.5 | BIHDC/XHDC锚点检索无作者h档案 |
| 40 | Jiaqi You | 8053 | 3.9 | NUAA TCAM锚点仅论文记录，无h档案 |
| 41 | Bei Wang | 8097 | 3.6 | 常见名；NTT/Dilithium锚点检索结果均为同名异领域，无匹配h档案 |
| 42 | Hao Cai | 8133 | 3.6 | alphaXiv档案238篇/3336引/h=26疑常见名合并（稀疏恢复+STT-MRAM等），未见VoAD/时序容错CNN锚点作，不填 |
| 43 | Haonan Zhu | 8452 | 3.5 | MLiM锚点检索无匹配档案，结果多为同名生物医学作者 |
| 44 | Jienan Chen | 8511 | 3.5 | RLDALS锚点检索无作者h档案 |
| 45 | Na Xie | 8632 | 3.5 | 常见名；时序容错CNN锚点检索无匹配h档案 |
| 46 | Zhengkuan Wang | 8852 | 3.5 | GBC LSTM锚点检索无作者h档案，结果为近名他人 |
| 47 | Zikun Zhao | 8874 | 3.5 | U2V信道模拟器锚点确认合作者链，但无可见h档案 |
| 48 | Baosheng Wang | 9010 | 3.0 | 常见名；Exaly h=21档案未见PUF锚点且另有医学/生态同名档案，无法消歧 |
| 49 | Bin Gong | 9021 | 3.0 | NUAA MSO乘法器锚点确认，但无可见h档案；同名NLP档案为异人 |
| 50 | Bozhi Xiu | 9038 | 3.0 | NUAA BPF极化译码锚点仅2026论文记录，无h档案 |
| 51 | Cuiyu Qi | 9155 | 3.0 | C2NoC锚点检索无作者h档案 |
| 53 | Glen Isaac Maciel García | 9299 | 3.0 | KAUST金属氧化物晶体管锚点确认，但无可见h档案 |
| 54 | Junjie Zhong | 9595 | 3.0 | NUAA NTT/Dilithium锚点确认，但无可见h档案 |
| 55 | Kai Tian | 9600 | 3.0 | 常见名；SOT-MRAM锚点作被并入ByteDance推荐系统同名档案疑合并，无可信h |
| 56 | Kan Yao | 9608 | 3.0 | CRYSTALS-Kyber锚点检索无作者h档案 |
| 57 | Leo Raj Solay | 9677 | 3.0 | KAUST ASL博士生锚点(2025 Nature Electronics hybrid complementary circuits)确认，但检索仅见论文/ORCID，无显示h数值的本人档案 |
| 58 | Leonidas Tsetseris | 9681 | 3.0 | NTUA物理系锚点确认；仅见2021-2022讲座页Scopus h=36(>3300引)，为过时快照且无新版数值，留空 |
| 59 | Michael-Alexandros Kourtis | 9769 | 3.0 | Demokritos锚点(halide perovskite neuromorphic)确认，但两轮检索无显示h数值的本人档案 |
| 60 | Mohammad Khaja Nazeeruddin | 9815 | 3.0 | EPFL钙钛矿锚点确认且打开EPFL页见h=197(>980篇/194333引)，但二次检索同页CV段Google Scholar h=202(202869引)、WoS h=179，数值冲突/197疑过时，留空 |
| 61 | Mritunjay Kumar | 9825 | 3.0 | KAUST锚点(2024 metal-oxide transistors)确认，但无显示h数值的本人档案 |
| 62 | Nicola Gasparini | 9853 | 3.0 | Imperial锚点确认，Research.com打开页无h数值；二次检索CV h=56(135篇/>13000引)与exaly 2025-02旧版h=51/53冲突，留空 |
| 63 | Patsy Arely Miranda Cortez | 9891 | 3.0 | KAUST ECE锚点确认，但无显示h数值的本人档案 |
| 64 | Qiao He | 9932 | 3.0 | 常见名；锚点作Imperial/KAUST hybrid complementary circuits仅见论文页，无可锚定本人的h档案 |
| 65 | Qingting Hu | 9940 | 3.0 | 南航集成电路学院TCAM锚点确认，但无显示h数值的本人档案 |
| 66 | Rose Du | 9979 | 3.0 | exaly档案h=58(256篇/12391引)打开核对为合并档案：神经外科/卒中与钙钛矿neuromorphic锚点作混杂，留空 |
| 67 | Ruofan Yan | 9992 | 3.0 | XHDC锚点检索未检出本人h档案 |
| 68 | Tanmay Ghoshal | 10173 | 3.0 | 有机氢传感器锚点确认，但无显示h数值的本人档案 |
| 69 | Toshinori Matsushima | 10221 | 3.0 | 九州大学钙钛矿锚点确认，Research.com打开页无h数值，二次检索亦无可见h数值本人档案 |
| 70 | Yong-Young Noh | 10396 | 3.0 | POSTECH钙钛矿锚点确认，alphaXiv打开见h=87(664篇/31364引)与exaly h=77(466篇/24717引，含锚点作)数值冲突，留空 |
| 71 | Yuantuo Zhang | 10439 | 3.0 | 南航Saber多项式乘法器锚点确认，但无显示h数值的本人档案 |
| 72 | Yuxuan Cui | 10470 | 3.0 | Approximate BPF polar decoder锚点检索未检出本人h档案 |
| 73 | Zilong Su | 10515 | 3.0 | 南航集成电路学院硬件木马HDC锚点确认，但无显示h数值的本人档案 |
| 75 | Da Song | 10584 | 2.5 | 常见名；南航STT-MRAM sense amplifier锚点仅见论文记录，无可锚定本人的h档案 |
| 76 | Lianghua Quan | 10695 | 2.5 | binary/decimal logarithms TVLSI锚点检索未检出本人h档案 |
| 77 | Xinjun Zhou | 10802 | 2.5 | E2CAP FPGA DRL锚点检索未检出本人h档案 |
| 78 | Yue Gao | 10825 | 2.5 | 常见名；南航approximate softmax锚点确认，但无可锚定本人的h档案 |
| 79 | Zeqiang Li | 10837 | 2.5 | BCD adder锚点确认，但无显示h数值的本人档案 |
| 80 | Zhongkun Shen | 10913 | 2.4 | TST-MRAM/TCAM锚点确认，但无显示h数值的本人档案 |
| 81 | Ahmed Louri | 10939 | 2.1 | GWU锚点确认，alphaXiv打开见h=39(307篇/4713引)与exaly现行版h=29(230篇/2766引)数值冲突，留空 |
| 82 | Anupam Chattopadhyay | 11023 | 2.1 | NTU后量子锚点确认；exaly为2025-02旧版h=19(147篇)且与alphaXiv 552篇档案规模不符，打开alphaXiv未见h数值，留空 |
| 83 | Chonghang Xie | 11193 | 2.1 | timing-error-tolerant CNN accelerator锚点检索未检出本人h档案 |
| 84 | Jian Xiao | 11709 | 2.1 | 锚点作(TCAS-I 2026硬件木马近似计算,共著含Shiquan Liu/Weiqiang Liu)可确认,但常见名,未找到与锚点机构/方向绑定的可见h-index档案 |
| 85 | Kai Mao | 11864 | 2.1 | 身份锚点吻合(QUB research fellow,NUAA本硕博,U2V信道建模/仿真,共著Qiuming Zhu/Xiaomin Chen,alphaXiv 96篇),但打开的alphaXiv档案无Metrics/h-index数值,其他结果仅论文页 |
| 86 | Kamal Raj | 11873 | 2.1 | 身份可确认(NTU/TUMCREATE硬件安全/PQC,M.Tech IIT Mandi 2023,ORCID 8 works,个人站),但无任何可见h-index;同名h=28为MANIT数学教授Kamal Raj Pardasani,不可用 |
| 87 | Qihui Wu | 12344 | 2.1 | 身份锚点吻合(NUAA无线/UAV/MIMO,共著Qiuming Zhu等),但打开的Research.com档案未暴露h数值;Bohrium h=41为泉州师范学院化学同名者,不可用 |
| 88 | Qingwen Wei | 12346 | 2.1 | 锚点作(TCAD 2024 CNN加速器)东南大学共著语境可确认,但未找到带可见h-index的本人档案 |
| 89 | Shiquan Liu | 12540 | 2.1 | 锚点作(TCAS-I 2026硬件木马)可确认,但常见名,未找到与锚点绑定的可见h-index档案 |
| 90 | Xiaomin Chen | 12898 | 2.1 | exaly档案(42篇/526引/h=13)疑似合并:榜首为高校辅导员思政大数据等无关作,混有工作流调度/差分隐私推荐,与NUAA MIMO信道建模身份不洁净匹配,按合并档案留空 |
| 91 | Zhuoyao Zhang | 13221 | 2.1 | 身份可确认(NUAA集成电路学院,Kyber/NTT,共著Yijun Cui/Weiqiang Liu),但未找到可见h-index数值 |
| 92 | Imtiaz Ahmed | 13285 | 2.0 | 身份可确认(Purdue ECE/GaN MEMS,ResearchGate 18篇含锚点Sezawa SAW作),但无可见h-index;其他同名档案属不同领域 |
| 93 | Mingfu Xue | 13289 | 2.0 | 身份锚点吻合(华东师范大学教授,AI/硬件安全与DNN IP主动授权方向,alphaXiv 81篇),但打开的alphaXiv档案无Metrics/h-index数值,ResearchGate仅显示84篇无h |
| 94 | Rong Niu | 13298 | 2.0 | 锚点作(TAP 2026电离层散射信道)作者表可确认(R. Niu等),但常见名污染严重(RIKEN/线粒体等同名者),未找到与锚点绑定的h-index档案 |
| 95 | Fei Lyu | 13618 | 1.5 | 锚点身份可确认(NUAA集成电路学院,ISCAS 2026 HDC硬件木马检测),但未找到可见h-index档案 |
| 96 | Jiaao Dai | 13785 | 1.5 | 锚点作(TCAS-II 2025 STT-MRAM灵敏放大器,NUAA)可确认,但OpenAlex显示作者为J. P. Dai带ORCID,与Jiaao Dai存在碎片/身份歧义,且无可见h-index |
| 100 | Kewei Chen | 14645 | 1.0 | 同名污染严重:ASU/Banner阿尔茨海默h=119、宁波机器人、exaly h=6(联邦学习等)均与锚点作(TIFS 2025 DRL主动授权)无关,未找到锚定档案 |
| 101 | Boxiang Zhang | 14736 | 0.9 | 锚点作(ISCAS 2026 C²NoC)可确认,但其余结果为医学同名者,未找到可见h-index档案 |
| 102 | Chenkai Cao | 14760 | 0.9 | 锚点作(ISCAS 2026 C²NoC)可确认,但未找到可见h-index档案 |
| 103 | Guanyu Zhao | 14840 | 0.9 | 锚点身份可确认(NUAA,ISCAS 2026 TCAM half-cell),但未找到可见h-index档案 |
| 104 | Hao Kang | 14849 | 0.9 | 锚点身份可确认(NUAA TCAM),但可见h=2为Georgia Tech LLM压缩方向同名者,不可用;本人无锚定h档案 |
| 105 | Lixia Han | 14954 | 0.9 | 身份轨迹可确认(北大集成电路学院nvCIM/CNN加速器,后NUAA集成电路学院,与C²NoC锚点语境吻合),但未找到可见h-index数值 |
| 106 | Yongjun Xia | 15204 | 0.9 | 锚点身份可确认(NUAA,ISCAS 2026 HDC硬件木马检测),但未找到可见h-index档案 |
| 107 | Zeren Zhu | 15229 | 0.9 | 身份可确认(Dilithium/NTT,共著Bei Wang/Chenghua Wang/Yijun Cui/Weiqiang Liu),但未找到可见h-index档案 |
| 108 | Jiandong Li | 15292 | 0.6 | 常见名:西电无线通信Jiandong Li有AD Scientific Index h=61,但锚点作(TAP 2026电离层散射信道,J. Li末位)机构/共著无法与西电档案确证绑定,按同名存疑留空,不采用h=61 |
| 109 | Jr-Tai Chen | 15300 | 0.6 | 身份可确认(SweGaN联合创始人/CEO,锚点作单位SweGaN AB Linköping),但结果均为公司/新闻页,无可见h-index |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 10 + 留空 100 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand63.csv` 10 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand63.csv` 与 `docs/hindex-expand63.md` 两文件，未改既有文件，未 build/commit/push。
