# h-index Expand73（2027-01-02）

基线 HEAD `30f6af7`（Expand72 已并入）。口径沿用 `docs/hindex-expand72.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；打开页抽不到 h 数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立换词检索复核同值，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand72 并入后 persons 25,335、图内已有 `h_index` 3,160 人；按同一排除口径复算未尝试且无 h 池 3,549 人（有 score 172 人、score 空 3,377 人；历批留空已尝试名 18,497 个）。本轮候选 110 人全部为有 score 者（按 `weighted.score` 降序、同分姓名升序，最高 Hao Qiu 31.0、战力第 1,158 名，无 Top1000 候选；最低 Markus Thalmann 0.9、战力第 15,866 名）。本批后余池 3,439 人（有 score 62 人、score 空 3,377 人）。

## 结果总览

- 候选 110 人全部主检索完成（五子批检索合计 169 次、打开来源页核对 17 次；汇总补检/复查检索 6 次、开页 3 次，含子批检索失败的 Hao Qiu 与 Ling-Chia Chen 补检），限流未检索 0 人，全程未遇 429。
- **最终填上 3 人，留空 107 人，填充率 3/110=2.7%**（上轮 6/110=5.5%）。汇总复查 3 人全部同值再现、无剔除。
- 基线 graph persons 25,335，图内已有 `h_index` 3,160 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand73.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 460/1000（46.0%）；本批无 Top1000 候选，Top1000 增量 +0，并入后仍 460/1000（46.0%），距 80% 判据还差 340 人。
- 来源分布（3 条）：exaly 2、College Monte Carlo 1。
- 输出 `data/hindex_expand73.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，3 行）。

## 填上 3 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 21 | Mohammad Al Faruque | 41 | College Monte Carlo | caution: 聚合页开页核到UC Irvine Electrical Engineering and Computer Science教授、h-index 41，代表作Energy Management-as-a-Service Over Fog Computing Platform (2015)，与锚点SMORE (DAC2024)的UC Irvine CPS/EDA作者Mohammad Abdullah Al Faruque身份一致；二次换词检索摘要再现41，汇总复查开页再现h=41。 |
| 88 | Cheng Zhang | 16 | exaly | caution: exaly档案64篇/848引用/h-index 16，开页核到该数值，列表含锚点Two-Timescale Optimization for Aerial Rotatable Antenna Array in Cell-Free Networks (TWC2026)及massive/cell-free MIMO作品，东南大学方向匹配；二次换词检索Bohrium东南大学档同为16，汇总复查开页再现h=16。 |
| 93 | Feng Shu | 50 | exaly | caution: exaly档案493篇/10,363引用/h-index 50，开页核到该数值，列表含锚点Adaptive Finite-Blocklength Optimization for the Communication–Sensing Tradeoff in Network-Assisted Full-Duplex Cell-Free ISAC Systems (TWC2026)，海南大学信息与通信工程学院教授身份与无线通信方向匹配；二次换词检索复现同值，汇总复查开页再现h=50。 |

## 留空

以下 107 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定、打开页抽不到数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Hao Qiu | 1158 | 31.0 | 南京大学无线供电锚点可确认，汇总补检未见可核h数值源。 |
| 2 | Kohei Horii | 3117 | 13.5 | 仅核到东京大学数字栅驱动论文锚点，未见可开页核验的h数值。 |
| 3 | Po-Hung Chen | 3390 | 12.3 | 仅核到NYCU无线输电/电源管理锚点，检索到的AD数值属他人，未见本人可核h。 |
| 4 | Fu-Bin Yang | 4114 | 10.0 | 仅核到NYCU无线输电论文锚点，未见可核h数值，且同名物理方向作者干扰。 |
| 5 | Katsuhiro Hata | 5187 | 7.6 | 仅核到东京大学数字栅驱动锚点，未见可核h数值。 |
| 6 | Vojkan Vidojkovic | 5461 | 7.1 | 仅核到TU/e RF/星间链路锚点，未见可核h数值。 |
| 7 | Zhihui Ren | 5477 | 7.1 | 仅核到GaSb纳米线光电探测锚点，未见本人可核h，且同名化学方向作者干扰。 |
| 8 | Dao-Han Yao | 5565 | 7.0 | 仅核到NYCU无线输电论文锚点，未见可核h数值。 |
| 9 | Dibo Zhang | 5577 | 7.0 | 仅核到东京大学数字栅驱动锚点，未见可核h数值。 |
| 10 | Han-Lin Wang | 5632 | 7.0 | 仅核到NYCU SiC主动栅驱动锚点，未见本人h，且同名土木方向教授干扰。 |
| 11 | Kota Shiba | 5741 | 7.0 | AD摘要显示TSMC关联h=5，但开页抽不到数值；另有NIMS同名材料学者干扰。 |
| 12 | Mariam Ali Issa | 5784 | 7.0 | 仅核到UC Irvine CyberRL锚点，未见可核h数值。 |
| 13 | Yen-Yun Huang | 5998 | 7.0 | 仅核到NYCU能量采集锚点，未见可核h，且同名其他方向作者干扰。 |
| 14 | Yichen Zhang | 6002 | 7.0 | 常见名多位同名，未定位到与隔离DC-DC锚点一致且可核验的h。 |
| 15 | Dusan Milosevic | 6195 | 6.5 | AD页h=14但机构为University of Nis、代表作含无关论文，疑同名合并，与TU/e RF锚点不一致。 |
| 16 | Mark Bentum | 7109 | 5.1 | Research.com页机构TU/e、射电天文方向与锚点一致，但开页抽不到h数值。 |
| 17 | Dong Gyu Kim | 7419 | 5.0 | 仅核到成均馆BLE两点调制锚点，Research.com数值属Samsung材料方向同名者，未见本人可核h。 |
| 18 | Jonathan Fuh | 7541 | 5.0 | 仅核到NYCU无线输电锚点，未见可核h数值。 |
| 19 | Yoshitaka Yamauchi | 7868 | 5.0 | 仅核到东京大学Fibonacci DC-DC锚点，未见可核h，且同名医学方向作者干扰。 |
| 20 | Yi Shi | 8379 | 4.2 | 南京大学锚点下Bohrium h=15（32篇碎片）与Research.com D-index 52（302篇）冲突，常见名合并/碎片存疑。 |
| 22 | Tatsuo Omori | 9194 | 3.5 | 仅核到东京大学/庆应3D堆叠SRAM锚点，未见可核h数值。 |
| 23 | Tzu-Ning Liu | 9215 | 3.5 | 仅见ORCID与2023 TCAS-I无线供电锚点论文，无可见h的作者页。 |
| 24 | Xusheng Zhang | 9268 | 3.5 | 南京大学无线供电锚点一致，但检索只见论文全文，无h数值来源。 |
| 25 | Yaogan Liang | 9271 | 3.5 | 东京大学gate driver方向锚点可确认，但无可见h数值。 |
| 26 | Yuntao Jiang | 9298 | 3.5 | 常见名且结果多为同名异人，未找到与无线供电锚点一致的h页。 |
| 27 | Toru Sai | 9356 | 3.4 | 东京工芸大学教授、gate driver/DC-DC锚点一致，但两轮检索均无h数值。 |
| 28 | Rainier van Dommele | 10449 | 3.0 | TU/e星间链路锚点一致，但无可见h数值的作者页。 |
| 29 | Yu Shan Cheng | 10958 | 3.0 | Bohrium页h=11但13篇却2,243引用、与exaly的18篇/260引用冲突，疑同名合并。 |
| 30 | Yu-Hsien Li | 10964 | 3.0 | 仅见2021 JSSC锚点论文著录与同名专利，无h数值来源。 |
| 31 | Hiroki Yano | 11191 | 2.5 | 东京大学gate driver锚点一致，但无h数值且有医学同名干扰。 |
| 32 | Ling-Chia Chen | 11262 | 2.5 | NYCU SiC主动栅驱动锚点可确认，汇总补检未见本人h数值源。 |
| 33 | Pan Wang | 11295 | 2.5 | 常见名，检索到的h=20页为成都大学MXene方向，与GaSb纳米线锚点无法确认同一人。 |
| 34 | Ree Jin Joe | 11308 | 2.5 | 成均馆大学BLE锚点可确认，但无可见h数值。 |
| 35 | Toshiaki Inuma | 11360 | 2.5 | 东京大学gate driver锚点一致，但无h数值来源。 |
| 36 | Keiji Wada | 11469 | 2.4 | 東京都立大学锚点一致且已开ResearchGate页核查，但页内未抽到h数值。 |
| 37 | Dongyang Yan | 11921 | 2.1 | imec/VUB功放锚点一致，但无可见h数值。 |
| 38 | Junji Chen | 12461 | 2.1 | 南京大学无线供电锚点一致，但无h数值且有医学同名干扰。 |
| 39 | Kai Zhao | 12484 | 2.1 | 中科院半导体所光电探测锚点可确认，但常见名且无h数值来源。 |
| 40 | Masato Motomura | 12700 | 2.1 | 北海道/东京科学大学教授锚点一致，但三轮检索均无可见h数值。 |
| 41 | Shinya Takamaeda-Yamazaki | 13177 | 2.1 | 东京大学/RIKEN锚点一致，但三轮检索均无可见h数值。 |
| 42 | Daiki Yamaguchi | 14233 | 1.5 | AIST gate drive锚点一致，但无h数值且有物理/医学同名干扰。 |
| 43 | Guozhen Shen | 14370 | 1.5 | 数值多源冲突（旧简介h-factor 76/79、CiteLink h=115、Research.com D-index 121），按冲突留空。 |
| 44 | Hyung Ki Huh | 14456 | 1.5 | 成均馆大学/SKAIChips BLE锚点一致，但无可见h数值。 |
| 45 | Ichiro Omura | 14462 | 1.5 | Research.com页机构与SiC方向、代表作均与锚点一致，但开页抽不到h数值，补检亦无其他h来源。 |
| 46 | Jianwen Hu | 14530 | 1.5 | 检索结果均为他人Ga2O3论文，未见与锚点绑定的作者档案或h值。 |
| 47 | Kazuto Mikami | 14630 | 1.5 | 仅见锚点论文（Mitsubishi Electric IGBT栅驱）及同机构会议记录，无h档案。 |
| 48 | Kenji Hatori | 14633 | 1.5 | 仅见锚点论文与Mitsubishi Electric的IGBT模块/专利记录，无h档案。 |
| 49 | Kexin He | 14638 | 1.5 | 见中科院半导体所β-Ga2O3偏振探测论文，但无h档案，且同名医学方向作者混杂。 |
| 50 | Koji Tanaka | 14643 | 1.5 | 常见名，检索到的h档案属异人，Mitsubishi Electric锚点作者无h来源。 |
| 51 | Ruizhi Wang | 14956 | 1.5 | 锚点作者仅ORCID两篇作品、无h，且与Cambridge二维材料同名者并存易混。 |
| 52 | Seok Kee Kim | 14999 | 1.5 | 见成均馆/SKAIChips的BLE调制器等论文记录，但无h档案。 |
| 53 | Shin-Ichiro Hayashi | 15037 | 1.5 | Synapse页显h=10且含锚点TPEL论文，但仅署名首字母、无机构且混入异人论文，属合并档案。 |
| 54 | Wenhao Ran | 15184 | 1.5 | ResearchGate自动生成作品页、Bohrium页均未见h数值。 |
| 55 | Yu Xia | 15335 | 1.5 | 极常见名，未见与TGV-IPD带通滤波锚点绑定的档案或h值，结果多为异人。 |
| 56 | Yuanhao He | 15344 | 1.5 | GaN方向与太赫兹超材料同名者并存，均无h档案。 |
| 57 | Yuanlei Zhang | 15345 | 1.5 | 唯一带h=14的Bohrium档案属磁性材料方向，与GaN p-FET锚点不一致，系异人。 |
| 58 | Yueyang Liu | 15353 | 1.5 | 中科院半导体所身份与Ga2O3方向可确认，但两次检索均未见h档案。 |
| 59 | Yueying Mao | 15354 | 1.5 | 仅见锚点TVT论文作者列表记录，无个人档案或h值。 |
| 60 | Yuhan Wang | 15356 | 1.5 | 锚点为清华RISC-V GPGPU作者，带h=9的档案属Stanford空气质量方向异人。 |
| 61 | Yuhang Sun | 15358 | 1.5 | 锚点作者为南京邮电大学CF-RAN论文作者，无h档案，且同名异领域者众多。 |
| 62 | Yushi Guo | 15379 | 1.5 | 仅见锚点TVLSI束调整加速器论文作者记录，无档案或h值。 |
| 63 | Yusi Liu | 15380 | 1.5 | 检索未返回与LLC谐振变换器锚点绑定的作者记录或h值。 |
| 64 | Yuyang Wang | 15387 | 1.5 | 仅在SiC模块论文引用中见名，无h档案。 |
| 65 | Zhao Yuan | 15396 | 1.5 | University of Arkansas电力电子身份与锚点一致，但两次检索均无h档案。 |
| 66 | Zheng Lou | 15403 | 1.5 | 中科院半导体所身份与纳米线光电探测方向可确认，但两次检索均未见h档案。 |
| 67 | Zhongfang Zhang | 15419 | 1.5 | 仅核到西湖大学NbOx忆阻器相关论文，未见与锚点一致且可见h值的作者页。 |
| 68 | Zhuowen Feng | 15429 | 1.5 | 仅核到阿肯色大学博士生ORCID与SiC方向，未见可见h值的作者页。 |
| 69 | Adrian De Luis | 15450 | 1.0 | 仅核到S3Former论文与作者聚合页，未见可见h值。 |
| 70 | Choonsup Lee | 15454 | 1.0 | 核到NASA JPL超表面天线锚点作，但未见可见h值的作者页。 |
| 71 | Hai Zhang | 15460 | 1.0 | 同名众多，检索到的h值属其他方向，未能与GaN功放锚点对应。 |
| 72 | Jiafei Fu | 15466 | 1.0 | 核到东南大学cell-free MIMO锚点作，但未见可见h值的作者页。 |
| 73 | Kai Liao | 15474 | 1.0 | 同名众多，检索结果多为其他方向，未能与GaAs功放锚点对应。 |
| 74 | Luyang Fang | 15479 | 1.0 | 核到佐治亚大学统计方向锚点作，但未见可见h值的作者页。 |
| 75 | Runfeng Chen | 15497 | 1.0 | 检索到的同名者为钙钛矿量子点方向，与GaN低噪放锚点不一致。 |
| 76 | Shi-Yu Zhu | 15504 | 1.0 | 检索结果被他人占据，未核到锚点作者的h值页。 |
| 77 | Xincheng Xiong | 15520 | 1.0 | 核到华东交通大学交通流预测锚点作，但未见可见h值的作者页。 |
| 78 | Yifan Peng | 15525 | 1.0 | 同名众多，未能与V波段移相器锚点对应。 |
| 79 | Abbas Jamalipour | 15537 | 0.9 | 悉尼大学无线方向与锚点一致，但Research.com开页抽不到h，另见43与50互相冲突且过时。 |
| 80 | Anand Vikas Lalwani | 15551 | 0.9 | 核到斯坦福XLab Hall传感器方向，但未见可见h值的作者页。 |
| 81 | Arindam Maliik | 15566 | 0.9 | 仅核到imec的AiMC锚点作，未见可见h值的作者页。 |
| 82 | Binzhong Dong | 15578 | 0.9 | 核到高温光耦锚点作及相关论文，但未见本人可见h值的作者页。 |
| 83 | Bo Tan | 15579 | 0.9 | 核到cell-free RSMA/NOMA锚点作，但同名风险高且未见可见h值的作者页。 |
| 84 | Ce Zhang | 15591 | 0.9 | 锚点作者为港科大博士生，检索到的h值均为同名他人。 |
| 85 | Changjiang Sun | 15595 | 0.9 | 核到南洋理工DAB变换器方向锚点作，但未见可见h值的作者页。 |
| 86 | Changlu Liu | 15596 | 0.9 | 锚点作仅见会议目录，同名结果多为其他方向，未能对应。 |
| 87 | Chen Ji | 15602 | 0.9 | 核到南通大学有限码长massive MIMO锚点作，但未见可见h值的作者页。 |
| 89 | Christian Di Battista | 15620 | 0.9 | 两轮检索仅确认HSLU谷物湿度锚点论文，未找到h数值。 |
| 90 | Christoph Zumbuhl | 15624 | 0.9 | HSLU个人页确认锚点论文，未找到h数值。 |
| 91 | Eli De Poorter | 15659 | 0.9 | AD摘要同页总h=47与表格h=42、exaly另给h=43，三值冲突且AD开页未抽到数值。 |
| 92 | F. Richard Yu | 15668 | 0.9 | AD摘要h=134但开页未抽到数值，Carleton官方页仅给下限表述，无可开页核实的精确值。 |
| 94 | François Leduc-Primeau | 15688 | 0.9 | alphaXiv开页确认身份与Quark锚点论文但未抽到metrics；exaly旧版同时给h=12与h=6，冲突且过时。 |
| 95 | Fu Xiao | 15690 | 0.9 | 南京邮电大学身份确认，ResearchGate仅见篇数/引用未抽到h，且姓名常见。 |
| 96 | Guangyi Liu | 15702 | 0.9 | 中国移动研究院6G方向确认，未找到个人h数值。 |
| 97 | Gui Zhou | 15704 | 0.9 | FAU Erlangen-Nürnberg RIS/ISAC方向确认，ResearchGate为自动生成页，未找到h，且姓名常见。 |
| 98 | Hendrik Rogier | 15720 | 0.9 | alphaXiv开页核到h=54（549篇），但exaly给h=44（396篇），两源冲突。 |
| 99 | Ikumi Rachi | 15738 | 0.9 | 东京工业大学牛行为方向确认，未找到h数值。 |
| 100 | Jean-Pierre David | 15753 | 0.9 | alphaXiv检索摘要显示h=23，但开页全文未抽到metrics，且无第二来源同值。 |
| 101 | Jelle Jocqué | 15757 | 0.9 | Ghent University-imec天线/UWB方向确认，未找到h数值。 |
| 102 | Jinshui Miao | 15779 | 0.9 | 首轮仅确认VIR-EH作者名单，另有同名记录身份未核清，未找到可归属锚点的h。 |
| 103 | Josep M. Guerrero | 15788 | 0.9 | AD排名页h=174抓取约306天前且主题疑似合并，另有166与旧CV 33多值冲突。 |
| 104 | K. Asif Faruque | 15797 | 0.9 | University of Arkansas身份与Hall传感器方向确认，未找到h数值。 |
| 105 | Kenichi Takeda | 15813 | 0.9 | 信州大学农学部牛行为方向确认，未找到h数值。 |
| 106 | Koutarou Miyazaki | 15818 | 0.9 | 东京大学数字栅极驱动方向确认，未找到h数值。 |
| 107 | Leopoldo Garcia Franquelo | 15825 | 0.9 | AD摘要h=72但开页未抽到数值，无可开页核实的精确值。 |
| 108 | Lexi Xu | 15826 | 0.9 | Bohrium开页核到h=28（213篇），但其他源显示514/483篇，覆盖差异过大属碎片档案。 |
| 109 | Li Chao | 15827 | 0.9 | 东京工业大学牛行为方向确认，检索到的h=41属上海交通大学同名者，不可用。 |
| 110 | Markus Thalmann | 15866 | 0.9 | HSLU个人页确认锚点论文，未找到h数值。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立换词检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据，粗筛亦无增益。

## 自检

- 填 3 + 留空 107 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand73.csv` 3 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand73.csv` 与 `docs/hindex-expand73.md` 两文件，未改既有文件，未 build/commit/push。
