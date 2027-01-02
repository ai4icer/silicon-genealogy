# h-index Expand65（2027-01-02）

基线 HEAD `98824f1`（Expand64 已并入）。口径沿用 `docs/hindex-expand64.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand64 并入后 persons 23,740、图内已有 `h_index` 3,114 人；按同一排除口径复算未尝试且无 h 池 2,845 人（有 score 67 人、score 空 2,778 人；历批留空已尝试名 17,676 个）。Expand64 论文/师承入图新增学者，故有 score 池再现 67 人，本轮候选 110 人 = 有 score 67 人（按 `weighted.score` 降序、同分姓名升序，最高 Jianyi Zhou 28.2、战力第 1,272 名）+ score 空 43 人（图内无论文的师承端点，按论文数降序、同数姓名升序，锚点为导师/学生关系与 bio 学位信息）。本批后余池 2,735 人（有 score 0 人、score 空 2,735 人）；下一轮候选将全部来自 score 空层。

## 结果总览

- 候选 110 人全部主检索完成（四子批检索合计 242 次；`browser.open` 打开核对 19 次；汇总复查检索 3 次），限流未检索 0 人，全程未遇 429。
- **最终填上 3 人，留空 107 人，填充率 3/110=2.7%**（上轮 8/110=7.3%）。汇总复查 3 人全部再现原值、无剔除。
- 基线 graph persons 23,740，图内已有 `h_index` 3,114 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand65.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 451/1000（45.1%）；本批无 Top1000 候选（最高战力第 1,272 名），并入后仍 451/1000，Top1000 增量 0，距 80% 判据还差 349 人。
- 来源分布（3 条）：bohrium 2、exaly 1。
- 输出 `data/hindex_expand65.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，3 行）。

## 填上 3 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 27 | Zhang-Cheng Hao | 50 | bohrium | caution: Bohrium scholar profile, 244 papers/9749 citations, Southeast University Professor (2011-present); anchor paper 'A Grid-Based Competitive Mixture of Experts Approach...' in profile list, direction SIW/filters/phased arrays consistent; independent recheck search reproduced same 9749 citations/h-index 50/244 papers。汇总复查再现h=50。 |
| 38 | Yaoming Huang | 2 | bohrium | caution: Bohrium 学者档案，17 papers / 22 citations / h-index 2；本人清单含两篇锚点作 'A Dual-Polarized Aperture-Sharing Phased-Array Antenna for 5G (3.5, 26) GHz Communication' 与 'A Design Method to Realize Manufacture-Friendly Millimeter-Wave Folded Substrate Integrated Waveguide Bandpass Filters'，研究方向含 phased array antenna / SIW filters 与锚点一致；独立换词复核检索再现同一档案及 h=2/17篇/22引用。汇总复查再现h=2。 |
| 57 | Naofal Al-Dhahir | 72 | exaly | caution: exaly作者发表清单（数据库快照2026-12-18，打开核对），705篇/23,994引用/h=72；锚点作From Fixed to Fluid: Two-Loop Optimization for FAS Relay-Assisted Vehicular AirComp Networks在清单中（第688条），无线/RIS方向与图内锚点一致；独立复核检索再现705篇/23,994引用/h=72（2023年旧Google Scholar h=59为过时值未采用）。汇总复查再现h=72。 |

## 留空

以下 107 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。score 空者战力排名/score 记「—」。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Jianyi Zhou | 1272 | 28.2 | 两次+换词检索仅见东南大学天线/SIW论文与ORCID，无本人h-index档案；同名Jian Zhou exaly旧快照非本人 |
| 2 | Weiheng Chen | 1577 | 23.9 | exaly档案(17篇/128引/h5)锚点作在清单，但含无关2016汽油调合合并篇，且独立复核检索未再现该档案(仅同名材料方向h22)，按合并档案/复核未再现留空 |
| 3 | Hongji Fan | 1824 | 21.0 | 锚点词与site:exaly检索均无本人h档案，仅同名光学等无关结果 |
| 4 | Yiqiu Liang | 1839 | 21.0 | 锚点词与site:exaly检索均无本人h档案 |
| 5 | Hao Ji | 2865 | 14.0 | exaly同名Hao Ji为生物/环境方向(29篇/h13等)，与东南大学LNA锚点不一致，无本人档案 |
| 6 | Jinghao Chen | 2946 | 13.6 | 宁波大学DPD锚点确认身份，但site:exaly无结果，无本人h数值 |
| 7 | Xiaowei Wang | 3013 | 13.5 | exaly同名Xiaowei Wang为医学等方向(h33/h14)，与东南大学balun LNA锚点不一致 |
| 8 | Zhuang Xu | 3037 | 13.3 | DPD锚点与site:exaly检索均无本人h档案，同名结果为医学/物理方向 |
| 9 | Shilin Yang | 3227 | 12.5 | SIW滤波器锚点与site:exaly检索均无本人h档案(所见h为合作者YaoMing Huang) |
| 10 | Jianfeng Zhai | 3741 | 10.5 | 三次检索确认东南大学身份，但无本人h档案(所见h50为合作者Zhang-Cheng Hao) |
| 11 | Wanjing Huang | 3826 | 10.2 | alphaxiv同名Wanjing Huang为UCSB CS方向(h2)，与东南大学filtenna锚点不一致；site:exaly无结果 |
| 12 | Liyu Zhu | 3843 | 10.1 | filtenna/相控阵锚点与site:exaly检索均无本人h档案 |
| 13 | Gaoming Xu | 3927 | 10.0 | 三次检索确认宁波大学PA方向身份，但无本人h档案，所见bohrium h为合作者/同名他人 |
| 14 | Ayca Akkaya | 4225 | 9.5 | EPFL SAR ADC锚点确认身份，site:exaly无结果，无本人h数值 |
| 15 | Zhiying Xia | 4569 | 8.6 | 衰减器锚点与site:exaly检索均无本人h档案，同名结果为光声方向 |
| 16 | Firat Celik | 4595 | 8.5 | EPFL PAM-4锚点确认身份，site:exaly无结果，无本人h数值 |
| 17 | Jun Hua | 4618 | 8.5 | Doherty PA锚点与site:exaly检索均无本人h档案 |
| 18 | Jun Xu | 4766 | 8.1 | exaly Jun Xu(255篇/h44)开页核对为材料/电池/硅纳米线方向，无filtenna锚点，系同名他人；其余同名档案亦不一致 |
| 19 | Taijun Liu | 5019 | 7.5 | 仅见exaly 2025-02旧快照(h18,116篇)，与现exaly提示177篇/2.5K引不一致，属过时/碎片数值，留空 |
| 20 | Zhaoyi Wang | 5044 | 7.3 | filtenna/MIMO锚点与site:exaly检索均无本人h档案，同名结果为CS/医学方向 |
| 21 | Chenrui Xu | 5299 | 7.0 | 仅1篇锚点作(ORCID确认东南大学)，site:exaly无结果，无本人h数值 |
| 22 | Bofan Chen | 5914 | 6.5 | 衰减器锚点与site:exaly检索均无本人h档案，同名结果为CS方向 |
| 23 | Li Qian | 6483 | 5.6 | filtenna锚点与site:exaly检索均无本人h档案；所见Qian Li exaly(h26)姓名顺序/方向不一致 |
| 24 | Yan Lv | 7493 | 5.0 | GaAs PA锚点与site:exaly检索均无本人h档案 |
| 25 | Chuanchuan Wan | 7789 | 4.2 | LNA锚点与site:exaly检索均无本人h档案 |
| 26 | Nianzu Zhang | 7909 | 4.2 | 行为模型锚点与site:exaly检索均无本人h档案(所见h50为合作者Zhang-Cheng Hao) |
| 28 | Dohyeon Kwon | 9272 | 3.0 | exaly Dohyeon Kwon(KAIST)开页h数值与检索不一致(16→17)，引用学科为机械/航空/物理，无MLSE锚点，疑同名/合并档案，留空 |
| 29 | Haili Zhang | 9399 | 3.0 | 两次检索未找到与 FAS relay vehicular AirComp 锚点作一致且 h 可见的本人档案 |
| 30 | Wenhua Zhao | 10356 | 3.0 | 检索到的 alphaXiv 档案为南京农业大学 LLM 方向同名他人，与 DPD/RF PA 锚点不符；未找到本人一致档案 |
| 31 | Tianxiang Ji | 10846 | 2.5 | 检索主要返回同组 Yaoming Huang 的 Bohrium 档案，不得误填同组他人 h；未找到本人一致档案 |
| 32 | Hongwei Guo | 11640 | 2.1 | 常见名，检索混入其他方向同名者，未找到与 2-6 GHz receiver 锚点一致且 h 可见的本人档案 |
| 33 | Jiancong Du | 11788 | 2.1 | 两次检索未找到与 2-6 GHz receiver 锚点一致且 h 可见的本人档案 |
| 34 | Jiangbo Yang | 11792 | 2.1 | 两次检索未找到与 Doherty PA 锚点一致且 h 可见的本人档案 |
| 35 | Tianyang Cao | 12792 | 2.1 | Bohrium 本人档案显示 12 篇/7 引用/h=2，但打开页面可见清单未出现两篇锚点作，复核检索仅再现同组 Yaoming Huang 档案中含其作者名的锚点作，未能核实本人清单含锚点作，疑碎片/截断档案，留空 |
| 36 | Wenbo Fan | 12910 | 2.1 | 检索到无线通信方向同名者但未证明与 Fast Estimation IBFD 锚点为同一人，且无可见 h |
| 37 | Yan Yao | 13044 | 2.1 | 检索到的高 h 档案为电池/材料方向同名他人（h=81/83），与东南大学 RF-IC 锚点不符，不得误填 |
| 39 | Yingyao Zou | 13101 | 2.1 | 两次检索（含站点限定）未找到本人 h 档案 |
| 40 | Yuwen Huang | 13215 | 2.1 | 两次检索未找到与 beta-Ga2O3 phototransistor 锚点一致且 h 可见的本人档案 |
| 41 | Hengfei Xu | 13373 | 2.0 | 确认南京工程学院天线方向及 ORCID 线索，但未找到 h 可见的本人档案 |
| 42 | Letian Wen | 13379 | 2.0 | 检索主要返回同组 Yaoming Huang 的 Bohrium 档案，不得误填同组他人 h；未找到本人一致档案 |
| 43 | Tianxiang Jin | 13396 | 2.0 | 两次检索未找到与 differentially fed dual-polarized antenna array 锚点一致且 h 可见的本人档案 |
| 44 | Danyu Zhou | 13636 | 1.5 | 两次检索（含站点限定）未找到本人 h 档案 |
| 45 | Donggeon Kim | 13669 | 1.5 | alphaXiv 档案为中央大学 AI 方向同名他人，与 wireline MLSE 锚点不符；ORCID 线索无 h 数值 |
| 46 | Lin Xin | 14050 | 1.5 | 公开论文作者序为 Xin Lin，两次检索未找到与 DPD 锚点一致且 h 可见的本人档案 |
| 47 | Luxin Jin | 14073 | 1.5 | 两次检索未找到与 Centroid-Index DPD 锚点一致且 h 可见的本人档案 |
| 48 | Wentao Lin | 14503 | 1.5 | 检索结果为管理/体育等同名他人，未找到与 Centroid-Index DPD 锚点一致的本人档案 |
| 49 | Zhaoyu Fang | 14685 | 1.5 | 站点限定检索仅命中生物信息方向同名作者所在他人档案，未找到与 step attenuator 锚点一致的本人档案 |
| 50 | Haitao Zhao | 14728 | 1.2 | 常见名，检索混入医学/药学/材料等同名他人，未找到与 filtenna 锚点一致且 h 可见的本人档案 |
| 51 | Yunlong Lu | 14732 | 1.2 | 确认宁波大学天线/功放方向及 ORCID 线索，但未找到 h 可见的本人档案；Bohrium 命中均为他人档案 |
| 52 | Fei Xu | 14740 | 1.0 | 极常见名，检索混入材料/计算/医学等同名他人，Bohrium 命中为癌症方向他人，未找到与 OTA calibration 锚点一致的本人档案 |
| 53 | Min Ye | 14764 | 1.0 | 确认宁波大学 Doherty-CP 天线锚点作作者身份，但未找到 h 可见的本人档案 |
| 54 | Pu Wei | 14771 | 1.0 | 确认南京工程学院天线方向及与 Hengfei Xu 合作关系，但未找到 h 可见的本人档案 |
| 55 | Fumiyuki Adachi | 14941 | 0.9 | Research.com 档案机构/方向一致（Tohoku University 无线通信）但打开页面 h 数值不可见；检索仅见 2017 年会议 bio 称 Google Scholar h=72（>20,500 引用），属过时数值，留空 |
| 56 | Maged Elkashlan | 15085 | 0.9 | 仅见Research.com学科D-index=73（303篇学科子集，打开页无h数值）与旧bio h=73，alphaXiv/ADSI打开页均无h数值，口径冲突/不可核，留空 |
| 58 | Tuo Wu | 15262 | 0.9 | 常见名；锚点检索仅见FAS论文与合作者页，无本人h档案可核，留空 |
| 59 | Yujin Choi | 15333 | 0.9 | 同名多（ML/医学等）；wireline方向仅见论文，无本人h档案可核，留空 |
| 60 | Chuanqing Liu | 15386 | 0.6 | 仅见天线论文记录，无本人h档案可核，留空 |
| 61 | Jifu Huang | 15412 | 0.6 | 仅见宁波大学天线论文记录，无本人h档案可核，留空 |
| 62 | Lingguo Min | 15430 | 0.6 | 仅见ORCID 2篇记录，无h数值档案，留空 |
| 63 | Liying Sun | 15433 | 0.6 | exaly同名档案为植物病毒方向（131篇/h=19）与宁波大学天线锚点不符，合并/同名存疑，留空 |
| 64 | Rong Lu | 15450 | 0.6 | exaly同名档案为凝聚态/生物等方向，与东南大学毫米波锚点不符，同名存疑，留空 |
| 65 | Shu Jiang | 15463 | 0.6 | exaly同名档案为地质/天然气方向，与南京天线锚点不符，同名存疑，留空 |
| 66 | Xiaozhou Zhang | 15483 | 0.6 | alphaXiv同名档案为自动驾驶方向，与中国移动研究院OTA锚点不符，留空 |
| 67 | Xuan He | 15488 | 0.6 | 常见名；filtenna锚点检索无本人h档案可核，留空 |
| 68 | Abdullah Talayhan | — | — | EPFL/Vaudenay 2025锚点确认身份，但无h档案可核，留空 |
| 69 | Alexandra Thoma | — | — | EPFL/Amstad 2024锚点确认身份，但无h档案可核，留空 |
| 70 | Alexandre Duc | — | — | EPFL/Vaudenay 2015锚点确认身份，但无h档案可核，留空 |
| 71 | Alvaro Lino Boris Charlet | — | — | EPFL/Amstad 2022锚点确认身份，但无h档案可核，留空 |
| 72 | Amit Chowdhary | — | — | Michigan/Hayes 1997 FPGA锚点确认身份；exaly仅见拼写不同的Amit Choudhary档案，存疑不填，留空 |
| 73 | Andrea Felice Caforio | — | — | EPFL/Vaudenay 2023锚点确认身份，但无h档案可核，留空 |
| 74 | Antoine Claude Jean Vian | — | — | EPFL/Amstad 2018锚点确认身份，但无h档案可核（检索到的h为导师Amstad的，不误填），留空 |
| 75 | Antoine Dorcier | — | — | EPFL/Dyson 2006锚点确认身份，但无h档案可核，留空 |
| 76 | Antoine Murat | — | — | EPFL/Guerraoui锚点确认身份，但无h档案可核，留空 |
| 77 | Antoine Philippe Van Muyden | — | — | EPFL/Dyson 2020锚点确认身份（14篇记录），但无本人h数值（检索到的h为同组Bobbink的，不误填），留空 |
| 78 | Anwar Qasem M Alanazi | — | — | exaly档案打开核对仅16篇（2021-2025）/119引用/h=6，缺EPFL/Graetzel时期2019年JACS等锚点作，属碎片档案，留空 |
| 79 | Anwitaman Datta | — | — | EPFL/Aberer 2006、NTU身份确认；Research.com打开页无h数值，ADSI/exaly无档案，留空 |
| 80 | Apoorv Vyas | — | — | EPFL/Bourlard 2022锚点确认身份，但无h档案可核（检索到的h为导师组他人的，不误填），留空 |
| 81 | Arash Alahgholipour Omrani | — | — | exaly档案打开核对仅12篇（2015-2020）/h=12，缺EPFL/Kis时期2012年锚点作且含重复计数，属碎片档案，留空 |
| 82 | Aravind Kumar Chandiran | — | — | EPFL/Graetzel 2013锚点确认身份；ADSI打开页无h数值，exaly无档案，留空 |
| 83 | Aravind Menon | — | — | EPFL/Zwaenepoel 2009 Xen锚点确认身份，但无h档案可核，留空 |
| 84 | Ariana Serban | — | — | 锚点确认（EPFL/Xile Hu组/HER电催化），但两次检索未找到本人可见h-index的完整档案 |
| 85 | Arianna Marchioro | — | — | 锚点确认（EPFL 2014/Grätzel/Moser），三次检索未找到本人可见h-index档案；检索中h数值属他人 |
| 86 | Armin Alaghi | — | — | alphaXiv档案锚点一致（Michigan PhD/随机计算/Hayes共著，75篇）但打开页面未显示h-index，三次检索无可见h数值 |
| 87 | Arsany Hany Abdelmessih Guirguis | — | — | exaly显示h=6但仅12篇/138引用，明显少于alphaXiv的17篇且漏重要合作学习工作，属碎片档案，留空 |
| 88 | Artem Pulkin | — | — | 锚点确认（EPFL/Yazyev），仅见旧CV篇数/引用总数无h数值，两次检索无完整h档案 |
| 89 | Arvindh Sekar | — | — | 锚点确认（EPFL 2022/Sivula），两次检索未找到本人h档案；检索中h数值属他人 |
| 90 | Ashtosh Sapru | — | — | 锚点确认（EPFL-Idiap/Bourlard），site:exaly无结果，未找到本人可见h档案 |
| 91 | Asli Bay | — | — | 锚点确认（EPFL 2014/Vaudenay），site:exaly无结果；检索中Scopus h=39属另一作者，不得误填 |
| 92 | Asmund Kjellegaard Ottesen | — | — | 锚点确认（EPFL LANES/Kis），site:exaly无结果，未找到本人可见h档案 |
| 93 | Assia Doudou | — | — | 锚点确认（EPFL 2000/Guerraoui），site:exaly无结果，未找到本人可见h档案 |
| 94 | Astrid Hagen | — | — | 锚点确认（EPFL-Idiap 2001/Bourlard），常见名加锚点检索仍未找到本人h档案，exaly结果属他人 |
| 95 | Astrid Johana Olaya Avendano | — | — | 锚点确认（EPFL/Girault共著JACS等），三次检索未找到本人可见h-index档案 |
| 96 | Aswin Gopakumar | — | — | EPFL/Dyson化学方向锚点确认，ResearchGate仅见17篇/623引用无h数值，且有同名数学/生态学作者混杂，留空 |
| 97 | Athanasios Xygkis | — | — | 锚点确认（EPFL 2023/Guerraoui共著OSDI等），两次检索未找到本人可见h档案 |
| 98 | Avaneendra (Avi) Gupta | — | — | Michigan/Intel/Hayes共著锚点确认，但alphaXiv的Avi Gupta为IIIT-Delhi另一人，同名混杂且无本人h档案，留空 |
| 99 | Axel Elie Joseph Séguin | — | — | 锚点确认（EPFL 2023/Kressner），两次检索仅见学位论文记录，未找到本人h档案 |
| 100 | Axel Fanget | — | — | 锚点确认（EPFL 2013/Forró），两次检索未找到本人可见h档案 |
| 101 | Ayee Goundan | — | — | 锚点确认（USC 1978/Hayes），仅见少量旧论文，两次检索未找到本人h档案 |
| 102 | Aymeric Genet | — | — | 锚点确认（EPFL 2024/Vaudenay/SPHINCS+），Bohrium学者页打开后未显示篇数/引用/h数值，留空 |
| 103 | Aysu Ceren Okur | — | — | 锚点确认（EPFL 2022/Amstad），检索中h=39属导师Amstad本人，未找到Okur本人h档案 |
| 104 | Balazs Sipos | — | — | 锚点确认（EPFL 2009/Forró/ORNL），三次检索未找到本人h档案；AD Scientific Index的Bálint Sipos为另一人 |
| 105 | Barbara Alexandra Primera Darwich | — | — | 仅找到exaly 2025-02-01旧快照（8篇/3571引用/h=8），属过时数值，按口径留空 |
| 106 | Bastian Pochon | — | — | 锚点确认（EPFL 2006/Guerraoui共著），两次检索未找到本人可见h档案 |
| 107 | Bastian Schnell | — | — | Bohrium显示h=5但仅5篇/65引用，明显少于实际发表（至少8篇会议/期刊论文），属碎片档案，留空 |
| 108 | Benjamin Goldman | — | — | 锚点确认（EPFL LIMNO/Sivula/光电化学），两次检索未找到本人h档案；检索中h数值属他人 |
| 109 | Berker Agir | — | — | 锚点确认（EPFL 2016/Aberer/位置隐私），两次检索未找到本人h档案；检索中Scopus h=39属另一作者 |
| 110 | Bernard Wenger | — | — | 锚点确认（EPFL PhD/Helio/Oxford/钙钛矿），但AD Scientific Index显示h=38（82 works/11307引用）与exaly 2026-12快照h=37（61篇/9562引用）数值冲突，按口径留空 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 3 + 留空 107 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand65.csv` 3 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand65.csv` 与 `docs/hindex-expand65.md` 两文件，未改既有文件，未 build/commit/push。
