# 芯谱论文覆盖第四圈批次A（Chi / Jia / Lacaita / Cong / Hu / Wong / Lim / Kahng / Pop）

日期：2026-12-30。基线 commit a71e13d。本批只写 `data/papers_extra_pool4A.csv` 与本文件，未改主表/graph/site，未 commit。

## 方法

- Crossref `api.crossref.org/works` 顺序查询、间隔 ≥2.6–3 秒，未并行。每位先 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000（9 请求；Wong 首查 `Philip Wong Stanford` 召回差，改 `H.-S. Philip Wong` 重查 1 请求）；再按易漏 venue 做 `query.author` + `query.container-title` 定向补召回 rows=300，共 52 组（Chi IMS/MWTL/SSCL/ESSCIRC；Jia IMS/MWTL/SSCL/ESSCIRC/TCAS-II/TMTT；Lacaita ESSCIRC/SSCL/IMS/MWTL；Cong DAC/ICCAD/DATE/ASP-DAC/TCAD/TVLSI/TPDS；Hu IEDM/TED/EDL/VLSI/Nature Electronics/JEDS；Wong IEDM/TED/EDL/VLSI/Nature Electronics/JSSC/DAC；Lim DAC/ICCAD/DATE/TCAD/TVLSI/ASP-DAC/TPDS；Kahng DAC/ICCAD/DATE/ASP-DAC/TCAD；Pop IEDM/EDL/TED/VLSI/Nature Electronics/JEDS）。
- venue 口径：`docs/data-model.md` 六档中 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/ASP-DAC/OJ-SSCS/Sensors Journal）+ 任务明列的专题 Transactions TSP/TPDS 及 data-model 识别段明列的 TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE。未明列的 T5/T6（如 BioCAS 会议、GLSVLSI、VLSI-TSA、Nano Letters、Nature Nanotechnology、Proceedings of the IEEE、IEEE Trans. Materials for Electron Devices）不入。container-title 归一时 A-SSCC 优先于 ISSCC、ASP-DAC 优先于 DAC、TCAS-II 先于 TCAS-I；GLSVLSI/VLSI-TSA 不计 VLSI，BioCAS 会议不计 TBioCAS。
- 年份取 published-print（无则 published/online），限 2021–2026。目标作者精确匹配（given+family；Lacaita 认 Andrea/Andrea Leonardo，Wong 须 H.-S./Hon-Sum Philip，Lim 认 Sung Kyu/Sung-Kyu，Kahng 认 Andrew B.），入 CSV 用 canonical 名。排除 editorial/guest editorial/correction/erratum/讣告/lightning talk 等非研究条目；invited/special-session 研究论文按主表先例保留。
- 消歧逐篇核机构署名+合著圈：Chi/Jia 全 Tsinghua（合著圈 Wei Deng/Zhihua Wang/彼此）；Lacaita 全 Politecnico di Milano（Levantino/Samori/Bonfanti 圈）；Cong 全 UCLA（4 篇署名仅写 University of California，合著圈与题材确证）；Hu 为 Berkeley EECS + National Yang Ming Chiao Tung University 双署名（BSIM/负电容/铁电建模圈，1 篇署名被 Crossref 误挂 IIT Jodhpur、合著圈 Girish Pahwa/Harshit Agarwal 确证）；Wong 为 Stanford EE + TSMC Corporate Research 双署名（2D/CNT/增益单元存储圈）；Lim 为 Georgia Tech ECE，2025–2026 多篇署名转 University of Southern California（3D IC 圈连续，1 篇署名 Intel、合著 Madhavan Swaminathan 确证）；Kahng 全 UCSD；Pop 全 Stanford（与 Wong 同校合著多篇）。同名剔除 1 篇（见下）。
- 查重对照 `data/papers_extra.csv`（1,708 篇）+ `data/graph.json` papers（2,977 篇）+ 既有 `papers_extra_pool*.csv`：DOI 集合 2,869、归一标题 2,954（去 ISSCC session 编号前缀）；另做模糊标题查重（token 预筛 + difflib，≥0.80 命中 0）。批次内 DOI 无重复；与并行 pool4 其他批次的合并去重待合并时做（落盘时仓内尚无其他 pool4 文件）。
- topic 沿用主表 10 类关键词口径（wireline/optical → PLL → transceiver/RF 相控阵/DPD → sensor/reference → ADC/DAC → power → EDA 三人 digital/EDA、器件三人 device → VCO/oscillator → analog/mixed-signal）。
- Magpie 线索：research 组 1 次（实际模型 remote-magpie/amd/DeepSeek-V4.1-Flash，prompt 341 / completion 2,080 / total 2,421 tokens，186.7s）。线索仅为主题/venue 提示、无 DOI，全部经 Crossref 核实后才入选；其中 Lacaita「Doherty PA/Colantonio 圈」与实查不符（实为 Levantino/Samori 的 PLL/ADC 圈），Lim 转 USC、Hu 双聘 NYCU、Wong TSMC 署名线索未提，均以 Crossref 署名为准更正。

## 限流与复核

- 429 情况：全程 **0 次 429**（主查 10 + 定向 52 + 逐 DOI 复核 41 = 103 请求，顺序低速）。
- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核标题/container/年份/作者序：**41/267 已复核，其中 40 篇全一致，1 篇标题/venue/年份一致、仅作者 family 解析差异（10.1109/ted.2026.3652538，复姓 Kumar Dabhi），不一致剔除 0；待复核 226 篇**（协调者催收先落盘，余量标注待补）。
> **复核状态警告（合并前必读）**：CSV 共 267 篇，41 篇逐 DOI 复核通过（✓），其余 226 篇元数据来自 Crossref 检索 API（同一注册库），尚未完成逐 DOI 复核，入选清单中标「待补」。合并入主表前应先补完待补篇的逐 DOI 复核，不一致者剔除。

## 候选 / 剔除 / 入选

- venue 命中 + 目标作者精确匹配候选（九人合计、跨人重复计）：**549 篇**；入选 CSV：**267 篇**（Chi/Jia、Wong/Pop 等共同合著只计一行，逐人篇数按合著计、合计 286 人次）。
- Baoyong Chi：候选 133，入选 22（venue ESSCIRC 4、TCAS-II 3、TMTT 3、SSCL 3、MWTL 3、ISCAS 1、RFIC 1、IMS 1、TAP 1、TVLSI 1、VLSI 1；年份 2021 1、2024 7、2025 5、2026 9），剔除已有 109、非研究/同名 2。
  - 剔除 2026 JSSC Guest Editorial Introduction to the Special Section on the 2025 Asian Solid-State Circuits Conference (A-SSCC)（10.1109/jssc.2026.3726128）
  - 剔除 2024 TCAS-II Correction to “A 4.4-GHz 193.2-dB FoM 8-Shaped-Inductor-Based LC-VCO Using Orthogonal-Coupled Triple-Coil Transformer”（10.1109/tcsii.2023.3275689）
- Haikun Jia：候选 121，入选 11（venue ESSCIRC 4、SSCL 3、RFIC 1、IMS 1、TAP 1、VLSI 1；年份 2021 1、2024 2、2025 3、2026 5），剔除已有 108、非研究/同名 2。
  - 剔除 2024 TCAS-II Correction to “A 4.4-GHz 193.2-dB FoM 8-Shaped-Inductor-Based LC-VCO Using Orthogonal-Coupled Triple-Coil Transformer”（10.1109/tcsii.2023.3275689）
  - 剔除 2021 ISSCC 8.5 A Scalable Adaptive ADC/DSP-Based 1.25-to-56Gbps/112Gbps High-Speed Transceiver Architecture Using Decision-Directed MMSE CDR in 16nm and 7nm [同名他人：Haikun Jia 署名 eTopus Technology (Hong Kong)，合著圈为 wireline 团队，无清华/Chi/Deng]（10.1109/isscc42613.2021.9366063）
- Andrea L. Lacaita：候选 40，入选 3（venue ESSCIRC 1、IMS 1、TCAS-I 1；年份 2021 1、2025 1、2026 1），剔除已有 37、非研究/同名 0。
- Jason Cong：候选 30，入选 28（venue DAC 11、ICCAD 9、TCAD 3、ASP-DAC 2、TBioCAS 1、CICC 1、ISCAS 1；年份 2021 1、2022 6、2023 6、2024 7、2025 5、2026 3），剔除已有 1、非研究/同名 1。
  - 剔除 2023 DAC Lightning Talk: Scaling Up Quantum Compilation – Challenges and Opportunities（10.1109/dac56929.2023.10247677）
- Chenming Hu：候选 55，入选 54（venue TED 27、EDL 15、VLSI 6、JEDS 3、IEDM 2、TCAD 1；年份 2021 8、2022 12、2023 5、2024 13、2025 9、2026 7），剔除已有 0、非研究/同名 1。
  - 剔除 2023 TED Corrections to “Low-Temperature Microwave Annealing Processes for Future IC Fabrication—A Review” [Mar 14 651-665]（10.1109/ted.2023.3272843）
- H.-S. Philip Wong：候选 52，入选 51（venue IEDM 20、TED 12、VLSI 8、EDL 7、DAC 2、Nature Electronics 2；年份 2021 6、2022 8、2023 12、2024 14、2025 9、2026 2），剔除已有 0、非研究/同名 1。
  - 剔除 2022 Nature Electronics Tso-Ping Ma (1945−2021) [非研究：Tso-Ping Ma 讣告/纪念文]（10.1038/s41928-022-00737-7）
- Sung Kyu Lim：候选 59，入选 59（venue DAC 15、ICCAD 13、TCAD 10、TVLSI 10、ASP-DAC 4、TED 2、TCAS-I 1、VLSI 1、ISCAS 1、IEDM 1、TEMC 1；年份 2021 12、2022 6、2023 10、2024 11、2025 11、2026 9），剔除已有 0、非研究/同名 0。
- Andrew B. Kahng：候选 31，入选 31（venue ICCAD 13、TCAD 11、DAC 3、ASP-DAC 2、ISCAS 1、TVLSI 1；年份 2021 5、2022 6、2023 3、2024 6、2025 4、2026 7），剔除已有 0、非研究/同名 0。
- Eric Pop：候选 28，入选 27（venue EDL 8、Nature Electronics 6、IEDM 5、TED 5、VLSI 3；年份 2021 4、2022 6、2023 5、2024 6、2025 5、2026 1），剔除已有 0、非研究/同名 1。
  - 剔除 2022 Nature Electronics Author Correction: How to report and benchmark emerging field-effect transistors（10.1038/s41928-022-00839-2）
- venue 分布：TED 43、ICCAD 35、DAC 31、EDL 27、TCAD 25、IEDM 25、VLSI 19、TVLSI 12、ASP-DAC 8、Nature Electronics 8、ESSCIRC 5、ISCAS 4、TCAS-II 3、TMTT 3、JEDS 3、SSCL 3、MWTL 3、RFIC 2、TCAS-I 2、IMS 2、TAP 1、TBioCAS 1、CICC 1、TEMC 1。
- 年份分布：2021 37、2022 41、2023 39、2024 63、2025 47、2026 40。
- topic 分布：digital/EDA 118、device 118、transceiver/RF 17、VCO/oscillator 4、wireline/optical 4、sensor/reference 3、ADC/DAC 2、power 1。
- 注：Chi/Jia/Lacaita 在主表已有 102/101/19 篇，本批为其 SSCL/MWTL/IMS/ESSCIRC/TCAS-II 等缺口补录，故篇数少；Cong/Hu/Wong/Lim/Kahng/Pop 主表近乎空白，本批为首轮系统补录。DATE/TPDS/TSP 定向查无命中（EDA 三人 2021–2026 产出集中 DAC/ICCAD/TCAD）。

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | ASP-DAC | Andrew B. Kahng | Au-MEDAL: Adaptable Grid Router with Metal Edge Detection And Layer Integration | [10.1109/asp-dac66049.2026.11420637](https://doi.org/10.1109/asp-dac66049.2026.11420637) | ✓ |
| 2026 | ASP-DAC | Sung Kyu Lim | Boosting Scalability and Performance: Macro Placement for Flexible 3D-Stacked ML Accelerators | [10.1109/asp-dac66049.2026.11420699](https://doi.org/10.1109/asp-dac66049.2026.11420699) | ✓ |
| 2026 | ASP-DAC | Sung Kyu Lim | Differentiable Tier Assignment for Timing and Congestion-Aware Routing in 3D ICs | [10.1109/asp-dac66049.2026.11420682](https://doi.org/10.1109/asp-dac66049.2026.11420682) | ✓ |
| 2026 | ASP-DAC | Sung Kyu Lim | DPO-3D: Differentiable Power Delivery Network Optimization via Flexible Modeling for Routability and IR-Drop Tradeoff in Face-to-Face 3D ICs | [10.1109/asp-dac66049.2026.11420394](https://doi.org/10.1109/asp-dac66049.2026.11420394) | ✓ |
| 2026 | ASP-DAC | Jason Cong | FIFOAdvisor: A DSE Framework for Automated FIFO Sizing of High-Level Synthesis Designs | [10.1109/asp-dac66049.2026.11420742](https://doi.org/10.1109/asp-dac66049.2026.11420742) | ✓ |
| 2026 | ASP-DAC | Sung Kyu Lim | Graph Attention-Based Current Crowding Analysis at TSV Interfaces in 3D Power Delivery Networks | [10.1109/asp-dac66049.2026.11420623](https://doi.org/10.1109/asp-dac66049.2026.11420623) | ✓ |
| 2026 | DAC | Andrew B. Kahng | Escaping Flatland: A Placement Flow for Enabling 3D FPGAs | [10.1145/3770743.3804424](https://doi.org/10.1145/3770743.3804424) | ✓ |
| 2026 | DAC | Sung Kyu Lim | Mixed-structure Double-sided Redistribution Layer Routing for Glass Interposer-based 5.5D ICs | [10.1145/3770743.3804040](https://doi.org/10.1145/3770743.3804040) | ✓ |
| 2026 | DAC | Jason Cong | Quantum Circuit Synthesis Using an Exact T Library | [10.1145/3770743.3803894](https://doi.org/10.1145/3770743.3803894) | ✓ |
| 2026 | DAC | Sung Kyu Lim | RTL-3D: Timing-aware Tier Partitioning for 3D ICs Using Pre-synthesis Timing Analysis | [10.1145/3770743.3804036](https://doi.org/10.1145/3770743.3804036) | ✓ |
| 2026 | DAC | Andrew B. Kahng | Special Research Session: Progress and Roadmap Toward an Automated EDA R&D Engineer | [10.1145/3770743.3815396](https://doi.org/10.1145/3770743.3815396) | ✓ |
| 2026 | EDL | Chenming Hu | Demonstration of Near Ideal Short Channel Effect in <i>L</i> <sub>g</sub> = 25-nm Gate-All-Around Transistors Using Negative Capacitance Gate Stack | [10.1109/led.2026.3651607](https://doi.org/10.1109/led.2026.3651607) | ✓ |
| 2026 | EDL | Chenming Hu | Physics-Informed Neural Networks for Device and Circuit Modeling: A Case Study of NeuroSPICE | [10.1109/led.2026.3667891](https://doi.org/10.1109/led.2026.3667891) | ✓ |
| 2026 | ESSCIRC | Baoyong Chi, Haikun Jia | A 0.1mm <sup>2</sup> 35GHz Octa-Phase Series-Resonance VCO with Dual Magnetic Coupling Achieving 198.1dBc/Hz FoM <sub>A</sub> in 65nm CMOS | [10.1109/esserc71398.2026.11781912](https://doi.org/10.1109/esserc71398.2026.11781912) | ✓ |
| 2026 | ESSCIRC | Andrea L. Lacaita | A 12-bit 2-GS/s TI Pipe-SAR ADC with Optimized Signal Distribution and Fully On-Chip Calibrations | [10.1109/esserc71398.2026.11782013](https://doi.org/10.1109/esserc71398.2026.11782013) | ✓ |
| 2026 | ESSCIRC | Baoyong Chi, Haikun Jia | A 3.0 pJ/b 112 Gb/s Wireline Transceiver with 5-tap DSP-Based TX and Dual-PD-Mode RX in 28-nm CMOS | [10.1109/esserc71398.2026.11781981](https://doi.org/10.1109/esserc71398.2026.11781981) | ✓ |
| 2026 | ESSCIRC | Baoyong Chi, Haikun Jia | A 50-Gb/s D-band Zero-IF Transceiver for Wireless and Dielectric Waveguide Communication in 28-nm CMOS | [10.1109/esserc71398.2026.11781950](https://doi.org/10.1109/esserc71398.2026.11781950) | ✓ |
| 2026 | ESSCIRC | Baoyong Chi, Haikun Jia | A Compact D-Band LNA Achieving 8.6-dB/Stage Gain and 7.35-dB NF Enabled by Complex Embedding Network in 28-nm CMOS | [10.1109/esserc71398.2026.11781911](https://doi.org/10.1109/esserc71398.2026.11781911) | ✓ |
| 2026 | ISCAS | Baoyong Chi | Iterative Time-Constant Tuning for Finite-GBW Compensation in Continuous-Time Delta–Sigma Modulators | [10.1109/iscas66217.2026.11562805](https://doi.org/10.1109/iscas66217.2026.11562805) | ✓ |
| 2026 | ISCAS | Andrew B. Kahng | LSMC Meets GPU Acceleration: Scalable and High-Quality Multi-Row Detailed Placement | [10.1109/iscas66217.2026.11562434](https://doi.org/10.1109/iscas66217.2026.11562434) | ✓ |
| 2026 | Nature Electronics | Eric Pop | Flexible radio-frequency carbon nanotube transistors operating at frequencies above 100 GHz | [10.1038/s41928-026-01632-1](https://doi.org/10.1038/s41928-026-01632-1) | ✓ |
| 2026 | RFIC | Haikun Jia | A $4 \times 212$ Gbps $3.34 \text{pJ} /$ Bit Electronic-Photonic Co-Designed Transmitter Chipset in 0.18 -Um SiGe BICMOS and 90 NM Silicon Photonics | [10.1109/rfic70222.2026.11602210](https://doi.org/10.1109/rfic70222.2026.11602210) | ✓ |
| 2026 | RFIC | Baoyong Chi | A General-Purpose Schematic-Layout Co-Optimization Platform for RFIC Design Demonstrated with a 1.7-dB-Nf 12-28GHz LNA | [10.1109/rfic70222.2026.11602376](https://doi.org/10.1109/rfic70222.2026.11602376) | ✓ |
| 2026 | TCAD | Sung Kyu Lim | A Machine Learning–Guided Methodology for Metal Layer Sharing in Mixed-Node 3D ICs | [10.1109/tcad.2026.3721421](https://doi.org/10.1109/tcad.2026.3721421) | ✓ |
| 2026 | TCAD | Andrew B. Kahng | An Extended Study of Gear-Ratio-Aware Standard Cell Layout Generation for DTCO Exploration | [10.1109/tcad.2026.3752009](https://doi.org/10.1109/tcad.2026.3752009) | ✓ |
| 2026 | TCAD | Andrew B. Kahng | An Updated Assessment of Reinforcement Learning for Macro Placement | [10.1109/tcad.2025.3644293](https://doi.org/10.1109/tcad.2025.3644293) | ✓ |
| 2026 | TCAD | Andrew B. Kahng | ArtNet: Hierarchical Clustering-Based Artificial Netlist Generator for ML and DTCO Applications | [10.1109/tcad.2026.3691287](https://doi.org/10.1109/tcad.2026.3691287) | ✓ |
| 2026 | TCAD | Jason Cong | Enhancing ASIC HLS Design Optimization via Knowledge Transfer from FPGA HLS Models | [10.1109/tcad.2026.3693066](https://doi.org/10.1109/tcad.2026.3693066) | ✓ |
| 2026 | TCAS-I | Sung Kyu Lim | REACT: Reconfigurable Area-Efficient Crosstalk Test Pattern Generator for At-Speed Chiplet Interconnect Testing | [10.1109/tcsi.2026.3767544](https://doi.org/10.1109/tcsi.2026.3767544) | ✓ |
| 2026 | TCAS-II | Baoyong Chi | A Compact 2–19.5-GHz 150-ps True Time Delay Circuit With High Area Efficiency of 882.4-ps/mm <sup>2</sup> | [10.1109/tcsii.2026.3669200](https://doi.org/10.1109/tcsii.2026.3669200) | ✓ |
| 2026 | TCAS-II | Baoyong Chi | A DC-to-30 GHz NMOS Attenuator With Constant MOSFET On-Resistance | [10.1109/tcsii.2025.3637298](https://doi.org/10.1109/tcsii.2025.3637298) | ✓ |
| 2026 | TED | Chenming Hu | A Physics-Based Compact Model for Ferroelectric-HEMTs: Transient, DC, CV, and RF Modeling | [10.1109/ted.2026.3754664](https://doi.org/10.1109/ted.2026.3754664) | ✓ |
| 2026 | TED | Chenming Hu | Nonlinear Body Resistance in SOI MOSFETs Under Dynamic Depletion: Compact Modeling and DC Characterization | [10.1109/ted.2026.3652538](https://doi.org/10.1109/ted.2026.3652538) | ✓ |
| 2026 | TED | H.-S. Philip Wong | Quantum-Well Oxide Semiconductor Transistors Overcome Mobility–V <sub>T</sub> Trade-Off | [10.1109/ted.2026.3677020](https://doi.org/10.1109/ted.2026.3677020) | ✓ |
| 2026 | TMTT | Baoyong Chi | A Time-Diversity and Frequency-Interleaving Combined Method for Band-Limited Digital Predistortion | [10.1109/tmtt.2026.3745041](https://doi.org/10.1109/tmtt.2026.3745041) | ✓ |
| 2026 | TVLSI | Sung Kyu Lim | A Unified Delay-Based Chiplet Interconnect Test Architecture Supporting Postbond Testing and Runtime Monitoring | [10.1109/tvlsi.2026.3740075](https://doi.org/10.1109/tvlsi.2026.3740075) | ✓ |
| 2026 | VLSI | H.-S. Philip Wong | 10-nm-Gate-Length Nanosheet CNFET with Self-Aligned Extension Doping for Ambipolar Leakage Suppression | [10.1109/vlsitechnologyandcir65830.2026.11577498](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577498) | ✓ |
| 2026 | VLSI | Chenming Hu | Enhancement-Mode Monolayer $\text{WSe}_{2} \text{pFETs}$ with Record $\mathrm{I}_{\text{on}}/\mathrm{I}_{\text{off}}$ at Contact Length of 30 nm | [10.1109/vlsitechnologyandcir65830.2026.11577353](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577353) | ✓ |
| 2026 | VLSI | Chenming Hu | First Demonstration of Heterogeneous n-IGZO/p-WSe <sub>2</sub> Integration as a Power-Performance Area Booster for BEOL Complementary Gain-Cell Memory | [10.1109/vlsitechnologyandcir65830.2026.11577393](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577393) | ✓ |
| 2026 | VLSI | Chenming Hu | Interfacial-Layer-Free NCFETs Achieving $\mathbf{2 mV}$ Hysteresis, $\mathbf{27 mV}$ /dec SS, $\mathbf{2 mV/V}$ DIBL, and Record $2088 \mu \mathrm{A} / \boldsymbol{\mu} \mathrm{m}$ Ion at $\mathrm{V}_{\text{DS}}=\mathrm{V}_{\text{ov}}=0.5 \mathrm{V}$ | [10.1109/vlsitechnologyandcir65830.2026.11577648](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577648) | ✓ |
| 2025 | ASP-DAC | Jason Cong | Compilation for Dynamically Field-Programmable Qubit Arrays with Efficient and Provably Near-Optimal Scheduling | [10.1145/3658617.3697778](https://doi.org/10.1145/3658617.3697778) | ✓ |
| 2025 | ASP-DAC | Andrew B. Kahng | Use Cases and Deployment of ML in IC Physical Design | [10.1145/3658617.3703143](https://doi.org/10.1145/3658617.3703143) | 待补 |
| 2025 | DAC | Sung Kyu Lim | A Systematic Approach for Multi-objective Double-side Clock Tree Synthesis | [10.1109/dac63849.2025.11133160](https://doi.org/10.1109/dac63849.2025.11133160) | 待补 |
| 2025 | DAC | Jason Cong | Assessing Quantum Layout Synthesis Tools via Known Optimal-SWAP Cost Benchmarks | [10.1109/dac63849.2025.11133143](https://doi.org/10.1109/dac63849.2025.11133143) | 待补 |
| 2025 | DAC | Sung Kyu Lim | BS-PDN-Last: Towards Optimal Power Delivery Network Design With Multifunctional Backside Metal Layers | [10.1109/dac63849.2025.11133344](https://doi.org/10.1109/dac63849.2025.11133344) | 待补 |
| 2025 | DAC | Sung Kyu Lim | DCO-3D: Differentiable Congestion Optimization in 3D ICs | [10.1109/dac63849.2025.11132448](https://doi.org/10.1109/dac63849.2025.11132448) | 待补 |
| 2025 | DAC | Sung Kyu Lim | GNN-MLS: Signal Routing in Mixed-Node 3D ICs through GNN-Assisted Metal Layer Sharing | [10.1109/dac63849.2025.11132697](https://doi.org/10.1109/dac63849.2025.11132697) | 待补 |
| 2025 | DAC | Sung Kyu Lim | InsightAlign: A Transferable Physical Design Recipe Recommender Based on Design Insights | [10.1109/dac63849.2025.11133146](https://doi.org/10.1109/dac63849.2025.11133146) | 待补 |
| 2025 | DAC | Jason Cong | Monolithic 3D FPGA Design and Synthesis with Back-End-of-Line Configuration Memories | [10.1109/dac63849.2025.11132615](https://doi.org/10.1109/dac63849.2025.11132615) | 待补 |
| 2025 | EDL | Chenming Hu | Demonstration of High Transconductance Gate-All-Around Transistors Using Negative Capacitance ‘Super High-K’ Gate Stack | [10.1109/led.2025.3541547](https://doi.org/10.1109/led.2025.3541547) | 待补 |
| 2025 | EDL | Eric Pop | Role of Oxygen Deficiencies on the Stability of Indium Tin Oxide (ITO) Transistors | [10.1109/led.2025.3587706](https://doi.org/10.1109/led.2025.3587706) | 待补 |
| 2025 | EDL | Chenming Hu | Ultra-Thin Body, Short Channel Silicon Transistors Down to 3-nm Si Channel | [10.1109/led.2024.3507635](https://doi.org/10.1109/led.2024.3507635) | 待补 |
| 2025 | ICCAD | Sung Kyu Lim | 3D Acceleration for Mixture-of-Experts and Multi-Head Attention Spiking Transformers with Dynamic Head Pruning | [10.1109/iccad66269.2025.11240876](https://doi.org/10.1109/iccad66269.2025.11240876) | 待补 |
| 2025 | ICCAD | Jason Cong | Automated Design Space Exploration in High-Level Physical Synthesis | [10.1109/iccad66269.2025.11240757](https://doi.org/10.1109/iccad66269.2025.11240757) | 待补 |
| 2025 | ICCAD | Sung Kyu Lim | BUFFALO: PPA-Configurable, LLM-based Buffer Tree Generation via Group Relative Policy Optimization | [10.1109/iccad66269.2025.11240744](https://doi.org/10.1109/iccad66269.2025.11240744) | 待补 |
| 2025 | ICCAD | Sung Kyu Lim | Capacitance Extraction via Machine Learning with Application to Interconnect Geometry Exploration | [10.1109/iccad66269.2025.11240935](https://doi.org/10.1109/iccad66269.2025.11240935) | 待补 |
| 2025 | ICCAD | Sung Kyu Lim | Closing the Gap: Advantages of Block-Level over Gate-Level in 3D IC Design for Advanced Nodes | [10.1109/iccad66269.2025.11240683](https://doi.org/10.1109/iccad66269.2025.11240683) | 待补 |
| 2025 | ICCAD | Andrew B. Kahng | Invited: IEEE DATC RDF-2025: Enabling an EDA Research Ecosystem | [10.1109/iccad66269.2025.11240743](https://doi.org/10.1109/iccad66269.2025.11240743) | 待补 |
| 2025 | ICCAD | Jason Cong | Routing-Aware Placement for Zoned Neutral Atom-based Quantum Computing | [10.1109/iccad66269.2025.11240721](https://doi.org/10.1109/iccad66269.2025.11240721) | 待补 |
| 2025 | ICCAD | Sung Kyu Lim | Snake-3D: Differentiable Learning for Cross-Tier Logic Path Snaking Optimization in 3D ICs | [10.1109/iccad66269.2025.11240802](https://doi.org/10.1109/iccad66269.2025.11240802) | 待补 |
| 2025 | ICCAD | Andrew B. Kahng | SO3-Cell: Standard Cell Layout Automation Framework for Simultaneous Optimization of Topology, Placement, and Routing | [10.1109/iccad66269.2025.11240677](https://doi.org/10.1109/iccad66269.2025.11240677) | 待补 |
| 2025 | IEDM | H.-S. Philip Wong | Amp Cell: 3D-Scalable Gain Cell Memory with Decoupled Read, Write, and Store | [10.1109/iedm50572.2025.11353670](https://doi.org/10.1109/iedm50572.2025.11353670) | 待补 |
| 2025 | IEDM | H.-S. Philip Wong, Eric Pop | First Comparative Thermal Evaluation of 2D Semiconductor vs. Silicon Nanosheet Transistors | [10.1109/iedm50572.2025.11353799](https://doi.org/10.1109/iedm50572.2025.11353799) | 待补 |
| 2025 | IEDM | H.-S. Philip Wong | Gain Cell Memory Scalability to 5-nm and Beyond | [10.1109/iedm50572.2025.11353618](https://doi.org/10.1109/iedm50572.2025.11353618) | 待补 |
| 2025 | IEDM | Chenming Hu | Mechanics of Integration and Component Performance Step-up for Nanosheet Transistors with Ultrathin 2D Channel | [10.1109/iedm50572.2025.11353734](https://doi.org/10.1109/iedm50572.2025.11353734) | 待补 |
| 2025 | IEDM | H.-S. Philip Wong | Sub-micron AlN Films with High Thermal Conductivity and Electrical Resistivity for Efficient Heat Dissipation in 3D ICs | [10.1109/iedm50572.2025.11353773](https://doi.org/10.1109/iedm50572.2025.11353773) | 待补 |
| 2025 | IEDM | H.-S. Philip Wong, Eric Pop | Thermal Evaluation and Comparison of CAA and GAA Indium Tin Oxide Vertical Channel Transistors | [10.1109/iedm50572.2025.11353743](https://doi.org/10.1109/iedm50572.2025.11353743) | 待补 |
| 2025 | IMS | Andrea L. Lacaita | A 10-GHz Localized-LO-Phase-Shifting Phased-Array Transmitter | [10.1109/ims40360.2025.11103785](https://doi.org/10.1109/ims40360.2025.11103785) | 待补 |
| 2025 | IMS | Baoyong Chi, Haikun Jia | A 16.2-to-22.2-GHz Phased-Array Receiver with –60-to-85 °C Simultaneously Gain and NF Temperature Compensation Supporting 24 Gb/s 64QAM Modulation | [10.1109/ims40360.2025.11103993](https://doi.org/10.1109/ims40360.2025.11103993) | 待补 |
| 2025 | JEDS | Chenming Hu | Impact Ionization in LDMOS Transistors: Improved Compact Model and Asymmetry Under Forward and Reverse Modes of Operation | [10.1109/jeds.2025.3529730](https://doi.org/10.1109/jeds.2025.3529730) | 待补 |
| 2025 | JEDS | Chenming Hu | Utilizing Symmetric BSIM-SOI SPICE Model for Dynamically Depleted RF SOI T/R Switches and Logic Circuits | [10.1109/jeds.2024.3484295](https://doi.org/10.1109/jeds.2024.3484295) | 待补 |
| 2025 | Nature Electronics | Eric Pop | An electro-optical Mott neuron based on niobium dioxide | [10.1038/s41928-025-01406-1](https://doi.org/10.1038/s41928-025-01406-1) | 待补 |
| 2025 | SSCL | Baoyong Chi, Haikun Jia | A Series-Parallel-Resonance Oscillator With a 191.5 dBc/Hz FoM | [10.1109/lssc.2025.3564312](https://doi.org/10.1109/lssc.2025.3564312) | 待补 |
| 2025 | TAP | Baoyong Chi, Haikun Jia | Compact Series-Fed Monopulse Antenna Array Based on Multi-feed Technology | [10.1109/tap.2025.3613531](https://doi.org/10.1109/tap.2025.3613531) | 待补 |
| 2025 | TCAD | Andrew B. Kahng | DG-RePlAce: A Dataflow-Driven GPU-Accelerated Analytical Global Placement Framework for Machine Learning Accelerators | [10.1109/tcad.2024.3436521](https://doi.org/10.1109/tcad.2024.3436521) | 待补 |
| 2025 | TED | Chenming Hu | A Compact Model for Perpendicular STT-MRAM Incorporating Free and Pinned Layer Thickness Dependence, Accurate Bias Dependence, and Real-Time 3-D Switching Dynamics | [10.1109/ted.2025.3582547](https://doi.org/10.1109/ted.2025.3582547) | 待补 |
| 2025 | TED | Eric Pop | Achieving 1-nm-Scale Equivalent Oxide Thickness Top-Gate Dielectric on Monolayer Transition Metal Dichalcogenide Transistors With CMOS-Friendly Approaches | [10.1109/ted.2024.3466112](https://doi.org/10.1109/ted.2024.3466112) | 待补 |
| 2025 | TED | Chenming Hu | Boltzmann-Statistics-Aware Non-Quasi-Static-Charge Model for IC Simulations | [10.1109/ted.2024.3513945](https://doi.org/10.1109/ted.2024.3513945) | 待补 |
| 2025 | TED | H.-S. Philip Wong | Monolithic 3-D Integration of Diverse Memories: Resistive Switching (RRAM) and Gain Cell (GC) Memory Integrated on Si CMOS | [10.1109/ted.2025.3556113](https://doi.org/10.1109/ted.2025.3556113) | 待补 |
| 2025 | TED | H.-S. Philip Wong | Multi- <i>V</i> <sub>T</sub> in Oxide--Semiconductor Transistors Leveraging Sub-1-nm Dipoles for Low-Refresh Energy Gain Cell Memory | [10.1109/ted.2025.3616087](https://doi.org/10.1109/ted.2025.3616087) | 待补 |
| 2025 | TED | Chenming Hu | Physics-Enhanced Neural Network Compact Model for Fast and Flexible Transistor Modeling | [10.1109/ted.2025.3627591](https://doi.org/10.1109/ted.2025.3627591) | 待补 |
| 2025 | TED | Sung Kyu Lim | Power, Performance, and Area Analysis of Ultra-Stacked Forksheet-FET for Angstrom Nodes | [10.1109/ted.2025.3582225](https://doi.org/10.1109/ted.2025.3582225) | 待补 |
| 2025 | TED | H.-S. Philip Wong | Signal Margin, Density, and Scalability of 3-D DRAM: A Comparative Study of Two Bitline Architectures | [10.1109/ted.2024.3520074](https://doi.org/10.1109/ted.2024.3520074) | 待补 |
| 2025 | TMTT | Baoyong Chi | A Ka-Band Transmitter With 2.7°/0.28 dB Phase/Gain Error and 21.6% PAE Maintaining Stable Performance Across Process Corners | [10.1109/tmtt.2025.3550366](https://doi.org/10.1109/tmtt.2025.3550366) | 待补 |
| 2025 | TVLSI | Baoyong Chi | A Sample-and-Hold-Based 453-ps True Time Delay Circuit With a Wide Bandwidth of 0.5–2.5 GHz in 65-nm CMOS | [10.1109/tvlsi.2025.3578959](https://doi.org/10.1109/tvlsi.2025.3578959) | 待补 |
| 2025 | VLSI | H.-S. Philip Wong | $1000 \times$ Lower Leakage in High-Performance Carbon Nanotube Nanosheet Fets | [10.23919/vlsitechnologyandcir65189.2025.11074843](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074843) | 待补 |
| 2025 | VLSI | Chenming Hu | Homo-Channel WSe<sub>2</sub> n/pFETs with High Performance and On/Off Ratio Using Tunable Doping | [10.23919/vlsitechnologyandcir65189.2025.11074883](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074883) | 待补 |
| 2024 | DAC | H.-S. Philip Wong | Bitwise Adaptive Early Termination in Hyperdimensional Computing Inference | [10.1145/3649329.3656532](https://doi.org/10.1145/3649329.3656532) | 待补 |
| 2024 | DAC | H.-S. Philip Wong | Efficient Open Modification Spectral Library Searching in High-Dimensional Space with Multi-Level-Cell Memory | [10.1145/3649329.3657341](https://doi.org/10.1145/3649329.3657341) | 待补 |
| 2024 | DAC | Sung Kyu Lim | GNN-assisted Back-side Clock Routing Methodology for Advance Technologies | [10.1145/3649329.3657333](https://doi.org/10.1145/3649329.3657333) | 待补 |
| 2024 | DAC | Sung Kyu Lim | ML-based Physical Design Parameter Optimization for 3D ICs: From Parameter Selection to Optimization | [10.1145/3649329.3656509](https://doi.org/10.1145/3649329.3656509) | 待补 |
| 2024 | DAC | Andrew B. Kahng | PPA-Relevant Clustering-Driven Placement for Large-Scale VLSI Designs | [10.1145/3649329.3655991](https://doi.org/10.1145/3649329.3655991) | 待补 |
| 2024 | DAC | Jason Cong | Q-Pilot: Field Programmable Qubit Array Compilation with Flying Ancillas | [10.1145/3649329.3658470](https://doi.org/10.1145/3649329.3658470) | 待补 |
| 2024 | DAC | Jason Cong | SpectraFlux: Harnessing the Flow of Multi-FPGA in Mass Spectrometry Clustering | [10.1145/3649329.3657354](https://doi.org/10.1145/3649329.3657354) | 待补 |
| 2024 | EDL | Chenming Hu | A Novel Neural Network-Based Transistor Compact Model Including Self-Heating | [10.1109/led.2024.3408151](https://doi.org/10.1109/led.2024.3408151) | 待补 |
| 2024 | EDL | Chenming Hu | Boost in Carrier Velocity Due to Electrostatic Effects of Negative Capacitance Gate Stack | [10.1109/led.2024.3354458](https://doi.org/10.1109/led.2024.3354458) | 待补 |
| 2024 | EDL | H.-S. Philip Wong | Hybrid 2T nMOS/pMOS Gain Cell Memory With Indium-Tin-Oxide and Carbon Nanotube MOSFETs for Counteracting Capacitive Coupling | [10.1109/led.2023.3344370](https://doi.org/10.1109/led.2023.3344370) | 待补 |
| 2024 | EDL | Eric Pop | Low-Energy Spiking Neural Network Using Ge<sub>4</sub>Sb<sub>6</sub>Te<sub>7</sub> Phase Change Memory Synapses | [10.1109/led.2024.3439532](https://doi.org/10.1109/led.2024.3439532) | 待补 |
| 2024 | EDL | Chenming Hu | Non-Quasi-Static Modeling of Neural Network-Based Transistor Compact Model for Fast Transient, AC, and RF Simulations | [10.1109/led.2024.3404404](https://doi.org/10.1109/led.2024.3404404) | 待补 |
| 2024 | EDL | Eric Pop | Strain Induced by Evaporated-Metal Contacts on Monolayer MoS<sub>2</sub> Transistors | [10.1109/led.2024.3410095](https://doi.org/10.1109/led.2024.3410095) | 待补 |
| 2024 | ICCAD | Sung Kyu Lim | AI-Driven Evaluation and Optimization of Bump Pitch Effects on Chiplet and Interposer Design Quality | [10.1145/3676536.3676817](https://doi.org/10.1145/3676536.3676817) | 待补 |
| 2024 | ICCAD | Jason Cong | Efficient Task Transfer for HLS DSE | [10.1145/3676536.3676723](https://doi.org/10.1145/3676536.3676723) | 待补 |
| 2024 | ICCAD | Jason Cong | GNN-Based Performance Prediction of Quantum Optimization of Maximum Independent Set | [10.1145/3676536.3697129](https://doi.org/10.1145/3676536.3697129) | 待补 |
| 2024 | ICCAD | Sung Kyu Lim | Multi-Tier 3D SRAM Module Design: Targeting Bit-Line and Word-Line Folding | [10.1145/3676536.3676810](https://doi.org/10.1145/3676536.3676810) | 待补 |
| 2024 | ICCAD | Andrew B. Kahng | Placement Tomography-Based Routing Blockage Generation for DRV Hotspot Mitigation | [10.1145/3676536.3676828](https://doi.org/10.1145/3676536.3676828) | 待补 |
| 2024 | ICCAD | Jason Cong | Quantum State Preparation Circuit Optimization Exploiting Don't Cares | [10.1145/3676536.3676646](https://doi.org/10.1145/3676536.3676646) | 待补 |
| 2024 | ICCAD | Jason Cong | RapidStream IR: Infrastructure for FPGA High-Level Physical Synthesis | [10.1145/3676536.3676649](https://doi.org/10.1145/3676536.3676649) | 待补 |
| 2024 | ICCAD | Sung Kyu Lim | Spiking Transformer Hardware Accelerators in 3D Integration | [10.1145/3676536.3676826](https://doi.org/10.1145/3676536.3676826) | 待补 |
| 2024 | ICCAD | Andrew B. Kahng | Strengthening the Foundations for IC Physical Design and ML EDA Research | [10.1145/3676536.3697136](https://doi.org/10.1145/3676536.3697136) | 待补 |
| 2024 | IEDM | Eric Pop | AI-Accelerated Atoms-to-Circuits Thermal Simulation Pipeline for Integrated Circuit Design | [10.1109/iedm50854.2024.10873564](https://doi.org/10.1109/iedm50854.2024.10873564) | 待补 |
| 2024 | IEDM | H.-S. Philip Wong | Bilayer Alloy Contacts for High-Performance P-Type 2D Semiconductor Transistors | [10.1109/iedm50854.2024.10873333](https://doi.org/10.1109/iedm50854.2024.10873333) | 待补 |
| 2024 | IEDM | H.-S. Philip Wong | Edge Continual Training and Inference with RRAM-Gain Cell Memory Integrated on Si CMOS | [10.1109/iedm50854.2024.10873546](https://doi.org/10.1109/iedm50854.2024.10873546) | 待补 |
| 2024 | IEDM | H.-S. Philip Wong | Future of Memory: Massive, Diverse, Tightly Integrated with Compute - from Device to Software | [10.1109/iedm50854.2024.10873508](https://doi.org/10.1109/iedm50854.2024.10873508) | 待补 |
| 2024 | IEDM | H.-S. Philip Wong | ISO-Performance N-Type and P-Type MOSFETs on Densely Aligned CNT Array Enabled by Self-Aligned Extension Doping with Barrier Booster | [10.1109/iedm50854.2024.10873418](https://doi.org/10.1109/iedm50854.2024.10873418) | 待补 |
| 2024 | IEDM | H.-S. Philip Wong | Statistics Based Modeling and Analysis of Ultra-Low Impedance Carbon Nanotube MOS Capacitors | [10.1109/iedm50854.2024.10873578](https://doi.org/10.1109/iedm50854.2024.10873578) | 待补 |
| 2024 | MWTL | Baoyong Chi | A Compact 3–20-GHz 106-ps Passive True-Time Delay Circuit in 65-nm CMOS | [10.1109/lmwt.2024.3370607](https://doi.org/10.1109/lmwt.2024.3370607) | 待补 |
| 2024 | MWTL | Baoyong Chi | A Ku-Band 3.3-V LNA With Multicoupled Q-Enhancement Transformer and Current-Reuse Techniques in 65-nm CMOS | [10.1109/lmwt.2023.3344575](https://doi.org/10.1109/lmwt.2023.3344575) | 待补 |
| 2024 | MWTL | Baoyong Chi | An Ultracompact DC–20-GHz nMOS-Based CMOS Attenuator | [10.1109/lmwt.2024.3410669](https://doi.org/10.1109/lmwt.2024.3410669) | 待补 |
| 2024 | Nature Electronics | Eric Pop | CMOS-compatible strain engineering for monolayer semiconductor transistors | [10.1038/s41928-024-01244-7](https://doi.org/10.1038/s41928-024-01244-7) | 待补 |
| 2024 | SSCL | Baoyong Chi, Haikun Jia | A 4-Element Ka-Band Phased-Array Receiver With Code-Domain Hybrid Beamforming | [10.1109/lssc.2024.3379562](https://doi.org/10.1109/lssc.2024.3379562) | 待补 |
| 2024 | SSCL | Baoyong Chi, Haikun Jia | A Two-Story Quad-Core Dual-Mode VCO in 65-nm CMOS | [10.1109/lssc.2024.3506672](https://doi.org/10.1109/lssc.2024.3506672) | 待补 |
| 2024 | TCAD | Andrew B. Kahng | <i>Hier-RTLMP</i>: A Hierarchical Automatic Macro Placer for Large-Scale Complex IP Blocks | [10.1109/tcad.2023.3346284](https://doi.org/10.1109/tcad.2023.3346284) | 待补 |
| 2024 | TCAD | Sung Kyu Lim | Hier-3D: A Methodology for Physical Hierarchy Exploration of 3-D ICs | [10.1109/tcad.2023.3342753](https://doi.org/10.1109/tcad.2023.3342753) | 待补 |
| 2024 | TCAD | Andrew B. Kahng | K-SpecPart: Supervised Embedding Algorithms and Cut Overlay for Improved Hypergraph Partitioning | [10.1109/tcad.2023.3332268](https://doi.org/10.1109/tcad.2023.3332268) | 待补 |
| 2024 | TCAD | Sung Kyu Lim | On Legalization of Die Bonding Bumps and Pads for 3-D ICs | [10.1109/tcad.2024.3382835](https://doi.org/10.1109/tcad.2024.3382835) | 待补 |
| 2024 | TCAD | Sung Kyu Lim | Pin-3D: Effective Physical Design Methodology for Multidie Co-Optimization in Monolithic 3-D ICs | [10.1109/tcad.2023.3337193](https://doi.org/10.1109/tcad.2023.3337193) | 待补 |
| 2024 | TCAD | Andrew B. Kahng | PROBE3.0: A Systematic Framework for Design-Technology Pathfinding With Improved Design Enablement | [10.1109/tcad.2023.3334591](https://doi.org/10.1109/tcad.2023.3334591) | 待补 |
| 2024 | TCAD | Jason Cong | Rubick: A Unified Infrastructure for Analyzing, Exploring, and Implementing Spatial Architectures via Dataflow Decomposition | [10.1109/tcad.2023.3337208](https://doi.org/10.1109/tcad.2023.3337208) | 待补 |
| 2024 | TCAS-II | Baoyong Chi | A 3.3-V <i>Ku</i>-Band Front-End Module With 2.6-dB NF and 18.9-dBm OP1dB in 65-nm CMOS | [10.1109/tcsii.2024.3407758](https://doi.org/10.1109/tcsii.2024.3407758) | 待补 |
| 2024 | TED | Chenming Hu | A Compact Model of Perpendicular Spin-Transfer-Torque Magnetic Tunnel Junction | [10.1109/ted.2023.3313997](https://doi.org/10.1109/ted.2023.3313997) | 待补 |
| 2024 | TED | Chenming Hu | An All-Region BSIM Thin-Film Transistor Model for Display and BEOL 3-D Integration Applications | [10.1109/ted.2024.3416083](https://doi.org/10.1109/ted.2024.3416083) | 待补 |
| 2024 | TED | Chenming Hu | Compact Modeling of Impact Ionization and Conductivity Modulation in LDMOS Transistors | [10.1109/ted.2024.3398620](https://doi.org/10.1109/ted.2024.3398620) | 待补 |
| 2024 | TED | Chenming Hu | Comprehensive High-Voltage Parameter Extraction Strategy for BSIM-BULK HV Model | [10.1109/ted.2023.3257121](https://doi.org/10.1109/ted.2023.3257121) | 待补 |
| 2024 | TED | H.-S. Philip Wong, Eric Pop | Design Guidelines for Oxide Semiconductor Gain Cell Memory on a Logic Platform | [10.1109/ted.2024.3372938](https://doi.org/10.1109/ted.2024.3372938) | 待补 |
| 2024 | TED | Chenming Hu | Elevated-Epi (Elepi) Technique for 3D IC With Stacked FinFETs, Interlevel Metal, and 25×33 mm<sup>2</sup> Single-Crystalline Silicon on SiO<sub>2</sub> | [10.1109/ted.2024.3460763](https://doi.org/10.1109/ted.2024.3460763) | 待补 |
| 2024 | TED | Chenming Hu | Extending Standard BSIM-BULK Model to Cryogenic Temperatures | [10.1109/ted.2024.3419783](https://doi.org/10.1109/ted.2024.3419783) | 待补 |
| 2024 | TED | H.-S. Philip Wong | Forming-Free Selectors Based on Te in an Insulating SiO<sub> <i>x</i> </sub> Matrix | [10.1109/ted.2023.3336629](https://doi.org/10.1109/ted.2023.3336629) | 待补 |
| 2024 | TED | Chenming Hu | Physical Insights and Accurate Modeling of Transconductance in Body-Contacted Dynamically Depleted SOI MOSFETs | [10.1109/ted.2024.3461670](https://doi.org/10.1109/ted.2024.3461670) | 待补 |
| 2024 | TED | Chenming Hu | Symmetric BSIM-SOI—Part I: A Compact Model for Dynamically Depleted SOI MOSFETs | [10.1109/ted.2024.3363110](https://doi.org/10.1109/ted.2024.3363110) | 待补 |
| 2024 | TED | Chenming Hu | Symmetric BSIM-SOI—Part II: A Compact Model for Partially Depleted SOI MOSFETs | [10.1109/ted.2024.3363117](https://doi.org/10.1109/ted.2024.3363117) | 待补 |
| 2024 | TMTT | Baoyong Chi | A Compact 1–11-GHz 106.7-ps CMOS Passive True Time Delay Chain Implemented by Spiral Transmission Lines | [10.1109/tmtt.2024.3355945](https://doi.org/10.1109/tmtt.2024.3355945) | 待补 |
| 2024 | TVLSI | Sung Kyu Lim | A PPA Study for Heterogeneous 3-D IC Options: Monolithic, Hybrid Bonding, and Microbumping | [10.1109/tvlsi.2023.3342734](https://doi.org/10.1109/tvlsi.2023.3342734) | 待补 |
| 2024 | TVLSI | Sung Kyu Lim | Heterogeneous Monolithic 3-D IC Designs: Challenges, EDA Solutions, and Power, Performance, Cost Tradeoffs | [10.1109/tvlsi.2023.3347372](https://doi.org/10.1109/tvlsi.2023.3347372) | 待补 |
| 2024 | VLSI | Chenming Hu | 3DIC with Stacked FinFET, Inter-Level Metal, and Field-Size ($\mathbf{25}\times \mathbf{33}\mathbf{mm}^{\mathbf{2}}$) Single-Crystalline Si on SiO <sub>2</sub> by Elevated-Epi | [10.1109/vlsitechnologyandcir46783.2024.10631506](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631506) | 待补 |
| 2024 | VLSI | Eric Pop | Achieving 1-nm-Scale Equivalent Oxide Thickness Top Gate Dielectric on Monolayer Transition Metal Dichalcogenide Transistors with CMOS-Friendly Approaches | [10.1109/vlsitechnologyandcir46783.2024.10631360](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631360) | 待补 |
| 2024 | VLSI | Sung Kyu Lim | Back-side Design Methodology for Power Delivery Network and Clock Routing | [10.1109/vlsitechnologyandcir46783.2024.10631379](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631379) | 待补 |
| 2024 | VLSI | H.-S. Philip Wong | First Experimental Demonstration of Hybrid Gain Cell Memory with Si PMOS and ITO FET for High-speed On-chip Memory | [10.1109/vlsitechnologyandcir46783.2024.10631344](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631344) | 待补 |
| 2024 | VLSI | H.-S. Philip Wong | High Performance Transistor of Aligned Carbon Nanotubes in a Nanosheet Structure | [10.1109/vlsitechnologyandcir46783.2024.10631464](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631464) | 待补 |
| 2024 | VLSI | H.-S. Philip Wong | On the Extreme Scaling of Transistors with Monolayer MOS2 Channel | [10.1109/vlsitechnologyandcir46783.2024.10631401](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631401) | 待补 |
| 2024 | VLSI | H.-S. Philip Wong | Positive Bias Stress Measurement Guideline and Band Analysis for Evaluating Instability of Oxide Semiconductor Transistors | [10.1109/vlsitechnologyandcir46783.2024.10631369](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631369) | 待补 |
| 2023 | DAC | Jason Cong | A Comprehensive Automated Exploration Framework for Systolic Array Designs | [10.1109/dac56929.2023.10248016](https://doi.org/10.1109/dac56929.2023.10248016) | 待补 |
| 2023 | DAC | Sung Kyu Lim | Glass Interposer Integration of Logic and Memory Chiplets: PPA and Power/Signal Integrity Benefits | [10.1109/dac56929.2023.10247949](https://doi.org/10.1109/dac56929.2023.10247949) | 待补 |
| 2023 | DAC | Sung Kyu Lim | INVITED: Design Automation Needs for Monolithic 3D ICs: Accomplishments and Gaps | [10.1109/dac56929.2023.10247666](https://doi.org/10.1109/dac56929.2023.10247666) | 待补 |
| 2023 | DAC | Sung Kyu Lim | RL-CCD: Concurrent Clock and Data Optimization using Attention-Based Self-Supervised Reinforcement Learning | [10.1109/dac56929.2023.10248008](https://doi.org/10.1109/dac56929.2023.10248008) | 待补 |
| 2023 | DAC | Jason Cong | Rubick: A Synthesis Framework for Spatial Architectures via Dataflow Decomposition | [10.1109/dac56929.2023.10247743](https://doi.org/10.1109/dac56929.2023.10247743) | 待补 |
| 2023 | DAC | Jason Cong | Scalable Optimal Layout Synthesis for NISQ Quantum Processors | [10.1109/dac56929.2023.10247760](https://doi.org/10.1109/dac56929.2023.10247760) | 待补 |
| 2023 | EDL | H.-S. Philip Wong, Eric Pop | Effect of Top-Gate Dielectric Deposition on the Performance of Indium Tin Oxide Transistors | [10.1109/led.2023.3265316](https://doi.org/10.1109/led.2023.3265316) | 待补 |
| 2023 | EDL | Eric Pop | High Thermal Conductivity Insulators for Thermal Management in 3D Integrated Circuits | [10.1109/led.2023.3240676](https://doi.org/10.1109/led.2023.3240676) | 待补 |
| 2023 | EDL | Chenming Hu | Single-Crystal Germanium by Elevated-Laser-Liquid-Phase-Epitaxy (ELLPE) Technique for Monolithic 3D ICs | [10.1109/led.2023.3275181](https://doi.org/10.1109/led.2023.3275181) | 待补 |
| 2023 | ICCAD | Sung Kyu Lim | 3DNN-Xplorer: A Machine Learning Framework for Design Space Exploration of Heterogeneous 3D DNN Accelerators | [10.1109/iccad57390.2023.10323675](https://doi.org/10.1109/iccad57390.2023.10323675) | 待补 |
| 2023 | ICCAD | Andrew B. Kahng | An Open-Source Constraints-Driven General Partitioning Multi-Tool for VLSI Physical Design | [10.1109/iccad57390.2023.10323975](https://doi.org/10.1109/iccad57390.2023.10323975) | 待补 |
| 2023 | ICCAD | Andrew B. Kahng | Invited Paper: IEEE CEDA DATC Emerging Foundations in IC Physical Design and MLCAD Research | [10.1109/iccad57390.2023.10323736](https://doi.org/10.1109/iccad57390.2023.10323736) | 待补 |
| 2023 | ICCAD | Andrew B. Kahng | Invited Paper: The Inevitability of AI Infusion Into Design Closure and Signoff | [10.1109/iccad57390.2023.10323684](https://doi.org/10.1109/iccad57390.2023.10323684) | 待补 |
| 2023 | ICCAD | Jason Cong | Robust GNN-Based Representation Learning for HLS | [10.1109/iccad57390.2023.10323853](https://doi.org/10.1109/iccad57390.2023.10323853) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | Barrier Booster for Remote Extension Doping and its DTCO for 1D & 2D FETs | [10.1109/iedm45741.2023.10413727](https://doi.org/10.1109/iedm45741.2023.10413727) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | Gain Cell Memory on Logic Platform – Device Guidelines for Oxide Semiconductor Transistor Materials Development | [10.1109/iedm45741.2023.10413726](https://doi.org/10.1109/iedm45741.2023.10413726) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | High-Endurance MoS<sub>2</sub> FeFET with Operating Voltage Fess Than IV for eNVM in Scaled CMOS Technologies | [10.1109/iedm45741.2023.10413873](https://doi.org/10.1109/iedm45741.2023.10413873) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | High-performance and low parasitic capacitance CNT MOSFET: 1.2 mA/μm at V<sub>DS</sub> of 0.75 V by self-aligned doping in sub-20 nm spacer | [10.1109/iedm45741.2023.10413827](https://doi.org/10.1109/iedm45741.2023.10413827) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | Low N-Type Contact Resistance to Carbon Nanotubes in Highly Scaled Contacts through Dielectric Doping | [10.1109/iedm45741.2023.10413771](https://doi.org/10.1109/iedm45741.2023.10413771) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | Multi-gate FeFET Discriminates Spatiotemporal Pulse Sequences for Dendrocentric Learning | [10.1109/iedm45741.2023.10413707](https://doi.org/10.1109/iedm45741.2023.10413707) | 待补 |
| 2023 | IEDM | H.-S. Philip Wong | Status and Performance of Integration Modules Toward Scaled CMOS with Transition Metal Dichalcogenide Channel | [10.1109/iedm45741.2023.10413779](https://doi.org/10.1109/iedm45741.2023.10413779) | 待补 |
| 2023 | ISCAS | Sung Kyu Lim | A 3D Implementation of Convolutional Neural Network for Fast Inference | [10.1109/iscas46773.2023.10181622](https://doi.org/10.1109/iscas46773.2023.10181622) | 待补 |
| 2023 | JEDS | Chenming Hu | A Comprehensive RF Characterization and Modeling Methodology for the 5nm Technology Node FinFETs | [10.1109/jeds.2023.3298290](https://doi.org/10.1109/jeds.2023.3298290) | 待补 |
| 2023 | Nature Electronics | H.-S. Philip Wong | Complementary carbon nanotube metal–oxide–semiconductor field-effect transistors with localized solid-state extension doping | [10.1038/s41928-023-01047-2](https://doi.org/10.1038/s41928-023-01047-2) | 待补 |
| 2023 | TBioCAS | Jason Cong | FPGA-Based In-Vivo Calcium Image Decoding for Closed-Loop Feedback Applications | [10.1109/tbcas.2023.3268130](https://doi.org/10.1109/tbcas.2023.3268130) | 待补 |
| 2023 | TCAD | Sung Kyu Lim | Parameter Optimization of VLSI Placement Through Deep Reinforcement Learning | [10.1109/tcad.2022.3193647](https://doi.org/10.1109/tcad.2022.3193647) | 待补 |
| 2023 | TCAD | Chenming Hu | Robust Compact Model of High-Voltage MOSFET’s Drift Region | [10.1109/tcad.2022.3172599](https://doi.org/10.1109/tcad.2022.3172599) | 待补 |
| 2023 | TCAD | Sung Kyu Lim | Snap-3D: A Constrained Placement-Driven Physical Design Methodology for High Performance 3-D ICs | [10.1109/tcad.2022.3218763](https://doi.org/10.1109/tcad.2022.3218763) | 待补 |
| 2023 | TCAD | Jason Cong | TARO: Automatic Optimization for Free-Running Kernels in FPGA High-Level Synthesis | [10.1109/tcad.2022.3216544](https://doi.org/10.1109/tcad.2022.3216544) | 待补 |
| 2023 | TCAD | Sung Kyu Lim | Transferable Graph Neural Network-Based Delay-Fault Localization for Monolithic 3-D ICs | [10.1109/tcad.2023.3275532](https://doi.org/10.1109/tcad.2023.3275532) | 待补 |
| 2023 | TED | H.-S. Philip Wong | Ab Initio Computational Screening and Performance Assessment of van der Waals and Semimetallic Contacts to Monolayer WSe<sub>2</sub>P-Type Field-Effect Transistors | [10.1109/ted.2023.3241569](https://doi.org/10.1109/ted.2023.3241569) | 待补 |
| 2023 | TED | Chenming Hu | Compact Modeling of Impact Ionization in High-Voltage Devices | [10.1109/ted.2023.3253101](https://doi.org/10.1109/ted.2023.3253101) | 待补 |
| 2023 | TED | H.-S. Philip Wong | Comprehensive Study of Contact Length Scaling Down to 12 nm With Monolayer MoS <sub>2</sub> Channel Transistors | [10.1109/ted.2023.3330461](https://doi.org/10.1109/ted.2023.3330461) | 待补 |
| 2023 | TED | H.-S. Philip Wong, Eric Pop | Effect of Back-Gate Dielectric on Indium Tin Oxide (ITO) Transistor Performance and Stability | [10.1109/ted.2023.3319300](https://doi.org/10.1109/ted.2023.3319300) | 待补 |
| 2023 | TED | Eric Pop | High Number of Transport Modes: A Requirement for Contact Resistance Reduction to Atomically Thin Semiconductors | [10.1109/ted.2023.3244512](https://doi.org/10.1109/ted.2023.3244512) | 待补 |
| 2023 | TED | Chenming Hu | Neural Network-Based BSIM Transistor Model Framework: Currents, Charges, Variability, and Circuit Simulation | [10.1109/ted.2023.3244901](https://doi.org/10.1109/ted.2023.3244901) | 待补 |
| 2023 | TVLSI | Sung Kyu Lim | Built-In Self-Test of High-Density and Realistic ILV Layouts in Monolithic 3-D ICs | [10.1109/tvlsi.2022.3228850](https://doi.org/10.1109/tvlsi.2022.3228850) | 待补 |
| 2023 | TVLSI | Sung Kyu Lim | On Continuing DNN Accelerator Architecture Scaling Using Tightly Coupled Compute-on-Memory 3-D ICs | [10.1109/tvlsi.2023.3299564](https://doi.org/10.1109/tvlsi.2023.3299564) | 待补 |
| 2023 | VLSI | Eric Pop | Co-designed Capacitive Coupling-Immune Sensing Scheme for Indium-Tin-Oxide (ITO) 2T Gain Cell Operating at Positive Voltage Below 2 V | [10.23919/vlsitechnologyandcir57934.2023.10185433](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185433) | 待补 |
| 2022 | CICC | Jason Cong | StreamGCN: Accelerating Graph Convolutional Networks with Streaming Processing | [10.1109/cicc53496.2022.9772832](https://doi.org/10.1109/cicc53496.2022.9772832) | 待补 |
| 2022 | DAC | Jason Cong | Automated accelerator optimization aided by graph neural networks | [10.1145/3489517.3530409](https://doi.org/10.1145/3489517.3530409) | 待补 |
| 2022 | DAC | Jason Cong | Improving GNN-based accelerator design automation with meta learning | [10.1145/3489517.3530629](https://doi.org/10.1145/3489517.3530629) | 待补 |
| 2022 | DAC | Jason Cong | Serpens | [10.1145/3489517.3530420](https://doi.org/10.1145/3489517.3530420) | 待补 |
| 2022 | EDL | Chenming Hu | A Compact Model of Antiferroelectric Capacitor | [10.1109/led.2021.3135001](https://doi.org/10.1109/led.2021.3135001) | 待补 |
| 2022 | EDL | Chenming Hu | A Compact Model of Ferroelectric Field-Effect Transistor | [10.1109/led.2022.3182141](https://doi.org/10.1109/led.2022.3182141) | 待补 |
| 2022 | EDL | H.-S. Philip Wong | Bandgap Extraction at 10 K to Enable Leakage Control in Carbon Nanotube MOSFETs | [10.1109/led.2022.3141692](https://doi.org/10.1109/led.2022.3141692) | 待补 |
| 2022 | EDL | Chenming Hu | Deep-Learning-Assisted Physics-Driven MOSFET Current-Voltage Modeling | [10.1109/led.2022.3168243](https://doi.org/10.1109/led.2022.3168243) | 待补 |
| 2022 | EDL | H.-S. Philip Wong, Eric Pop | Electro-Thermal Confinement Enables Improved Superlattice Phase Change Memory | [10.1109/led.2021.3133906](https://doi.org/10.1109/led.2021.3133906) | 待补 |
| 2022 | EDL | Chenming Hu | Engineering Hf<sub>0.5</sub>Zr<sub>0.5</sub>O<sub>2</sub> Ferroelectric/Anti- Ferroelectric Phases With Oxygen Vacancy and Interface Energy Achieving High Remanent Polarization and Dielectric Constants | [10.1109/led.2022.3149309](https://doi.org/10.1109/led.2022.3149309) | 待补 |
| 2022 | EDL | Chenming Hu | Fast Read-After-Write and Depolarization Fields in High Endurance n-Type Ferroelectric FETs | [10.1109/led.2022.3163354](https://doi.org/10.1109/led.2022.3163354) | 待补 |
| 2022 | EDL | H.-S. Philip Wong | Impact of Metal Hybridization on Contact Resistance and Leakage Current of Carbon Nanotube Transistors | [10.1109/led.2022.3185991](https://doi.org/10.1109/led.2022.3185991) | 待补 |
| 2022 | EDL | H.-S. Philip Wong, Eric Pop | Understanding Interface-Controlled Resistance Drift in Superlattice Phase Change Memory | [10.1109/led.2022.3203971](https://doi.org/10.1109/led.2022.3203971) | 待补 |
| 2022 | EDL | Chenming Hu | Write Disturb-Free Ferroelectric FETs With Non-Accumulative Switching Dynamics | [10.1109/led.2022.3212330](https://doi.org/10.1109/led.2022.3212330) | 待补 |
| 2022 | ICCAD | Andrew B. Kahng | A Mixed Open-Source and Proprietary EDA Commons for Education and Prototyping | [10.1145/3508352.3561378](https://doi.org/10.1145/3508352.3561378) | 待补 |
| 2022 | ICCAD | Andrew B. Kahng | IEEE CEDA DATC | [10.1145/3508352.3561379](https://doi.org/10.1145/3508352.3561379) | 待补 |
| 2022 | ICCAD | Sung Kyu Lim | On Advancing Physical Design Using Graph Neural Networks | [10.1145/3508352.3561094](https://doi.org/10.1145/3508352.3561094) | 待补 |
| 2022 | ICCAD | Jason Cong | Qubit Mapping for Reconfigurable Atom Arrays | [10.1145/3508352.3549331](https://doi.org/10.1145/3508352.3549331) | 待补 |
| 2022 | ICCAD | Andrew B. Kahng | SpecPart | [10.1145/3508352.3549390](https://doi.org/10.1145/3508352.3549390) | 待补 |
| 2022 | IEDM | Eric Pop | First Demonstration of Dual-Gated Indium Tin Oxide Transistors with Record Drive Current ~2.3 mA/μm at L ≈ 60 nm and V<sub>DS</sub> = 1 V | [10.1109/iedm45625.2022.10019544](https://doi.org/10.1109/iedm45625.2022.10019544) | 待补 |
| 2022 | IEDM | H.-S. Philip Wong | pMOSFET with CVD-grown 2D semiconductor channel enabled by ultra-thin and fab-compatible spacer doping | [10.1109/iedm45625.2022.10019321](https://doi.org/10.1109/iedm45625.2022.10019321) | 待补 |
| 2022 | ISCAS | Jason Cong | Efficient Kernels for Real-Time Position Decoding from In Vivo Calcium Images | [10.1109/iscas48785.2022.9937945](https://doi.org/10.1109/iscas48785.2022.9937945) | 待补 |
| 2022 | Nature Electronics | Eric Pop | How to report and benchmark emerging field-effect transistors | [10.1038/s41928-022-00798-8](https://doi.org/10.1038/s41928-022-00798-8) | 待补 |
| 2022 | TCAD | Sung Kyu Lim | A Clock Tree Prediction and Optimization Framework Using Generative Adversarial Learning | [10.1109/tcad.2021.3122109](https://doi.org/10.1109/tcad.2021.3122109) | 待补 |
| 2022 | TCAD | Sung Kyu Lim | A Machine Learning-Powered Tier Partitioning Methodology for Monolithic 3-D ICs | [10.1109/tcad.2021.3139310](https://doi.org/10.1109/tcad.2021.3139310) | 待补 |
| 2022 | TCAD | Sung Kyu Lim | Design-Aware Partitioning-Based 3-D IC Design Flow With 2-D Commercial Tools | [10.1109/tcad.2021.3065005](https://doi.org/10.1109/tcad.2021.3065005) | 待补 |
| 2022 | TCAD | Andrew B. Kahng | In-Route Pin Access-Driven Placement Refinement for Improved Detailed Routing Convergence | [10.1109/tcad.2021.3066528](https://doi.org/10.1109/tcad.2021.3066528) | 待补 |
| 2022 | TCAD | Andrew B. Kahng | PROBE2.0: A Systematic Framework for Routability Assessment From Technology to Design in Advanced Nodes | [10.1109/tcad.2021.3093015](https://doi.org/10.1109/tcad.2021.3093015) | 待补 |
| 2022 | TCAD | Andrew B. Kahng | TritonRoute-WXL: The Open-Source Router With Integrated DRC Engine | [10.1109/tcad.2021.3079268](https://doi.org/10.1109/tcad.2021.3079268) | 待补 |
| 2022 | TED | Chenming Hu | A Compact Model of Metal–Ferroelectric-Insulator–Semiconductor Tunnel Junction | [10.1109/ted.2021.3130857](https://doi.org/10.1109/ted.2021.3130857) | 待补 |
| 2022 | TED | Chenming Hu | A Compact Model of Nanoscale Ferroelectric Capacitor | [10.1109/ted.2022.3181573](https://doi.org/10.1109/ted.2022.3181573) | 待补 |
| 2022 | TED | Chenming Hu | Critical Importance of Nonuniform Polarization and Fringe Field Effects for Scaled Ferroelectric FinFET Memory | [10.1109/ted.2022.3190252](https://doi.org/10.1109/ted.2022.3190252) | 待补 |
| 2022 | TED | Chenming Hu | Deep Learning-Based BSIM-CMG Parameter Extraction for 10-nm FinFET | [10.1109/ted.2022.3181536](https://doi.org/10.1109/ted.2022.3181536) | 待补 |
| 2022 | TED | H.-S. Philip Wong, Eric Pop | Extended Scale Length Theory for Low-Dimensional Field-Effect Transistors | [10.1109/ted.2022.3190464](https://doi.org/10.1109/ted.2022.3190464) | 待补 |
| 2022 | TED | Chenming Hu | Neural Network-Based and Modeling With High Accuracy and Potential Model Speed <i/> <i/> | [10.1109/ted.2022.3208514](https://doi.org/10.1109/ted.2022.3208514) | 待补 |
| 2022 | TED | Sung Kyu Lim | Performance, Power, and Area of Standard Cells in Sub 3 nm Node Using Buried Power Rail | [10.1109/ted.2021.3138865](https://doi.org/10.1109/ted.2021.3138865) | 待补 |
| 2022 | TVLSI | Sung Kyu Lim | Metal Layer Sharing: A Routing Optimization Technique for Monolithic 3D ICs | [10.1109/tvlsi.2022.3181185](https://doi.org/10.1109/tvlsi.2022.3181185) | 待补 |
| 2022 | VLSI | Eric Pop | First Demonstration of Ge<sub>2</sub>Sb<sub>2</sub>Te<sub>5</sub>-Based Superlattice Phase Change Memory with Low Reset Current Density (~3 MA/cm<sup>2</sup>) and Low Resistance Drift (~0.002 at 105°C) | [10.1109/vlsitechnologyandcir46769.2022.9830348](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830348) | 待补 |
| 2022 | VLSI | Chenming Hu | On the PBTI Reliability of Low EOT Negative Capacitance 1.8 nm HfO <sub>2</sub> -ZrO <sub>2</sub> Superlattice Gate Stack on L <sub>g</sub> =90 nm nFETs | [10.1109/vlsitechnologyandcir46769.2022.9830440](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830440) | 待补 |
| 2022 | VLSI | H.-S. Philip Wong | Perspective on Low-dimensional Channel Materials for Extremely Scaled CMOS | [10.1109/vlsitechnologyandcir46769.2022.9830447](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830447) | 待补 |
| 2022 | VLSI | H.-S. Philip Wong | Wafer-Scale Bi-Assisted Semi-Auto Dry Transfer and Fabrication of High-Performance Monolayer CVD WS<sub>2</sub> Transistor | [10.1109/vlsitechnologyandcir46769.2022.9830376](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830376) | 待补 |
| 2021 | DAC | Sung Kyu Lim | Heterogeneous Monolithic 3D ICs: EDA Solutions, and Power, Performance, Cost Tradeoffs | [10.1109/dac18074.2021.9586246](https://doi.org/10.1109/dac18074.2021.9586246) | 待补 |
| 2021 | DAC | Sung Kyu Lim | Micro-bumping, Hybrid Bonding, or Monolithic? A PPA Study for Heterogeneous 3D IC Options | [10.1109/dac18074.2021.9586229](https://doi.org/10.1109/dac18074.2021.9586229) | 待补 |
| 2021 | DAC | Sung Kyu Lim | RL-Sizer: VLSI Gate Sizing for Timing Optimization using Deep Reinforcement Learning | [10.1109/dac18074.2021.9586138](https://doi.org/10.1109/dac18074.2021.9586138) | 待补 |
| 2021 | EDL | Chenming Hu | Ferroelectric HfO<sub>2</sub> Memory Transistors With High-<i>κ</i> Interfacial Layer and Write Endurance Exceeding 10<sup>10</sup> Cycles | [10.1109/led.2021.3083219](https://doi.org/10.1109/led.2021.3083219) | 待补 |
| 2021 | EDL | H.-S. Philip Wong | Reduced HfO₂ Resistive Memory Variability by Inserting a Thin SnO₂ as Oxygen Stopping Layer | [10.1109/led.2021.3124290](https://doi.org/10.1109/led.2021.3124290) | 待补 |
| 2021 | EDL | Eric Pop | Sub-Nanosecond Pulses Enable Partial Reset for Analog Phase Change Memory | [10.1109/led.2021.3094765](https://doi.org/10.1109/led.2021.3094765) | 待补 |
| 2021 | ICCAD | Andrew B. Kahng | DATC RDF-2021: Design Flow and Beyond ICCAD Special Session Paper | [10.1109/iccad51958.2021.9643553](https://doi.org/10.1109/iccad51958.2021.9643553) | 待补 |
| 2021 | ICCAD | Sung Kyu Lim | Doomed Run Prediction in Physical Design by Exploiting Sequential Flow and Graph Learning | [10.1109/iccad51958.2021.9643435](https://doi.org/10.1109/iccad51958.2021.9643435) | 待补 |
| 2021 | ICCAD | Andrew B. Kahng | METRICS2.1 and Flow Tuning in the IEEE CEDA Robust Design Flow and OpenROAD ICCAD Special Session Paper | [10.1109/iccad51958.2021.9643541](https://doi.org/10.1109/iccad51958.2021.9643541) | 待补 |
| 2021 | ICCAD | Jason Cong | Optimal qubit mapping with simultaneous gate absorption | [10.1109/iccad51958.2021.9643554](https://doi.org/10.1109/iccad51958.2021.9643554) | 待补 |
| 2021 | ICCAD | Sung Kyu Lim | ParaMitE: Mitigating Parasitic CNFETs in the Presence of Unetched CNTs | [10.1109/iccad51958.2021.9643513](https://doi.org/10.1109/iccad51958.2021.9643513) | 待补 |
| 2021 | ICCAD | Sung Kyu Lim | Security Closure of Physical Layouts ICCAD Special Session Paper | [10.1109/iccad51958.2021.9643543](https://doi.org/10.1109/iccad51958.2021.9643543) | 待补 |
| 2021 | ICCAD | Andrew B. Kahng | VeriGOOD-ML: An Open-Source Flow for Automated ML Hardware Synthesis | [10.1109/iccad51958.2021.9643449](https://doi.org/10.1109/iccad51958.2021.9643449) | 待补 |
| 2021 | IEDM | H.-S. Philip Wong | Antimony Semimetal Contact with Enhanced Thermal Stability for High Performance 2D Electronics | [10.1109/iedm19574.2021.9720608](https://doi.org/10.1109/iedm19574.2021.9720608) | 待补 |
| 2021 | IEDM | Chenming Hu | Ge Single-Crystal-Island (Ge-SCI) Technique and BEOL Ge FinFET Switch Arrays on Top of Si Circuits for Monolithic 3D Voltage Regulators | [10.1109/iedm19574.2021.9720512](https://doi.org/10.1109/iedm19574.2021.9720512) | 待补 |
| 2021 | IEDM | Sung Kyu Lim | Monolithic 3D Compute-in-Memory Accelerator with BEOL Transistor based Reconfigurable Interconnect | [10.1109/iedm19574.2021.9720690](https://doi.org/10.1109/iedm19574.2021.9720690) | 待补 |
| 2021 | IEDM | H.-S. Philip Wong, Eric Pop | Sub-200 Ω·µm Alloyed Contacts to Synthetic Monolayer MoS2 | [10.1109/iedm19574.2021.9720609](https://doi.org/10.1109/iedm19574.2021.9720609) | 待补 |
| 2021 | Nature Electronics | Eric Pop | High-performance flexible nanoscale transistors based on transition metal dichalcogenides | [10.1038/s41928-021-00598-6](https://doi.org/10.1038/s41928-021-00598-6) | 待补 |
| 2021 | Nature Electronics | H.-S. Philip Wong | Illusion of large on-chip memory by networked computing chips for neural network inference | [10.1038/s41928-020-00515-3](https://doi.org/10.1038/s41928-020-00515-3) | 待补 |
| 2021 | Nature Electronics | Eric Pop | Transistors based on two-dimensional materials for future integrated circuits | [10.1038/s41928-021-00670-1](https://doi.org/10.1038/s41928-021-00670-1) | 待补 |
| 2021 | TCAD | Andrew B. Kahng | TritonRoute: The Open-Source Detailed Router | [10.1109/tcad.2020.3003234](https://doi.org/10.1109/tcad.2020.3003234) | 待补 |
| 2021 | TCAS-I | Andrea L. Lacaita | A Generalization of the Groszkowski’s Result in Differential Oscillator Topologies | [10.1109/tcsi.2021.3077416](https://doi.org/10.1109/tcsi.2021.3077416) | 待补 |
| 2021 | TED | Chenming Hu | A Compact Model of Polycrystalline Ferroelectric Capacitor | [10.1109/ted.2021.3100814](https://doi.org/10.1109/ted.2021.3100814) | 待补 |
| 2021 | TED | Chenming Hu | Compact Modeling of Temperature Effects in FDSOI and FinFET Devices Down to Cryogenic Temperatures | [10.1109/ted.2021.3097971](https://doi.org/10.1109/ted.2021.3097971) | 待补 |
| 2021 | TED | Chenming Hu | Electric Field-Induced Permittivity Enhancement in Negative-Capacitance FET | [10.1109/ted.2021.3049763](https://doi.org/10.1109/ted.2021.3049763) | 待补 |
| 2021 | TED | Chenming Hu | Energy Storage and Reuse in Negative Capacitance | [10.1109/ted.2021.3055177](https://doi.org/10.1109/ted.2021.3055177) | 待补 |
| 2021 | TED | H.-S. Philip Wong | RADAR: A Fast and Energy-Efficient Programming Technique for Multiple Bits-Per-Cell RRAM Arrays | [10.1109/ted.2021.3097975](https://doi.org/10.1109/ted.2021.3097975) | 待补 |
| 2021 | TED | Chenming Hu | S-Curve Engineering for ON-State Performance Using Anti-Ferroelectric/Ferroelectric Stack Negative-Capacitance FinFET | [10.1109/ted.2021.3099090](https://doi.org/10.1109/ted.2021.3099090) | 待补 |
| 2021 | TED | H.-S. Philip Wong | SAPIENS: A 64-kb RRAM-Based Non-Volatile Associative Memory for One-Shot Learning and Inference at the Edge | [10.1109/ted.2021.3110464](https://doi.org/10.1109/ted.2021.3110464) | 待补 |
| 2021 | TED | Chenming Hu | Single-Crystal Islands (SCI) for Monolithic 3-D and Back-End-of-Line FinFET Circuits | [10.1109/ted.2021.3101180](https://doi.org/10.1109/ted.2021.3101180) | 待补 |
| 2021 | TEMC | Sung Kyu Lim | Worst-Case Eye Analysis of High-Speed Channels Based on Bayesian Optimization | [10.1109/temc.2020.3012960](https://doi.org/10.1109/temc.2020.3012960) | 待补 |
| 2021 | TVLSI | Sung Kyu Lim | Clock Delivery Network Design and Analysis for Interposer-Based 2.5-D Heterogeneous Systems | [10.1109/tvlsi.2021.3058300](https://doi.org/10.1109/tvlsi.2021.3058300) | 待补 |
| 2021 | TVLSI | Andrew B. Kahng | Enhanced Power Delivery Pathfinding for Emerging 3-D Integration Technology | [10.1109/tvlsi.2020.3041665](https://doi.org/10.1109/tvlsi.2020.3041665) | 待补 |
| 2021 | TVLSI | Sung Kyu Lim | Heterogeneous Mixed-Signal Monolithic 3-D In-Memory Computing Using Resistive RAM | [10.1109/tvlsi.2020.3042411](https://doi.org/10.1109/tvlsi.2020.3042411) | 待补 |
| 2021 | TVLSI | Sung Kyu Lim | High-Performance Logic-on-Memory Monolithic 3-D IC Designs for Arm Cortex-A Processors | [10.1109/tvlsi.2021.3073070](https://doi.org/10.1109/tvlsi.2021.3073070) | 待补 |
| 2021 | TVLSI | Sung Kyu Lim | Power Supply Noise-Aware At-Speed Delay Fault Testing of Monolithic 3-D ICs | [10.1109/tvlsi.2021.3108787](https://doi.org/10.1109/tvlsi.2021.3108787) | 待补 |
| 2021 | VLSI | Baoyong Chi, Haikun Jia | A 122-168GHz Radar/Communication Fusion-Mode Transceiver with 30GHz Chirp Bandwidth, 13dBm Psat, and 8.3dBm OP1dB in 28nm CMOS | [10.23919/vlsicircuits52068.2021.9492460](https://doi.org/10.23919/vlsicircuits52068.2021.9492460) | 待补 |
