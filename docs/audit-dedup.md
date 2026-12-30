# 芯谱数据质量审计 A：重复核实（dedup）

基线 `a71e13d`：8190 学者 / 2977 论文（graph）/ 2946 师承边。审计只产出本文件与 `data/person_aliases_audit.csv`，未改主表/graph/site/scripts，未 commit。方法：脚本候选生成（姓名归一/中间名/缩写/连字符拼写/中文名/昵称/编辑距离1/姓序互换）+ 证据打分（共同合著者含归一姓名合著者、机构、中文名、bio 证据页、共同导师/学生、师承上下文）+ 疑难组 web 核实（dblp/Crossref/KU Leuven 等公开页）。未用 模型辅助仅作线索。

## 结论速览

| 项 | 数 |
|---|---|
| 确证合并簇 | **474 簇**（涉及 1037 节点） |
| 确证别名行（alias→canonical） | **563** |
| 存疑对 | **20** |
| 合并后学者数估计 | 8190 − 563 = **7627** |
| 论文 DOI 重复（graph 内） | **12 组**（多余 12 条） |
| 同题异 DOI（会议/期刊版） | 13 组 + 近似同题 6 对，建议保留双条 |
| papers_extra 未入 graph | 6 条（均为会议版，graph 只收期刊版） |
| 师承边精确重复 | **0**；按别名合并后重复 **2 组**（多余 2 条） |

## 1. 同一人多节点

### 结构性来源

- 节点 id 三类：`name:` 5752、`stub-` 2326（师承边端点）、`orcid:` 112。**105 个 orcid 节点与同名 name 节点并存**（如 Pui-In Mak name 节点 218 篇 + orcid 节点 1 篇），是最大单一重复源；合并时须把 ORCID 迁到 canonical（CSV evidence 已标注）。
- 逗号倒序名 186 节点（`Lacaita, Andrea L.`、`MARZIN, GIOVANNI`，Crossref family,given 格式），95 个为确证别名，其余多为无全名对应节点的单例。
- `null ` 前缀名 80 节点（Crossref given=null，如 `null Lei Lu`），42 个确证别名，余 38 个为单例（建议直接去前缀改名）。
- 缩写式名 227 节点（`A. L. Lacaita`、`Samori C.`、`Kim, B`），114 个确证别名；常见姓缩写式（如 J. Lee 类）无证据者未列入存疑，见局限。
- 中间名全称/缩写/省略：Gabriel Rebeiz / Gabriel M. Rebeiz、Andrea L. Lacaita / Andrea Leonardo Lacaita（7 节点簇）、Howard C. Luong / Howard Cam Luong / H.C. Luong（4 节点簇）、Robert Bogdan Staszewski 7 节点簇。
- 连字符/拼写变体：Wei-Han Yu / Weihan Yu（澳门大学、Mak/Martins 学生）、Tae-Kwang Jang / Taekwang Jang、Po-Chiun Huang / Po-Chun Huang（同中文名黃柏鈞）、Sunghwan Park / Sungwan Park、Chanwoong Hwang / Hwanq（拼写错误）、Bert Boons / Bert Moons（TinyVers 元数据拼写，KU Leuven Verhelst 组，canonical 取 Moons）、Jinglin Zhang / Jingling Zhang（清华同组，dblp 作 Jingling）、Junhee Jung / Jun-Hee Jung（同 DOI 论文作者位互证）。
- 姓名被拆成两节点：`Jussi` + `Ryynänen` 同 5 篇论文（另有 Jussi Ryynänen、Ryynänen Jussi，共 4 节点）；`Renat` + `Yuldashev`（与 Marat Yuldashev 为不同人，同篇合著）。
- 中文名重复：同中文名 35 组，绝大多数为同人变体（麦沛然/王志华等 name+orcid、步枫 Feng Bu/Bu Feng、刘杰 Jie Liu/Liu Jie）；例外见「同名陷阱」。

确证别名构成：orcid 节点 105、缩写式 114、逗号倒序 95、stub 师承端点 88、null 前缀 42、其他姓名变体 119。canonical 选择：论文数优先，逗号/null/纯缩写式降权，全名优先（如 Kari Stadius 优先于 Stadius, Kari）；alias/canonical 均带 `[id]` 以区分同名节点（102 行 alias 与 canonical 显示名完全相同）。

判定门槛（防误合并）：中间名全称冲突、中文名不同、直接合著（同篇两作者位）一律判不同人；东亚名只同首音节（如 Wei-Zen/Wei-Ming Chen、Chun Wang/Chun-Cheng Wang）判不同人；常见姓+短名精确同名无证据判存疑；缩写式仅在同姓同首字母唯一候选（姓氏低频）或有合著/bio/机构证据时确证。

### 存疑 20 对（CSV confidence=uncertain）

| alias | canonical 候选 | 说明 |
|---|---|---|
| Wang, Bo [name:wang--bo] | Bo Wang [name:bo-wang] | TMTT 2020（Bermak 组）vs TCAS-I 2012（Ngoya 组），倾向不同人，未确证 |
| Wang Chen [stub-3269804a5c] | Chen Wang [name:chen-wang] | 常见名/姓序互换，无合著/机构证据 |
| Chen Dong [stub-d40dbe6ea1] | Dong Chen [name:dong-chen] | 常见名/姓序互换，无合著/机构证据 |
| Liu, Gang [name:liu--gang] | Gang Liu [name:gang-liu] | 2025 相控阵（UESTC 圈）vs 2012 SiGe PLL（Ulm），倾向不同人 |
| Ju, H [name:ju--h] | Haisu Ju [name:haisu-ju] | JSSC 2016 ADPLL 作者，web 核实为 Hyungsik Ju，与 Haisu/Haram Ju 均非同人，建议改名而非合并 |
| Li Hao [stub-55774fbeb4] | Hao Li [name:hao-li] | 常见名/姓序互换，无合著/机构证据 |
| Hao-Yen Tang [stub-ddbb9675bf] | Hao Tang [name:hao-tang] | 常见名/姓序互换，无合著/机构证据 |
| Ju, H [name:ju--h] | Haram Ju [name:haram-ju] | JSSC 2016 ADPLL 作者，web 核实为 Hyungsik Ju，与 Haisu/Haram Ju 均非同人，建议改名而非合并 |
| J. F. Liu [name:j--f--liu] | Jenlung Liu [name:jenlung-liu] | 常见名/姓序互换，无合著/机构证据 |
| Li Jing [stub-7b8fcc3122] | Jing Li [name:jing-li] | 常见名/姓序互换，无合著/机构证据 |
| Yang Li (HIT-Weihai) [stub-9a6037b3e2] | Li Yang [stub-774b0c12ab] | 常见名/姓序互换，无合著/机构证据 |
| Li Lin [name:li-lin] | Lin Li [name:lin-li] | 常见名/姓序互换，无合著/机构证据 |
| Yu Peng [name:yu-peng] | Peng Yu [name:peng-yu] | 常见名/姓序互换，无合著/机构证据 |
| Pin Su [stub-5a6ef108e6] | Pin-En Su [name:pin-en-su] | 常见名/姓序互换，无合著/机构证据 |
| Xu Rui [stub-2cfb133861] | Rui Xu [name:rui-xu] | 常见名/姓序互换，无合著/机构证据 |
| Xi Wang [orcid:0000-0002-0622-2451] | Xi Wang [name:xi-wang] | JSSC 2017 MEMS 加速度计 vs ISCAS 2022 W 波段 PA，方向迥异，倾向不同人 |
| Li Yang [stub-774b0c12ab] | Yang Li [name:yang-li] | 常见名/姓序互换，无合著/机构证据 |
| Yi Wu [stub-e6a3a4d37f] | Yi-Da Wu [name:yi-da-wu] | 常见名/姓序互换，无合著/机构证据 |
| Yiseng Zhang [name:yiseng-zhang] | Yisen Zhang [name:yisen-zhang] | 复旦 Xue/Ren 组，2023 作 Yiseng、2024 作 Yisen，倾向同人拼写漂移，未确证 |
| (Cody) Hao Yu [stub-33d6ba3a47] | Yu, Hao [name:yu--hao] | 常见名/姓序互换，无合著/机构证据 |

### 同名陷阱（已判不同人，勿合并）

- Qiang Li（酈强）≠ Qiang Li (Fudan)（李强）；Shuai Liu（复旦）≠ Shuai Liu (HIT-Weihai)（刘帅）；Yang Li（复旦）≠ Yang Li (HIT-Weihai)（李洋）；Yang Zhao（上交，赵阳）≠ Yang Zhao (HIT-Weihai)（赵扬）。括号消歧后缀节点与同名节点多为不同人，例外 Zheng Wang (UESTC)、Li Li (Michigan) 经机构吻合确证同人，Cheng Wang (UESTC) 经 Ruonan Han 师承+合著确证同人。
- Ming Yang 三人混杂：多伦多 wireline Ming Yang（name 节点）、清华杨明（师承边 Ming Yang→Wenjian Yu 挂在该 name 节点上、中文名杨明亦源于清华页）、哈工大杨明 Ming Yang (HIT)。name 节点论文与中文名/师承边疑属不同人，需拆分而非合并。
- Dan Zhang（Intel PLL）≠ Danny Zhang（多伦多 Carusone 组）；John Lee（Cornell，2008）≠ Jack C.-Y. Lee（Berkeley 1988）；Shin, J = Jaewook Shin ≠ Shin, JB = Jung-Bum Shin（web 核实）；Jie Fang（UCLA 2001）≠ Jie Wang（UCLA 2021，同导师 Jason Cong 不同届）；Hung-Yu Cheng（鄭閎彧）≠ Yu-Cheng Hung、Yuan Lu（Georgia Tech）≠ Lu Yuan（复旦）——姓序 token 集合相同但为不同人。
- Haihua Li ≠ Huihua Li、Jiyuan Liu ≠ Liyuan Liu（同组同事，编辑距离1）；WooSeob Kim（Sogang）≠ Wooseok Kim（SNU/Samsung）；Yen-Hsiang Tseng（曾彥翔）≠ Yen-Min Tseng（曾彥閔，同实验室同导师）；Zhao Zhang 与 Zhaoyu Zhang 直接合著 2 篇，为不同人。

### 无合并目标的不完整名（建议改名）

`Atharav`（UCLA Razavi 组）、`Aurangozeb` 只有名无姓；`Hong, S`=Seunghwan Hong、`Chang, K`=Kapseok Chang、`Ju, H`=Hyungsik Ju、`Shin, JB`=Jung-Bum Shin（JSSC 2016 ADPLL 全名表 web 核实）为图内唯一节点，建议补全名而非合并。

## 2. 同一论文多条

graph 2977 篇中 102 篇无 DOI；papers_extra 1708 条 DOI 内部重复 0。

### DOI 重复 12 组（建议各保留 1 条）

| DOI | 条目（venue 年） | 标题 | 建议 |
|---|---|---|---|
| 10.1109/isscc49661.2025.10904662 | ISSCC 2025; ISSCC 2025 | 19.11 A 13GHz Charge-Pump PLL Achieving $\mathbf{15.8}\mathbf{fs}_{\mathbf{rms}}$ Integrat | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/a-sscc60305.2024.10848887 | A-SSCC 2024; A-SSCC 2024 | A 13.75-14.75-GHz 32.1-fsRMS Jitter -100.6-dBc Reference Spur -261.4-dB FoM Sub-Sampling P | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/esscirc59616.2023.10268691 | ESSCIRC 2023; ESSCIRC 2023 | A 4-12.1-GHz Fractional-N Ring Sampling PLL Based on Adaptively-Biased PD-Merged DTC Achie | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.23919/vlsic.2019.8778061 | JSSC 2019; VLSI 2019 | A 0.25-0.4V, Sub-0.11mW/GHz, 0.15-1.6GHz PLL Using an Offset Dual-Path Loop Architecture w | 保留 VLSI 条（DOI 为 VLSI，JSSC 标注错误） |
| 10.23919/vlsicircuits52068.2021.9492419 | VLSI 2021; VLSI 2021 | A 19-GHz PLL with 20.3-fs Jitter | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/jssc.2020.2993717 | JSSC 2020; JSSC 2020 | Analysis of a 28-nm CMOS Fast-Lock Bang-Bang Digital PLL With 220-fs RMS Jitter for Millim | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/vlsicircuits18222.2020.9162861 | VLSI 2020; VLSI 2020 | A 4GHz 0.73psrms-Integrated-Jitter PVT-Insensitive Fractional-N Sub-Sampling Ring PLL with | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.23919/vlsic.2017.8008458 | VLSI 2017; VLSI 2017 | A 5.12-GHz fractional-N frequency synthesizer with an LC-VCO-based MDLL | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/esscirc.2016.7598278 | ESSCIRC 2016; ESSCIRC 2016 | A 2 GHz 3.1 mW type-I digital ring-based PLL | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/tcsi.2012.2189042 | TCAS-I 2012; TCAS-I 2012 | Quantization Noise Suppression in Fractional-$N$ PLLs Utilizing Glitch-Free Phase Switchin | 保留标题无 HTML 标签/作者名规范的一条 |
| 10.1109/jssc.2011.2162917 | ISSCC 2011; JSSC 2011 | A 2.9–4.0-GHz Fractional-N Digital PLL With Bang-Bang Phase Detector and 560-${\rm fs}_{\r | 保留 JSSC 条（DOI 为 JSSC，ISSCC 标注错误） |
| 10.1109/tcsi.2009.2016180 | TCAS-I 2009; TCAS-I 2009 | Dynamic Current-Matching Charge Pump and Gated-Offset Linearization Technique for Delta-Si | 保留标题无 HTML 标签/作者名规范的一条 |

注：重复条会双计 venue_tier/weighted 与合著权重（如 ISSCC 2025 13GHz CP-PLL 10 位作者各多计 1 篇）。

### 同题异 DOI 13 组 + 近似同题 6 对（会议→期刊版，建议保留双条）

标题归一（去会话号/标点/大小写）相同但 DOI 不同 13 组，均为 ISSCC/VLSI/CICC/ESSCIRC 会议版与 JSSC/TCAS 期刊版：

- JSSC 2026 (10.1109/jssc.2026.3657367) ↔ VLSI 2025 (10.23919/vlsitechnologyandcir65189.2025.11074869)：A 52 Gb/s 8.9-dBm EIRP 300-GHz-Band Amplifier-Last Outphasing Transmitter With Path Mismat
- JSSC 2026 (10.1109/jssc.2025.3607917) ↔ ISSCC 2023 (10.1109/isscc42615.2023.10067602)：A Carrier Phase Recovery Loop for a 3.2-pJ/b, 24-Gb/s QPSK Coherent Optical Receiver
- ISSCC 2024 (10.1109/isscc49657.2024.10454307) ↔ JSSC 2024 (10.1109/jssc.2024.3462093)：23.4 A 167 μW 71.7dB-SFDR 2.4GHz BLE Receiver Using a Passive Quadrature-Front-End, a Doub
- JSSC 2024 (10.1109/jssc.2023.3300589) ↔ ISSCC 2023 (10.1109/isscc42615.2023.10067401)：A 12-/13.56-MHz Crystal Oscillator With Binary-Search-Assisted Two-Step Injection Achievin
- JSSC 2023 (10.1109/jssc.2022.3232137) ↔ VLSI 2022 (10.1109/vlsitechnologyandcir46769.2022.9830274)：A 39-GHz CMOS Bidirectional Doherty Phased- Array Beamformer Using Shared-LUT DPD With Int
- ISSCC 2022 (10.1109/isscc42614.2022.9731610) ↔ JSSC 2022 (10.1109/jssc.2022.3200932)：A 266µW Bluetooth Low-Energy (BLE) Receiver Featuring an N-Path Passive Balun-LNA and a Pi
- JSSC 2026 (10.1109/jssc.2025.3616265) ↔ VLSI 2025 (10.23919/vlsitechnologyandcir65189.2025.11075144)：A 0.0035-mm 2 86-dB-SNR 1.25-MHz-BW Noise-Shaping SAR ADC Enabling kT/C Noise Shaping
- JSSC 2024 (10.1109/jssc.2023.3344461) ↔ ISSCC 2022 (10.1109/isscc42614.2022.9731599)：A 0.004-mm 2 200-MS/s Pipelined SAR ADC With kT/C Noise Cancellation and Robust Ring-Amp
- ISSCC 2023 (10.1109/isscc42615.2023.10067475) ↔ JSSC 2023 (10.1109/jssc.2023.3307435)：17.5 A 10mW 10-ENOB 1GS/s Ring-Amp-Based Pipelined TI-SAR ADC with Split MDAC and Switched
- JSSC 2023 (10.1109/jssc.2023.3257820) ↔ ISSCC 2022 (10.1109/isscc42614.2022.9731745)：A 300-GHz 52-mW CMOS Receiver With On-Chip LO Generation
- JSSC 2022 (10.1109/jssc.2021.3109032) ↔ ISSCC 2021 (10.1109/isscc42613.2021.9365997)：A 56-Gb/s 50-mW NRZ Receiver in 28-nm CMOS
- JSSC 2022 (10.1109/jssc.2021.3128394) ↔ CICC 2021 (10.1109/cicc51472.2021.9431477)：Envelope Tracking Supply Modulator with Trellis-Search-Based Switching and 160-MHz Capabil
- ESSCIRC 2026 (10.1109/esserc71398.2026.11781945) ↔ JSSC 2026 (10.1109/jssc.2026.3739314)：HEMAIA: A 16nm Heterogeneous Multi-Accelerator SoC with Accelerator-Centric Execution

标题 token Jaccard ≥0.85 的近似同题 6 对（同为会议/期刊版）：

- (1.0) ISSCC 2022 ↔ JSSC 2022：A -91 dB THD+N Resistor-Less Class-D Piezoelectric Speaker Driver Using a Dual Voltage/ Cu
- (0.89) JSSC 2011 ↔ ESSCIRC 2010：A Low Phase Noise, Wideband and Compact CMOS PLL for Use in a Heterodyne 802.15.3c Transce
- (0.88) JSSC 2025 ↔ ESSCIRC 2023：Compute SNDR-Boosted 22-nm MRAM-Based In-Memory Computing Macro Using Statistical Error Co
- (0.87) ISSCC 2024 ↔ JSSC 2024：3.7 A β-Compensated NPN-Based Temperature Sensor with ±0.1°C (3σ) Inaccuracy from -55°C to
- (0.86) TCAD 2023 ↔ DATE 2022：Gibbon: An Efficient Co-Exploration Framework of NN Model and Processing-In-Memory Archite
- (0.86) ISSCC 2022 ↔ JSSC 2022：A 68.6fsrms-total-integrated-jitter and 1.56μs-locking-time fractional-N bang-bang PLL bas

这类双条使同一成果在 venue 计数中计 2 次（会议+期刊），属口径选择而非数据错误；如需去重口径，建议只在计数层标注版本关系，不删条目。papers_extra 内部同题 19 组 = 上述 13 组 + 下节 6 条。

### papers_extra 未入 graph 6 条

以下会议版在 papers_extra 中但 graph 只收同题期刊版，与上节 13 组双收口径不一致，建议协调者确认是构建期标题去重还是漏入：

- VLSI 2023 (10.23919/vlsitechnologyandcir57934.2023.10185423)：A Sub-THz Full-Duplex Phased-Array Transceiver with Self-Interference Cancellation and LO Feedthroug
- ESSCIRC 2025 (10.1109/esserc66193.2025.11214134)：A 16 MHz RC Frequency Reference with ± 450 ppm Inaccuracy from −45°C to 85° C After Accelerated Agin
- CICC 2021 (10.1109/cicc51472.2021.9431398)：An In-Memory-Computing Charge-Domain Ternary CNN Classifier
- TCAS-I 2025 (10.1109/tcsi.2025.3591557)：Efficient Circuit Performance Prediction Using Machine Learning: From Schematic to Layout and Silico
- DATE 2023 (10.23919/date56975.2023.10137055)：ISOP: Machine Learning-Assisted Inverse Stack-Up Optimization for Advanced Package Design
- VLSI 2023 (10.23919/vlsitechnologyandcir57934.2023.10185279)：A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC with Time-Interleaved Sub-ADC-DAC Achieving 61.7-d

## 3. 师承边重复

advisor_edges.csv 2946 条：(student, advisor) 精确重复 **0 组**，自环 0。按本审计别名映射归一学生/导师名后，重复 **2 组**（graph 边同）：

| 归一后边 | 原始条目 | 建议 |
|---|---|---|
| Romesh Kumar Nandwana → Pavan Kumar Hanumolu (phd, UIUC 2017) | Romesh Nandwana→Hanumolu 与 Romesh Kumar Nandwana→Hanumolu 各 1 条 | 删 1 条 |
| Feng Bu → Ruixue Ding (phd, Xidian) | Feng Bu→Ding（年份空）与 Bu Feng→Ding（2025）各 1 条 | 保留带年份条，删空年份条 |

另：218 名学生有多位导师（co-advised/ms+phd 等），经核为多导师而非重复。别名合并后无自环边。

## 局限

- 本审计只查「同人多节点」；反向问题「同名多人被并入一节点」（消歧 v1 局限）未系统查，已发现 Cheng Wang 节点混 NTU 与 MIT 两人论文、Ming Yang 节点混多伦多论文与清华中文名/师承边，建议另开审计。
- 常见姓缩写式节点（J. Lee 类）与常见名精确同名节点在无证据时未列存疑，实际重复数可能高于 563；563 为确证下限。
- 缩写式唯一候选确证（131 对）依赖「同姓同首字母图内唯一」假设，个别可能是同姓亲属/同组同首字母者，合并前可抽查。

