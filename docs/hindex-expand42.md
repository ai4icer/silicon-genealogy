# h-index expand42 (2027-01-01)

- 基线：HEAD d0f1b30（Expand41 并入后），graph persons 19,863，图内已有 `h_index` 2,891 人，`data/hindex.csv` 主表 2,890 行。候选 **110 人**（沿用 Expand41 口径：尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,442 人，其中有战力分 218 人、score 为空 1,224 人，取前 110 人，全部有战力分（score 99.8→3.5，战力第 139–8,115 名），以 Expand41 新增论文作者为主：天津大学 Fanyi Meng 组、北大/ECNU Weixin Gai wireline 组、华科 PQC/EVS 组、韩国 PAM-3 组、TU Dresden 神经 SoC 组等；机构/学位/bio 字段在图内多为空，锚点靠论文标题/venue/年份）。结果：填上 **3 人**，已检索留空 **107 人**，限流未检索 **0 人**（填上+留空=110），填充率 3/110≈2.7%（上轮 Expand41 为 10/110≈9.1%；本轮候选以近年新增论文的青年作者/博士生为主，公开 h 记录稀少）。Top1000 候选 6 人（Nengxu Zhu 战力第 139、Bingyi Ye 268、Yiting Zhang 379、Kai Sheng 524、Zenglong Zhao 696、Zhen Yang 761），其中填上 1 人（Bingyi Ye，h=8），Top1000 覆盖由 442/1000（44.2%）升至 **443/1000（44.3%）**。输出 `data/hindex_expand42.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,890+3=2,893 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 2、Bohrium 1（3 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 wireline/stimulator/phase shifter/PAM/FBAR）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 110 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**补查**：主检索后对 Top1000 未填者（Nengxu Zhu、Yiting Zhang、Kai Sheng、Zenglong Zhao、Zhen Yang）与资深学者 Zhi-Gong Wang（东南大学教授，500+ 篇）做了 exaly/Bohrium 定向补查，均无锚点吻合的 h 数值，维持留空（Zhi-Gong Wang 可见数值属 Zhigang Wang，另一人）。个别取舍：Yu Luo（天津大学天线教授）可见数值冲突且来源不可靠/合并（奖项站称 Google Scholar h=8、Scopus h=7 且页面混有他人简介；Research.com D-index 51 跨 1996–2025 共 314 篇系合并档案），按两源冲突规则留空不取舍；Zhuang Miao 唯一 exaly 档案（82 篇，h=12）混经济学/IR 图像融合、Zhengtao Zhu 的 Research.com 记录（150 篇，1997–2025）为合并档案、Luxin Yan 可见档案为华科 AI 学院图像处理教授与图内 IC ROIC 合作者身份未确认，均留空。自检：3 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（8–21）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 3+留空 107 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/Bohrium 均为自动生成聚合记录，覆盖与口径与 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（107 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Nengxu Zhu | Identity confirmed Tianjin University RF/mmWave/THz front-end researcher (PhD 2026, 50+ papers) but no own h value visible; visible h values belong to Nengxiu/Nengjun/Ning Zhu namesakes |
| Yiting Zhang | Visible h profiles belong to Waymo ML, human-centered sensing and medical namesakes; no RF/power-amplifier profile matching the graph anchor found |
| Kai Sheng | Identity confirmed wireline transceiver author in Weixin Gai group (ISSCC 2022/JSSC 2024) but no h-index value visible in results |
| Zenglong Zhao | Identity confirmed Tianjin University microelectronics PhD candidate in mmWave LNA/front-end (JSSC 2025 anchors) but no own h value visible; visible h values belong to Zenggang/Zengli Zhao |
| Zhen Yang | No h value visible; visible records point to a Southeast University mmWave-radar sensing student and other namesakes, not clearly the graph radar-transceiver/LNA author |
| Junhong Liu | Identity confirmed South China University of Technology super-regenerative/D-band receiver author but no h-index value visible; other profiles are energy/ML namesakes |
| Bing Liu | Highly ambiguous common name; no profile matching the graph mmWave doubler/LNA/radar anchors with a visible h value found |
| Kai Li | Highly ambiguous common name; visible records are speech-processing and other namesakes, no oscillator/doubler/stimulator profile with visible h value found |
| Ziheng Liu | Identity confirmed Tianjin/Peking University Class-E converter author (Fanyi Meng group) but no own h value visible; the h=21 shown belonged to co-author Jin-yan Wang |
| Haowei Niu | Identity confirmed Peking University wireline/optical receiver author (Weixin Gai group) but no own h value visible; visible h values belonged to co-authors/other namesakes |
| Jiahao Lu | Identity confirmed HUST post-quantum/RISC-V crypto processor author but no h-index value visible in results |
| Lize Wang | Identity confirmed Tianjin University D-band phase-shifter author (Fanyi Meng group) but no own h value visible in results |
| Genyin Ma | Identity confirmed Tianjin University RF switch/phase-shifter author but no h-index value visible in results |
| Tianchen Ye | Visible records belong to Alibaba/ML namesakes; no wireline-receiver profile with visible h value matching the graph anchor found |
| Zhifei Wang | Identity confirmed Peking University PhD candidate in high-speed SerDes transceivers but no h-index value visible in results |
| Guangdong Wu | Identity confirmed wireline-receiver author in Weixin Gai group; the AD Scientific Index profile shown is a Chongqing University namesake with no visible h value |
| Hyunsu Park | Identity confirmed Korea University PAM-3/memory-link transceiver author but no h-index value visible in results |
| Isabel Kraus | Identity confirmed D-band radar MMIC/VCO author (Nils Pohl group) but no h-index value visible in results |
| Yixin Zhou | Identity confirmed Tianjin University stimulator author; visible h values belong to CAS physics and CityU namesakes, no own value visible |
| Zhiwen Huang | Identity confirmed wireline XSR receiver co-author but no matching h-index profile visible among biomedical/civil namesakes |
| Jongchan An | Identity confirmed Incheon National University memory-interface transceiver author but no h-index value visible in results |
| Zhijun Zhou | Identity confirmed Tianjin University bio-signal amplifier/stimulator author (ex-Bristol neural front-end) but no h-index value visible in results |
| Yandong He | Identity plausible as wireline co-author in Weixin Gai group but no matching h-index profile visible among device/ergonomics namesakes |
| Zheng Ma | Highly ambiguous common name; no profile matching the 28-GHz beamformer/Doherty anchors with a visible h value found |
| Aobo Li | Identity confirmed HUST post-quantum crypto-processor author; the alphaXiv h=3 profile is a Queen's University Belfast metasurface namesake with unrelated papers, not used |
| Yanwen Su | Identity confirmed HUST event-based vision sensor ROIC author but no h-index value visible in results |
| Xianghui Chen | Identity confirmed Tianjin University LNA/amplifier author but no own h value visible; other records are cardiology/materials namesakes |
| Jialei Wu | Identity confirmed Tianjin University stimulator author but no own h value visible; visible h values belonged to co-authors/other namesakes |
| Rundi Wu | Identity confirmed Tianjin University blocker-tolerant receiver author; the alphaXiv profile shown is a Google DeepMind computer-vision namesake, no own h value visible |
| Seyed Mohammad Ali Zeinolabedin | Identity confirmed Utah/TU Dresden neural-recording SoC author but no own h value visible; the h=6 shown belonged to co-author Liyuan Guo |
| Congcong Chen | No profile matching the wireline/coherent-receiver anchors with a visible h value found; visible profiles are security/LLM namesakes |
| Yuwen Long | Identity confirmed SCUT D-band receiver co-author but no h-index value visible in results |
| Yongqiang Wang | TJU beamformer/radar co-author; visible h profiles are speech-recognition (h=41), Clemson optimization (h=31) and LANL materials (h=47) namesakes; exaly records (h=21, h=38) unanchored/merged, not used. |
| Dunshan Yu | Peking University microelectronics professor (wireline anchor); no public h-index value found for him. |
| Hai Ye | VGA/VCO author; no matching profile or h-index value found (results unrelated). |
| Hector A. Gonzalez | TU Dresden/SpiNNcloud radar MPSoC author; ORCID/profile pages show no h-index value. |
| Zhuang Miao | TJU SPDT-switch author; only visible exaly record (82 pubs, h=12) mixes economics/IR-image-fusion namesakes (merged), not used. |
| Hany Abolmagd | UBC full-duplex LPWAN author; no public h-index value found. |
| Seung-Myeong Yu | Incheon National University memory-interface PhD candidate; no public h-index value found. |
| Simeng Yin | Tianjin University stimulator/rectifier author; no public h-index value found. |
| Jiaming Zhang | HUST Kyber/RISC-V author; visible h profiles are NTU LLM-safety (h=12) and Zhejiang ML (h=3) namesakes. |
| Hang Zhou | Weixin Gai group coherent-receiver co-author; very common name, no anchor-matching h profile found. |
| Yibo Cui | TJU phase-shifter/PA author; no public h-index value found. |
| Zhenhua Xu | TJU radar/VGA author; visible h profiles are oceanography (h=53) and aero-engine (h=32) namesakes. |
| Yoonjae Choi | Korea University PAM-3/PAM-4 author; no public h-index value found. |
| Tianyuan Zhong | Peking University wireline author; no public h-index value found (visible namesakes in chemistry/CS). |
| Mai Luo | VGA/LNA author; no anchor-matching profile or h-index value found. |
| Zhifu Hu | TJU phase-shifter author; no public h-index value found. |
| Meilin He | TJU phase-shifter author; visible profiles are wireless-communications/soil/cochlear-implant namesakes, no matching h value. |
| Keyuan Chen | TJU phase-shifter author; only visible exaly record (h=5) is a materials/battery namesake, not used. |
| Yetong Wang | TJU receiver/FBAR-modulator author; no public h-index value found. |
| Shiyue Ma | TJU FBAR-oscillator author; no public h-index value found. |
| Zirui Jin | HUST VCO/PLL author; no public h-index value found. |
| Jianquan Hu | TJU distributed-amplifier author; no public h-index value found. |
| Junyan Zhang | EVS author; visible h profile (h=1) is an NLP namesake, no anchor-matching value. |
| Dong Liang | TJU FBAR-oscillator author; visible h profiles are medical-imaging/remote-sensing namesakes. |
| Lixiang Han | SWIR image-sensor author (Wuhan); visible h profile (h=3) is a Tencent TinyML namesake. |
| Pengfei Li | Wi-Fi 7 FEM author; very common name, no anchor-matching h profile found. |
| Julien Baumgartner | TU Braunschweig/Infineon D-band radar author; no public h-index value found. |
| Yun He | SISL-filter author; visible h profiles are chemistry/HPC namesakes. |
| Jingsong Cui | HUST optical-receiver/CDR author; no public h-index value found. |
| Fangzhu Li | Peking University wireline author; no public h-index value found. |
| Jincheol Sim | Korea University PAM author; no public h-index value found. |
| Jonghyuck Choi | Korea University PAM author; no public h-index value found. |
| Song Jia | wireline author; very common name, no anchor-matching h profile found. |
| Jiaqi Yu | wireline author; visible h profiles are pharmacology (h=11) and materials (h=6) namesakes. |
| Zongyang Zhang | frequency-multiplier author; visible h profile (h=19) is a Beihang cryptography namesake. |
| Kaiyue Li | HUST EVS ROIC author; no public h-index value found (visible namesake in computer vision). |
| Marco Stolba | TU Dresden/SpiNNcloud MPSoC author; alphaXiv profile shows no h-index value. |
| Gwangmyeong An | Korea University PAM author; no public h-index value found. |
| Xuguang Li | TJU radar/PA author; no anchor-matching h profile found. |
| Zeze Feng | Peking University PAM-4 transmitter author; no public h-index value found. |
| Zhipeng Wang | TJU frequency-quadrupler author; visible h profile (h=4) is a complex-systems namesake. |
| Longbin Zhu | Tianjin Univ / Southeast Univ neural-signal amplifier and SAR ADC author in the Zhijun Zhou group; no public h-index value found |
| Ju Gao | Peking Univ GaN Class-E converter author (Jinyan Wang group); visible profiles are same-name researchers in other fields, no h-index value for this author |
| Yuanliang Li | wireline channel-analyzer author; visible results are same-name researchers in oncology and power systems, no anchor-matching h-index record |
| Jiancheng Huang | Tianjin Univ radar transceiver co-author; visible profiles are same-name researchers in microbiology and computer vision, no anchor-matching h-index record |
| Raghav Subbaraman | UC San Diego full-duplex wireless researcher (PhD 2024, now Apple); no public h-index value found |
| Guiyue Mao | Tianjin Univ mmWave power-amplifier author; no public h-index value found |
| Wentao Zhong | Huazhong Univ optical-receiver co-author; visible results are same-name researchers in photonics materials and biomedical engineering, no anchor-matching h-index record |
| Jianbing Liu | Tianjin Univ ultra-wideband power-amplifier author; visible profiles are same-name researchers in graph theory and chemical biology, no h-index value for this author |
| Xin Hong | Huazhong Univ fractional-output-divider author; visible h-index records belong to same-name researchers in medicine (h=19/23) and chemistry (D-index 64), not used |
| Minseob Shim | Gyeongsang National Univ assistant professor, TCAM and comparator author; no public h-index value found |
| Shuo Yang | Huazhong Univ Kyber/PQC co-author; visible h-index records belong to same-name researchers in condensed-matter physics (h=19), Google ML (h=7) and AI (h=11), not used |
| Wenjie Wang | Southeast Univ / Tianjin Univ bio-signal amplifier and SAR ADC author; no public h-index value found, visible records mix same-name researchers |
| Jiayin He | Peking Univ GaN Class-E converter co-author; visible results are same-name people in biostatistics, astrophysics and music, no h-index value for this author |
| Ruixu Wang | wireline channel-analyzer / PAM-4 author; no anchor-matching public profile or h-index value found |
| Bernhard Vogginger | TU Dresden SpiNNaker2 / radar MPSoC researcher; institutional pages list publications but no h-index value |
| Tianze Huang | Huazhong Univ post-quantum crypto-processor author; no public h-index value found, visible ORCID belongs to a same-name Peking Univ computer-science researcher |
| Zhichen Yang | Huazhong Univ event-based vision sensor ROIC co-author; visible profiles are a same-name Fuzhou Univ computer-vision researcher, no h-index value for this author |
| Luxin Yan | event-based vision sensor ROIC co-author; the visible Huazhong Univ profile is an AI/automation professor in image processing, identity with the IC ROIC co-author unconfirmed and no h-index value visible, left blank |
| Wen-Yuan Li | Southeast Univ Institute of RF- & OE-ICs stimulator co-author; visible results are same-name researchers in physics and medicine, no h-index value for this author |
| Zhi-Gong Wang | senior Southeast Univ professor (500+ publications); targeted exaly/bohrium re-check found no personal h-index value (visible values belong to Zhigang Wang, a different researcher), left blank |
| Yu Luo | Tianjin Univ antenna professor; visible values conflict and come from unreliable or merged records (award-farm page claiming Google Scholar h=8 / Scopus h=7 amid mixed biographies; research.com D-index 51 over 314 publications spanning 1996-2025, a merged profile), left blank per conflict rule |
| Jinxin Li | Tianjin Univ distributed-attenuator author; visible h-index records belong to same-name researchers in environmental engineering (exaly h=13) and cardiology (h=12), not used |
| Florian Kelber | TU Dresden MPSoC / neural SoC co-author; no public h-index value found |
| Heiner Bauer | TU Dresden MPSoC / neural SoC researcher; institutional pages list publications but no h-index value |
| Stefan Scholze | TU Dresden MPSoC / neural SoC researcher since 2007; institutional pages list publications but no h-index value |
| Songi Cheon | Incheon National Univ PAM/CDR author; no public h-index value found (a same-name KAIST biomedical researcher exists) |
| Ming Yin | Tianjin Univ 28-GHz beamformer co-author; very common name, visible profiles belong to same-name researchers in HCI and other fields, no anchor-matching h-index record |
| Yifei Yan | Tianjin Univ 28-GHz beamformer co-author; visible results are same-name researchers in photonics, public administration and other fields, no h-index value for this author |
| Weihong Liu | Tianjin Univ 28-GHz beamformer co-author; visible h-index records belong to same-name researchers in astrophysics (exaly h=15) and federated learning (h=8), not used |
| Siyuan Xie | Tianjin Univ bio-signal amplifier co-author; no public h-index value found |
| Risheng Su | Southeast Univ / Tianjin Univ bio-signal amplifier author; no public h-index value found |
| Jianan Zheng | Southeast Univ instrumentation-amplifier author; visible h-index records belong to same-name researchers in neuroscience (h=8) and oncology (h=5), not used |
| Zhengtao Zhu | Tianjin Univ noise-shaping SAR ADC author; the visible research.com record (150 publications, 1997-2025) is a merged same-name profile, not used |
| Changzi Xie | Tianjin Univ distributed-amplifier co-author; no public h-index value found |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 110 人全部完成检索，未触发限流。
