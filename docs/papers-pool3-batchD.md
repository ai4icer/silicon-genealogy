# 芯谱论文覆盖第三圈批次 D（Heydari / Krishnaswamy / Ruonan Han / 闫娜 / 何卫锋 / 董元旦）

日期：2026-12-30。基线 commit fe12fd2（7,653 学者 / 2,946 边 / 2,600 论文）。本批只写 `data/papers_extra_pool3D.csv` 与本文件，未改主表/graph/site，未 commit/push。

> **复核状态警告（合并前必读）**：逐 DOI 复核被 Crossref 429 多次限流阻断（见「限流与复核」）。CSV 共 153 篇，其中 31 篇已逐 DOI 复核且与候选一致；其余 122 篇元数据来自 Crossref 检索 API（同一注册库），尚未完成逐 DOI 复核，入选清单中标「待补」。合并入主表前应先补完待补篇的逐 DOI 复核，不一致者剔除。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 ≥3 秒（复核轮降速至 5 秒），未批量抓 Google Scholar。每位 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
- 召回补充：主查询精确匹配散布至第 768–999 位（董元旦止于 325 位），六人均加 `query.container-title` 定向（Heydari/Krishnaswamy/Han 各 6 组 ISSCC/JSSC/RFIC/TMTT/VLSI/CICC；闫娜 9 组 + Fudan University 机构定向；何卫锋 10 组 + Shanghai Jiao Tong University 机构定向；董元旦 7 组 + University of Electronic Science and Technology of China 机构定向），container 组 rows=300、机构组 rows=1000。共 53 查（6 主 + 47 补充）。补充净增顶会顶刊候选：Han 26→34、闫娜 6→49、何卫锋 36→47，Heydari/Krishnaswamy/董元旦补充后候选数不变（21/23/15，交叉验证召回已饱和）。
- venue 口径：container-title 归一至 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；A-SSCC/ESSCIRC/ASP-DAC/TVLSI 长名优先判，TCAS-II 先于 TCAS-I，VLSI 认 VLSI Technology and Circuits / VLSI Circuits，ESSERC 计 ESSCIRC。
- 目标作者精确匹配（given 去连字符/空格 + family；中国组另容姓名序互换，入 CSV 用 canonical 名 Na Yan / Weifeng He / Yuandan Dong）。排除 editorial/tutorial/erratum/(Invited) 等非研究及单作者邀请综述。
- 中国组消歧（机构 + 合著圈，存疑剔除）：入选须满足其一——(1) 目标作者本人机构署名命中（闫娜=Fudan University、何卫锋=Shanghai Jiao Tong University、董元旦=University of Electronic/Electrical/Electric Science and Technology of China 含拼写变体）；(2) 无机构字段时合著者含已知组内成员（强证据 ≥1 或弱证据 ≥2；合著圈由图内既有论文 + 机构确认种子论文的合著者构成，闫娜种子 82 篇、何卫锋 45 篇、董元旦 237 篇）。异机构署名且无已知合著者判同名剔除（1 篇，见下）。何卫锋 1 篇 LDPC 论文无机构字段、仅二阶合著圈证据（Zihan Lian 与何卫锋在 ISCAS 2021 另一篇与 Jieyu Li/Yanan Sun/Mingoo Seok 同组同现），按二阶证据收录并在此明示。Heydari/Krishnaswamy/Han 为唯一名且机构署名（UC Irvine / Columbia / MIT）与合著圈全程连续，无同名剔除。
- 查重对照：`data/graph.json` papers 2,600 篇 + `data/papers_extra*.csv`（含并行批次 pool3B/pool3C）+ `data/cache/metadata.jsonl`（seed_title/work.title/work.doi），既有 DOI 2623 个、归一标题 2864 条（去 ISSCC session 编号前缀与 HTML 标签）；模糊查重 token 预筛 + difflib ≥0.90，入选最高相似度 0.615，模糊剔除 0。
- topic 按标题关键词：wireline/optical → PLL → sensor/reference → ADC/DAC → power → transceiver/RF → digital/EDA → device → VCO/oscillator → analog/mixed-signal。CSV 按年份降序、venue、标题排序。

## 限流与复核

- Crossref 429 多次硬停：首查即 429，冷却约 4.5 分钟、9 分钟后仍 429，冷却约 12 分钟后恢复；补充查询阶段 2 次 429（冷却约 8 分钟后续跑）；逐 DOI 复核阶段多次 429，均硬停、冷却 8–12 分钟并降速至 5 秒间隔续跑（checkpoint 断点续跑），未绕限流、未轰炸。期间服务重启 1 次，checkpoint 保留已复核部分。
- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核标题/container/年份：**31/153 已复核全部 200 且与候选一致，0 不一致，待补 122**（429 持续限流，合并前须补完）。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**189 篇**；入选 CSV：**153 篇**。批次内 DOI 无重复，与对照集 DOI/归一标题无重叠。
- Payam Heydari：候选 21，入选 20（venue JSSC 5、ISCAS 4、TCAS-II 2、CICC 2、TCAS-I 2、VLSI 1、RFIC 1、ESSCIRC 1、TVLSI 1、TMTT 1；年份 2026 1、2025 4、2024 2、2023 5、2022 2、2021 6），剔除 1。
  - 剔除[邀请/综述性（单作者 CICC）] Transceivers for 6G Wireless Communications: Challenges and Design Solutions（10.1109/cicc51472.2021.9431450）
- Harish Krishnaswamy：候选 23，入选 22（venue JSSC 8、ISSCC 5、RFIC 5、TMTT 2、TCAS-I 2；年份 2026 2、2025 1、2024 3、2023 3、2022 3、2021 10），剔除 1。
  - 剔除[邀请/综述性（CICC 泛题）] Millimeter-wave Full-Duplex Wireless: Circuits and Systems（10.1201/9781003338499-3）
- Ruonan Han 韩若楠：候选 34，入选 13（venue ISSCC 6、JSSC 5、CICC 1、RFIC 1；年份 2026 2、2025 1、2024 2、2023 1、2022 2、2021 5），剔除 21。
  - 剔除[DOI已有] A 1.54mm<sup>2</sup> Wake-Up Receiver Based on THz Carrier Wave and Integrated Cryptographic Authentication（10.1109/cicc57935.2023.10121285）
  - 剔除[非研究（invited）] The Pursuit of Practical Applications of THz CMOS Chips (Invited)（10.1109/cicc60959.2024.10529072）
  - 剔除[DOI已有] A 110-to-130GHz SiGe BiCMOS Doherty Power Amplifier With Slotline-Based Power-Combining Technique Achieving &g（10.1109/isscc42614.2022.9731552）
  - 剔除[DOI已有] A 140GHz Transceiver with Integrated Antenna, Inherent-Low-Loss Duplexing and Adaptive Self-Interference Cance（10.1109/isscc42614.2022.9731637）
  - 剔除[DOI已有] 12.5 A Packageless Anti-Tampering Tag Utilizing Unclonable Sub-THz Wave Scattering at the Chip-Item Interface（10.1109/isscc49657.2024.10454498）
  - 剔除[DOI已有] Self-Programmable Twin PUFs via Photovoltaic Energy Harvesting During the Pre-Wafer-Dicing Stage（10.1109/isscc49663.2026.11409258）
  - 剔除[DOI已有] CMOS THz-ID: A 1.6-mm² Package-Less Identification Tag Using Asymmetric Cryptography and 260-GHz Far-Field Bac（10.1109/jssc.2020.3015717）
  - 剔除[非研究（erratum）] Erratum to “High-Power Radiation at 1 THz in Silicon: A Fully Scalable Array Using a Multi-Functional Radiatin（10.1109/jssc.2021.3080556）
  - 剔除[DOI已有] A High-Efficiency 142–182-GHz SiGe BiCMOS Power Amplifier With Broadband Slotline-Based Power Combining Techni（10.1109/jssc.2021.3107428）
  - 剔除[DOI已有] A 0.31-THz Orbital-Angular-Momentum (OAM) Wave Transceiver in CMOS With Bits-to-OAM Mode Mapping（10.1109/jssc.2022.3141366）
  - 剔除[DOI已有] A 140-GHz FMCW TX/RX-Antenna-Sharing Transceiver With Low-Inherent-Loss Duplexing and Adaptive Self-Interferen（10.1109/jssc.2022.3202814）
  - 剔除[DOI已有] A 110-to-130 GHz SiGe BiCMOS Doherty Power Amplifier With a Slotline-Based Power Combiner（10.1109/jssc.2022.3211828）
  - 剔除[DOI已有] A 1.54-mm<sup>2</sup>, 264-GHz Wake-Up Receiver With Integrated Cryptographic Authentication for Ultra-Miniatu（10.1109/jssc.2023.3332504）
  - 剔除[DOI已有] A 60-GHz Low-Noise mmWave Divider-Less Fractional- <i>N</i> Cascaded PLL Achieving −250.2-dB FoM <sub>J</sub> （10.1109/jssc.2026.3652928）
  - 剔除[DOI已有] A 0.31THz CMOS Uniform Circular Antenna Array Enabling Generation/Detection of Waves with Orbital-Angular Mome（10.1109/rfic51843.2021.9490402）
  - 剔除[DOI已有] A Dual-Antenna, 263-GHz Energy Harvester in CMOS for Ultra-Miniaturized Platforms with 13.6% RF-to-DC Conversi（10.1109/rfic54546.2022.9863171）
  - 剔除[DOI已有] A Fully Integrated 263-GHz Retro-Backscatter Circuit with 105°/82° Reading Angle and 12-dB Conversion Loss（10.1109/rfic61188.2025.11082847）
  - 剔除[DOI已有] 3D-Millimeter Wave Integrated Circuit (3D-mmWIC): A Gold-Free 3D-Integration Platform for Scaled RF GaN-on-Si （10.1109/rfic61188.2025.11082852）
  - 剔除[DOI已有] A 4 W Heterogeneous Power Amplifier With Gan-On-Si Dielets in Single-Crystal Diamond Interposer for 6G Fr3 App（10.1109/rfic70222.2026.11602311）
  - 剔除[DOI已有] 3-D-Millimeter Wave Integrated Circuits (3D-mmWIC) Using GaN-on-Si Dielets With Si CMOS for 5G FR2 Power Ampli（10.1109/tmtt.2026.3653256）
  - 剔除[DOI已有] A 55.8-to-64.2GHz, $58.3\text{fs}_{\text{rms}}$ -Jitter, $-250.2\text{dB-FoM}_{\mathrm{J}}$ Fractional-N Casca（10.23919/vlsitechnologyandcir65189.2025.11075118）
- Na Yan 闫娜（复旦）：候选 49，入选 36（venue JSSC 7、RFIC 6、TCAS-II 5、TCAS-I 4、ISSCC 3、CICC 2、ESSCIRC 2、ISCAS 2、TMTT 2、TVLSI 1、VLSI 1、A-SSCC 1；年份 2026 14、2025 11、2024 6、2023 3、2022 2），剔除 13。
  - 剔除[DOI已有] A 7.9-14.3GHz -243.3dB FoM<sub>T</sub> Sub-Sampling PLL with Transformer-Based Dual-Mode VCO in 40nm CMOS（10.1109/a-sscc53895.2021.9634839）
  - 剔除[DOI已有] A Fractional-N Cascaded PLL Employing the Calibration-Free Noise-and-Spur Cancellation Technique（10.1109/cicc63670.2025.10983717）
  - 剔除[DOI已有] A 0.65V 10-to-21.5GHz Time-amplifying-based Sampling PLL Achieving 41.3-67.3fs jitter and -255dB Peak FoM <sub（10.1109/cicc65509.2026.11509466）
  - 剔除[DOI已有] A 6.8GHz -269.9 FOM<sub>Jitter-N-Area</sub> Fractional-N Pulse Shaper Based PLL with Range Extension DTC（10.1109/esserc62670.2024.10719470）
  - 剔除[DOI已有] A Two-Way Power-Combining 60GHz CMOS Power Amplifier with 22.0% PAE and 19.4dBm Psat in 65nm Bulk CMOS（10.1109/iscas51556.2021.9401191）
  - 剔除[DOI已有] A Self-Bias Rectifier with 27.6% PCE at -30dBm for RF Energy Harvesting（10.1109/iscas51556.2021.9401611）
  - 剔除[DOI已有] 19.11 A 13GHz Charge-Pump PLL Achieving $\mathbf{15.8}\mathbf{fs}_{\mathbf{rms}}$ Integrated Jitter and -98.5d（10.1109/isscc49661.2025.10904662）
  - 剔除[DOI已有] A 0.4μW/MHz Reference-Replication-Based RC Oscillator with Path-Delay and Comparator-Offset Cancellation Achie（10.1109/isscc49661.2025.10904801）
  - 剔除[DOI已有] Analysis and Design of a Dual-Mode VCO With Inherent Mode Compensation Enabling a 7.9–14.3-GHz 85-fs-rms Jitte（10.1109/jssc.2023.3242617）
  - 剔除[DOI已有] A 23.4--42.1-GHz Fractional-N Synthesizer With ADC-Based Direct Phase Digitization（10.1109/jssc.2026.3671094）
  - 剔除[DOI已有] A −251.4-dB FoM Calibration-Free Fractional-N Cascaded PLL With Wideband Oversampling Noise-and-Spur Cancellat（10.1109/jssc.2026.3725003）
  - 剔除[DOI已有] Analysis and Design of a Sub-Sampling PLL of Low Phase Noise and Low Reference Spur（10.1109/tcsi.2024.3380600）
  - 剔除[同名存疑（异机构署名且无已知合著者）] Design of Wideband 16 × 16 3-D Butler Matrix for Multimode OAM Generation（10.1109/tmtt.2025.3564525）
- Weifeng He 何卫锋（上海交大）：候选 47，入选 47（venue TCAD 10、ISCAS 7、JSSC 6、DAC 5、TCAS-I 5、CICC 4、TVLSI 4、TCAS-II 2、ICCAD 2、ESSCIRC 1、ISSCC 1；年份 2026 13、2025 9、2024 4、2023 9、2022 3、2021 9），剔除 0。
- Yuandan Dong 董元旦（电子科大）：候选 15，入选 15（venue TCAS-II 10、TMTT 4、ISCAS 1；年份 2026 1、2025 2、2024 2、2023 4、2022 6），剔除 0。

- venue 分布：JSSC 31、TCAS-II 19、ISSCC 15、ISCAS 14、RFIC 13、TCAS-I 13、TCAD 10、CICC 9、TMTT 9、TVLSI 6、DAC 5、ESSCIRC 4、VLSI 2、ICCAD 2、A-SSCC 1。
- 年份分布：2026 33、2025 28、2024 19、2023 25、2022 18、2021 30。
- topic 分布：transceiver/RF 57、digital/EDA 36、analog/mixed-signal 35、PLL 8、ADC/DAC 7、power 5、VCO/oscillator 4、device 1。
- 注：董元旦主力 venue 含 IEEE TAP 等口径外期刊，顶会顶刊口径内以 TCAS-II/TMTT 滤波器与功放为主，仅 15 篇；Han/闫娜既有图内论文多（19/13 篇），本批以增量为主。

## 作者名归一

共 7 处（与图内/批内写法对齐，均有同组合著证据）：
- Md. Hedayatullah Maktoomi → Md Hedayatullah Maktoomi（1 处）
- Alfred Festus Davidson → Alfred Davidson（1 处）
- Robert Stingel → Robert A. Stingel（1 处）
- Yannan Sun → Yanan Sun（1 处）
- Member Mingoo Seok → Mingoo Seok（1 处）
- Dongxu Lv → Dongxu Lyu（1 处）
- Gu Lin → Lin Gu（1 处）

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过，待补 = 429 限流未及复核）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | CICC | 闫娜 | A 10GHz Double-Edge Sampling PLL with 12.8fs <sub>rms</sub> Jitter and -257.8dB FoM <sub>J</sub> in 65nm CMOS Process | [10.1109/cicc65509.2026.11509574](https://doi.org/10.1109/cicc65509.2026.11509574) | ✓ |
| 2026 | CICC | 何卫锋 | A 51.19 mm <sup>2</sup> , 4 TB/s bandwidth 3D Logic-on-SRAM Stacking CGRA Chip | [10.1109/cicc65509.2026.11509617](https://doi.org/10.1109/cicc65509.2026.11509617) | ✓ |
| 2026 | DAC | 何卫锋 | DRCA: Reliable Bitwise Logic in DRAM via Dual-Rail Compute and Access | [10.1145/3770743.3803990](https://doi.org/10.1145/3770743.3803990) | ✓ |
| 2026 | ESSCIRC | 闫娜 | Design of Wideband Doherty Power Amplifier with 35% Fractional Bandwidth, 22dBm Psat and 25% 6dB-PBO PAE in 40nm Bulk CMOS | [10.1109/esserc71398.2026.11781951](https://doi.org/10.1109/esserc71398.2026.11781951) | ✓ |
| 2026 | ESSCIRC | 何卫锋 | MCFF: A 0.22fJ/Cycle 23-Transistor D Flip-Flop Featuring the Minimum Clock-load and Complete Redundant Transition Elimination in 28nm CMOS | [10.1109/esserc71398.2026.11782032](https://doi.org/10.1109/esserc71398.2026.11782032) | ✓ |
| 2026 | ISCAS | 闫娜 | A 17-39GHz Transformer-Based Noise-Cancelling LNA with 2.7-4.3dB Noise Figure in 28nm CMOS | [10.1109/iscas66217.2026.11563023](https://doi.org/10.1109/iscas66217.2026.11563023) | ✓ |
| 2026 | ISCAS | 闫娜 | A Compact 0.2-19GHz Zero-IF Reconfigurable Quadrature Transmitter with Dual-Band Selection in 28nm CMOS Process | [10.1109/iscas66217.2026.11563058](https://doi.org/10.1109/iscas66217.2026.11563058) | ✓ |
| 2026 | ISSCC | 韩若楠 | 22.1 A Cryo-CMOS Color-Center Quantum Controller with Diamond Waveguide Micro-Chiplet Integration | [10.1109/isscc49663.2026.11409159](https://doi.org/10.1109/isscc49663.2026.11409159) | ✓ |
| 2026 | ISSCC | 韩若楠 | A 234-to-252GHz Dual-Polarized Transceiver Using Antenna-in-Package Technologies for Cross-Polarimetric Sensing | [10.1109/isscc49663.2026.11408966](https://doi.org/10.1109/isscc49663.2026.11408966) | ✓ |
| 2026 | ISSCC | Krishnaswamy | Full-Duplex RF Canceler Achieving Wideband High-SI-Power Low-Noise Cancellation Through a Novel N-Path-Filter-Based Architecture and ML-Based Canceler Configuration | [10.1109/isscc49663.2026.11409260](https://doi.org/10.1109/isscc49663.2026.11409260) | ✓ |
| 2026 | JSSC | 闫娜 | A 28-nm 8–28-GHz Eight-Phase Clock Generator Using an Injection-Locked Dual-Feedback Ring Oscillator | [10.1109/jssc.2025.3613940](https://doi.org/10.1109/jssc.2025.3613940) | ✓ |
| 2026 | JSSC | 闫娜 | A <i>K</i> / <i>Ka</i> -Band Transmit/Receive Front-End With Triple-Coupled Transformer Technique in 65-nm Bulk CMOS | [10.1109/jssc.2026.3667736](https://doi.org/10.1109/jssc.2026.3667736) | ✓ |
| 2026 | JSSC | Heydari | An Antenna-to-Bits F-Band 120-Gbps CMOS RF-64QAM Receiver | [10.1109/jssc.2025.3648748](https://doi.org/10.1109/jssc.2025.3648748) | ✓ |
| 2026 | JSSC | 闫娜 | An Ultra-Low-Jitter Sampling-Filter-Based Charge-Pump PLL With Resistive-Discharge Time-Amplifying Phase-Frequency Detector and Series-Resonance VCO | [10.1109/jssc.2026.3690771](https://doi.org/10.1109/jssc.2026.3690771) | ✓ |
| 2026 | JSSC | 闫娜 | High-Frequency Multi-Phase Clock Generation Using Nested Feedback—Demonstrated by 8–28-GHz 16-Phase Delay-Locked Loop and Ring Oscillator | [10.1109/jssc.2026.3762060](https://doi.org/10.1109/jssc.2026.3762060) | ✓ |
| 2026 | RFIC | 闫娜 | An 8–28-GHz 16-Phase Delay Locked Loop Employing Nested Feedback Loops in 28-nm CMOS | [10.1109/rfic70222.2026.11602194](https://doi.org/10.1109/rfic70222.2026.11602194) | ✓ |
| 2026 | TCAD | 何卫锋 | AURORA: Unlocking the Potential of 3D-stacked PIM for Fully Homomorphic Encryption | [10.1109/tcad.2026.3715071](https://doi.org/10.1109/tcad.2026.3715071) | ✓ |
| 2026 | TCAD | 何卫锋 | DELTA: Deferred-Layout Timing-Aware Standard Cell Library Extension Framework for Area and Delay Co-Optimization | [10.1109/tcad.2026.3747808](https://doi.org/10.1109/tcad.2026.3747808) | ✓ |
| 2026 | TCAD | 何卫锋 | Harmonia: Algorithm-Hardware Co-Design for Memory- and Compute-Efficient BFP-Based LLM Inference | [10.1109/tcad.2026.3731383](https://doi.org/10.1109/tcad.2026.3731383) | ✓ |
| 2026 | TCAD | 何卫锋 | HEIRS-PS: Hybrid 3-D RRAM- and SRAM-CIM for Pipelined Sparse Multitask Transformer Acceleration | [10.1109/tcad.2026.3687152](https://doi.org/10.1109/tcad.2026.3687152) | ✓ |
| 2026 | TCAD | 何卫锋 | LGLP: A Timing Constraint-Aware Logic-Guided Library Pruning Framework for Efficient Exploration of the Synthesis Pareto Frontier | [10.1109/tcad.2026.3717177](https://doi.org/10.1109/tcad.2026.3717177) | ✓ |
| 2026 | TCAD | 何卫锋 | MPDAP : MILP-based Power Density-Aware Chiplet and EMIB Co-Placement Optimization Framework | [10.1109/tcad.2026.3759141](https://doi.org/10.1109/tcad.2026.3759141) | ✓ |
| 2026 | TCAS-I | 闫娜 | A 6.8-GHz Fractional-N Pulse-Shaper-Based PLL Achieving −269.9-dB FoM <sub>Jitter-N-Area</sub> | [10.1109/tcsi.2025.3628957](https://doi.org/10.1109/tcsi.2025.3628957) | ✓ |
| 2026 | TCAS-I | 何卫锋 | A Full-Digital Heterogeneous Computing-in-Memory With Dual-Bit Serialized Weight Stream and Ping-Pong Computing for Efficient Transformer Acceleration | [10.1109/tcsi.2026.3695668](https://doi.org/10.1109/tcsi.2026.3695668) | ✓ |
| 2026 | TCAS-II | 闫娜 | A 4-GHz Ring-VCO-Based Wideband Double-Sampling PLL With −88.2-dBc Reference Spur, 119-fs <sub>RMS</sub> Jitter and −244.1-dB FOM | [10.1109/tcsii.2026.3680570](https://doi.org/10.1109/tcsii.2026.3680570) | ✓ |
| 2026 | TCAS-II | 闫娜 | Design of a Dual-Path noise-canceling CMOS LNA at Millimeter-Wave Frequencies | [10.1109/tcsii.2026.3749455](https://doi.org/10.1109/tcsii.2026.3749455) | ✓ |
| 2026 | TCAS-II | 闫娜 | Efficient Time-Skew Calibration for Time-Interleaved ADC via Matrix Binary Decomposition and Increment-Based Adaption | [10.1109/tcsii.2025.3641796](https://doi.org/10.1109/tcsii.2025.3641796) | ✓ |
| 2026 | TCAS-II | 何卫锋 | TDComp: Energy Efficient Time Domain Bitmap Compression | [10.1109/tcsii.2026.3705196](https://doi.org/10.1109/tcsii.2026.3705196) | ✓ |
| 2026 | TMTT | 闫娜 | A 17–32-GHz Bidirectional Front-End With Coupling Polarity Switching and Low-Noise Interstage Matching | [10.1109/tmtt.2026.3759676](https://doi.org/10.1109/tmtt.2026.3759676) | ✓ |
| 2026 | TMTT | 董元旦 | Design and Analysis of Three-Way Doherty Power Amplifier With Self-Adaptive Bias Network | [10.1109/tmtt.2025.3650121](https://doi.org/10.1109/tmtt.2025.3650121) | ✓ |
| 2026 | TMTT | Krishnaswamy | Performance-Optimized Heterogeneously Integrated 0.15 <i>μ</i> m GaN Circulator and 45 nm RF SOI Voltage-Boosted Clock Generation IC | [10.1109/tmtt.2026.3655337](https://doi.org/10.1109/tmtt.2026.3655337) | ✓ |
| 2026 | TVLSI | 何卫锋 | A Heterogeneous CIM Architecture With Splittable Nonvolatile Computing-in-SRAM Cell Pairs Enabling Efficient On-Chip Neural Network Inference | [10.1109/tvlsi.2025.3628329](https://doi.org/10.1109/tvlsi.2025.3628329) | 待补 |
| 2026 | TVLSI | 何卫锋 | DBP-CIM: Energy-Efficient 8T SRAM-Based Diagonal-Block Parallel Computing-in-Memory With Compact Data Layout for Arithmetic Operations | [10.1109/tvlsi.2025.3615793](https://doi.org/10.1109/tvlsi.2025.3615793) | 待补 |
| 2025 | CICC | 何卫锋 | SparseTrim: A Neural Network Accelerator Featuring On-Chip Decompression of Fine-Grained Sparse Model with 10.1TOPS/W System Energy Efficiency | [10.1109/cicc63670.2025.10982861](https://doi.org/10.1109/cicc63670.2025.10982861) | 待补 |
| 2025 | DAC | 何卫锋 | EPIC: Error PredIction and Correction for Power-Efficient Voltage Underscaling Multiply-Accumulate Unit | [10.1109/dac63849.2025.11132540](https://doi.org/10.1109/dac63849.2025.11132540) | 待补 |
| 2025 | ISCAS | Heydari | Minimizing Bit-Error-Rate by Optimizing Power Amplifier’s Output Power in Wireless Links | [10.1109/iscas56072.2025.11043581](https://doi.org/10.1109/iscas56072.2025.11043581) | 待补 |
| 2025 | ISCAS | 董元旦 | Topology-Guided Optimization Methodology for High-Efficiency Power Amplifier Design | [10.1109/iscas56072.2025.11043436](https://doi.org/10.1109/iscas56072.2025.11043436) | 待补 |
| 2025 | ISSCC | 闫娜 | 7.10 An 8-to-28GHz 8-Phase Clock Generator Using Dual-Feedback Ring Oscillator in 28nm CMOS | [10.1109/isscc49661.2025.10904739](https://doi.org/10.1109/isscc49661.2025.10904739) | 待补 |
| 2025 | ISSCC | 闫娜 | A 17.7-to-29.5GHz Transceiver Front-End with 3.3dB NF and 20.2dBm OP1dB in 65nm CMOS | [10.1109/isscc49661.2025.10904500](https://doi.org/10.1109/isscc49661.2025.10904500) | 待补 |
| 2025 | ISSCC | 韩若楠 | A 232-to-260GHz CMOS Amplifier-Multiplier Chain With a Low-Cost, Matching-Sheet-Assisted Radiation Package and 11.1dBm Total Radiated Power | [10.1109/isscc49661.2025.10904783](https://doi.org/10.1109/isscc49661.2025.10904783) | 待补 |
| 2025 | JSSC | 何卫锋 | A 12-nm High-Density Energy-Efficient 1-Mb 2R2W Scratchpad With Local Blocks for Neural Network Applications | [10.1109/jssc.2024.3434649](https://doi.org/10.1109/jssc.2024.3434649) | 待补 |
| 2025 | JSSC | 闫娜 | A 25–31-GHz Compact True Power Detector With &gt;33-dB Dynamic Range and Intrinsic Phase Offset Compensation in 40-nm Bulk CMOS | [10.1109/jssc.2025.3531911](https://doi.org/10.1109/jssc.2025.3531911) | 待补 |
| 2025 | JSSC | 何卫锋 | A 394-TOPS/W Matched Filter With Charge-Domain Computing for GPS Signal Acquisition | [10.1109/jssc.2024.3463691](https://doi.org/10.1109/jssc.2024.3463691) | 待补 |
| 2025 | JSSC | 闫娜 | A 5–18-GHz Reconfigurable Quadrature Receiver With Enhanced I–Q Isolation and 100–500-MHz Baseband Bandwidth | [10.1109/jssc.2024.3515198](https://doi.org/10.1109/jssc.2024.3515198) | 待补 |
| 2025 | JSSC | Heydari | A Bits-to-Antenna <i>F</i>-Band 120-Gb/s CMOS RF-64QAM Transmitter for FutureG Wireless Links | [10.1109/jssc.2024.3523842](https://doi.org/10.1109/jssc.2024.3523842) | 待补 |
| 2025 | JSSC | Heydari | A CMOS 49–63-GHz Phase-Locked Stepped-Chirp FMCW Radar Transceiver | [10.1109/jssc.2025.3556649](https://doi.org/10.1109/jssc.2025.3556649) | 待补 |
| 2025 | JSSC | 何卫锋 | CRFF: A Static Contention-Free 23T Flip-Flop With Three Clock Load Transistors for Ultra-Low-Power Applications | [10.1109/jssc.2024.3510098](https://doi.org/10.1109/jssc.2024.3510098) | 待补 |
| 2025 | RFIC | 闫娜 | An 18–32-GHz Reconfigurable Multi-Beam Phased-Array Transceiver in 65-nm CMOS for Wideband Wireless Communications | [10.1109/rfic61188.2025.11082850](https://doi.org/10.1109/rfic61188.2025.11082850) | 待补 |
| 2025 | RFIC | Krishnaswamy | Heterogeneous Integration of a 0.15μm GaN Circulator and a 45nm RF SOI Voltage-Boosted Clock Generation IC | [10.1109/rfic61188.2025.11082955](https://doi.org/10.1109/rfic61188.2025.11082955) | 待补 |
| 2025 | TCAD | 何卫锋 | An Ultraspeed Middle Voltage and Timing Analyzer With Near-SPICE Accuracy for Charge-Recycling Buses | [10.1109/tcad.2025.3568777](https://doi.org/10.1109/tcad.2025.3568777) | 待补 |
| 2025 | TCAD | 何卫锋 | HyCTor: A Hybrid CNN-Transformer Network Accelerator With Flexible Weight/Output Stationary Dataflow and Multicore Extension | [10.1109/tcad.2024.3490173](https://doi.org/10.1109/tcad.2024.3490173) | 待补 |
| 2025 | TCAS-I | 何卫锋 | An Efficient Multi-View Cross-Attention Accelerator for Vision-Centric 3D Perception in Autonomous Driving | [10.1109/tcsi.2025.3555837](https://doi.org/10.1109/tcsi.2025.3555837) | 待补 |
| 2025 | TCAS-I | 何卫锋 | Robust Monolithic 3D Carbon-Based Computing-in-SRAM With Variation-Aware Bit-Wise Data-Mapping for High-Performance and Integration Density | [10.1109/tcsi.2024.3506775](https://doi.org/10.1109/tcsi.2024.3506775) | 待补 |
| 2025 | TCAS-I | 闫娜 | Systematic Design of a 3.5 GS/s 11-bit Time-Interleaved SAR ADC in 28 nm CMOS Achieving 54 dB SNDR at Nyquist Frequency | [10.1109/tcsi.2025.3559354](https://doi.org/10.1109/tcsi.2025.3559354) | 待补 |
| 2025 | TCAS-II | 闫娜 | A 0.2-19GHz Zero-IF Reconfigurable Quadrature Transmitter With T-Coil Matching Network | [10.1109/tcsii.2025.3577994](https://doi.org/10.1109/tcsii.2025.3577994) | 待补 |
| 2025 | TCAS-II | 闫娜 | An All-Digital Spread-Spectrum Clock Generator With Feedforward Gain Calibration for LPWAN Chirp Transmission System | [10.1109/tcsii.2025.3539721](https://doi.org/10.1109/tcsii.2025.3539721) | 待补 |
| 2025 | TMTT | 闫娜 | A 26–32-GHz CMOS Attenuator With Optimized Capacitive Compensation and High Linearity Enhancement | [10.1109/tmtt.2024.3515134](https://doi.org/10.1109/tmtt.2024.3515134) | 待补 |
| 2025 | TMTT | 董元旦 | A Unified Synthesis Method for Acoustic Wave Filters With Pseudo Resonators and Out-of-Band Poles | [10.1109/tmtt.2025.3613594](https://doi.org/10.1109/tmtt.2025.3613594) | 待补 |
| 2025 | TVLSI | 闫娜 | Design and Analysis of a 26–32-GHz 6-bit Passive Vector Modulation Phase Shifter for CMOS Bidirectional Transceiver | [10.1109/tvlsi.2024.3490618](https://doi.org/10.1109/tvlsi.2024.3490618) | 待补 |
| 2025 | VLSI | 闫娜 | A 0.06mm<sup>2</sup> 14.7-to-20.2GHz Quad-Core VCO Enabled by the Folded Circular Transformer Achieving 201.1dBc/Hz FoM<sub>T</sub> and 203.4dBc/Hz FoM<sub>A</sub> | [10.23919/vlsitechnologyandcir65189.2025.11074803](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074803) | 待补 |
| 2025 | VLSI | Heydari | A CMOS Antenna-to-Bits 230-mW 120-Gbps F-band Receiver with Analog-Domain 64QAM Detection and Extraction | [10.23919/vlsitechnologyandcir65189.2025.11075138](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075138) | 待补 |
| 2024 | CICC | 韩若楠 | A CMOS-Integrated Color Center Pulse-Sequence Control and Detection System | [10.1109/cicc60959.2024.10529078](https://doi.org/10.1109/cicc60959.2024.10529078) | 待补 |
| 2024 | CICC | 闫娜 | An 8-14GHz 180fs-rms DTC-Less Fractional ADPLL with ADC-Based Direct Phase Digitization in 40nm CMOS | [10.1109/cicc60959.2024.10529006](https://doi.org/10.1109/cicc60959.2024.10529006) | 待补 |
| 2024 | DAC | 何卫锋 | Reducing DRAM Latency via In-situ Temperature- and Process-Variation-Aware Timing Detection and Adaption | [10.1145/3649329.3656228](https://doi.org/10.1145/3649329.3656228) | 待补 |
| 2024 | ESSCIRC | 闫娜 | A Compact 0.1-19.7GHz Ultra-Wideband Power Amplifier with ±0.5dB Gain Ripple in 28 nm CMOS Process | [10.1109/esserc62670.2024.10719480](https://doi.org/10.1109/esserc62670.2024.10719480) | 待补 |
| 2024 | ISSCC | 闫娜 | 5.1 A 5-to-16GHz Reconfigurable Quadrature Receiver with 50% Duty-Cycle LO and IQ-Leakage Suppression | [10.1109/isscc49657.2024.10454493](https://doi.org/10.1109/isscc49657.2024.10454493) | 待补 |
| 2024 | JSSC | 韩若楠 | A 265-GHz CMOS Reflectarray With 98×98 Elements for 1°-Wide Beam Forming and High-Angular-Resolution Radar Imaging | [10.1109/jssc.2024.3393021](https://doi.org/10.1109/jssc.2024.3393021) | 待补 |
| 2024 | JSSC | 何卫锋 | A Metastability Risk Prediction and Mitigation Technique for Clock-Domain Crossing With Single-Stage Synchronizer in Near-Threshold-Voltage Multivoltage/ Frequency-Domain Network-on-Chip | [10.1109/jssc.2023.3283961](https://doi.org/10.1109/jssc.2023.3283961) | 待补 |
| 2024 | JSSC | Krishnaswamy | Full-Duplex Receiver With Wideband, High-Power RF Self-Interference Cancellation Based on Capacitor Stacking in Switched-Capacitor Delay Lines | [10.1109/jssc.2024.3351615](https://doi.org/10.1109/jssc.2024.3351615) | 待补 |
| 2024 | JSSC | 何卫锋 | TICA: Timing Slack Inference and Clock Frequency Adaption Technique for a Deeply Pipelined Near-Threshold-Voltage Bitcoin Mining Core | [10.1109/jssc.2023.3303424](https://doi.org/10.1109/jssc.2023.3303424) | 待补 |
| 2024 | RFIC | 闫娜 | A 25-31GHz Compact True Power Detector with &gt;33dB Dynamic Range in 40nm Bulk CMOS | [10.1109/rfic61187.2024.10599995](https://doi.org/10.1109/rfic61187.2024.10599995) | 待补 |
| 2024 | RFIC | 闫娜 | A 56 – 65 GHz Highly-Integrated FMCW Radar Transceiver with 7.8 dB NF and 8 GHz Chirp-Bandwidth in 65-nm CMOS | [10.1109/rfic61187.2024.10600016](https://doi.org/10.1109/rfic61187.2024.10600016) | 待补 |
| 2024 | RFIC | Heydari | A CMOS Fully Integrated 120-Gbps RF-64QAM F-band Transmitter with an On-Chip Antenna for 6G Wireless Communication | [10.1109/rfic61187.2024.10600049](https://doi.org/10.1109/rfic61187.2024.10600049) | 待补 |
| 2024 | RFIC | Krishnaswamy | Phased-Array-Compatible Area-Efficient D-Band Power Amplifiers in 45 RF SOI based on Cascade Stacking | [10.1109/rfic61187.2024.10599988](https://doi.org/10.1109/rfic61187.2024.10599988) | 待补 |
| 2024 | TCAS-I | 闫娜 | A 10-bit 563-fs Step Constant-Slope Digital-to-Time Converter in 40-nm CMOS With Nonlinearity Cancellation and Range Extension Techniques | [10.1109/tcsi.2023.3323429](https://doi.org/10.1109/tcsi.2023.3323429) | 待补 |
| 2024 | TCAS-I | Krishnaswamy | Passive Frequency Shifting of <i>N</i>-Path Filters Through Rotary Clocking: Analysis and Design | [10.1109/tcsi.2023.3332466](https://doi.org/10.1109/tcsi.2023.3332466) | 待补 |
| 2024 | TCAS-II | Heydari | An Isolated Frequency Compensation Technique for Ultra-Low-Power Low-Noise Two-Stage OTAs | [10.1109/tcsii.2023.3298890](https://doi.org/10.1109/tcsii.2023.3298890) | 待补 |
| 2024 | TCAS-II | 董元旦 | Design of Miniaturized Narrow-Band POI-SAW Filter Using Mixed Ladder-DMS Topology | [10.1109/tcsii.2024.3382501](https://doi.org/10.1109/tcsii.2024.3382501) | 待补 |
| 2024 | TMTT | 董元旦 | Synthesis of Ladder- and DMS-Type Acoustic Wave Filters and Duplexers in Bandpass Domain | [10.1109/tmtt.2024.3354937](https://doi.org/10.1109/tmtt.2024.3354937) | 待补 |
| 2024 | TVLSI | 何卫锋 | FLNA: Flexibly Accelerating Feature Learning Networks for Large-Scale Point Clouds With Efficient Dataflow Decoupling | [10.1109/tvlsi.2024.3355126](https://doi.org/10.1109/tvlsi.2024.3355126) | 待补 |
| 2023 | A-SSCC | 闫娜 | A 26-30GHz Digitally-Controlled Variable Gain Power Amplifier with Phase Compensation and Third Order Nonlinearity Cancellation Technique | [10.1109/a-sscc58667.2023.10347966](https://doi.org/10.1109/a-sscc58667.2023.10347966) | 待补 |
| 2023 | CICC | Heydari | A CMOS BD-BCI Incorporating Stimulation with Dual-Mode Charge Balancing and Time-Domain Pipelined Recording | [10.1109/cicc57935.2023.10121211](https://doi.org/10.1109/cicc57935.2023.10121211) | 待补 |
| 2023 | ESSCIRC | Heydari | A 49-63 GHz Phase-locked FMCW Radar Transceiver for High Resolution Applications | [10.1109/esscirc59616.2023.10268798](https://doi.org/10.1109/esscirc59616.2023.10268798) | 待补 |
| 2023 | ICCAD | 何卫锋 | TL-nvSRAM-CIM: Ultra-High-Density Three-Level ReRAM-Assisted Computing-in-nvSRAM with DC-Power Free Restore and Ternary MAC Operations | [10.1109/iccad57390.2023.10323889](https://doi.org/10.1109/iccad57390.2023.10323889) | 待补 |
| 2023 | ISCAS | Heydari | A Comparative Study of RF-QAM and Conventional Transmitter Architectures | [10.1109/iscas46773.2023.10182203](https://doi.org/10.1109/iscas46773.2023.10182203) | 待补 |
| 2023 | ISCAS | 何卫锋 | A Metastability Inference and Avoidance Technique for Near-Threshold-Voltage Network-on-Chip | [10.1109/iscas46773.2023.10181952](https://doi.org/10.1109/iscas46773.2023.10181952) | 待补 |
| 2023 | ISCAS | 何卫锋 | An Area-Efficient Single-Phase-Clocked and Contention-Free Flip-Flop for Ultra-Low-Voltage Operations | [10.1109/iscas46773.2023.10181517](https://doi.org/10.1109/iscas46773.2023.10181517) | 待补 |
| 2023 | ISSCC | 何卫锋 | 29.7 CCSA: A 394TOPS/W Mixed-Signal GPS Accelerator with Charge-Based Correlation Computing for Signal Acquisition | [10.1109/isscc42615.2023.10067275](https://doi.org/10.1109/isscc42615.2023.10067275) | 待补 |
| 2023 | ISSCC | 韩若楠 | 34.1 THz Cryo-CMOS Backscatter Transceiver: A Contactless 4 Kelvin-300 Kelvin Data Interface | [10.1109/isscc42615.2023.10067445](https://doi.org/10.1109/isscc42615.2023.10067445) | 待补 |
| 2023 | ISSCC | Krishnaswamy | A 1-to-5GHz All-Passive Frequency-Translational 4<sup>th</sup>-Order N-path Filter with Low-Power Clock Boosting for High Linearity and Relaxed $\mathrm{P}_{\text{dc}}$-Frequency Trade-Off | [10.1109/isscc42615.2023.10067862](https://doi.org/10.1109/isscc42615.2023.10067862) | 待补 |
| 2023 | JSSC | Krishnaswamy | A Third-Order Quasi-Elliptic N-Path Filter With Enhanced Linearity Through Clock Boosting | [10.1109/jssc.2023.3318357](https://doi.org/10.1109/jssc.2023.3318357) | 待补 |
| 2023 | RFIC | 闫娜 | A 23-30 GHz 4-Path Series-Parallel-Combined Class-AB Power Amplifier with 23 dBm P<sub>sat</sub>, 38.5% Peak PAE and 1.3° AM-PM Distortion in 40nm Bulk CMOS | [10.1109/rfic54547.2023.10186197](https://doi.org/10.1109/rfic54547.2023.10186197) | 待补 |
| 2023 | RFIC | Krishnaswamy | Frequency-Domain-Equalization-based Full-Duplex Receiver with Passive-Frequency-Shifting N-Path Filters Achieving &gt;53 dB SI Suppression Across 160 MHz BW | [10.1109/rfic54547.2023.10186132](https://doi.org/10.1109/rfic54547.2023.10186132) | 待补 |
| 2023 | TCAD | 何卫锋 | A DFT-Compatible <i>In-Situ</i> Timing Error Detection and Correction Structure Featuring Low Area and Test Overhead | [10.1109/tcad.2022.3187311](https://doi.org/10.1109/tcad.2022.3187311) | 待补 |
| 2023 | TCAD | 何卫锋 | CDAR-DRAM: Enabling Runtime DRAM Performance and Energy Optimization via In-Situ Charge Detection and Adaptive Data Restoration | [10.1109/tcad.2023.3238292](https://doi.org/10.1109/tcad.2023.3238292) | 待补 |
| 2023 | TCAS-I | 闫娜 | A 6–12 GHz Wideband Low-Noise Amplifier With 0.8–1.5 dB NF and ±0.75 dB Ripple Enabled by the Capacitor Assisting Triple-Winding Transformer | [10.1109/tcsi.2023.3267791](https://doi.org/10.1109/tcsi.2023.3267791) | 待补 |
| 2023 | TCAS-I | Heydari | A Study of a Millimeter-Wave Transmitter Architecture Realizing QAM Directly in RF Domain | [10.1109/tcsi.2023.3255109](https://doi.org/10.1109/tcsi.2023.3255109) | 待补 |
| 2023 | TCAS-I | 何卫锋 | BC-MVLiM: A Binary-Compatible Multi-Valued Logic-in-Memory Based on Memristive Crossbars | [10.1109/tcsi.2023.3241441](https://doi.org/10.1109/tcsi.2023.3241441) | 待补 |
| 2023 | TCAS-I | 何卫锋 | CREAM: Computing in ReRAM-Assisted Energy- and Area-Efficient SRAM for Reliable Neural Network Acceleration | [10.1109/tcsi.2023.3272874](https://doi.org/10.1109/tcsi.2023.3272874) | 待补 |
| 2023 | TCAS-II | 何卫锋 | A Unified Clock-Gated Error Correction Scheme With Three-Phase Latch-Based Pipeline for Energy-Efficient Wide Supply Voltage Range Router | [10.1109/tcsii.2023.3288894](https://doi.org/10.1109/tcsii.2023.3288894) | 待补 |
| 2023 | TCAS-II | 董元旦 | An Inline Compact SIW Bandpass Filter With Quasi-Elliptic Response Using Microstrip Extracted-Pole Resonators | [10.1109/tcsii.2022.3231577](https://doi.org/10.1109/tcsii.2022.3231577) | 待补 |
| 2023 | TCAS-II | 董元旦 | Miniaturized Reciprocal DMS-DGS Unit and Its Application to Single-/Dual-Band Bandstop Filters | [10.1109/tcsii.2023.3292136](https://doi.org/10.1109/tcsii.2023.3292136) | 待补 |
| 2023 | TCAS-II | 董元旦 | Packaged Filtering Power Divider With High Selectivity, Extended Stopband and Wideband Isolation | [10.1109/tcsii.2022.3227169](https://doi.org/10.1109/tcsii.2022.3227169) | 待补 |
| 2023 | TMTT | 董元旦 | SIW Triplets Including Meander-Line and CRLH Resonators and Their Applications to Quasi-Elliptic Filters | [10.1109/tmtt.2022.3225447](https://doi.org/10.1109/tmtt.2022.3225447) | 待补 |
| 2023 | TVLSI | Heydari | A Current-Adjusting Auto-Zeroing Technique for DC-Offset and Flicker-Noise Cancellation | [10.1109/tvlsi.2023.3311794](https://doi.org/10.1109/tvlsi.2023.3311794) | 待补 |
| 2022 | CICC | 何卫锋 | MPAM: Reliable, Low-Latency, Near-Threshold-Voltage Multi-Voltage/Frequency-Domain Network-on-Chip with Metastability Risk Prediction and Mitigation | [10.1109/cicc53496.2022.9772849](https://doi.org/10.1109/cicc53496.2022.9772849) | 待补 |
| 2022 | CICC | 何卫锋 | TICA: A 0.3V, Variation-Resilient 64-Stage Deeply-Pipelined Bitcoin Mining Core with Timing Slack Inference and Clock Frequency Adaption | [10.1109/cicc53496.2022.9772803](https://doi.org/10.1109/cicc53496.2022.9772803) | 待补 |
| 2022 | DAC | 何卫锋 | CREAM | [10.1145/3489517.3530399](https://doi.org/10.1145/3489517.3530399) | 待补 |
| 2022 | ISSCC | 韩若楠 | Electronic THz Pencil Beam Forming and 2D Steering for High Angular-Resolution Operation: A 98 $\times$ 98-Unit 265GHz CMOS Reflectarray with In-Unit Digital Beam Shaping and Squint Correction | [10.1109/isscc42614.2022.9731671](https://doi.org/10.1109/isscc42614.2022.9731671) | 待补 |
| 2022 | JSSC | 闫娜 | A 15-Bit Quadrature Digital Power Amplifier With Transformer-Based Complex-Domain Efficiency Enhancement | [10.1109/jssc.2021.3128363](https://doi.org/10.1109/jssc.2021.3128363) | 待补 |
| 2022 | JSSC | Heydari | A CMOS Dual-Mode Brain-Computer Interface Chipset With 2-mV Precision Time-Based Charge Balancing and Stimulation-Side Artifact Suppression | [10.1109/jssc.2021.3108578](https://doi.org/10.1109/jssc.2021.3108578) | 待补 |
| 2022 | JSSC | Krishnaswamy | A Passive Wideband Noise-Canceling Mixer-First Architecture With Shared Antenna Interface for Interferer-Tolerant Wake-Up Receivers and Low-Noise Primary Receivers | [10.1109/jssc.2022.3148088](https://doi.org/10.1109/jssc.2022.3148088) | 待补 |
| 2022 | RFIC | Krishnaswamy | A 28 GHz/39 GHz Dual-Band Four-Element MIMO RX with Beamspace Multiplexing at IF in 65-nm CMOS | [10.1109/rfic54546.2022.9863191](https://doi.org/10.1109/rfic54546.2022.9863191) | 待补 |
| 2022 | RFIC | Krishnaswamy | A 60GHz Phased Array Transceiver Chipset in 45nm RF SOI Featuring Channel Aggregation Using HRM-Based Frequency Interleaving | [10.1109/rfic54546.2022.9863112](https://doi.org/10.1109/rfic54546.2022.9863112) | 待补 |
| 2022 | RFIC | 闫娜 | A Capacitor Assisting Triple-Winding Transformer Low-Noise Amplifier with 0.8-1.5dB NF $6-12\text{GHz BW} \pm 0.75\text{dB}$ Ripple in 130nm SOI CMOS | [10.1109/rfic54546.2022.9862955](https://doi.org/10.1109/rfic54546.2022.9862955) | 待补 |
| 2022 | RFIC | 韩若楠 | A Sub- THz CMOS Molecular Clock with 20 ppt Stability at 10,000 s Based on Dual-Loop Spectroscopic Detection and Digital Frequency Error Integration | [10.1109/rfic54546.2022.9863147](https://doi.org/10.1109/rfic54546.2022.9863147) | 待补 |
| 2022 | TCAS-I | Heydari | A Study of BER and EVM Degradation in Digital Modulation Schemes Due to PLL Jitter and Communication-Link Noise | [10.1109/tcsi.2022.3172707](https://doi.org/10.1109/tcsi.2022.3172707) | 待补 |
| 2022 | TCAS-II | 董元旦 | A Compact Dual-Band Quasi-Elliptic Filter Based on Hybrid SIW and Microstrip Technologies | [10.1109/tcsii.2021.3111860](https://doi.org/10.1109/tcsii.2021.3111860) | 待补 |
| 2022 | TCAS-II | 董元旦 | A Compact, Hybrid SIW Filter With Controllable Transmission Zeros and High Selectivity | [10.1109/tcsii.2022.3144268](https://doi.org/10.1109/tcsii.2022.3144268) | 待补 |
| 2022 | TCAS-II | 董元旦 | Compact 1.75–2.7 GHz Tunable BPF With Wide Stopband Up to 9.5 GHz Using Harmonic-Controlled SIDGS Resonators | [10.1109/tcsii.2022.3185805](https://doi.org/10.1109/tcsii.2022.3185805) | 待补 |
| 2022 | TCAS-II | 董元旦 | Compact Low-Loss Half-Mode Substrate Integrated Waveguide Filter With Controllable Transmission Zeros | [10.1109/tcsii.2022.3188528](https://doi.org/10.1109/tcsii.2022.3188528) | 待补 |
| 2022 | TCAS-II | 董元旦 | Miniaturized Hybrid Filter Using Stripline and LC-Loaded SIW Resonators | [10.1109/tcsii.2022.3179393](https://doi.org/10.1109/tcsii.2022.3179393) | 待补 |
| 2022 | TCAS-II | 董元旦 | Miniaturized Multilayer Surface-Mountable 5G Filter Based on Shielded Spiral Resonator | [10.1109/tcsii.2022.3168613](https://doi.org/10.1109/tcsii.2022.3168613) | 待补 |
| 2021 | CICC | Heydari | A 40V Voltage-Compliance 12.75mA Maximum-Current Multipolar Neural Stimulator Using Time-Based Charge Balancing Technique Achieving 2mV Precision | [10.1109/cicc51472.2021.9431428](https://doi.org/10.1109/cicc51472.2021.9431428) | 待补 |
| 2021 | DAC | 何卫锋 | CDAR-DRAM: An In-situ Charge Detection and Adaptive Data Restoration DRAM Architecture for Performance and Energy Efficiency Improvement | [10.1109/dac18074.2021.9586146](https://doi.org/10.1109/dac18074.2021.9586146) | 待补 |
| 2021 | ICCAD | 何卫锋 | An Area-Efficient Scannable In Situ Timing Error Detection Technique Featuring Low Test Overhead for Resilient Circuits | [10.1109/iccad51958.2021.9643525](https://doi.org/10.1109/iccad51958.2021.9643525) | 待补 |
| 2021 | ISCAS | Heydari | A Comprehensive Analysis of Charge-Pump-Based Multi-Stage Multi-Output DC-DC Converters | [10.1109/iscas51556.2021.9401129](https://doi.org/10.1109/iscas51556.2021.9401129) | 待补 |
| 2021 | ISCAS | 何卫锋 | An Energy-Efficient Logic Cell Library Design Methodology with Fine Granularity of Driving Strength for Near- and Sub-Threshold Digital Circuits | [10.1109/iscas51556.2021.9401508](https://doi.org/10.1109/iscas51556.2021.9401508) | 待补 |
| 2021 | ISCAS | 何卫锋 | An Ultra-Low Leakage Bitcell Structure with the Feedforward Self-Suppression Scheme for Near-Threshold SRAM | [10.1109/iscas51556.2021.9401717](https://doi.org/10.1109/iscas51556.2021.9401717) | 待补 |
| 2021 | ISCAS | 何卫锋 | Design of Ternary Logic-in-Memory Based on Memristive Dual-Crossbars | [10.1109/iscas51556.2021.9401308](https://doi.org/10.1109/iscas51556.2021.9401308) | 待补 |
| 2021 | ISCAS | 何卫锋 | High Energy-Efficient LDPC Decoder with AVFS System for NAND Flash Memory | [10.1109/iscas51556.2021.9401163](https://doi.org/10.1109/iscas51556.2021.9401163) | 待补 |
| 2021 | ISCAS | 何卫锋 | Investigation of Dynamic Leakage-Suppression Logic Techniques Crossing Different Technology Nodes from 180 nm Bulk CMOS to 7 nm FinFET Plus Process | [10.1109/iscas51556.2021.9401171](https://doi.org/10.1109/iscas51556.2021.9401171) | 待补 |
| 2021 | ISCAS | Heydari | Noise Analysis of Passive Sampling Mixers Using Auto- and Cross-Correlation Functions | [10.1109/iscas51556.2021.9401595](https://doi.org/10.1109/iscas51556.2021.9401595) | 待补 |
| 2021 | ISSCC | 韩若楠 | 11.9 A 105Gb/s Dielectric-Waveguide Link in 130nm BiCMOS Using Channelized 220-to-335GHz Signal and Integrated Waveguide Coupler | [10.1109/isscc42613.2021.9365857](https://doi.org/10.1109/isscc42613.2021.9365857) | 待补 |
| 2021 | ISSCC | Krishnaswamy | 21.4 A 0.75-to-1GHz Passive Wideband Noise-Cancelling 171µW Wake-Up RX and 440µW Primary RX FE with -86dBm/10kb/s Sensitivity, 35dB SIR and 3.8dB RX NF | [10.1109/isscc42613.2021.9365817](https://doi.org/10.1109/isscc42613.2021.9365817) | 待补 |
| 2021 | ISSCC | Krishnaswamy | 26.7 An Impedance-Transforming N-Path Filter Offering Passive Voltage Gain | [10.1109/isscc42613.2021.9365778](https://doi.org/10.1109/isscc42613.2021.9365778) | 待补 |
| 2021 | ISSCC | Krishnaswamy | 6.6 Full-Duplex Receiver with Wideband Multi-Domain FIR Cancellation Based on Stacked-Capacitor, N-Path Switched-Capacitor Delay Lines Achieving &gt;54dB SIC Across 80MHz BW and &gt;15dBm TX Power-Handling | [10.1109/isscc42613.2021.9365947](https://doi.org/10.1109/isscc42613.2021.9365947) | 待补 |
| 2021 | JSSC | 韩若楠 | A 220-to-320-GHz FMCW Radar in 65-nm CMOS Using a Frequency-Comb Architecture | [10.1109/jssc.2020.3020291](https://doi.org/10.1109/jssc.2020.3020291) | 待补 |
| 2021 | JSSC | Krishnaswamy | A 28-GHz Beam-Space MIMO RX With Spatial Filtering and Frequency-Division Multiplexing-Based Single-Wire IF Interface | [10.1109/jssc.2020.3044089](https://doi.org/10.1109/jssc.2020.3044089) | 待补 |
| 2021 | JSSC | Krishnaswamy | A Full-Duplex Receiver With True-Time-Delay Cancelers Based on Switched-Capacitor-Networks Operating Beyond the Delay–Bandwidth Limit | [10.1109/jssc.2021.3063658](https://doi.org/10.1109/jssc.2021.3063658) | 待补 |
| 2021 | JSSC | 韩若楠 | A Terahertz Molecular Clock on CMOS Using High-Harmonic-Order Interrogation of Rotational Transition for Medium-/Long-Term Stability Enhancement | [10.1109/jssc.2020.3021335](https://doi.org/10.1109/jssc.2020.3021335) | 待补 |
| 2021 | JSSC | Heydari | An LO Leakage Suppression Technique for Blocker-Tolerant Wideband Receivers With High-<i>Q</i> Selectivity at RF Input | [10.1109/jssc.2020.3046248](https://doi.org/10.1109/jssc.2020.3046248) | 待补 |
| 2021 | JSSC | Krishnaswamy | Frequency-Domain-Multiplexing Single-Wire Interface and Harmonic-Rejection-Based IF Data De-Multiplexing in Millimeter-Wave MIMO Arrays | [10.1109/jssc.2021.3066207](https://doi.org/10.1109/jssc.2021.3066207) | 待补 |
| 2021 | JSSC | 韩若楠 | High-Scalability CMOS Quantum Magnetometer With Spin-State Excitation and Detection of Diamond Color Centers | [10.1109/jssc.2020.3027056](https://doi.org/10.1109/jssc.2020.3027056) | 待补 |
| 2021 | JSSC | Krishnaswamy | Inductorless, Widely Tunable <i>N</i>-Path Shekel Circulators Based on Harmonic Engineering | [10.1109/jssc.2021.3063383](https://doi.org/10.1109/jssc.2021.3063383) | 待补 |
| 2021 | JSSC | 何卫锋 | MEDAC: A Metastability Condition Detection and Correction Technique for a Near-Threshold-Voltage Multi-Voltage-/Frequency-Domain Network-on-Chip | [10.1109/jssc.2020.3036856](https://doi.org/10.1109/jssc.2020.3036856) | 待补 |
| 2021 | JSSC | 韩若楠 | Realization of In-Band Full-Duplex Operation at 300 and 4.2 K Using Bilateral Single-Sideband Frequency Conversion | [10.1109/jssc.2021.3062079](https://doi.org/10.1109/jssc.2021.3062079) | 待补 |
| 2021 | JSSC | Krishnaswamy | Ultra-Wideband Switched-Capacitor Delays and Circulators—Theory and Implementation | [10.1109/jssc.2021.3055230](https://doi.org/10.1109/jssc.2021.3055230) | 待补 |
| 2021 | TCAS-I | Krishnaswamy | Universal Frequency-Domain Analysis of N-Path Networks | [10.1109/tcsi.2020.3040592](https://doi.org/10.1109/tcsi.2020.3040592) | 待补 |
| 2021 | TCAS-II | Heydari | An Analysis of CMRR Degradation in Multi-Channel Biosignal Recording Systems | [10.1109/tcsii.2020.3011180](https://doi.org/10.1109/tcsii.2020.3011180) | 待补 |
| 2021 | TMTT | Krishnaswamy | A Code-Domain, In-Band, Full-Duplex Wireless Communication Link With Greater Than 100-dB Rejection | [10.1109/tmtt.2020.3035354](https://doi.org/10.1109/tmtt.2020.3035354) | 待补 |
| 2021 | TMTT | Heydari | An mm-Wave Scalable PLL-Coupled Array for Phased-Array Applications in 65-nm CMOS | [10.1109/tmtt.2020.3039517](https://doi.org/10.1109/tmtt.2020.3039517) | 待补 |
| 2021 | TVLSI | 何卫锋 | A 3.85-Gb/s 8 × 8 Soft-Output MIMO Detector With Lattice-Reduction-Aided Channel Preprocessing | [10.1109/tvlsi.2020.3036822](https://doi.org/10.1109/tvlsi.2020.3036822) | 待补 |
