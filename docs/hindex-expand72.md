# h-index Expand72（2027-01-02）

基线 HEAD `dca896b`（Expand71 已并入）。口径沿用 `docs/hindex-expand71.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；打开页抽不到 h 数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立换词检索复核同值，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand71 并入后 persons 25,181、图内已有 `h_index` 3,154 人；按同一排除口径复算未尝试且无 h 池 3,507 人（有 score 224 人、score 空 3,283 人；历批留空已尝试名 18,398 个）。本轮候选 110 人全部为有 score 者（按 `weighted.score` 降序、同分姓名升序，最高 Hui-Yang Li 57.9、战力第 452 名，含 Top1000 共 1 人；最低 Yogesh K. Ramadass 1.5、战力第 15,261 名）。本批后余池 3,397 人（有 score 114 人、score 空 3,283 人）。

## 结果总览

- 候选 110 人全部主检索完成（五子批检索合计 178 次、打开来源页核对 27 次；汇总复查检索 6 次、开页 6 次），限流未检索 0 人，全程未遇 429。
- **最终填上 6 人，留空 104 人，填充率 6/110=5.5%**（上轮 2/110=1.8%）。汇总复查 6 人全部同值再现、无剔除。
- 基线 graph persons 25,181，图内已有 `h_index` 3,154 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand72.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 460/1000（46.0%）；本批 Top1000 候选 1 人（Hui-Yang Li，留空），Top1000 增量 +0，并入后仍 460/1000（46.0%），距 80% 判据还差 340 人。
- 来源分布（6 条）：alphaXiv 2、OpenAlex 1、Bohrium 1、exaly 1、ScienceDirect/Scopus 1。
- 输出 `data/hindex_expand72.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，6 行）。

## 填上 6 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 7 | Wan-Li Zhan | 7 | OpenAlex | caution: OpenAlex作者页开页核到H-index: 7、Citation count: 184，ORCID 0000-0002-9467-6655，作品含锚点Filtering T-Type Switch (MWTL2022)与Reconfigurable Filtering Power Divider (TCAS-I2022)，华南理工微波滤波方向一致；二次换词检索后重开同页仍为7，汇总复查开页再现h=7。 |
| 40 | Baoshun Zhang | 37 | Bohrium | caution: Bohrium档案357篇/5,057引用/h-index 37，开页核到该数值；机构University of Science and Technology of China;Suzhou Institute of Nano-Tech and Nano-Bionics,Chinese Academy of Sciences，最新作含GaN-on-Si Bidirectional Switch，与锚点GaN双向开关/p-GaN HEMT方向匹配；二次换词检索复现同值，汇总复查再现h=37。 |
| 44 | Guohao Yu | 19 | exaly | caution: exaly档案117篇/1,445引用/h-index 19，开页核到该数值；作品以GaN HEMT/p-GaN为主，含锚点Enhancement-Mode GaN Monolithic Bidirectional Switch (EDL2025)与Hydrogen Plasma Treated p-GaN Gate HEMTs (EDL2024)，苏州纳米所方向匹配；二次换词检索复现同值，汇总复查再现h=19。 |
| 46 | Jainaveen Sundaram | 5 | alphaXiv | caution: alphaXiv页开页核对Papers 18/Citations 80/h-index 5，论文表含锚点A 300MB SRAM 2.5D chiplet (ISSCC2025)及SRAM in-memory/chiplet方向作品，现标Microsoft AI System Architect；二次换词检索复现同值，汇总复查再现h=5。 |
| 70 | Zhongming Zeng | 43 | ScienceDirect/Scopus | caution: ScienceDirect/Scopus档开页核到355 Documents/6,814 Citations/h-index 43，机构Suzhou Institute of Nano-tech and Nano-Bionics, Chinese Academy of Sciences，页内含p-GaN/AlGaN/GaN等GaN作品及与B. Zhang的合作，与锚点GaN双向开关/p-GaN HEMT作者Zeng Zhongming匹配；二次换词检索复现同值，汇总复查再现h=43。 |
| 88 | Dong Dong | 46 | alphaXiv | caution: alphaXiv档开页核对Papers 327/Citations 10,538/h-index 46，身份为Virginia Tech EE Associate Professor，方向power conversion/SiC converters，代表作均为VT功率电子，与锚点TPEL2021 SiC MOSFET第三象限导通损耗的VT CPES共作者身份匹配；二次换词检索复现同值，汇总复查再现h=46。 |

## 留空

以下 104 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定、打开页抽不到数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Hui-Yang Li | 452 | 57.9 | 华南理工锚点可核，但OpenAlex作者页开页抽不到h数值，其余同名/异名结果不可用。 |
| 2 | Cheng-Jie Hu | 1787 | 22.0 | OpenAlex页显示h=4但混入Charles Hu/Chenge Hu等异名旧作，属合并档案。 |
| 3 | Ning-Zheng Sun | 2279 | 18.0 | ORCID与两篇JSSC锚点一致，但作者页开页抽不到h数值。 |
| 4 | Weisen Zeng | 2472 | 17.0 | 作者页缺CICC2024锚点且开页抽不到h数值，疑碎片。 |
| 5 | Xuanming Zhang | 2476 | 17.0 | 仅核到西交利物浦GaN方向，未见可信h数值源。 |
| 6 | Yunsong Xu | 2823 | 15.0 | GaN锚点方向可核，但无h数值源且同名异领域结果多。 |
| 8 | Chanqi Huang | 4523 | 9.1 | 仅核到LTCC滤波锚点相关记录，未见h数值源。 |
| 9 | Jiachen Duan | 4753 | 8.6 | 西交利物浦GaN方向可核，但无h数值源且同名光子学结果混杂。 |
| 10 | Bohuai You | 5501 | 7.0 | 仅核到TMTT2026锚点论文记录，未见h数值源。 |
| 11 | Hai-Tao Lin | 5606 | 7.0 | 23.6-46.5GHz LNA锚点可核，但未见h数值源。 |
| 12 | Mijing Sun | 5770 | 7.0 | Microstrip-SAW锚点可核，但未见h数值源。 |
| 13 | Yanmei Xue | 5966 | 7.0 | 检索未定位到与锚点一致的作者档案及h数值。 |
| 14 | Yihan Ding | 6242 | 6.5 | ORCID仅2篇2026 EDL锚点作，未见h数值源。 |
| 15 | Shibin Zhang | 6292 | 6.3 | 检索未定位到与锚点一致的作者档案及h数值，同名风险高。 |
| 16 | Brando Perez Esparza | 6354 | 6.0 | Intel Guadalajara与两锚点一致，OpenAlex作者页开页抽不到h数值。 |
| 17 | Esdras Juarez Hernandez | 6375 | 6.0 | Intel Guadalajara与两锚点一致，OpenAlex作者页开页抽不到h数值。 |
| 18 | Siwei Zhang | 6539 | 6.0 | 华南理工V-Band LNA锚点可核，但未见h数值源且同名极多。 |
| 19 | Xiao-Sheng Liufu | 6578 | 6.0 | InGaP/GaAs HBT锚点可核，但未见h数值源。 |
| 20 | He Guan | 6740 | 5.6 | 检索结果多为西北工业大学同名GaN作者，与锚点机构未证一致，无可信h。 |
| 21 | Hao Cui | 6971 | 5.1 | Vertical GaN Fin-JFET锚点可核，但未定位到无合并的h数值源，同名极多。 |
| 22 | Hao Tian | 6972 | 5.1 | 检索未定位到与GaN锚点一致的作者档案及h数值，同名极多。 |
| 23 | Ivona Mitrovic | 6996 | 5.1 | 利物浦大学GaN方向与锚点一致，但公开检索未见可核h数值。 |
| 24 | Dileep Kurian | 7386 | 5.0 | Intel锚点论文可确认，未见其h-index公开数值。 |
| 25 | Liang Zhou | 7554 | 5.0 | 上交大RF/EMC本人可确认，但检索到的h值均为同名他人（南邮/武理工等），存疑留空。 |
| 26 | Shao Fei Bo | 7695 | 5.0 | 华南理工锚点论文可确认，未见h数值。 |
| 27 | Shiqiang Wu | 8427 | 4.0 | exaly开页现值h=4且含锚点三篇，但检索摘要旧值h=1、二次换词未复核到同值，数值冲突留空。 |
| 28 | Haotian Ji | 8547 | 3.6 | 未检索到与GaN锚点匹配的h数值，同名结果为其他方向。 |
| 29 | Harm van Zalinge | 8549 | 3.6 | 利物浦大学GaN锚点一致，未见h数值。 |
| 30 | Jun-Fa Mao | 8583 | 3.6 | Research.com页机构与锚点LTCC论文均匹配，但开页抽不到h数值。 |
| 31 | Lek Baubutr | 8599 | 3.6 | 垂直GaN锚点可确认，未见h数值。 |
| 32 | Zifeng Qu | 8718 | 3.6 | GaN双向开关等锚点相关工作可确认，未见h数值。 |
| 33 | Jingtian Dang | 8935 | 3.5 | Georgia Tech锚点论文可确认，未见h数值。 |
| 34 | Le Feng Xu | 8994 | 3.5 | 滤波器方向可确认，未见与锚点匹配的h数值。 |
| 35 | Kai Xuan | 9324 | 3.3 | Lansus/华南理工合作锚点可确认，未见h数值。 |
| 36 | Alejandro Cardenas Lopez | 9355 | 3.0 | Intel锚点可确认，检索到的同名h相关结果为医学/传播方向。 |
| 37 | Anuradha Srinivasan | 9405 | 3.0 | Intel本人及锚点可确认，未见h数值。 |
| 38 | Arun Radhakrishnan | 9416 | 3.0 | Intel锚点可确认，检索到的h=17为药学同名者。 |
| 39 | Asma Beevi K. T. | 9425 | 3.0 | Intel cryo-CMOS锚点可确认，未见h数值。 |
| 41 | Daniel Lake | 9606 | 3.0 | 锚点作者作Dan Lake，未见可确认本人的h数值。 |
| 42 | Dileep J. Kurian | 9635 | 3.0 | 与#24应为同一Intel作者、cryo-CMOS锚点可确认，未见h数值。 |
| 43 | Erika Ramirez Lozano | 9673 | 3.0 | Intel锚点可确认，未见h数值。 |
| 45 | Ilya Klotchkov | 9855 | 3.0 | 仅见JSSC2021锚点作者名单，无本人h数值页。 |
| 47 | James Greensky | 9889 | 3.0 | 仅见ISSCC2025作者记录，无h数值页。 |
| 48 | Kamakhya Prasad Sahu | 10046 | 3.0 | 检索命中同名影视/其他领域，无Intel锚点匹配的h页。 |
| 49 | Leonid Azarenkov | 10127 | 3.0 | 仅见ISSCC2025/2019作者名单，无本人h数值页。 |
| 50 | Mikhail Moiseev | 10226 | 3.0 | 同名混杂且仅见Intel锚点记录，无可核h数值页。 |
| 51 | Mukesh Bhartiya | 10281 | 3.0 | 命中近名Mukesh Shankar Bharti等非锚点记录，无匹配h页。 |
| 52 | Paolo Aseron | 10337 | 3.0 | ORCID/OpenAlex可证Intel与ISSCC2025，但无h数值可见页。 |
| 53 | Prerna Budhkar | 10387 | 3.0 | exaly开页h=4但仅5篇至2021年、缺ISSCC2025锚点，属碎片记录。 |
| 54 | Robert Munoz | 10433 | 3.0 | 仅见ISSCC2025作者记录，无h数值页。 |
| 55 | Ronald Kalim | 10439 | 3.0 | 仅见Intel/早期模拟VLSI记录，无h数值页。 |
| 56 | Saksham Soni | 10467 | 3.0 | 同名混杂，仅见JSSC2021作者名单，无匹配h页。 |
| 57 | Saransh Chhabra | 10491 | 3.0 | 仅见Intel作者名单与同名记录，无h数值页。 |
| 58 | Satish Yada | 10494 | 3.0 | 仅见Intel论文/专利记录，无h数值页。 |
| 59 | Satoshi Suzuki | 10497 | 3.0 | 同名众多，命中h页为教育技术领域非Intel Cryo-CMOS作者。 |
| 60 | Shavindra P. Premaratne | 10540 | 3.0 | PaperPulse开页显h=16但仅列14篇且缺JSSC2021锚点、i10=22与篇数不自洽，按碎片留空。 |
| 61 | Shawna Liff | 10542 | 3.0 | 仅见Intel专利记录，无h数值页。 |
| 62 | Sirisha Rani Kale | 10595 | 3.0 | 仅见Intel/JSSC2021作者与简介记录，无h数值页。 |
| 63 | Sriram Kabisthalam Muthukumar | 10606 | 3.0 | 仅见Intel专利与ISSCC2025记录，同名h页方向不符。 |
| 64 | Suresh Kadavakollu | 10633 | 3.0 | 仅见ISSCC2025作者名单，无h数值页。 |
| 65 | Thomas Thomas | 10672 | 3.0 | 锚点作Thomas P. Thomas，同名混杂且无匹配h数值页。 |
| 66 | Vinayak Honkote | 10730 | 3.0 | 仅见Intel/Drexel履历与论文记录，无h数值页。 |
| 67 | Weisheng Wang | 10762 | 3.0 | 锚点为XJTLU GaN团队，检得exaly同名档代表作不符、同名存疑。 |
| 68 | Xavier Brun | 10796 | 3.0 | 确认为Intel ISSCC2025作者，但未检得可见h数值。 |
| 69 | Yuhao Zhu | 10948 | 3.0 | ResearchGate为自动生成页无h，exaly为Youhua Zhu异人。 |
| 71 | Boyan Wang | 11090 | 2.5 | exaly PDF含锚点且h=11，但版本为2025-02-01、仅13篇，过时且二次检索未复核同值。 |
| 72 | Chenyan Zheng | 11097 | 2.5 | 未检得与GaN电压基准锚点匹配的h档，余为同名异方向。 |
| 73 | Jun-Hui Ou | 11199 | 2.5 | 确认华南理工锚点作者，但未检得可见h数值。 |
| 74 | Xiang Lin | 11332 | 2.5 | 确认Virginia Tech CPES锚点作者，但未检得可见h数值。 |
| 75 | Asra Ali | 11595 | 2.1 | alphaXiv档含DAC2026锚点并已开页，但页内无h数值。 |
| 76 | Chengmurong Ding | 11711 | 2.1 | 仅见XJTLU GaN学生署名，未检得h档。 |
| 77 | Jeremy Kun | 12255 | 2.1 | alphaXiv档含DAC2026锚点并已开页，但页内无h数值。 |
| 78 | Jevin Jiang | 12262 | 2.1 | 确认Google DAC2026作者，但未检得可见h数值。 |
| 79 | Jinghui Liu | 12328 | 2.1 | 未定位与LTCC滤波器锚点匹配的作者档，常见名存疑。 |
| 80 | Michael Craven | 12694 | 2.1 | 检得的TED2021作者名单未见该名，锚点匹配存疑且无h。 |
| 81 | Run-Feng Chen | 13003 | 2.1 | 仅见RFIC2025目录，未检得匹配h档。 |
| 82 | Simon Langowski | 13168 | 2.1 | 确认MIT DAC2026作者，但未检得可见h数值。 |
| 83 | Tianhao Huang | 13301 | 2.1 | alphaXiv档含DAC2026锚点并已开页，但页内无h数值。 |
| 84 | Xingchen Yao | 13518 | 2.1 | 未检得与LiNbO3/SiC SAW锚点匹配的h档。 |
| 85 | Qing-Yi Guo | 13910 | 2.0 | 确认CityU Fabry-Pérot天线作者，但未检得可开页核实的h数值，Scopus h=6为武汉同名档。 |
| 86 | Chao Ding | 14117 | 1.5 | 仅确认锚点共作者身份，未检得匹配h档。 |
| 87 | Cyril Buttay | 14183 | 1.5 | AD档检索摘要含锚点且h=33，但开页抽不到数值，且旧合作者页作32冲突，严格留空。 |
| 89 | Guo-Quan Lu | 14321 | 1.5 | Virginia Tech封装方向与锚点一致，但开页仅见Research.com D-index=54而非明确h-index，且二次换词未复核同值，exaly另有碎片记录。 |
| 90 | Huiqing Wen | 14402 | 1.5 | XJTLU/GaN方向及锚点论文一致，但exaly h=49与alphaXiv开页h=56数值冲突。 |
| 91 | Ivona Z. Mitrovic | 14420 | 1.5 | Liverpool GaN方向一致，但仅间接检索到h=32，开来源页抽不到数值。 |
| 92 | Jingyue Wu | 14505 | 1.5 | 检索到的h=13为NVIDIA软件方向同名者，与GaN p-FET锚点不符。 |
| 93 | Joseph Kozak | 14540 | 1.5 | Virginia Tech GaN可靠性方向一致，但未检索到可核h数值。 |
| 94 | Kain Lu Low | 14560 | 1.5 | exaly开页h=14且列有锚点GaN p-FET论文，但多次二次独立换词检索未再复核到同值，按严格口径留空。 |
| 95 | Liang Jing | 14623 | 1.5 | 同名多且机构/方向无法唯一锁定，未见锚点一致的h数值。 |
| 96 | Liang Xu | 14626 | 1.5 | 锚点为卫星滤波PA，检索h值属其他同名方向，无法确认同一人。 |
| 97 | Liying Cai | 14649 | 1.5 | 锚点论文可确认，但未检索到该作者可核h数值。 |
| 98 | Miao Cui | 14710 | 1.5 | XJTLU GaN方向一致，但未检索到锚点一致的h数值，同名记录多。 |
| 99 | Ping Zhang | 14830 | 1.5 | 同名严重混杂，检索h=51为信息学方向，与p-GaN锚点不符。 |
| 100 | Qiyi Guo | 14856 | 1.5 | 仅确认锚点论文作者身份，未检索到可核h数值。 |
| 101 | Qiyuan Zhang | 14858 | 1.5 | 同名多，未检索到GaN Micro-LED/MIS-HEMT方向一致的h数值。 |
| 102 | Shengchang Lu | 14974 | 1.5 | ORCID列有锚点论文，但未检索到可核h数值。 |
| 103 | Slavko Mocevic | 15010 | 1.5 | Virginia Tech/ABB SiC方向一致，但exaly开页抽不到h数值。 |
| 104 | Su-Li Song | 15029 | 1.5 | 未检索到与双同轴谐振器滤波器锚点一致的作者h数值。 |
| 105 | Xin Yu Zhou | 15163 | 1.5 | CityU/PolyU Doherty方向一致，但未检索到可核h数值，同名记录多。 |
| 106 | Yan Jun Peng | 15202 | 1.5 | 仅确认Lansus GaAs HBT Doherty锚点，未检索到可核h数值。 |
| 107 | Ye Liang | 15219 | 1.5 | XJTLU/Liverpool GaN方向一致，但未检索到可核h数值。 |
| 108 | Yichao Yang | 15232 | 1.5 | 同名多，未检索到GaN电压基准方向一致的h数值。 |
| 109 | Yinchao Zhao | 15249 | 1.5 | XJTLU GaN方向一致，但未检索到可核h数值。 |
| 110 | Yogesh K. Ramadass | 15261 | 1.5 | TI能量收集/功率方向与锚点一致，但未检索到可核h数值。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立换词检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据，粗筛亦无增益。

## 自检

- 填 6 + 留空 104 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand72.csv` 6 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand72.csv` 与 `docs/hindex-expand72.md` 两文件，未改既有文件，未 build/commit/push。
