# h-index expand43 (2027-01-01)

- 基线：HEAD 9fedbfd（Expand42 并入后），graph persons 20,031，图内已有 `h_index` 2,894 人，`data/hindex.csv` 主表 2,893 行。候选 **110 人**（沿用 Expand42 口径：尚无 h 者按 `weighted.score` 降序、同分按姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,495 人，其中有战力分 203 人、score 为空 1,292 人，取前 110 人，全部有战力分（score 63.9→2.1，战力第 364–12,138 名），以韩国 LiDAR/SPAD 传感器组（UNIST/SKKU/SolidVue）、GDDR/PAM 内存接口组、imec/华科量子点 SWIR 组、TU Dresden 雷达 MPSoC 组等近年论文作者为主；机构/bio 字段在图内多为空，锚点靠论文标题/venue/年份）。结果：填上 **5 人**，已检索留空 **105 人**，限流未检索 **0 人**（填上+留空=110），填充率 5/110≈4.5%（上轮 Expand42 为 3/110≈2.7%；本轮候选以青年作者/博士生与产业作者为主，公开 h 记录稀少，资深学者 Jiang Tang h=106 为例外）。Top1000 候选 6 人（Seong-Jin Kim 战力第 364、Seonghyeok Park 386、Su-Hyun Han 557、Hyeongseok Seo 776、Bumjun Kim 837、Minkyung Kim 887），其中填上 0 人，Top1000 覆盖维持 **442/1000（44.2%）**（按当前 graph 重算；Expand42 汇报时为 443/1000，其后 pool45 论文并入改变 weighted 分数与 Top1000 构成，复算为 442，非本轮回退）。输出 `data/hindex_expand43.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,893+5=2,898 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 2、Bohrium 2、UNSW 讲座 bio 1（5 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 LiDAR/SPAD/GDDR transceiver/phase interpolator/SWIR image sensor）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 110 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**复核**：Jiang Tang（h=106，本轮最高）经独立二次检索核实：UNSW SPREE 2025-05-23 讲座 bio 明示华科武汉光电国家研究中心教授、300+ 篇、40,000 引用、H index 106，与图内 TED 2026 CQD SWIR 图像传感器锚点的机构/方向一致，URL 与分批检索逐字一致。个别取舍：Su-Hyun Han exaly 记录冲突/合并（h=18/13/4/5 碎片）、Chenwen Cheng AD Scientific Index 同页 h=16 与 42 冲突，均按两源冲突规则留空；Donguk Kim exaly h=8 为合并档案（IGZO memristor+代谢综合征+显示论文，无 ToF 锚点）、Xiaoyan Shen 唯一 exaly 记录为 94 篇物理合并档案、Vincent Lammert exaly 为 2 篇过时碎片（锚点缺席），均留空。自检：5 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（2–106）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 5+留空 105 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/Bohrium 均为自动生成聚合记录，UNSW bio 为自报数值，覆盖与口径与 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（105 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Seong-Jin Kim | Identity confirmed as UNIST/Sogang LiDAR/SPAD professor matching anchors, but no explicit h-index value in search results; common name with other profiles |
| Seonghyeok Park | Identity confirmed via UNIST flash LiDAR anchors, but no explicit h-index value found |
| Su-Hyun Han | Identity confirmed via UNIST LiDAR anchors, but exaly records conflict/merged (h=18 with 77 pubs vs h=13 vs h=4/5 fragments), value not trustworthy, left blank per conflict rule |
| Hyeongseok Seo | Identity confirmed via SKKU/SolidVue LiDAR/SPAD anchors, but no explicit h-index value found |
| Bumjun Kim | Identity confirmed via UNIST flash LiDAR anchors, but no explicit h-index value found; other same-name authors present |
| Minkyung Kim | LiDAR anchor papers confirmed, but no anchored h-index found; many same-name researchers in other fields |
| Wonjong Roh | Identity confirmed via SKKU LiDAR anchors/ORCID, but no explicit h-index value found |
| Jubin Kang | Identity confirmed via SPAD/iToF anchors, but no explicit h-index value found |
| Canxing Piao | Identity confirmed via SKKU/SolidVue LiDAR/ToF anchors, but no explicit h-index value found |
| Luyang Chen | VCO anchor confirmed, but visible h-index records belong to same-name materials/finance researchers, no anchored record |
| Lizhen Zhang | Identity confirmed via KAIST SAR ADC anchors, but no explicit h-index value found; common name |
| Heyu Ren | Identity confirmed via Fudan wake-up receiver anchors, but no anchored h-index found; only unrelated/fragmentary Scopus record visible |
| Houk Lee | Identity confirmed via SKKU/SolidVue event vision sensor anchors, but no explicit h-index value found |
| Jinpyo Han | Identity confirmed via SKKU event vision sensor anchors, but no explicit h-index value found |
| Kieop Hong | Identity confirmed via ISSCC 2026 hybrid SPAD anchor (first paper), but no explicit h-index value found |
| C. -J. Richard Shi | Identity confirmed as UW/Fudan circuits professor, but no anchored h-index found; visible exaly records are other Shi authors |
| Junhan Bae | Anchor papers not matched to an h-index record in results; no explicit value found |
| Heesung Lee | Identity confirmed via SKKU/SolidVue LiDAR/event sensor anchors, but no explicit h-index value found; common name |
| Dongsuk Kang | GDDR duobinary anchor confirmed, but no explicit h-index value found; same-name violinist dominates results |
| Jae-Woo Park | Identity confirmed via ORCID listing the 2022 JSSC GDDR transceiver anchor, but no h-index value visible; other same-name profiles present |
| Tae-Jin Kim | Anchor receiver confirmed, but only visible exaly h-index record is a different chemistry author; common name, no anchor-matched h value |
| Yongjae Park | Identity confirmed as UNIST LiDAR/iToF author matching 2022 VLSI/SSCL anchors, but no h-index value visible |
| Junsang Bae | Identity confirmed via SKKU EEMIX Lab listing both ISSCC 2026 LiDAR anchors, but no h-index value visible; medical same-name records present |
| Geng Mu | Identity confirmed as Fudan author of CICC 2021 physiological AFE anchor, but no h-index value visible; computer-vision same-name record present |
| Myeongjin Oh | Anchor C-PHY 3.0 transmitter authorship confirmed, but no h-index value visible; phosphor-materials same-name record present |
| Zhenhua Jia | Anchor RFIC 2024 K-band VCO confirmed, but visible Scopus h-index=6 record shows Wuhan marine-equipment affiliation with no anchor match; chemistry/sensing same-name records present |
| Jung-Hye Hwang | Identity confirmed via SPAD/iToF sensor papers matching ISSCC 2026 and VLSI 2022 anchors, but no h-index value visible |
| Junyeong Lee | Common name; no anchor-matched h-index profile for the C-PHY/DFE wireline author found, visible records are unrelated fields |
| Songhyeon Kim | Identity confirmed via SKKU EEMIX LiDAR SPAD papers matching ISSCC 2024/JSSC 2026 anchors, but no h-index value visible; music/biomedical same-name records present |
| Stefano Saggini | Identity confirmed as University of Udine switched-tank converter author matching TPEL anchors, but no h-index value visible in searches |
| Taehoon Jeon | Identity confirmed via SKKU EEMIX LiDAR papers matching JSSC 2025/ISSCC 2026 anchors, but no h-index value visible; nuclear-forensics same-name record present |
| Jungwoo Kim | Identity confirmed as Samsung Electronics coauthor of JSSC 2021 LiDAR anchor, but common name and no anchor-matched h-index value visible |
| Chenwen Cheng | Identity confirmed as Southeast University IPT author matching TPEL 2023 anchor, but AD Scientific Index page shows conflicting h values (16 vs 42), left blank per conflict rule |
| Gihwan Cho | Identity confirmed via SKKU LiDAR histogramming papers matching VLSI 2021/Sensors 2022 anchors, but no h-index value visible; older computer-science same-name record present |
| Heesun Yoon | Identity confirmed as SOSLAB coauthor of JSSC 2021 direct-TOF LiDAR anchor, but no h-index value visible |
| Linlin Huang | Identity confirmed as Southeast University SAR ADC author matching TVLSI 2025 anchor, but only visible h-index=7 record is a different Beijing Jiaotong face-detection author |
| Meng-Che Sung | Identity confirmed as NSYSU vital-sign FLL author matching Sensors Journal 2021/TMTT 2021 anchors, but no h-index value visible |
| Wanfu Liu | Anchor RF SOI switch identity seen, but no h-index profile found; other Wanfu Liu records are unrelated fields |
| Insang Son | Identity confirmed as ISSCC 2026 hybrid SPAD sensor coauthor, but no explicit h-index found |
| Binbin Chen | Common name; wake-up receiver anchor identity seen, but no anchor-matched h-index record, many homonyms |
| Xu Jin | Common name; no anchor-matched h-index record found, Rongjin Xu in results is a different coauthor |
| Jehyeok Yu | No h-index profile found for the crystal-less clock generator author; identity not confirmed by any h record |
| Joo-Hyoung Kim | imec quantum-dot SWIR identity confirmed, but no explicit h-index found |
| Myeongkyu Song | No results for exact name with MIPI anchor; Min-Kyu Song records are a different person/field |
| Sanghyeon Park | Same-name exaly record is liquid-crystal/topology-optimization, not the duobinary-PAM4 transmitter author; no anchor match |
| Shih-Hsun Lin | Radar vital-sign coauthor seen, but h records found are chemistry/medicine homonyms with no anchor match |
| Vincent Lammert | Infineon/TU Braunschweig radar identity confirmed, but exaly record is an outdated fragment (2 PR articles, 2025-02 version, anchor absent), not used |
| Yeonsoo Ahn | SKKU EEMIX iTOF identity and TCAS-I anchor confirmed, but no explicit h-index found |
| Yihui Zhang | Common name; Wuhan SWIR anchor seen, but h profile found is a Tsinghua materials homonym, no anchor match |
| Yudan Zhang | Tianjin University Wi-Fi 7 identity seen, but no h-index found; other records are medicine/mechanics homonyms |
| Yuting Tu | No anchor-matched h-index profile found; same-name records are unrelated fields |
| iSwee Tao Liu | Unusual name form with no matched h-index record; Tao Liu profiles found are homonyms in other fields |
| Chen Liu | Very common name; TU Dresden 77GHz radar anchor identity seen, but no anchor-matched h-index record |
| Dae-Han Kwon | SK hynix GDDR identity and JSSC 2022 anchor confirmed, but no explicit h-index found |
| Dong Yanchi | Identity confirmed as Peking University circuits researcher, but no h-index value visible; exaly hits were different names |
| Donghyuk Kim | Identity confirmed via SKKU EEMIX LiDAR ISSCC 2026 anchor, but no h-index value visible; other same-name researchers in energy/materials |
| Dongkyu Kim | Anchor identity in SOSLAB LiDAR work, but visible h-index profiles belong to homonyms in HPC, mechanical engineering and neuroscience, none anchor-matched |
| Fei Li | Very common name; no anchor-matched profile or h-index for the 132-148GHz FMCW radar transceiver author |
| Feiyang Zhang | Common name; no anchor-matched profile or h-index for the 50Gb/s burst-mode PON receiver author, homonyms in medicine |
| Fu-Kang Wang | Identity confirmed as NSYSU vital-sign radar researcher matching both anchors, but no h-index value visible; exaly hit was a different Fu Wang record |
| Hyunsu Jang | Identity confirmed as Incheon National University CDR/wireline researcher, but no h-index value visible; homonyms in medicine and other fields |
| Injae Park | Anchor coauthorship on duobinary GDDR transceiver confirmed, but no author profile with visible h-index found |
| Jeongsik Yoo | Identity confirmed as Korea University PAM-3/memory-interface researcher, but no h-index value visible; homonyms in theatre and other areas |
| Jianye Li | Identity confirmed via Tianjin University tripolar stimulator anchor, but no h-index value visible; homonym in agriculture/chemistry |
| Jongbeom Kim | Identity confirmed via EEMIX flash LiDAR ISSCC 2025 anchor, but no h-index value visible; many homonyms in perovskite, photoacoustic imaging and other fields |
| Jun-Hee Cho | Identity confirmed via SolidVue flash LiDAR JSSC anchor, but no h-index value visible; homonyms in mechanics, medicine and other fields |
| Jundong Yeo | No anchor-matched profile or h-index for flash LiDAR author; visible same-name researcher is in 2D materials at SNU, identity vs anchor unconfirmed |
| Junsen He | Identity confirmed via NTU PAM-4 transceiver anchor, but no h-index value visible; exaly hits were Junxian He/Jun He mismatches |
| Kyu-Dong Hwang | Identity consistent with KAIST transceiver history and duobinary GDDR anchor, but no h-index value visible |
| Lei Shen | Very common name; anchor authorship on 224Gb/s XSR receiver confirmed only as author list, no anchor-matched profile or h-index, other Lei Shen profiles in optics/communications |
| Mengming Zhang | Identity consistent with HUST VCO/fractional-spurs group anchors, but no h-index value visible; exaly hits were Mengmeng/Mingming Zhang mismatches and a same-name fiber-laser author |
| Min-Su Park | Common name; anchor coauthorship on duobinary GDDR transceiver confirmed, but no anchor-matched profile or h-index, homonyms in medicine and other fields |
| Omid Esmaeeli | Identity confirmed via UBC/JSSC 2023 LPWAN anchor, but no explicit h-index found; near-name exaly record is a different person (Omid Esmaili, aerosol/civil) |
| Ran Hong | Anchor authorship confirmed (JSSC 2025 wideband receiver), but common name with many homonyms in other fields and no anchor-matched h-index profile found |
| Richard Miru George | Identity confirmed via TU Dresden records for both anchor papers (SSCL 2023, TCAS-II 2022), but no explicit h-index value found |
| Ruipeng Liu | Anchor authorship confirmed (ISSCC 2025 FMCW radar), but common name (e.g. finance/econophysics homonyms) and no anchor-matched h-index profile found |
| Shuaizhe Ma | Identity confirmed via Xi'an Jiaotong optical-receiver/PON work matching ISSCC 2025 anchor, but no explicit h-index found; same-name Waseda thermal-boundary author is a different person |
| Shuangxu Li | Anchor authorship confirmed (ISSCC 2025 FMCW radar, Tianjin/Kaixue Ma group), but no explicit h-index found and a same-name ECOC 2025 optical author appears in results |
| Tim Rosmeisl | Identity confirmed via TU Dresden records for both anchors (CICC 2023 MPSoC, ISCAS 2024 FFT accelerator), but no explicit h-index value found |
| Tinghui Sun | Identity confirmed via Nantong University affiliation on JSSC 2026/CICC 2025 tripolar stimulator anchor, but no explicit h-index profile found |
| Xiaoyan Shen | Identity confirmed via Nantong University tripolar-stimulator anchor, but the only exaly h-index record (94 publications, physics) is a merged/different-person profile, left blank |
| Yeswanth Guntupalli | Identity confirmed via UC San Diego/JSSC 2023 LPWAN anchor, but no explicit h-index found; Synopsys verification engineer of same name not anchor-matched |
| Youngwook Kwon | Identity confirmed via Korea University/Chulwoo Kim group and ISSCC 2022 HBM anchor, but no explicit h-index found and multiple same-name authors exist in AI/statistics/veterinary fields |
| Zongle Ma | Identity confirmed via Tianjin University receiver work matching JSSC 2025 anchor, but no explicit h-index found; same-name photocatalyst and State Grid authors are different people |
| Chengyu Yang | Common name with homonyms in chemistry/biology; no anchor-matched (TCAS-II 2026 digital CDR) h-index profile found |
| Giacomo Ripamonti | Identity confirmed via CERN/EPFL DC-DC converter work matching TPEL 2023 anchor, but no explicit h-index value found in results (aggregator snippet ambiguous) |
| Huiying Wu | Common name; prominent h-index profiles are heat-transfer/business/medical homonyms with no match to the MWTL 2025 G-band phase-shifter anchor |
| Johannes Partzsch | Identity confirmed via TU Dresden CoreSight/DATE 2021 anchor, but no explicit h-index value found |
| Junwon Jeong | Identity confirmed via Sookmyung Women's University TCAM/TCAS-II 2022 anchor, but no explicit h-index value found |
| Ting Chen | Identity confirmed as Hebei Univ. of Technology IPT author (TPEL 2023 anchor), but only h-index record found is a different Ting Chen (teleoperation/rheometer, h=2); common name, no anchor-matching h value |
| Zhe Yang | Common name; no h-index record matching 132.5-142-GHz frequency multiplier / MWTL 2026 anchor found |
| Zhen Lin | Common name; h=10 record found is GPU-architecture Zhen Lin, not GaN boost converter author; no anchor match |
| Zhiheng Liu | Common name; exaly Zhi-Heng Liu h=15 record is wheat genetics/carbon materials, not 203-250GHz SiGe amplifier author; no anchor match |
| Bongkyu Kim | No h-index record matching MIPI C-PHY/D-PHY transmitter A-SSCC 2022 anchor; same-name records are Samsung kernel/biotech authors |
| Chanbin Hwang | No h-index record found matching PAM-3 transmitter ESSCIRC 2026 anchor |
| Cheng Wu | Common name; no h-index record matching RISC-V Crypto-SoC VLSI 2025 anchor |
| Chengjie Deng | Identity confirmed as Huazhong Univ. of Science and Technology SWIR/CQD author, but no h-index value visible in results for this person |
| Donguk Kim | Identity confirmed as Sungkyunkwan iToF author, but exaly h=8 record is a merged profile (IGZO memristor + metabolic syndrome + display papers) with no ToF anchor; merged record rejected |
| Epimitheas Georgitzikis | Identity confirmed as imec quantum-dot image sensor author, but no h-index value visible in results for this person |
| Fan Luo | Common name; anchor paper confirmed via lab publication list (TCAS-I 2025) but no h-index record matching this Fan Luo |
| Hans-Peter Forstner | Identity confirmed as Infineon mm-wave/radar transceiver author, but no h-index value visible in results |
| Hongjie Peng | Common name; prominent h-index records are materials/battery Hong-Jie Peng, not Class-E inverter TCAS-I 2025 author; no anchor match |
| Hyunki Park | No h-index record matching reference-less CDR A-SSCC 2025 anchor; same-name results are unrelated (artist etc.) |
| Jaewoo Park | Identity confirmed via ORCID works list including duobinary-PAM4 anchor, but no h-index value for this person; h-index records found are Chuo University marketing Jaewoo Park |
| Jiaming Zhao | Common name; no h-index record matching Wi-Fi 7 FEM TMTT 2026 anchor found |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 110 人全部完成检索，未触发限流。
