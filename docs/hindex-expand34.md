# h-index expand34 (2027-01-01)

- 基线：HEAD 6d8b73c，graph persons 18,464，图内已有 `h_index` 2,810 人，`data/hindex.csv` 主表 2,809 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 911 人——Expand33 尝试 110 人后 pool36 新增论文作者使队列回涨，取前 110 人；110 人全部有战力分，战力第 1,229–11,487 名，score 2.1–27.0，其中 Top1000 内 0 人；构成以 pool36 新入图作者为主：IHP SiGe mm-wave 群、Yonsei SPAD/有线群、Hanyang CDR/LNA 群、TSMC UCIe 群及 TED GaN/Ga2O3/铁电器件单篇作者（图内 1 篇者 89 人、score=2.1 者 48 人，机构字段均为空，以代表作标题与方向为身份锚点））。结果：填上 **3 人**，留空 **107 人**，填充率 3/110≈2.7%（上轮 Expand33 为 7/110≈6.4%）。Top1000 内新增 **0 人**（候选 Top1000 内 0 人），Top1000 覆盖 437/1000 → 并入后仍 437/1000（43.7%）。输出 `data/hindex_expand34.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,809+3=2,812 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 2（含 huf.us 镜像 1）、alphaXiv 1（3 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，资深/冲突个案补查或打开页面核对，Ze Feng 由主批复查检索确认）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex。
- **填充率进一步下沉**：候选已下沉至战力 1,229 名之后且 89/110 为图内单篇作者，身份多可由锚点论文确认（IHP/Yonsei/Hanyang/TSMC 群），但公开源无本人作者级 h 数值；少数可见 h 值为同名者（Joo-Hyun Kim 太阳能/Scopus 同名、Seung-Mo Jin 生物材料同名 h=7、Yueguang Lv 代谢组学同名 h=13、Hongbin Pu 食品科学同名 h=82/87、Tae-Young Choi 替代医学同名等）或合并/碎片记录（Minkyu Kim 92 篇合并记录含锚点论文但混心血管/药学、Jinggang Hao 2 篇碎片 h=1、Tangsheng Chen exaly 碎片 h=6 与 OpenAlex 合并 h=28 冲突、Chunxiang Zhu Research.com 合并且数值不可见），均留空不凑数。个别取舍：Lars Zimmermann 39 为 alphaXiv 口径（416 篇，TU Berlin/IHP 硅光身份与锚点一致）；Jeongho Hwang 9 为 exaly 口径（17 篇，列表含锚点 JSSC 2021 CDR 论文）；Ze Feng 5 为 exaly（huf.us 镜像）口径，列表 10 篇不含 2023 TED 锚点论文、但 HZO/高 k/非晶氧化物方向与锚点连贯，label 已标注该缺口，把握相对最低。自检：3 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（5–39）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：alphaXiv 为 Scholar 镜像系、exaly 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（107 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Alper Karakuzulu | No visible h-index found; results only confirm the IHP BiCMOS/mm-wave anchor papers |
| Joo-Hyun Kim | Same-name records only: exaly h=18 (23 publications, chalcopyrite solar-cell topic) and Scopus h=21 at Pukyong National University, neither matching the Yonsei SPAD anchor |
| Dae-Won Rho | No visible h-index found; results confirm the Yonsei PAM-4/silicon-photonic anchor but give no author metric |
| Jae-Geon Lee | No visible h-index for the CDR/FFE author; visible h values belong to differently named or unrelated Lee records |
| Hong-Seok Choi | No anchor-matched h-index; visible records include ambiguous H S Choi h=19, chemistry author Hongseo Choi h=2, and Hongsoo Choi h=40, none matching the CDR anchor |
| Ahmed Gadallah | No visible h-index found for the SiGe sub-THz/beamformer author |
| Eunsung Park | No visible h-index; an exaly SPAD search snippet shows Eunsung Park (16, 129) without an h value, while a separate Eun-Sung Park fragment (3 articles, agriculture) does not match |
| Andrea Malignaggi | No visible h-index found in two searches despite clear IHP group-leader anchor confirmation |
| Doyoon Eom | No visible h-index found; results confirm the Yonsei/KIST SPAD anchor only |
| Kwang-Ho Lee | Common name with no anchor-matched h-index; visible same-name records are in civil/ocean engineering, medicine, and other unrelated fields |
| Seung-Jae Yang | No visible h-index found; results confirm the Yonsei PAM-4/silicon-photonic anchor only |
| Jae-Ho Lee | Common name with no anchor-matched h-index; results confirm the Yonsei optical-receiver anchor but give no author metric |
| Sang-Hyeon Ok | No visible h-index found; ORCID and publication results match the FFE anchor but provide no h value |
| Leon Spießhofer | No visible h-index found for the 220-325 GHz BiCMOS PA/vector-modulator author |
| Dong-Hyeon Kim | Common name with no anchor-matched h-index; visible same-name records include battery, medical, and other unrelated topics |
| Seung-Mo Jin | Same-name AD Scientific Index record h=7 is a Sungkyunkwan biomaterials/immunoengineering researcher, not the PAM transmitter author |
| M Sazadur Rahman | No anchor-matched h-index; Md Sazedur Rahman exaly h=11 (54 publications) and Md Sazidur Rahman alphaXiv h=1 (medical imaging) are different-name/different-field records, while the matching hardware-security profile shows 34 publications without h |
| Jun-Seo Kim | No visible h-index found; results confirm the Yonsei VCSEL-transmitter anchor only |
| Defu Wang | No visible h-index found; results confirm the 240 GHz SiGe reflectometer anchor only |
| Sandipan Kundu | No anchor-matched h-index found; same-name results are dominated by the Anthropic/Constitutional AI author, while Intel transmitter results give no h value |
| Thomas Mausolf | No visible h-index found for the SiGe multiplier/LNA author |
| Daehyun Koh | No visible h-index found; only an ORCID record and unrelated Koh results appeared |
| Seyoung Yook | No visible h-index found; results confirm the Yonsei SPAD anchor only |
| Doo-Hee Son | No visible h-index found; results confirm the Yonsei SPAD anchor only |
| Woong Joo Chang | No visible h-index found; results confirm the Hanyang cryogenic-LNA anchor only |
| Alper Guner | An exaly author page exists, but neither the search snippet nor the opened page shows a visible h-index or publication count to verify against the anchor |
| Kee-Bong Hyun | No visible h-index found; ORCID shows the single anchor receiver paper without metrics |
| Hangil Yoo | No visible h-index found; results confirm the XOR-Spikformer anchor only |
| Jihun Choi | No h-index value found; the alphaXiv profile returned is an NLP researcher in Japan, with no match to the phase-noise/TDC anchor |
| Minkyu Kim | exaly record containing the exact PAM-4 MZM driver paper is a merged homonym record (92 articles) also listing cardiology, biomaterials and pharmaceutical papers, so its h-index cannot be used |
| Junhak Kim | No matching h-index record found; the exaly result returned is for the differently named Junhyeok Kim |
| Suk-Min Yoon | No h-index record found; search results are dominated by the baseball player of the same name, with no KWS-CIM anchor match |
| Dong-Ho Kim | Common name with no anchor-matched h-index record; results point to biochemistry, forensic and other unrelated homonyms |
| Kihun Kim | Yonsei VCSEL-driver anchor confirmed, but no h-index value is visible in any returned record |
| Shin-Uk Kang | eDRAM compute-in-memory anchor confirmed, but no h-index value found; other results are medical homonyms |
| Yu-Jin Byeon | Hanyang University SAR ADC anchor confirmed, but no h-index value found |
| Jihwan Kim | No h-index record matching the 128 Gb/s PAM-4 RibbonFET transmitter anchor was found |
| Wei-Shuo Lin | UCIe anchor confirmed in author lists, but no h-index value for this person was found |
| Yu-Jie Huang | The exaly h-index record found is headed by biomedical SoC and drug-delivery papers with no UCIe/die-to-die anchor match; other homonyms also appear |
| Yu-Chi Chen | Returned h-index records belong to homonyms in yeast/neural-spheroid biology, nursing and cryptography, none matching the UCIe anchor |
| Chin-Hua Wen | UCIe anchor confirmed in author lists, but no h-index value for this person was found |
| Hsin-Hung Kuo | Returned profiles are homonyms in biomedical engineering and OLED chemistry, with no UCIe anchor match |
| Han-Tzung Ke | UCIe anchor confirmed in author lists, but no h-index value for this person was found |
| Jie-Ren Huang | No h-index record for this exact name; returned records are for Jie Huang and other different names |
| Chang-Yi Li | Returned h-index records belong to homonyms in chemistry/materials and public health, with no UCIe anchor match |
| Sheng-Tsung Lai | Wireline/UCIe anchor confirmed, but no h-index value found; other results are dental and unrelated Lai homonyms |
| Kuan-Ting Chou | The exaly record found is a single education-technology paper by a homonym, with no UCIe anchor match |
| Yen-Ming Chen | The UCIe author is TSMC's James Chen (advanced packaging, about 11 papers), whereas the exaly h-index records found belong to a NYCU communications professor and a GaN power-electronics author; neither matches |
| Kenny Cheng-Hsiang Hsieh | TSMC chiplet/UCIe anchor confirmed, but no h-index value was found in either of two searches |
| Chuan-chang Liu | No h-index record for this exact name; the exaly result returned is for Chuan-Ming Liu |
| Seung-Hwan Gong | Hanyang referenceless-CDR anchor confirmed, but no h-index value for this person was found |
| Hyungrok Do | The exaly h-index record found lists statistics/COVID-19/machine-learning papers, and another homonym is a mechanical-engineering professor; neither matches the CDR anchor |
| Aniello Franzese | RWTH Aachen mm-wave beamformer thesis anchor confirmed, but no h-index value was found in either of two searches |
| Junhee Kwon | No h-index record matching the cryogenic CMOS LNA anchor; results were biology, NLP/networking homonyms and unrelated authors |
| Alexander Tiefenbach | No author h-index record found for the 250-325 GHz BiCMOS vector-modulator anchor |
| Tae-Young Choi | The visible exaly record is in complementary/alternative medicine, not the 80 Gb/s PAM-4 receiver field; homonym/merged record rejected |
| Sunoh Yeom | Anchor paper confirmed at Hanyang University, but no visible author h-index value was returned |
| Sangwook Na | Related delta-sigma modulator work was visible, but no author h-index value matching the phase-noise TDC anchor was returned |
| Young-Wook Kim | Visible h-index/profile records belong to a materials/ceramics researcher at University of Seoul, not the injection-locked CDR author |
| Jiho Kim | No h-index record matching the supply-noise-insensitive ring-DCO digital PLL anchor; results were other PLL authors and homonyms |
| Zebin Kong | No author h-index record matching the Ta heavy-ion single-event burnout anchor was returned |
| Zhongxu Wang | The visible exaly record is occupational-health research, not GaN single-event burnout; homonym record rejected |
| Miaomiao Zhang | ZrO2 antiferroelectric anchor and Xidian affiliation were corroborated, but no visible h-index value was returned |
| Shengshuai Wang | No attributable h-index record matching the stepped-gate MIS-HEMT anchor; the Scopus snippet did not identify the author |
| Qi Chen | Common name with no institution-matching h-index evidence for the C:GaN/p-GaN HEMT anchor; the visible exaly record was for C. Q. Chen |
| Yutai Man | HZO MFS ferroelectric-capacitor anchor was corroborated, but no visible author h-index value was returned |
| Jiale Yang | The visible AD Scientific Index record is a psychology researcher at Chukyo University with merged solar-cell items, not the AlN-memristor author |
| Jinshan He | No h-index record matching the AlN-memristor anchor; visible same-name work was in biochemistry |
| Yu Liu | Common name with no institution-matching evidence; the visible exaly record concerned PDMS/composites, not AlScN memristors |
| Haidong Yuan | Memristor coauthorship was visible, but no h-index value was returned; other results concerned a quantum-information homonym |
| He Yang | Common name with no institution-matching evidence for the p-channel GaN MESFET anchor; visible records were in mechanics, geotechnics, chemistry and other fields |
| Jingyu Jia | No author h-index record matching the p-GaN MESFET anchor was returned |
| Zhi Gong | No author h-index record matching the HfO2/ZrO2 superlattice ferroelectric-capacitor anchor was returned |
| Yaoming Chen | No author h-index record matching the Mg-doped p-GaN gate HEMT anchor was returned |
| Haonan Xia | No author h-index record matching the Mg-doped p-GaN gate HEMT anchor was returned |
| Chenyu Liu | No matching h-index record; the visible exaly record was for Chen Liu in solar-cell/materials research, not Chenyu Liu or Ga2O3 diodes |
| Yao Shao | No author h-index record matching the Ga2O3 Schottky-photodiode anchor was returned |
| Saud Wasly | No author h-index record matching the large-area beta-Ga2O3 Schottky-barrier-diode anchor was returned |
| Zheyuan Zheng | No author h-index record matching the beta-Ga2O3 Schottky-barrier-diode anchor was returned |
| Mingjie Xiang | No author h-index record matching the beta-Ga2O3 Schottky-barrier-diode anchor was returned |
| Heyuan Chen | No author-specific h-index record found; results were unrelated Chen/GaN papers and a different Xinghuan Chen exaly record |
| Yueguang Lv | The exaly Yueguang Lv record (21 papers, h=13) is mass-spectrometry/metabolomics, not GaN p-MESFET work; name collision |
| Chunxiang Zhu | Research.com NUS profile shows no visible h-index on the opened page and mixes in dark-matter/electrocatalyst topics, indicating a merged record |
| Ren Huang | No author-specific h-index record found for the GaN reverse-blocking HEMT author |
| Yu Wen | Common name; no GaN-anchor-matched h-index record found, results point to unrelated Yu Wen identities |
| Xusheng Tian | No author-specific h-index record found for the NiOx/Ga2O3 author |
| Yao Wang | Common name; AD Scientific Index/Bohrium Yao Wang records (Tsukuba h=2; South China Normal h=24) have no Ga2O3-diode anchor match |
| Xinke Liu | Only an award-site profile (Shenzhen University, wide-bandgap/GaN, h=31, over 110 papers) with no corroborating aggregator record; source quality insufficient under strict rule |
| Yuanjie Wang | No author-specific h-index record found; exaly hit was Yanjie Wang, a different person |
| Qun Li | Anchor identity is Xi'an University of Technology BN/diamond work, but no h-index value was visible; exaly hit was Quan Li, a different person |
| Hongbin Pu | exaly/Research.com Hongbin Pu records (h=82/87) are food-science/SERS at South China University of Technology, not c-BN/diamond; name collision |
| Yuewen Li | Ga2O3/HVPE papers confirmed, but no h-index value visible in any result |
| Jinggang Hao | exaly record is a fragment (2 articles, h=1, Ga2O3-related) not containing the TED anchor paper; fragment record left blank |
| Yiyang Shan | No author-specific h-index record found |
| Zhizhe Wang | GaN HEMT papers confirmed, but no h-index value visible |
| Chaofan Deng | No author-specific h-index record found |
| Zhenjiang Pang | No author-specific h-index record found; exaly hit was Jiri Pangrac |
| Xiaosong Bu | No author-specific h-index record found |
| Haimin Hong | GaN Schottky/etching papers confirmed, but no h-index value visible |
| Yan Cheng | Common name; ResearchGate profile is merged (295 publications spanning neurology affiliation and HfO2 ferroelectrics) and no h-index was visible |
| Luhua Wang | No anchor-matched h-index record found; results point to oncology/medicine and other Luhua Wang identities |
| Ni Zhong | No author-specific h-index record found for the doped-HfO2 capacitor author |
| Kai Zhang | Common name; GaN HEMT papers with Tangsheng Chen confirmed, but no h-index value visible and no institution-matched record |
| Yue Ai | No author-specific h-index record found |
| Tangsheng Chen | Conflicting records: exaly fragment (13 articles, h=6) versus OpenAlex h=28 with merged affiliations including AMD Canada; neither is a clean anchor-matched record for the Nanjing GaN HEMT author |
| Guosheng Wang | No author-specific h-index record found; exaly hit was Xingsheng Wang |
| Shulong Wang | No author-specific h-index record found |
