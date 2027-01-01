# h-index expand33 (2027-01-01)

- 基线：HEAD e443ca1，graph persons 18,263，图内已有 `h_index` 2,803 人，`data/hindex.csv` 主表 2,802 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 830 人——Expand32 尝试 110 人后 pool35 新增论文作者使队列回涨，取前 110 人；110 人全部有战力分，战力第 2,037–11,368 名，score 2.1–17.0，其中 Top1000 内 0 人）。结果：填上 **7 人**，留空 **103 人**，填充率 7/110≈6.4%（上轮 Expand32 为 4/110≈3.6%）。Top1000 内新增 **0 人**（候选 Top1000 内 0 人），Top1000 覆盖 437/1000 → 并入后仍 437/1000（43.7%）。输出 `data/hindex_expand33.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,802+7=2,809 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 4、alphaXiv 1、Bohrium 1、AD Scientific Index 1（7 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，资深/冲突个案补查或打开页面核对）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex。
- **候选队列已下沉至战力 2,037 名之后**：Top1000 内无 h 者历批已尝试殆尽，本轮候选以 pool35 新入图作者为主（IHP SiGe 雷达群、TI BAW 振荡器群、西电/北大 GaN/Ga2O3/铁电器件群、Bordeaux IMS 等），身份多可由锚点论文确认，但公开源无本人作者级 h 数值；少数可见 h 值为同名者（Raqibul Hasan 忆阻器同名、Jan Wessel 神经科学同名、Rucheng Jiang 武汉海工同名 h=6、Siyuan Ye 湿地科学同名 h=25、Minjeong Kim NLP 同名等）或碎片/合并记录（Bernd Meinerzhagen exaly 5 篇 h=2 与资深记录不符、Hiroshi Kawarada exaly 48 篇碎片、David Cordova 与健康研究者合并），均留空不凑数。个别取舍：Mohamed Hussein Eissa 20、Tao Wu 32、Xinhang Xu 10、Peiyu Chen 5 为 exaly 口径（Tao Wu 常见名、135 篇列表含锚点论文且方向连贯，label 已标注 outliers 可能）；Gopikrishnan Raveendran Nair 5 为 alphaXiv（Google Scholar 镜像）口径；Ernest Yen 6 为 Bohrium 口径；Ricardo Reis 37 为 AD Scientific Index（Scholar 派生）口径。自检：7 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（5–37）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：alphaXiv 为 Scholar 镜像、exaly/Bohrium/AD Scientific Index 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（103 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Jiaming Piao | No visible h-index for NTU LNA/receiver author |
| Wael Abdullah Ahmad | Identity matches IHP/Keysight radar work but no visible h-index |
| Yannick Wenger | Anchor matches TU Braunschweig/Keysight but no visible h-index |
| Maciej Kucharski | Anchor matches IHP radar work but no visible h-index |
| Batuhan Sutbas | Anchor matches IHP/Bilkent work but no visible h-index |
| Subhashish Mukherjee | Anchor matches TI BAW work but no visible h-index |
| Jackson Anderson | Common name; Purdue anchor found but no visible h-index |
| Ran Bu | No institution-matched visible h-index |
| Raqibul Hasan | Visible h-index belongs to different memristor researcher, not IHP radar author |
| Zhijie Yang | Common name with no anchor-matched visible h-index |
| Yufeng Liu | Common name with no anchor-matched visible h-index |
| Yogesh Darwhekar | Anchor matches TI BAW work but no visible h-index |
| Falk Korndorfer | IHP anchor context found but no visible h-index |
| Bernd Meinerzhagen | Only fragmented 5-paper exaly record with h=2, inconsistent with senior TU Braunschweig record |
| Kishore Kasichainula | ASU in-sensor anchor matches but no visible h-index |
| Jae-sun Seo | Cornell/ASU identity matches but no numeric h-index visible in retrieved profile text |
| Yongjae Lee | Visible h-index records belong to homonyms in other fields |
| Jan Wessel | Visible h-index belongs to neuroscience homonym, not IHP radar author |
| Gerhard Kahmen | IHP identity and anchors match but profile shows no h-index |
| Yu Fang | Common name with no anchor-matched visible h-index |
| Ruqi Jiang | No anchor-matched visible h-index |
| Peng Qian | Common name with no anchor-matched visible h-index |
| Minglei Ma | No anchor-matched visible h-index |
| Ruidong Li | Visible records are homonyms or unmatched; no AlScN-author h-index |
| Tongzhou Li | No anchor-matched visible h-index |
| Meng Wang | Common name; Xidian p-GaN context found but no visible h-index |
| Yan Cao | Common name; Xidian diamond-diode anchor found but no visible h-index |
| Yi-Lin Chen | Common name; Xidian GaN HEMT papers found but no matching h-index profile visible |
| Sunki Cho | Anchor die-to-die paper found but no h-index visible; other same-name records in different fields |
| Daniele Mastantuono | Ericsson ADC anchor confirmed but no own h-index profile visible |
| Lingshan Kong | NTU VGA anchor confirmed but no h-index value visible in search results |
| Rucheng Jiang | No matching h-index profile; Scopus h=6 record is a different Wuhan marine-equipment author |
| Keshan Guo | Anchor PLL paper found but no h-index profile visible |
| Daekeun Yoon | Korea University THz anchor confirmed; Bohrium profile found but no h-index value visible |
| Shichuang Zhang | Anchor Zoom ADC found but no matching h-index profile visible |
| TianTian Bai | No matching ferroelectric-device h-index profile visible |
| Yuanbo Du | Same-name records across unrelated fields; no perovskite-matching h-index profile visible |
| Faxin Jin | Anchor ferroelectric RFET found but no h-index profile visible |
| Mengjiao Xiang | Xidian GaN limiter anchor confirmed but no h-index profile visible |
| Wenbao Han | Anchor GaN module/inductor papers confirmed but no h-index profile visible |
| Tiantian Luan | RF HEMT/Ga2O3 direction confirmed but no h-index profile visible |
| Guillaume Melas | IMS Bordeaux hybrid-PLL PhD anchor confirmed; no h-index profile visible |
| Antoine Lhomel | IMS Bordeaux D-band PA anchor confirmed; no h-index profile visible |
| Siyuan Ye | Peking University anchor confirmed via AD Scientific Index but h value not shown; exaly h=25 profile is a different wetland-science author |
| Jie Li | Very common name; no Peking University ADC-matching h-index profile visible |
| Jiajia Cui | Peking University ADC anchor confirmed but no matching h-index profile visible; same-name records in other fields |
| Yunhung Gao | Peking University anchor confirmed but no h-index visible; Yun-Hung Gao records are a different person |
| Yanchi Dong | Peking University humidity-sensor anchor confirmed but no own h-index profile visible |
| Yerin Kim | No matching TDC h-index profile visible; same-name records in unrelated fields |
| Kwang-Yeon Lee | Anchor TDC authorship confirmed but no matching h-index profile visible |
| Hajung Park | Seoul National University PAM3 anchor confirmed via ORCID (2 works); no h-index value visible |
| Liu Bei | Common name, no h-index record matching NTU WLAN receiver anchor |
| Jayawardan Janardhanan | TI BAW/PLL identity confirmed but no visible h-index |
| Peeyoosh Mirajkar | TI/IIT Madras VCO identity confirmed but no visible h-index |
| Raghavendra Reddy | Common name, no h-index matching TI BAW anchor |
| Harish Ramesh | TI BAW identity confirmed but no visible h-index |
| Jagdish Chand | Visible h-index records belong to namesakes, none matching TI VCO anchor |
| Uday Meda | No h-index record matching TI BAW anchor |
| Shankar Karantha | No h-index record matching TI BAW anchor |
| Keegan Martin | No h-index record matching TI BAW anchor |
| Daniel Gan | Common name, no h-index matching TI BAW anchor |
| Amin Sijelmassi | No visible h-index matching TI BAW anchor |
| Cui Yang | Common name with multiple GaN researchers, no unambiguous h-index for anchor |
| Kelin Wang | No h-index record matching HEMT anchor; prominent namesake is geophysics |
| Yao Zhu | Common name, no h-index matching Ga2O3 HFET anchor |
| Qifeng Wang | No h-index record matching AlScN ferroelectric anchor |
| Xiao Kou | No visible h-index matching AlScN ferroelectric diode CAM anchor |
| Yawei Du | Ga2O3 RRAM identity confirmed but no visible h-index |
| Yu Qin | Common name, no h-index matching IGO TFT anchor |
| Huining Liu | GaN rectifier identity confirmed but no visible h-index |
| Maoqiang Liu | TU Eindhoven SAR ADC identity confirmed but no visible h-index |
| David Cordova | Visible h-index record is merged with unrelated health researcher |
| Zhenhui Wu | No h-index record matching Ga2O3 rectifier anchor |
| Ge Shang | Xidian GNN hardware Trojan identity confirmed but no visible h-index |
| Minjeong Kim | Common name, visible h-index belongs to unrelated NLP researcher |
| Pragnya S. Nalla | ASU in-sensor identity confirmed but no visible h-index |
| Zhaoqing Wang | Columbia DLDO identity confirmed but no unambiguous visible h-index |
| Frédéric Darracq | No h-index value found for the SRAM/space-radiation author |
| Frédéric Fauquet | Bordeaux IMS terahertz author confirmed, but no h-index value visible |
| Ying Liu | Common name; Peking University anchor affiliation confirmed but no matching h-index profile |
| Yangyuan Wang | Peking University anchor confirmed, but profile shows merged topics and no visible h value |
| Xiaoning He | Common name, no diamond-MOSFET h-index profile matching anchor |
| Hiroshi Kawarada | Waseda diamond author confirmed, but only fragmentary exaly record (48 articles) found, likely undercount |
| Xuman Ouyang | No matching Ga2O3 h-index profile found |
| Xinbin Zhan | No matching h-index profile found |
| An Xu | Common name, no institution/topic-matched h-index profile |
| Guorui Mo | No matching h-index profile found |
| Liang He | Common name, no Ga2O3-SBD-matched h-index profile |
| Hao Niu | Common name, search hits are unrelated fields, no matching h profile |
| Zhibo Chen | Common name, h profiles found are unrelated AI/other fields |
| Wenjuan Zhang | Common name, h profiles found are unrelated fields |
| Wenzhen Chen | No matching GaN h-index profile found |
| Wenyu Huang | Common name, prominent h profiles are chemistry/other fields, not AlN FET |
| Haoyin Ke | Anchor co-authorship confirmed but no h-index value found |
| Juan Gui | Common name, no GaN MIS-HEMT-matched h-index profile |
| Mengyue Yue | No matching h-index profile found |
| Jishen Zhang | NUS Ga2O3/photodetector author seen, but no h-index value visible |
| Jinghui Zhang | Common name, no Ga2O3-matched h-index profile |
| Huilong Yan | No diamond-MOSFET-matched h-index profile found |
| Li Fan | Common name, h profile found is unrelated rotor-dynamics field |
| Rui Guo | Common name, h profiles found are unrelated fields |
| Kunshu Wang | Single-event/GaN author confirmed, but no h-index value visible |
| Lin Du | Common name, no p-GaN HEMT-matched h-index profile |
