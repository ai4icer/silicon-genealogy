# h-index expand48 (2027-01-01)

- 基线：HEAD 5cb87ae，graph persons 20,922，图内已有 `h_index` 2,954 人，`data/hindex.csv` 主表 2,954 行。候选 **110 人**（沿用 Expand47 口径：尚无 h 者按 `weighted.score` 降序、同分按姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,826 人，其中有战力分 127 人、score 为空 1,699 人，取前 110 人，即全部有战力分者中的前 110 名（score 36.8→0.9，战力第 837–13,763 名；本轮候选以 KAIST DPIM eDRAM、DC-DC 电池充电、光子电路/光学逻辑综合、SRAF/版图 EDA、Politecnico di Torino 电池数字孪生、AUB 电磁传感/SkanMD、Renesas BLE 收发等近年论文作者为主）。结果：填上 **9 人**，已检索留空 **101 人**，限流未检索 **0 人**（填上+留空=110），填充率 9/110≈8.2%（上轮 Expand47 为 11/110=10.0%；本轮 Mazen Kurban h=32、Tung-Chieh Chen h=24、Rouwaida Kanj h=19 与 Andrea Calimera h=19 为前四）。Top1000 候选 1 人（Seongil Yeo 战力第 837 名未填上），Top1000 覆盖按当前 graph 重算为 **444/1000（44.4%）**，本批并入后仍为 **444/1000（44.4%）**（本批 9 名填上者均不在 Top1000）。输出 `data/hindex_expand48.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,954+9=2,963 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 3、alphaXiv 3、AD Scientific Index 1、OpenAlex 1、Bohrium 1（9 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 converter/photonic/VGA/battery/glucose）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 110 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**复核**：初报填上 10 条全部经独立二次检索核实数值与锚点，复核剔除 1 条改留空：Donkyu Baek 初报 exaly h=14（51 篇/681 引），复核所见 exaly 记录为同行评审子集 24 篇/288 引 h=7、全文档 45 篇/571 引 h=12 及旧版 22 篇/359 引 h=9，数值冲突。自检：9 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（2–32）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 9+留空 101 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/alphaXiv/AD Scientific Index/OpenAlex/Bohrium 均为自动生成聚合记录，覆盖与口径与当前 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（101 人）

下表为候选 110 人中未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Seongil Yeo | Anchor DC-DC/battery-charger papers confirmed, but no h-index value was visible in matching results |
| Geuntae Park | Only h-bearing record was a merged toxicology/neuroscience profile, not the hybrid DC-DC anchor author |
| Jun-Wei Liang | Photonic/optical-logic anchor confirmed, but no h-index value was visible in matching results |
| Gunmo Koo | DPIM anchor confirmed, but no h-index value was visible in matching results |
| Yuli Han | No matching h-index record was found and the DPIM/DC-DC anchor was not confirmed by an h-bearing result |
| Jaejin Kim | DPIM/digital-LDO anchor confirmed via ORCID works, but no h-index value was visible |
| Chanjung Park | Switched-capacitor charger anchor confirmed, but no h-index value was visible in matching results |
| Jaemin Kim | Visible h-index profiles belonged to business, stretchable-electronics, or other same-name authors, not the DPIM/DC-DC anchor |
| Assyifa Nur Annisa Rizkia Putri | dB-linear VGA anchor confirmed, but no h-index value was visible in matching results |
| Sara Vinco | Politecnico di Torino battery-digital-twin anchor confirmed, but visible h values conflicted across sources and a fragmented same-name biology record also appeared |
| Khaled Alamin | Battery SOH/digital-twin anchor confirmed, but no h-index value was visible in matching results |
| Joo-Young Kim | KAIST DPIM anchor confirmed, but visible h-index profiles were for Yonsei/plastic-surgery same-name authors, with no KAIST-matching h value |
| Hao-Yu Wu | Standard-cell timing/register-clustering anchor confirmed, but no h-index value was visible in matching results |
| Jae-Young Kim | DPIM anchor confirmed, but no h-index value was visible in matching results |
| Yi-Ting Lin | SRAF/DSA anchor confirmed, but the visible h-index record was for a Kaohsiung Medical University same-name author |
| Mina Shin | DC-DC battery-charger anchor confirmed, but no h-index value was visible in matching results |
| Kai-Hsiang Chiu | Photonic/optical-logic anchor confirmed, but no h-index value was visible in matching results |
| Akram Muhamad Rafli | dB-linear VGA anchor confirmed, but visible h-index results did not match this author |
| Chien-Pang Lu | 3D-IC backside-power-delivery anchor confirmed, but no h-index value was visible in matching results |
| Kevin Kai-Chun Chang | No h-index value was visible for the timing-macro-modeling author |
| Sean Shang-En Tseng | No h-index value was visible for the SRAF-insertion author |
| Surajit Kumar Nath | No h-index value was visible for the 40nm CMOS VCO author |
| Wonae Park | No anchor-matched h-index value was visible in the results |
| Yi-Ting Hsieh | Visible profiles appear merged with same-name medical researchers and do not match the register-clustering anchor |
| Seungjin Baek | No h-index value was visible for the A-SSCC charger author, amid same-name results |
| Chen Xie | The infrared people-counting anchor matched, but no h-index value was visible |
| Chanheum Han | No h-index value was visible for the DPIM coauthor |
| Hyunjun Cho | The visible h-index profile was for Caltech with conflicting values and no DPIM anchor match |
| Jongchan Lee | No h-index value was visible for the DPIM coauthor |
| Keonhee Park | No h-index value was visible for the DPIM coauthor |
| Ki-Soo Lee | No h-index value was visible for the DPIM/memory-interface author |
| Sukjin Lee | No h-index value was visible for the DPIM coauthor |
| Sungwoong Yune | No h-index value was visible for the DPIM coauthor |
| Francesco Tosoni | No h-index value was visible for the battery/coolant design-exploration author |
| Hiroaki Matsui | No h-index value was visible for the Renesas BLE-transceiver author, amid same-name researchers |
| Lorenzo Ruotolo | Anchor paper found at Politecnico di Torino but no matching profile showing an h-index |
| Nader Shafi | SkanMD anchor confirmed but no matching profile showing an h-index |
| Seongmin Bae | No anchor-matching profile showing an h-index was found |
| Sooyeon Kim | Common name with only non-matching profiles and no anchor-matching h-index |
| Sunghae Kim | Flying-capacitor anchor confirmed but no matching profile showing an h-index |
| Tony Liu | Common name with no anchor-matching profile showing an h-index |
| Tsung-Lin Tsou | Petri-net anchor confirmed but no matching profile showing an h-index |
| Wookang Jin | Gate-driver anchor confirmed but no matching profile showing an h-index |
| Yu-Yang Chen | Common name with floorplanning anchor confirmed but no matching h-index profile |
| Jae Hoon Shim | Visible h-index profile conflicts with the Kyungpook digital-LDO anchor, so identity is not confirmed |
| Muhammad Fakhri Mauludin | VGA anchor confirmed but no matching profile showing an h-index |
| Donkyu Baek | Conflicting exaly values on independent recheck (initially reported h=14 with 51 publications/681 citations, but recheck showed peer-reviewed subset 24 articles/288 citations h=7, all-documents 45/571 h=12, and an older 22/359 h=9 record), left blank per conflict rule |
| Hyunsoo Kim | Common name with no anchor-matching profile showing an h-index |
| James P. Shiely | SRAF anchor confirmed but visible exaly fragment shows no usable h-index |
| Sanghyeok Yang | No anchor-matching profile showing an h-index was found |
| Seongmin Lee | Common name with visible h-index belonging to a non-matching 3D-vision researcher |
| Chun-Hao Lai | 3D-IC backside-power anchor confirmed but no matching profile showing an h-index |
| Chun-Yao Chiang | Timing-macro GNN anchor confirmed but no matching profile showing an h-index |
| Hsin-Tzu Chang | No h-index profile matching the NTU standard-cell timing DAC 2025 anchor was visible, and same-name medical profiles conflict |
| Junyeop Kim | The only visible h-index profile is a POSTECH silicon-photonics namesake, not the digital power-delivery A-SSCC 2025 author |
| Uyong Hyeon | The VLSI 2023 hybrid DC-DC battery-charger paper was found, but no matching author h-index was visible |
| Assaad A. Eid | The AUB EM-sensing/SkanMD identity is confirmed, but no visible h-index value was found in the searched profiles |
| Dong-Jick Min | The Kyungpook digital-LDO ISCAS 2023 identity is confirmed, but no matching h-index was visible |
| Hironori Asano | The Renesas 22nm BLE ISSCC 2022 identity is confirmed, but no matching h-index was visible and a polymer-research namesake appears |
| Khaled Sidahmed Sidahmed Alamin | Exaly shows conflicting h-index values of 2 for peer-reviewed articles and 3 for all documents, so the value is left blank |
| Noriaki Matsuno | The Renesas BLE transceiver ISSCC 2022 identity is confirmed, but no matching h-index was visible |
| Rayan Al-Sayed Ali | The AUB creatinine EM-sensing identity is confirmed, but no matching h-index was visible |
| Sejeong Yang | No author profile or h-index matching the DPIM JSSC 2026 anchor was found |
| Young Hoo Cho | The KAIST EV-drone TVT 2023 identity is confirmed, but visible h-index profiles belong to Young-Ho/Young H. Cho namesakes in other fields |
| Yuichi Kusaka | The Renesas BLE transceiver ISSCC 2022 identity is confirmed, but no matching h-index was visible |
| Francesco Bianco Morghet | The Politecnico di Torino Bioformers DATE 2022 identity is confirmed, but visible Francesco Bianco h-index profiles are namesakes in unrelated fields |
| Hyunuk Jeong | No h-index matching the low-temperature CMOS modeling TCAS-II 2026 anchor was visible, and the ORCID record shows no displayable data |
| Taehee Lee | This is a common name with multiple unrelated h-index-bearing namesakes, and none matched the flying-capacitor buck-boost TVLSI 2025 anchor |
| Wei-Chen Tai | The NTU SRAF ICCAD 2022 identity is confirmed, but no matching h-index was visible and a medical namesake appears |
| Yi-Chen Lin | Anchor ICCAD2024 floorplanning paper found but no h-index visible for this author |
| Marco Castellano | Anchor infrared people-counting papers found but no h-index visible for this author |
| Benson Tsao | Anchor DAC2025 standard-cell timing paper found but no h-index visible for this author |
| Chien-Hsiu Kao | Anchor photonic work found but no h-index visible for this author |
| Chung-Ching Peng | Anchor 3D-IC power-mesh paper found but no h-index visible for this author |
| Il-Min Lee | No h-index visible and search results did not confirm the 140GHz FMCW radar anchor profile |
| Jeu Lee | Anchor A-SSCC2024 switched-capacitor charger paper found but no h-index visible for this author |
| Ming-Chang M. Lee | Anchor NTHU photonics identity confirmed but no h-index visible in search results |
| Mingyeong Kim | Anchor VLSI2023 hybrid DC-DC charger paper found but no h-index visible for this author |
| Shiuan-Yun Ding | Anchor DAC2025 standard-cell timing paper found but no h-index visible for this author |
| Tung-Yu Su | No h-index visible and search results did not confirm an anchor-matched author profile |
| Vinson Wu | Anchor DAC2025 standard-cell timing paper found but no h-index visible for this author |
| Wei-Kai Shih | Anchor DAC2025 standard-cell timing paper found but no h-index visible for this author |
| Ya-Chu Chang | Anchor register-clustering papers found but no h-index visible for this author |
| Firas N. Ayoub | Anchor W-band waveguide work confirmed but the only h-index shown belonged to an unrelated Scopus profile |
| Hoda M. Farhat | Anchor glucose-monitoring paper found but the only h-index shown belonged to coauthor Ali H. Ramadan |
| Daniele Palossi | Anchor ETH Zurich nano-drone CNN work confirmed but no h-index visible in search results |
| Davide Quaglia | University of Verona identity confirmed but no h-index value was visible in search results |
| Hua-Yu Chang | Synopsys floorplanning identity confirmed but no h-index value was visible |
| Hyeon-Sik Ahn | Cryogenic CMOS work confirmed but no h-index profile was found |
| Jihane Abou Rahal | AUB dermatology and SkanMD identity confirmed but no h-index value was visible |
| Jiyoung Kim | Visible high h-index profiles belong to a different materials-science Jiyoung Kim, not the low-temperature CMOS author |
| Joanna Ghaddar | No anchor-matched author profile with a visible h-index was found |
| Jun-Gi Lee | Kyungpook digital LDO identity confirmed but visible profiles are for a same-name spider taxonomist with no EE h-index |
| Nicola Dall'Ora | Verona digital-twin identity and 43-paper alphaXiv profile confirmed but its h-index was not visible |
| Noemi Tomasello | Politecnico di Torino PPG heart-rate identity confirmed but no h-index profile was found |
| Pu-Jen Cheng | NTU information-retrieval professor and SRAF coauthorship confirmed but no h-index value was visible |
| Roberta Chiaro | Politecnico di Torino C-NMT identity confirmed but no h-index profile was found |
| Seyedmorteza Mollaei | Politecnico di Torino infrared people-counting identity confirmed but no h-index profile was found |
| Tai-Chen Chen | Synopsys floorplanning identity confirmed but no h-index value was visible |
| Tzu-Han Hsu | NTU floorplanning author has only the anchor work visible and same-name formal-methods profiles create ambiguity, with no h-index shown |
| Victor Javier Kartsch | Bologna nano-drone CNN identity confirmed but no h-index profile was found |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 110 人全部完成检索，未触发限流。
