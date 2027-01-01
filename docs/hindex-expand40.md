# h-index expand40 (2027-01-01)

- 基线：HEAD d990879（Expand39 并入后），graph persons 19,419，图内已有 `h_index` 2,871 人，`data/hindex.csv` 主表 2,870 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,188 人，其中有战力分 67 人、score 为空师承端点 1,121 人，取前 110 人；67 人有战力分（战力第 489–12,972 名，score 1.5–51.1，其中 Top1000 内 1 人 Chung-Ching Lin 第 489 名，以 Washington State TTD、UW FAST Lab、HKUST/PolyU 光通信、UW 神经刺激等群作者为主），其余 43 人为 score 为空的师承端点（persons 数组序，学位机构均为 UC Berkeley：Henzinger 组 2 人、Prabal Dutta 组 10 人、Michael Lustig 组 6 人、Andreas Kuehlmann 组 4 人、Michael Gastpar 组 7 人、Jose M. Carmena 组 5 人、David Attwood 组 8 人、Thomas Courtade 组 1 人，以师承边学位机构/年份为身份锚点）。结果：填上 **10 人**，已检索留空 **70 人**，限流未检索 **30 人**（见文末单独章节，不计入留空、下轮可重试；填上+留空+未检索=110），已检索填充率 10/80=12.5%（上轮 Expand39 为 13/110≈11.8%）；有战力分段填上 7/67（其中 1 人未检索），师承端点段填上 3/43（其中 29 人未检索）。Top1000 内新增 **0 人**（唯一 Top1000 候选 Chung-Ching Lin 已检索留空），Top1000 覆盖现为 441/1000（44.1%，并入后不变）。输出 `data/hindex_expand40.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,870+10=2,880 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 7、alphaXiv 3（10 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（资深/冲突个案补查定向查询或打开页面核对，如 Huan Hu、Xichen Li、Jialin Liu、Veljko Boljanovic、Azadeh Yazdan-Shahmorad、Chik Patrick Yue、Kangping Zhong、Pak Tao Alan Lau）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份或师承边学位机构/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL（Erfan Ghaderi、Arpit Rao、Chase Puglisi 三条抄自打开的 exaly 档案页引用行），不猜 URL。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。
- **限流与未检索 30 人**：本轮检索中途多次触发 browser.search 上游限流（search service quota exceeded），冷却 7 分钟后仍 2 查即限流，故 Steve Perlmutter、Shaz Qadeer、Prabal Dutta、Patrick Pannuto、Suma Anand、Jonathan Tamir、Tobias Welp、Andreas Kuehlmann、Nathan Boyd Kitchen、Donald Chai、Michael Gastpar、Naveen Goela、Jiening Zhan、Galen Reeves、Bobak Anthony Nazer、Anand D. Sarwate、Jose M. Carmena、Archit Gupta、Vivek Athalye、Siddharth Dangi、Suraj Gowda、Brittany Marie McClinton、David Attwood、Weilun Chao、Kristine M. Rosfjord、Chang Chang、Regina Soufli、Max Wei、Khanh B. Nguyen、Syomantak Chaudhuri 共 30 人未完成检索，单列文末「限流未检索」章节、不进留空表，下轮候选按原口径自动重试（其中 Prabal Dutta、Jose M. Carmena、David Attwood、Michael Gastpar、Steve Perlmutter 等资深端点预计可填）。个别取舍：Huan Hu 的 exaly 96 篇 h=18 混入水下定位等他人论文系合并记录留空；Veljko Boljanovic 的 exaly PDF 页眉抽取不明确显示 h 值、不自行计算留空；Chik Patrick Yue 两查（含定向 exaly/Bohrium）身份确认（275 篇/8,837 引）但数值不可见留空；Diego Pena、Diego L. Peña-Colaiocco、Ajmal V. Kayyil、V. Rajesh Pamula、Steve I. Perlmutter 为变体重复节点留空防重复。自检：10 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（2–49）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 10+留空 70+限流未检索 30 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/alphaXiv 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（70 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Chung-Ching Lin | Washington State EECS TTD spatial-signal-processor identity confirmed (ESSCIRC 2021/JSSC 2022/JSSC 2025, sole Top1000 candidate at rank 489), but searches surfaced only a Microsoft computer-vision namesake and no institution-matched h-index record |
| Qiuyan Xu | Washington State TTD-localization identity confirmed (JSSC 2025/RFIC 2024), but visible records belong to namesakes (pediatrics, Gravitate AI) with no WSU-matched h value |
| Huan Hu | Southern University of Science and Technology assistant professor (Washington State PhD 2021); the exaly record (96 papers, h=18) merges in underwater-localization and other authors' papers, a merged record not used |
| Soumen Mohapatra | Washington State PhD 2024 (clock generation/TTD); no h-index record visible, hits are namesakes |
| Hesam Abbasi | Washington State doctoral student identity confirmed (TTD receiver/beam training); no h-index record visible |
| Xichen Li | UW FAST Lab identity confirmed (graduated 2025, RF self-interference canceler/full-duplex transceiver); the visible exaly record is a climate-scientist namesake (141 papers, h=35) and was not used |
| Jialin Liu | Oregon State chopper front-end identity confirmed (TCAS-I 2023); the visible exaly record (99 publications, h=20, incl. LLM game-playing paper) is a merged namesake record and was not used |
| Aditya Wadaskar | UCLA PhD 2020-2025 (Cabric group) TTD-localization identity confirmed; no h-index record visible |
| Arindam Mandal | UW to Georgia Tech PhD identity confirmed (46-channel vector stimulator CICC 2021/TCAS-I 2025); visible records belong to economics/physics namesakes, no matched h |
| Veljko Boljanovic | UCLA TTD identity and paper list match (11 papers, 208 citations) but the exaly PDF header extraction does not unambiguously show the h value, left blank rather than computing it |
| Yi-Hsiang Huang | UW FAST Lab identity confirmed (RF self-interference canceler, ring-oscillator PLL); the visible exaly record is a hepatology namesake (389 papers, h=48) and was not used |
| Diego Pena-Colaiocco | UW to Georgia Tech identity confirmed (digital beamforming V-band phased array ESSCIRC 2022/ISSCC 2022); no h-index record visible |
| Adam Slater | Washington State MS 2023 to UVA PhD identity confirmed (beam-angle TCAS-I 2024); no h-index record visible |
| Bo Qiao | Switched-capacitor power-amplifier identity confirmed (ISCAS 2021/RFIC 2022) but this common name yielded no institution-matched h value |
| Ajinkya Kharalkar | IIT Bombay identity confirmed (TTD combiner RFIC 2025, ringamp SC filters ESSCIRC 2025); no h-index record visible |
| Ahmed R. Aboulsaad | UW graduate student identity confirmed (RF self-interference canceler ESSCIRC 2024); no h-index record visible |
| Han Yan | UCLA PhD 2020 (Cabric group) TTD identity confirmed but this very common name yielded no UCLA-matched h value |
| Shuo Sarah Feng | HKUST doctoral candidate identity confirmed (40 Gb/s VCSEL driver ISSCC 2026); no h-index record visible for this early-career author |
| Sumit Khalapure | Identity matches the ringamp-based SC-filter paper (ESSCIRC 2025) but no h value was visible; the only h=35 result belonged to Sumit R. Das, a different person |
| Foad Beheshti | Washington State graduate-student co-author of the JSSC 2025 TTD-localization paper; no h value visible |
| Deniz Dosluoglu | Identity matches the ESSCIRC 2022 V-band digital-beamforming receiver paper; no h value visible |
| Po-Hao Cheng | Graduate-student co-author on the RF self-interference-canceler work; no h value visible and the name requires institution-level disambiguation |
| Dipan Kar | Washington State receiver author identity confirmed (RFIC 2025/TMTT 2026); no h-index record visible, hits are Dipankar namesakes |
| Chi-Hsiang Huang | Identity confirmed by the ISSCC 2022 mm-wave beamformer paper but no own h value visible; the only h=19 shown belonged to co-author Visvesh S. Sathe |
| Shrestha Bansal | Washington State TCAS-II 2021 identity confirmed but no author profile with an h value appeared; the h=1 result was Harsh Bansal, a different person |
| Ajmal Vadakkan Kayyil | Oregon State SC power-amplifier papers (ISCAS 2021) confirmed but no h value visible; the h=8 shown belonged to co-author Praveen Kumar Venkatachala |
| Forrest Pape | Medtronic affiliation and 46-channel vector stimulator (CICC 2021/TCAS-I 2025) confirmed but no h value visible |
| Rajesh Zele | IIT Bombay affiliation on the RFIC 2025 TTD combiner confirmed; no h value visible |
| Daniel Mazidi | Washington State 1.9-4 GHz receiver (RFIC 2025) identity confirmed; no author profile with an h value appeared |
| Fucheng Yin | UW identity confirmed (BSEE 2018, MSEE 2021, full-duplex transceiver) but same-name optics/chemistry authors dominate and no matching h value was visible |
| Diego Pena | Variant duplicate node of Diego Pena-Colaiocco (CICC 2021 vector stimulator); left blank to prevent double-filling |
| Zhuoran Wu | Only the UW 6 GHz subharmonic-mixer poster matched the anchor and this common name yielded no institution-matched h value |
| Paavan Gouniyal | IIT Bombay affiliation on the 8-element TTD combiner (RFIC 2025) confirmed but no h value visible; h=35/18/13 results were similarly named different people |
| Ajmal V. Kayyil | Variant duplicate node of Ajmal Vadakkan Kayyil (class-G SC PA RFIC 2022); left blank to prevent double-filling, main node also has no visible h |
| Diego L. Peña-Colaiocco | Variant duplicate node of Diego Pena-Colaiocco (TCAS-I 2025 computational vector stimulation); left blank to prevent double-filling |
| Lakshmi Sai Krishna Yarru | IIT Madras identity and ISCAS 2026 Gilbert-cell mixer paper confirmed; no h value visible |
| Hongyu Bruce Bao | ISSCC 2026 VCSEL-driver co-authorship confirmed but no h value visible; the Scopus h=6 result was an unrelated Wuhan author |
| Chik Patrick Yue | HKUST ECE professor identity confirmed (Stanford PhD 1998, at HKUST since 2011, 275 publications/8837 citations shown) but no visible h value appeared in two searches including a directed exaly/Bohrium query |
| Jayce Gaddis | Washington State student co-author of the JSSC 2022 spatial signal processor; no h-index profile visible |
| Yen-Chin Wang | UCLA CORES doctoral candidate on the CICC 2025 OTA chirp paper; no h value visible |
| Benjamin Domae | UCLA CORES graduate student on the CICC 2025 OTA chirp paper; no h value visible |
| Rajesh Pamula | UW/Skyworks co-author of the 46-channel vector stimulator (CICC 2021); ResearchGate shows 41 publications/763 citations but no visible h, same person as variant node V. Rajesh Pamula |
| Karam Khateeb | UW Bioengineering researcher identity confirmed; no h value visible |
| Logan Murphy | Common name; the UW anchor appears as R. Logan Murphy with no matching h-index profile, other Logan Murphys are in unrelated fields |
| Azadeh Yazdan-Shahmorad | UW Bioengineering/ECE associate professor identity confirmed (PhD Michigan 2011, joined UW 2017) but her Bohrium scholar page as opened showed no h-index or citation metrics |
| Elpida Karapepera | UW graduate student on the RF self-interference canceler (ESSCIRC 2024); no h value visible |
| Eugene Liu | Common name; only thanked for technical contributions in the canceler preprint, no institution-matched author h profile visible |
| Charles Chien | Senior RF figure identity confirmed (PhD UCLA 1995, Conexant/CreoNex CTO) but no h value visible; the AD Scientific Index h=30 result is Charles Chiang, a different person |
| Ivan Zhao | UW MS thesis 2021 on a 50-58 GHz digital-beamformer ADC matches the anchor but the common name is dominated by a namesake and no institution-matched h was visible |
| Noah Levy | UW student on the 6-GHz subharmonic-mixer poster; no h value visible |
| Mohammad Chahardori | Washington State co-author of the ramp phase interpolator (RFIC 2022); no h value visible |
| Md Aminul Hoque | Washington State student co-author (RFIC 2022) but the visible h=21/137-paper record belongs to a University of Rajshahi statistics professor of the same name and was not used |
| V. Rajesh Pamula | Variant duplicate node of Rajesh Pamula (TCAS-I 2025 computational vector stimulation); left blank to prevent double-filling, no h value visible in any case |
| Steve I. Perlmutter | Variant duplicate node of Steve Perlmutter (TCAS-I 2025); left blank to prevent double-filling while the primary node awaits rate-limit retry |
| S. Ramprasath | IIT Madras co-author of the ISCAS 2026 Gilbert-cell mixer paper; an S. Ramprasath also appears at University of Minnesota and no h value was visible |
| Benjamin Chacko | Washington State co-author of the FDSOI cryo-CMOS paper (JEDS 2026); no h value visible |
| Jason Chonko | Lake Shore Cryotronics co-author of the FDSOI cryo-CMOS paper (2026); no h value visible |
| Yukang Kuang | Keysight co-author of the FDSOI cryo-CMOS paper (2026); no h value visible |
| Sarah Guenther | Keysight co-author of the FDSOI cryo-CMOS paper (2026); no h value visible |
| Alvin Tan | Berkeley PhD 2026 under Prabal Dutta with 2025 sensing paper; no h-index record matching Berkeley embedded sensing visible |
| Jean-Luc Watson | Berkeley PhD 2024 co-advised by Dutta and Popa (cryptographic hardware/Nebula); no h-index record visible |
| Rohit Ramesh | Berkeley PhD 2023 under Dutta on embedded design tools; no h-index record visible |
| Thomas Zachariah | Berkeley PhD 2023 under Dutta on IoT gateways; no h-index record visible |
| Meghan Clark | Berkeley PhD 2021 under Dutta on smart-space interaction; no h-index record visible |
| William Huang | Common name; Berkeley PhD 2020 under Dutta identity confirmed but no institution-matched h record visible |
| Shreya Ramachandran | Berkeley PhD 2026 under Lustig on near-silent MRI, ORCID listed only 1 work; no h-index record visible |
| Alan Dong | Berkeley PhD 2024 under Lustig on metal-pad sensing; no h-index record matching MRI/sensing visible |
| Ekin Karasan | Berkeley PhD 2024 under Lustig, DiSpect Nature Communications 2025 lead author; no h-index record visible |
| Frank Ong | Berkeley PhD 2018 under Lustig, later Stanford affiliation on Extreme MRI 2020; no h-index record visible |
| Kelvin So | UC Berkeley EECS 2013 dissertation under Gastpar confirmed; no visible h value returned |

## 限流未检索名单（30 人，下轮可重试，不计入留空）

以下候选因 browser.search 上游限流未完成检索，未判定填/留空，下轮按原口径重试：

- Steve Perlmutter
- Shaz Qadeer
- Prabal Dutta
- Patrick Pannuto
- Suma Anand
- Jonathan Tamir
- Tobias Welp
- Andreas Kuehlmann
- Nathan Boyd Kitchen
- Donald Chai
- Michael Gastpar
- Naveen Goela
- Jiening Zhan
- Galen Reeves
- Bobak Anthony Nazer
- Anand D. Sarwate
- Jose M. Carmena
- Archit Gupta
- Vivek Athalye
- Siddharth Dangi
- Suraj Gowda
- Brittany Marie McClinton
- David Attwood
- Weilun Chao
- Kristine M. Rosfjord
- Chang Chang
- Regina Soufli
- Max Wei
- Khanh B. Nguyen
- Syomantak Chaudhuri
