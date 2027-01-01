# h-index expand47 (2027-01-01)

- 基线：HEAD 22773c4，graph persons 20,702，图内已有 `h_index` 2,944 人，`data/hindex.csv` 主表 2,943 行。候选 **110 人**（沿用 Expand46 口径：尚无 h 者按 `weighted.score` 降序、同分按姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,719 人，其中有战力分 117 人、score 为空 1,602 人，取前 110 人，即全部有战力分者中的前 110 名（score 53.6→0.9，战力第 472–13,854 名；本轮候选全为有论文锚点者，以 NSYSU 自注入锁定雷达、Marvell/Pavia 800Gb/s 收发与 SAR ADC、NYCU Cu-Cu 键合、imec/KU Leuven MIMO 雷达、Sorbonne CSRR 生物传感、kinetic energy harvesting 等近年论文作者为主）。结果：填上 **11 人**，已检索留空 **99 人**，限流未检索 **0 人**（填上+留空=110），填充率 11/110=10.0%（上轮 Expand46 为 18/110≈16.4%；本轮 Chao-Kai Wen h=55、Sofie Pollin h=51、Hichem Sahli h=42 为前三）。Top1000 候选 2 人（Ju-Yin Shih 战力第 472 名未填上、Ji-Xun Zhong 第 517 名填上 h=3），Top1000 覆盖按当前 graph 重算为 **442/1000（44.2%）**，本批并入后为 **443/1000（44.3%）**。输出 `data/hindex_expand47.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,943+11=2,954 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 5、alphaXiv 3、AD Scientific Index 1、OpenAlex 1、University of Pisa 官方 bio 页 1（11 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 radar/transceiver/Cu-Cu bonding/kinetic energy harvester）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 110 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**复核**：初报填上 14 条全部经独立二次检索核实数值与锚点，复核剔除 3 条改留空：Armine Karami 的 exaly 全文记录 h=10（31 篇/479 引）与同行评审子集 h=7（9 篇/263 引）冲突；Heidi Steendam 的 AD Scientific Index h=35 在两次复核检索中均不可见（仅见 Scopus 口径 h=28，不以异源异值替代）；Jean-Michel Davaine 的 exaly 当前记录（26 篇/34 引 h=3）与旧版较全记录（22 篇同行评审/245 引 h=7、子集 h=2）冲突且疑碎片。个别取舍：Luca Fanucci 为大学官方 bio 页引 Google Scholar 2022 年 h=34、label 已披露陈旧口径；Hamid Kokabi 为 OpenAlex summary_stats 口径、label 已披露。自检：11 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（2–55）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 11+留空 99 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/alphaXiv/AD Scientific Index/OpenAlex 均为自动生成聚合记录，University of Pisa bio 页为 2022 年 Google Scholar 转引，覆盖与口径与当前 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（99 人）

下表为候选 110 人中未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Ju-Yin Shih | Anchor confirmed as National Sun Yat-sen University self-injection-locked radar researcher, but the only visible h-index record found was a fragmentary 6-paper exaly-derived list, well below the graph record and missing anchor conference papers; left blank as a fragment record |
| Anand Subramanian | Anchor confirmed as Texas Instruments audio ADC/CTDSM author, but visible h-index records belong to namesakes in mathematics/operations research and cardiology; no anchor-matched h-index was visible |
| Claudio Nani | Anchor confirmed in Marvell/Pavia SerDes and ADC work, but the visible exaly record contains only 4 articles and omits the 2025/2026 anchor papers and earlier ADC work; left blank as a fragment record |
| Marco Sosio | Anchor confirmed in Pavia/Marvell ADC and SerDes transceiver work, but no visible h-index for this person was found |
| Fabio Giunco | Anchor confirmed in Pavia/Marvell SerDes and 800-Gb/s transceiver work, but no visible h-index was found |
| Pin-Hsun Juan | Anchor confirmed as National Sun Yat-sen University self-injection-locked radar researcher, but no visible h-index was found |
| Demin Liu | Anchor confirmed as National Yang Ming Chiao Tung University Cu-Cu/hybrid-bonding researcher; the visible AD Scientific Index h-index belongs to a University of Chicago namesake, and no anchor-matched h-index was visible |
| Alessio Di Pasquo | Anchor confirmed in Pisa/Marvell PAM SerDes sampler and ADC work, but no visible h-index was found |
| Domenico Albano | Anchor confirmed in Calabria/Marvell circuit and transceiver work; visible high h-index records belong to a nuclear-medicine namesake at Brescia, and no anchor-matched h-index was visible |
| Ivan Fabiano | Anchor confirmed in Pavia/Marvell SAW-less receiver and SerDes work, but no visible h-index was found |
| Marco Garampazzi | Anchor confirmed in Pavia/Marvell oscillator and SerDes work, but no visible h-index was found |
| Nicola Codega | Anchor confirmed in Marvell Pavia LTE transmitter and SerDes work, but no visible h-index was found |
| Nicola Ghittori | Anchor confirmed in Pavia/Marvell ADC/DAC and SerDes work, but no visible h-index was found |
| Shawn Scouten | Anchor confirmed as Marvell analog-design author on the 5-nm SAR ADC paper, but no visible h-index was found |
| Stephen Jantzi | Anchor confirmed as Marvell author on the 5-nm SAR ADC paper, but no visible h-index was found |
| Iou-Heng Chen | Anchor confirmed as National Sun Yat-sen University radar researcher, but no visible h-index was found |
| De-Ming Chian | Anchor confirmed as National Sun Yat-sen University RIS/Doppler-radar researcher, but no visible h-index was found |
| Abdur Rahman Mohamed Ismail | Anchor confirmed as the imec/Ghent University sub-THz PAPR-reduction author, but no visible h-index value was found in the search results |
| Alessandro Bosi | Anchor confirmed as coauthor of the 5-nm 60-GS/s SAR ADC paper; visible same-name records concern a nephrology researcher and other unrelated people, with no h-index for the transceiver/ADC author |
| Laxmi Vivek Tripurari | Anchor confirmed as the Texas Instruments low-power audio/CTDSM author, but no visible h-index value was found |
| Leonardo Daniel Herbas Burgos | Anchor confirmed as coauthor of the 5-nm SAR ADC and 800-Gb/s transceiver papers, but no visible h-index value was found |
| Travis Lovitt | Anchor confirmed via Marvell employment and the eight-lane 800-Gb/s PAM-4 transceiver paper, but no visible h-index value was found |
| Victor Karam | Anchor confirmed via the 800-Gb/s transceiver paper and earlier RF transceiver work; other visible same-name records are unrelated, and no h-index for this author was visible |
| Joséphine Masini Dupeyron | Anchor confirmed as first author of the complementary split-ring resonator atherosclerosis paper; the visible Scopus h-index result belonged to an unrelated Wuhan author, so no usable h-index was found |
| Po-Chih Chen | Anchor confirmed as the National Yang Ming Chiao Tung University Cu-bonding author; the visible exaly record was a medical homonym and another NYCU Po-Chih Chen works on communications, so same-name records were excluded and no matching h-index was visible |
| Tzu-Heng Hung | Anchor confirmed as the NYCU TSV/hybrid-bonding author, but no visible h-index value was found |
| Yuan-Chiu Huang | Anchor confirmed as the NYCU photosensitive-polyimide and Cu-bonding author, but no visible h-index value was found |
| Ming-Wei Weng | Anchor confirmed as the NYCU multi-chiplet Cu-Cu bonding author; visible same-name records include an unrelated management researcher, and no matching h-index was visible |
| Wei-Hsien Huang | Anchor confirmed via the NSYSU MIMO-FMCW hand-gesture radar work; the visible Wei Huang aggregator record was a different person, and no matching h-index was visible |
| Ming-Huan Hsu | Anchor confirmed via the Doppler-radar vital-signs and MIMO-FMCW hand-gesture papers, but no visible h-index value was found |
| Yu-Jen Chu | Anchor confirmed via the phase- and quadrature self-injection-locked radar heart-rate-variability work, but no visible h-index value was found |
| Chi-Yuan Chueh | Anchor confirmed as coauthor of Distributed MIMO CW Radar for Locating Multiple People and Detecting Their Vital Signs, but no visible h-index value was found |
| Aleksandra Marković | Anchor confirmed as LAAS-CNRS/Universite de Toulouse MEMS researcher (ISCAS 2026 in-sensor vibration classifier listed in LAAS directory), but no visible h-index for this person; same-name records in sociology, aquatic ecology and other fields excluded |
| Ali A. Gorji | Anchor confirmed as imec Leuven author of the TCOM 2021/TWC 2022 cell-free massive MIMO papers, but no visible h-index; the alphaXiv Ali Gorji record (h=3) is an ML researcher with unrelated papers, and neuroscience/cosmology same-name records excluded |
| Arash Farhoodfar | Anchor direction confirmed (Marvell/Inphi optical transceiver/FEC patents and OFC panel), but no visible h-index in search results |
| Armine Karami | Conflicting exaly values on independent recheck (all-articles record 31 articles/479 citations h=10 versus peer-reviewed subset 9 articles/263 citations h=7), left blank per conflict rule |
| B. Reyes | Initial-only canonical name; a Benjamin T. Reyes appears on a related Marvell coherent transceiver paper, but no visible h-index and same-name results (e.g. a California judge) do not match the anchor, so left blank |
| Daniel L. Herbas | No visible h-index found; search results did not confirm an author record matching the ISSCC 2026 800Gb/s Coherent-Lite transceiver anchor |
| Devrishi Khanna | RF/transmitter direction confirmed via 2018-2020 microwave/transmitter-front-end papers, but no visible h-index; unrelated h-index values in results belong to other people |
| Fulvio Martinelli | EPFL identity confirmed (PhD under Edoardo Charbon per graph bio; EPFL/CERN detector work), but no visible h-index; a same-name fluid-dynamics researcher (Politecnico di Milano) excluded |
| Gabriele Gira | Anchor-adjacent identity confirmed (University of Modena and Reggio Emilia cryogenic CMOS PLL/VCO paper), but no visible h-index; the exaly Gabriela Giro record (h=25) is a different person |
| Gabriele Minoia | Identity confirmed (Marvell Pavia, ex-STMicroelectronics/Inphi; coauthor on the JSSC 2025 60-GS/s SAR ADC anchor paper), but no visible h-index in search results |
| Josef Mueller | Common name; no author record matching the ISSCC 2026 800Gb/s Coherent-Lite transceiver anchor and no visible h-index, so left blank |
| Josep Maria Sanchez-Chiva | Identity/direction confirmed via CMOS sensor-integration and PMIC-related works, but no visible h-index in search results |
| Kishore Kota | Anchor confirmed as Marvell Coherent DSP engineering lead (800G coherent PHY work), but no visible h-index in search results |
| Leonardo Vignoli | No visible h-index for the JSSC 2025 SAR ADC coauthor; prominent same-name record is a Roma Tre ecology/zoology professor and was excluded |
| Marcin Wachowiak | Anchor confirmed as imec/KU Leuven author of the TWC 2026 aliased time-modulated array OFDM paper, but no visible h-index in search results |
| Mehdi Davoodi | Anchor direction confirmed via ISSCC 2019/2021 Marvell PAM-4/coherent transceiver papers, but no visible h-index; same-name operations-research and software records excluded |
| Mehdi N. Khiarak | No visible h-index and no author record matching the ISSCC 2026 transceiver anchor found; similarly named researchers (e.g. Mehdi Haji Khiadani, h=42) excluded |
| Michael Leung | Common name; no author record matching the ISSCC 2026 800Gb/s Coherent-Lite transceiver anchor and no visible h-index, so left blank |
| Moein Rahmani | Anchor field confirmed via kinetic-energy-harvesting/MEMS work with Gustave Eiffel/CNRS coauthors, but no visible h-index for this person was found; other Rahmani records are different people |
| Naveen Kakarla | Anchor confirmed as imec author of the CFET DATE 2022 and nanosheet/forksheet TVLSI 2022 papers, but no visible h-index was found; same-name hospitality/telecom profiles excluded |
| Nimesh N. Miral | Anchor identity supported by Nimesh Nadishka Miral, University of Pavia RFIC/TIA work, but no visible h-index was found |
| P. Rossi | Initial-only name; search suggests a Marvell Pavia Paolo Rossi, but no visible h-index tied to the 800-Gb/s transceiver anchor was found, and common-name aggregator records could not be safely assigned |
| Paolo Pascale | Marvell-related patent identity found, but no visible h-index tied to the 800-Gb/s PAM-4 transceiver anchor was found; Tecnam same-name results excluded |
| Paolo Rossi | Anchor confirmed in the Marvell Pavia 60-GS/s SAR ADC author list, but visible h-index records were for other Paolo Rossis (immunology, remote sensing, etc.), so no value could be safely assigned |
| Ruibin Jin | Coherent-optical identity supported by older Nortel/Ciena carrier-recovery patent work, but no visible h-index tied to the Coherent-Lite transceiver anchor was found |
| S. Hamed Javadi | Anchor confirmed as imec author of the ISAR human-pose-estimation paper and related mm-wave radar work, but no visible h-index was found |
| Sasan Cyrusian | Anchor strongly confirmed by ORCID biography: Marvell since 2021, 112 Gb/s coherent-lite DAC/driver work, but no visible h-index was found |
| Stanley S. K. Ho | Earlier Queen's University RF mixer work found under the exact name, but no visible h-index and insufficient evidence tying an aggregator record to the 800-Gb/s transceiver anchor |
| Yang Fu | Very common name; no institution/field-matching record with a visible h-index was found for the Coherent-Lite transceiver anchor |
| Frédérique Deshours | Anchor confirmed via Sorbonne/GeePs CSRR atherosclerosis/glucose-sensor work; an exaly record showed h=5 but covered only 6 peer-reviewed articles/10 documents and omitted earlier work, so it was rejected as a fragment record |
| James Yi-Jen Lo | Anchor confirmed via TSV-to-pad hybrid-bonding work and Nanya Technology affiliation, but no visible h-index was found |
| Amine Rhouni | Anchor confirmed as Sorbonne/CNRS LIP6 author of the PMIC/MPPT work, but no visible h-index was found |
| Chih-I Cho | Anchor confirmed as National Yang Ming Chiao Tung University author of Cu-Cu bonding work, but no visible h-index was found; a same-name public-health researcher was excluded |
| Chih-Yi Chiu | Anchor confirmed as coauthor with Fu-Kang Wang on SIMO-FMCW virtual-element localization, but no visible h-index was found; same-name National Chiayi University computer-vision records were not safely assignable |
| Kaoutar Bertrand | Anchor confirmed as imec author of the 1 Tb/s LDPC decoder paper, but no visible h-index was found |
| Shu-Ting Hsieh | Anchor confirmed only as co-author of the VLSI 2022 room-temperature Cu-Cu direct bonding paper (National Yang Ming Chiao Tung University affiliation in OpenAlex work record); no author profile with a visible h-index found, remaining hits are unrelated same-name records (speech therapy, nursing, swimming), so left blank |
| Ruoyu Feng | Anchor confirmed as KU Leuven/imec ESAT PhD researcher on indoor MIMO radar multipath/ghost recognition (matching TGRS 2022 paper) and earlier TU Delft automotive MIMO radar work; no profile with a visible h-index found, so left blank |
| Heidi Steendam | AD Scientific Index h=35 was not visible on independent recheck (two searches); only a Scopus-profile h=28 (161 documents, 2,942 citations) was visible, a different coverage basis, so left blank per recheck rule rather than substituting a different source/value |
| Bo-You Lai | Anchor partially confirmed via NSYSU radar-group co-authorship (Fu-Kang Wang/Chao-Kai Wen circle, matching IMS 2025 self-injection-locked radar paper); no author profile with a visible h-index found (the Scopus h-index 6 hit belongs to an unrelated Wuhan author), so left blank |
| Chiang-Lin Shih | Anchor confirmed as Nanya Technology co-author on Cu-Cu hybrid bonding/TSV DRAM stacking work (matching EDL 2023 paper); no profile with a visible h-index found, only proceedings/patent records, so left blank |
| Chih-Han Chen | Anchor confirmed as co-author of the EDL 2023 asymmetric Cu-Cu bonding multi-chiplet paper; the only visible h-index profile (alphaXiv h=1, health misinformation, National Taiwan University) is a different same-name person and was excluded, so left blank |
| Georges Alquié | Anchor confirmed as Sorbonne/GeePs professor emeritus co-authoring CSRR carotid-plaque microwave sensor work with Kokabi/Davaine (matching TBioCAS 2024 paper); no profile with a visible h-index found (exaly 'C Alquie' dielectrics record is a different person), so left blank |
| Hsiang-Hung Chang | Anchor confirmed as ITRI/NYCU-circle 3D-integration and Cu/SiO2 hybrid-bonding researcher (matching EDL 2023 TSV DRAM stacking paper, 41 items in NYCU repository); no visible h-index value found (exaly snippet shows only paper/citation counts), so left blank |
| Hsih-Yang Chiu | Anchor confirmed as Nanya Technology inventor/co-author on hybrid-bond/TSV DRAM work (matching EDL 2023 paper); no author profile with a visible h-index found, only patent records, so left blank |
| Hui-Ching Hsieh | Anchor not securely confirmed: polyimide/polymer-memory papers under this name (Wen-Chang Chen group) could not be tied to the in-graph JEDS 2024 photosensitive-polyimide paper, and no profile with a visible h-index was found; common-name ambiguity, so left blank |
| Jean-Michel Davaine | Conflicting/fragmentary exaly records on independent recheck (current page 26 publications/34 citations h=3 versus older fuller record 22 peer-reviewed articles/245 citations h=7 and a peer-reviewed subset h=2), left blank per conflict/fragment rule |
| Jeff J. P. Lin | Anchor confirmed as Nanya Technology executive (acting vice president, UT Austin EE PhD), consistent with the EDL 2023 TSV DRAM stacking paper; no author profile with a visible h-index found, so left blank |
| Meng-Kai Shih | Anchor confirmed as National Formosa University packaging-reliability researcher, co-author of the JEDS 2022 hybrid-soldering 2.3D assembly paper; no profile with a visible h-index found, so left blank |
| Mu-Ping Hsu | Anchor confirmed as National Yang Ming Chiao Tung University Institute of Electronics researcher on low-temperature Cu-Cu bonding with Kuan-Neng Chen (matching EDL 2023 paper); no profile with a visible h-index found, so left blank |
| Olivier Meyer | Anchor only weakly confirmed via co-authorship on the CSRR carotid atherosclerosis work; the name is very common and search returned no Sorbonne-linked profile with a visible h-index, so left blank to avoid a same-name mismatch |
| Sheng-Fu Huang | Anchor paper not confirmed in search results; visible same-name records are in unrelated biomedical fields, and no h-index with a matching institution or TSV/hybrid-bonding direction was found |
| Shing-Yih Shih | Anchor direction partially confirmed via Nanya Technology semiconductor-packaging patents, but no visible h-index for this person was found |
| Sibren De Bast | Anchor confirmed as KU Leuven massive-MIMO/radar researcher, but no visible h-index value was found |
| Sylvain Feruglio | Anchor identity confirmed as Sorbonne/LIP6 electronics researcher; the only aggregator record found is a fragmentary/inconsistent record (10 peer-reviewed articles) not showing the TBioCAS 2024 anchor paper, so left blank |
| Tai-Yu Lin | Anchor confirmed at National Yang Ming Chiao Tung University in Cu-Cu bonding work, but no visible h-index was found; common name without a matching aggregator record |
| Tzu-Chieh Chou | Anchor confirmed at National Yang Ming Chiao Tung University on the JEDS 2021 hybrid-bonding paper, but no visible h-index was found; other same-name records are in unrelated fields |
| Tzu-Ying Kuo | Anchor direction confirmed via ITRI 3D-integration/TSV work, but no visible h-index was found; same-name records in other fields excluded |
| Wei-Zhong Li | Anchor paper not confirmed in search results and no h-index with matching institution/direction was found for this common name |
| Yen-Cheng Chan | Anchor confirmed on the collaborative-MIMO paper (National Sun Yat-sen University / National Yang Ming Chiao Tung University), but no visible h-index was found |
| Yi-Chieh Tsai | Anchor confirmed at National Yang Ming Chiao Tung University on the JEDS 2022 hybrid-soldering paper; the only visible aggregator h-index record lists National Taiwan University with no matching papers shown, so treated as unconfirmed/possibly merged and left blank |
| Ying-Chan Hung | Anchor confirmed as co-author of the EDL 2023 multi-chiplet Cu-Cu bonding paper, but no visible h-index was found |
| Yun-Hsi Liu | Anchor confirmed as co-author on photosensitive-polyimide advanced-packaging work, but no visible h-index was found |
| Eddy De Greef | Anchor confirmed at imec on indoor MIMO radar; the only aggregator record found is a fragment (3 peer-reviewed articles) excluding his earlier imec work, so left blank |
| Bernard Legrand | Anchor confirmed at LAAS-CNRS on MEMS/in-sensor work; the visible aggregator record (120 articles) appears to merge same-name materials-physics and MEMS records with no institution shown, so left blank |
| Chao-Ting Chen | Anchor radar paper not confirmed in search results; visible same-name records are in medicine and NLP, and no matching h-index was found |
| Hao-Jun Zeng | Anchor confirmed as co-author of the collaborative-MIMO paper, but no visible h-index was found |
| Hervé Fanet | Anchor confirmed at CEA-LETI on contactless-MEMS/in-sensor work; the only aggregator record found is an early nuclear-physics fragment excluding his electronics work, so left blank |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 110 人全部完成检索，未触发限流。
