# 芯谱扩论文覆盖第三圈批次 C（Perrott / Sheikholeslami / Verhelst / Gielen）

日期：2026-12-30。基线 commit fe12fd2（7,653 学者 / 2,946 边 / 2,600 论文）。本批只写 `data/papers_extra_pool3C.csv` 与本文件，未改主表/graph/site，未 commit/push。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 ≥2.5 秒（补充轮 3.5 秒、复核轮 3–12 秒降速），未批量抓 Google Scholar。每位 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
  - Michael H. Perrott：主查询返回 1000，精确匹配 2（末位第 24 位），其中顶会顶刊候选 1。
  - Ali Sheikholeslami：主查询返回 1000，精确匹配 61（末位第 363 位），其中顶会顶刊候选 6。
  - Marian Verhelst：主查询返回 1000，精确匹配 148（末位第 941 位），其中顶会顶刊候选 50。
  - Georges Gielen：主查询返回 1000，精确匹配 141（末位第 292 位），其中顶会顶刊候选 47。
- 召回补充：Verhelst 精确匹配散布至第 941 位，加 `query.container-title` 定向 14 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/ISCAS/A-SSCC/TCAS/TCAD/TVLSI/DATE/DAC/ICCAD/ASP-DAC，rows=300），新增候选 6 篇（ISSCC 定向带出 ESSCIRC/ISCAS/ISSCC/JSSC 各篇、DATE 定向 1 篇）；Gielen 加 container 定向 8 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/ISCAS/TCAS/TCAD）新增候选 1 篇（VLSI cryo-CMOS）；Perrott 精确匹配仅 2 篇（其中 1 篇为同名 Michael A. Perrott 认知科学、非顶会顶刊，未入候选），加 container 定向 9 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/RFIC/ISCAS/A-SSCC/TMTT）+ 变体名 Michael Perrott 查询，新增候选 0；Sheikholeslami 精确匹配多为 IEEE Solid-State Circuits Magazine / OJ-CAS 等口径外 venue，加 container 定向 10 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/ISCAS/RFIC/A-SSCC/TCAS/IEDM）新增候选 0；Gielen 变体名 Georges G. E. Gielen 查询新增候选 0。
- venue 口径：container-title 归一至 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；A-SSCC 优先于 ISSCC，TCAS-II 先于 TCAS-I 判读，VLSI 只认 VLSI Technology and Circuits / Symposium on VLSI Circuits（VLSI-DAT/VLSI-SoC/VLSI Test Symposium/Great Lakes Symposium on VLSI 不计），ESSERC 计 ESSCIRC。
- 目标作者精确匹配（given 首词 + family；Michael Perrott、Georges G.E. Gielen / Georges G. E. Gielen 等变体均有同组合著证据，入 CSV 用 canonical 名 Michael H. Perrott / Georges Gielen）。排除 editorial/tutorial/short-course/keynote/welcome/live demonstration/综述邀请等非研究论文；Invited Paper / Special Research Session 等 proceedings 研究论文保留（同批次 2B 口径）。
- 消歧：Perrott 同名 Michael A. Perrott（认知科学）与 Katherine/Lisa Perrott 等均非目标人，唯一入选篇合著圈为 Ramkaj/Haroun/Murmann，确认目标人；Sheikholeslami 同名热流体/统计等方向作者（M./Mohsen Sheikholeslami 等）均非目标人，入选篇合著圈为多伦多 wireline/annealer 圈（Kashani/Shakiba、Bagherbeik 等）；Verhelst/Gielen 入选篇合著圈均为 KU Leuven/imec MICAS 圈，互为合著入选 5 篇。
- 查重对照：`data/graph.json` papers + `data/papers_extra.csv` + `data/cache/metadata.jsonl`（seed_title/work.title/work.doi），既有 DOI 2,492 个、归一标题 2,872 条（去 ISSCC session 编号前缀）；模糊查重 token 预筛 + difflib ≥0.85（严于批次 A 的 0.90）命中 0。
- topic 按标题关键词：wireline/optical → PLL → sensor/reference → ADC/DAC → power → transceiver/RF → digital/EDA → device → VCO/oscillator → analog/mixed-signal（TED 缺陷模型 1 篇人工改 device）。

## 限流与复核

- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核标题/container/年份/作者顺序：**101/101 全部 200 且与候选一致，0 不一致，待复核 0**（VM 重启前完成 38 篇全一致、checkpoint 随 /tmp 丢失，重启后补复核其余 63 篇全一致）。
- 429 情况：补充轮第 2 个请求遇 429 硬停，冷却约 4.5 分钟、间隔降至 3.5 秒后 42 个补充/变体请求一次完成；逐 DOI 复核多次遇 429（约每 8–18 个请求一次），每次硬停冷却 4–11 分钟、间隔在 3–12 秒间降速续跑，checkpoint 增量落盘不重复已复核 DOI，最终全部完成。未绕限流、未轰炸。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**106 篇**；入选 CSV：**101 篇**。批次内 DOI 无重复，与对照集 DOI/归一标题无重叠。Verhelst 与 Gielen 合著入选 5 篇，故逐学者入选数之和（106）大于入选总数。
- Michael H. Perrott：候选 1，入选 1（venue ISCAS 1；年份 2023 1），剔除 0。
- Ali Sheikholeslami：候选 6，入选 5（venue ESSCIRC 2、VLSI 2、JSSC 1；年份 2026 1、2024 1、2023 2、2022 1），剔除 1。
  - 剔除[非研究:keynote] The Power of Parallelism in Stochastic Search for Global Optimum: Keynote Paper（10.1109/esscirc53450.2021.9567809）
- Marian Verhelst：候选 56，入选 54（venue JSSC 10、DATE 7、ESSCIRC 6、TCAS-I 6、ISCAS 4、ISSCC 4、TCAD 3、DAC 3、VLSI 3、TVLSI 3、ASP-DAC 2、CICC 2、ICCAD 1；年份 2026 16、2025 8、2024 4、2023 14、2022 6、2021 6），剔除 2。
  - 剔除[非研究:综述/邀请（JSSC 18 页 Rooflines 综述）] How to Keep Pushing ML Accelerator Performance? Know Your Rooflines!（10.1109/jssc.2025.3553765）
  - 剔除[非研究:short-course] Short Course: Architecture and Design Approaches to ML Hardware Acceleration: Edge and Mobile Environments（10.1109/isscc49657.2024.11007239）
- Georges Gielen：候选 48，入选 46（venue JSSC 8、TCAD 7、TCAS-I 5、VLSI 5、DATE 4、ESSCIRC 4、DAC 3、ISCAS 3、TED 2、ISSCC 2、TCAS-II 2、ICCAD 1；年份 2026 8、2025 11、2024 7、2023 7、2022 10、2021 3），剔除 2。
  - 剔除[非研究:editorial] Guest Editorial TCAS-I Special Issue on the ESSERC 2024 Conference（10.1109/tcsi.2025.3589034）
  - 剔除[DOI已有] A 70dB SNDR 20MHz-BW VCO-Based CT Sturdy MASH Delta-Sigma Modulator with Robust Quantization Error Extraction（10.1109/iscas58744.2024.10558509）

- venue 分布：JSSC 18、ESSCIRC 12、DATE 11、TCAS-I 11、VLSI 10、TCAD 8、ISCAS 7、DAC 6、ISSCC 5、TVLSI 3、ASP-DAC 2、CICC 2、ICCAD 2、TED 2、TCAS-II 2。
- 年份分布：2026 23、2025 18、2024 12、2023 22、2022 17、2021 9。
- topic 分布：digital/EDA 58、sensor/reference 26、ADC/DAC 6、wireline/optical 5、analog/mixed-signal 3、device 2、power 1。
- 注：Perrott 近年以工业界为主、Sheikholeslami 主力产出多在口径外 venue（SSC Magazine/OJ-CAS 等），故分别仅入选 1 / 5 篇；Verhelst 与 Gielen 为 KU Leuven MICAS 高产圈，合计入选占绝大多数。

## 作者名归一

共 15 处（目标作者变体 + 其他作者批内写法对齐，均有同组合著证据）：
- Georges G. E. Gielen → Georges Gielen（5 处）
- Georges G.E. Gielen → Georges Gielen（4 处）
- Michael Perrott → Michael H. Perrott（1 处）
- Cedric Caron → Cédric Caron（1 处）
- Chris van Hoof → Chris Van Hoof（1 处）
- Nick van Helleputte → Nick Van Helleputte（1 处）
- Josse van Delm → Josse Van Delm（1 处）
- Abdelrahman Ayman → Abdelrahman Ayman Fathallah（1 处）

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | ASP-DAC | Verhelst | Precision-Scalable Microscaling Datapaths with Optimized Reduction Tree for Efficient NPU Integration | [10.1109/asp-dac66049.2026.11420756](https://doi.org/10.1109/asp-dac66049.2026.11420756) | ✓ |
| 2026 | CICC | Verhelst | EinChip: A 4.6/1.5 TOPS/W 6/24b Log-compute Einsum-based Accelerator for Neuro Symbolic AI | [10.1109/cicc65509.2026.11509460](https://doi.org/10.1109/cicc65509.2026.11509460) | ✓ |
| 2026 | CICC | Verhelst | STELLA: A 16nm Spatio-Temporal Elastic Low-Latency CGRA for Multi-Stage Pipelined Applications | [10.1109/cicc65509.2026.11509531](https://doi.org/10.1109/cicc65509.2026.11509531) | ✓ |
| 2026 | DAC | Gielen | Special Research Session: AnAutomate — Towards Full Spec-to-Layout Agentic LLM-aided Analog/Mixed-Signal Design Automation | [10.1145/3770743.3807768](https://doi.org/10.1145/3770743.3807768) | ✓ |
| 2026 | DATE | Verhelst | Torrent : A Distributed DMA for Efficient and Flexible Point-to-Multipoint Data Movement | [10.23919/date69613.2026.11539609](https://doi.org/10.23919/date69613.2026.11539609) | ✓ |
| 2026 | ESSCIRC | Verhelst | A 25-µs/inf Event-driven Graph Neural Network Processor with Spatiotemporal Caching and Spline Convolution for Ultra-low-latency AI at the Edge | [10.1109/esserc71398.2026.11782148](https://doi.org/10.1109/esserc71398.2026.11782148) | ✓ |
| 2026 | ESSCIRC | Sheikholeslami | A Second-order IIR-DFE for a Bandwidth-Limited TIA in a 0.43-pJ/b 8×25-Gb/s/λ Optical Receiver | [10.1109/esserc71398.2026.11781879](https://doi.org/10.1109/esserc71398.2026.11781879) | ✓ |
| 2026 | ESSCIRC | Verhelst | HEMAIA: A 16nm Heterogeneous Multi-Accelerator SoC with Accelerator-Centric Execution | [10.1109/esserc71398.2026.11781945](https://doi.org/10.1109/esserc71398.2026.11781945) | ✓ |
| 2026 | ISCAS | Verhelst | A 16 nm 1.60TOPS/W High Utilization DNN Accelerator with 3D Spatial Data Reuse and Efficient Shared Memory Access | [10.1109/iscas66217.2026.11562048](https://doi.org/10.1109/iscas66217.2026.11562048) | ✓ |
| 2026 | ISSCC | Verhelst | 29.3 A 256-Channel Event-Driven Readout for Solid-State Nanopore Single-Molecule Sensing with 193pArms Noise in a 1MHz Bandwidth | [10.1109/isscc49663.2026.11409180](https://doi.org/10.1109/isscc49663.2026.11409180) | ✓ |
| 2026 | JSSC | Gielen | A 200-MHz-BW 163-dB-FoM VCO-Based MASH 3-1 ΔΣ ADC With All-Pass-Filtering Gm- C Integrator in 16-nm FinFET | [10.1109/jssc.2025.3645444](https://doi.org/10.1109/jssc.2025.3645444) | ✓ |
| 2026 | JSSC | Verhelst | A 256-Channel Solid-State Nanopore Readout Array With 193-pA TIAs and Event Detection at 1-MHz in 65-nm CMOS | [10.1109/jssc.2026.3721767](https://doi.org/10.1109/jssc.2026.3721767) | ✓ |
| 2026 | JSSC | Gielen | A 3072:96 Multiplexed Neural Readout IC With Two-Step Incremental-SAR Conversion and Efficient Bulk-DAC-Based Offset Compensation | [10.1109/jssc.2026.3711437](https://doi.org/10.1109/jssc.2026.3711437) | ✓ |
| 2026 | JSSC | Verhelst | HEMAIA: A 16 nm Heterogeneous Multi-Accelerator SoC With Accelerator-Centric Execution | [10.1109/jssc.2026.3739314](https://doi.org/10.1109/jssc.2026.3739314) | ✓ |
| 2026 | JSSC | Verhelst | SparseCol: A 1320 BTOPS/W Precision-Scalable NPU Exploiting Training-Free Structured Bit-Level Sparsity and Dynamic Dataflow | [10.1109/jssc.2025.3636451](https://doi.org/10.1109/jssc.2025.3636451) | ✓ |
| 2026 | TCAD | Verhelst/Gielen | An Analytical Model for Performance-Carbon Co-Optimization of Edge AI Accelerators | [10.1109/tcad.2025.3602746](https://doi.org/10.1109/tcad.2025.3602746) | ✓ |
| 2026 | TCAD | Gielen | AnaCraft: Duel-Play Probabilistic-Model-Based Reinforcement Learning for Sample-Efficient PVT-Robust Analog Circuit Sizing Optimization | [10.1109/tcad.2025.3582175](https://doi.org/10.1109/tcad.2025.3582175) | ✓ |
| 2026 | TCAD | Gielen | AnaGlyph: Contrastive Representation Learning for a Topology-Aware LLM on Analog Circuit Netlists | [10.1109/tcad.2026.3765885](https://doi.org/10.1109/tcad.2026.3765885) | ✓ |
| 2026 | TCAD | Gielen | ASTRO: Automated Co-Synthesis of Analog/Mixed-Signal Circuit Topology and Sizing Parameters via Hierarchical Deep-RL and Bayesian Optimization | [10.1109/tcad.2026.3749877](https://doi.org/10.1109/tcad.2026.3749877) | ✓ |
| 2026 | TCAD | Verhelst/Gielen | SunPar : An Analytical Design Space Exploration Framework Modeling Performance Uncertainty in Sparse AI Accelerators | [10.1109/tcad.2025.3613662](https://doi.org/10.1109/tcad.2025.3613662) | ✓ |
| 2026 | TCAS-I | Verhelst | FlexiGen : An Automated AI Accelerator Generation Framework With Decoupled-Access-Execute and Dynamic Dataflows | [10.1109/tcsi.2026.3669425](https://doi.org/10.1109/tcsi.2026.3669425) | ✓ |
| 2026 | TCAS-I | Verhelst | HiKV: Hierarchical Importance-Aware KV Cache With Hardware Acceleration for LLM Decoding | [10.1109/tcsi.2026.3716602](https://doi.org/10.1109/tcsi.2026.3716602) | ✓ |
| 2026 | TCAS-I | Verhelst | LogSumExp: Efficient Approximate Logarithm Acceleration for Embedded Tractable Probabilistic Reasoning | [10.1109/tcsi.2025.3613975](https://doi.org/10.1109/tcsi.2025.3613975) | ✓ |
| 2025 | ASP-DAC | Verhelst | OpenGeMM: A Highly-Efficient GeMM Accelerator Generator with Lightweight RISC-V Control and Tight Memory Coupling | [10.1145/3658617.3697652](https://doi.org/10.1145/3658617.3697652) | ✓ |
| 2025 | DAC | Verhelst | DataMaestro: A Versatile and Efficient Data Streaming Engine Bringing Decoupled Memory Access To Dataflow Accelerators | [10.1109/dac63849.2025.11133141](https://doi.org/10.1109/dac63849.2025.11133141) | ✓ |
| 2025 | DAC | Gielen | Graph-Guided Transfer Learning to Boost the Efficiency of System-Level Optimization of Analog/Mixed-Signal Circuits | [10.1109/dac63849.2025.11132596](https://doi.org/10.1109/dac63849.2025.11132596) | ✓ |
| 2025 | ICCAD | Gielen | (Invited Paper) AnaFlow: Agentic LLM-based Workflow for Reasoning-Driven Explainable and Sample-Efficient Analog Circuit Sizing | [10.1109/iccad66269.2025.11240818](https://doi.org/10.1109/iccad66269.2025.11240818) | ✓ |
| 2025 | ISCAS | Verhelst | 3D IGZO Charge-Coupled Memory DTCO & STCO Analysis for Compute-near-Memory Applications | [10.1109/iscas56072.2025.11043541](https://doi.org/10.1109/iscas56072.2025.11043541) | ✓ |
| 2025 | ISCAS | Gielen | A Digital Jitter Correction Technique For High-Speed ADC-Based Communication Links | [10.1109/iscas56072.2025.11043547](https://doi.org/10.1109/iscas56072.2025.11043547) | ✓ |
| 2025 | ISCAS | Verhelst/Gielen | CIPL: A Fast and Low-Power Level Shifter for Wide-Range Voltage Conversion | [10.1109/iscas56072.2025.11043669](https://doi.org/10.1109/iscas56072.2025.11043669) | ✓ |
| 2025 | ISCAS | Gielen | DERMIS: Toward a Fully-Integrated Large-Area High-Resolution Tactile Slip Sensing Solution | [10.1109/iscas56072.2025.11043712](https://doi.org/10.1109/iscas56072.2025.11043712) | ✓ |
| 2025 | JSSC | Gielen | A 376- μ W per-Channel, Drift-Tolerant Translocation Recording Frontend With Event Detection for Nanopore Sensor Arrays | [10.1109/jssc.2025.3570935](https://doi.org/10.1109/jssc.2025.3570935) | ✓ |
| 2025 | JSSC | Verhelst | AIA: A Customized Multi-Core RISC-V SoC for Discrete Sampling Workloads in 16 nm | [10.1109/jssc.2025.3561880](https://doi.org/10.1109/jssc.2025.3561880) | ✓ |
| 2025 | JSSC | Verhelst | HUNBN, a 16-nm Digital In-Memory-Compute SoC for Edge CNN Application Achieving 24 TOPs/W (4b) at System Level | [10.1109/jssc.2025.3557967](https://doi.org/10.1109/jssc.2025.3557967) | ✓ |
| 2025 | TCAD | Verhelst | MATCH: Model-Aware TVM-Based Compilation for Heterogeneous Edge Devices | [10.1109/tcad.2025.3556967](https://doi.org/10.1109/tcad.2025.3556967) | ✓ |
| 2025 | TCAS-I | Gielen | A Fully-Integrated Many-Electrodes Pulsed-Voltage Control Architecture for Arbitrary-Waveform Neural Stimulation With High Energy Efficiency | [10.1109/tcsi.2025.3555895](https://doi.org/10.1109/tcsi.2025.3555895) | ✓ |
| 2025 | TCAS-I | Gielen | FREYA: A 0.023-mm²/Channel, 20.8- μW/Channel, Event-Driven 8-Channel SoC for Spiking End-to-End Sensing of Time-Sparse Biosignals | [10.1109/tcsi.2024.3504264](https://doi.org/10.1109/tcsi.2024.3504264) | ✓ |
| 2025 | TED | Gielen | Toward Wafer-Scale Screening of Spin Qubits: A Room-Temperature-Aware Single-Electron Transistor Design | [10.1109/ted.2025.3578553](https://doi.org/10.1109/ted.2025.3578553) | ✓ |
| 2025 | VLSI | Verhelst | A 16NM 550-1320 BTOPS/W NPU Exploiting Training-Free Structured Bit-Level Sparsity and Dynamic Dataflow Processing | [10.23919/vlsitechnologyandcir65189.2025.11074933](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074933) | ✓ |
| 2025 | VLSI | Gielen | An Active Silicon Perforated Mea for Seamless 3D Organoid Interfacing with Low-Noise, Scalable Multimodal Electrophysiology | [10.23919/vlsitechnologyandcir65189.2025.11075224](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075224) | ✓ |
| 2025 | VLSI | Gielen | DERMIS: A Flexible Fully-Integrated $\mathbf{6 0 0} \bm{\mu} \mathbf{m}$-Resolution Per-Taxel Slip-to-Spikes Tactile Sensor Readout on A-IGZO TFT for Large-Area High-Density Electronic Skins | [10.23919/vlsitechnologyandcir65189.2025.11074978](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074978) | ✓ |
| 2024 | DAC | Gielen | Using Probabilistic Model Rollouts to Boost the Sample Efficiency of Reinforcement Learning for Automated Analog Circuit Sizing | [10.1145/3649329.3657335](https://doi.org/10.1145/3649329.3657335) | ✓ |
| 2024 | DATE | Gielen | Self-Learning and Transfer Across Topologies of Constraints for Analog / Mixed-Signal Circuit Layout Synthesis | [10.23919/date58400.2024.10546850](https://doi.org/10.23919/date58400.2024.10546850) | ✓ |
| 2024 | DATE | Verhelst | TreeGRNG: Binary Tree Gaussian Random Number Generator for Efficient Probabilistic AI Hardware | [10.23919/date58400.2024.10546516](https://doi.org/10.23919/date58400.2024.10546516) | ✓ |
| 2024 | ESSCIRC | Gielen | A 170mV-to-1.8V Input Voltage Range DC-DC Boost Converter Using a 100nH Air-coil with Sub-μA Quiescent Current | [10.1109/esserc62670.2024.10719585](https://doi.org/10.1109/esserc62670.2024.10719585) | ✓ |
| 2024 | ESSCIRC | Gielen | A 376μW per-channel, Drift-tolerant Translocation Recording Frontend with Event Detection for Nanopore Sensor Arrays | [10.1109/esserc62670.2024.10719545](https://doi.org/10.1109/esserc62670.2024.10719545) | ✓ |
| 2024 | ESSCIRC | Verhelst | AIA: A 16nm Multicore SoC for Approximate Inference Acceleration Exploiting Non-normalized Knuth-Yao Sampling and Inter-Core Register Sharing | [10.1109/esserc62670.2024.10719485](https://doi.org/10.1109/esserc62670.2024.10719485) | ✓ |
| 2024 | ESSCIRC | Gielen | Detectability limits of single proteins with nanopore-based voltage and ionic-current sensing | [10.1109/esserc62670.2024.10719530](https://doi.org/10.1109/esserc62670.2024.10719530) | ✓ |
| 2024 | ESSCIRC | Verhelst | HUNBN, a 1.77MB Digital In-Memory-Compute SoC for edge applications achieving 126 TOPs/W (4b) at macro level and 24 TOPs/W at SoC level. | [10.1109/esserc62670.2024.10719477](https://doi.org/10.1109/esserc62670.2024.10719477) | ✓ |
| 2024 | ISCAS | Verhelst | Enabling Efficient Hardware Acceleration of Hybrid Vision Transformer (ViT) Networks at the Edge | [10.1109/iscas58744.2024.10558587](https://doi.org/10.1109/iscas58744.2024.10558587) | ✓ |
| 2024 | JSSC | Sheikholeslami | A Low-Power High-BW PAM4 VCSEL Driver With Three-Tap FFE in 12-nm CMOS FinFET Process | [10.1109/jssc.2024.3384936](https://doi.org/10.1109/jssc.2024.3384936) | ✓ |
| 2024 | JSSC | Gielen | Analysis and Design of a 10.4-ENOB 0.92–5.38-μW Event-Driven Level-Crossing ADC With Adaptive Clocking for Time-Sparse Edge Applications | [10.1109/jssc.2024.3373553](https://doi.org/10.1109/jssc.2024.3373553) | ✓ |
| 2024 | VLSI | Gielen | A 3072-Channel Neural Readout IC with Multiplexed Two-Step Incremental-SAR Conversion and Bulk-DAC-Based EDO Compensation in 22nm FDSOI | [10.1109/vlsitechnologyandcir46783.2024.10631524](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631524) | ✓ |
| 2023 | DAC | Verhelst | HTVM: Efficient Neural Network Deployment On Heterogeneous TinyML Platforms | [10.1109/dac56929.2023.10247664](https://doi.org/10.1109/dac56929.2023.10247664) | ✓ |
| 2023 | DAC | Verhelst | PATRONoC: Parallel AXI Transport Reducing Overhead for Networks-on-Chip targeting Multi-Accelerator DNN Platforms at the Edge | [10.1109/dac56929.2023.10247800](https://doi.org/10.1109/dac56929.2023.10247800) | ✓ |
| 2023 | DATE | Gielen | End-to-End Optimization of High-Density e-Skin Design: From Spiking Taxel Readout to Texture Classification | [10.23919/date56975.2023.10137077](https://doi.org/10.23919/date56975.2023.10137077) | ✓ |
| 2023 | DATE | Verhelst | Genetic Algorithm-based Framework for Layer-Fused Scheduling of Multiple DNNs on Multi-core Systems | [10.23919/date56975.2023.10137070](https://doi.org/10.23919/date56975.2023.10137070) | ✓ |
| 2023 | DATE | Verhelst | PetaOps/W edge-AI $\mu$ Processors: Myth or reality? | [10.23919/date56975.2023.10136926](https://doi.org/10.23919/date56975.2023.10136926) | ✓ |
| 2023 | DATE | Verhelst | Real-Time Acoustic Perception for Automotive Applications | [10.23919/date56975.2023.10137209](https://doi.org/10.23919/date56975.2023.10137209) | ✓ |
| 2023 | ESSCIRC | Sheikholeslami | A 0.82pJ/b 50Gb/s PAM4 VCSEL Driver with 3-Tap Asymmetric FFE in 12nm CMOS FinFET Process | [10.1109/esscirc59616.2023.10268813](https://doi.org/10.1109/esscirc59616.2023.10268813) | ✓ |
| 2023 | ESSCIRC | Verhelst | A 16nm 128kB high-density fully digital In Memory Compute macro with reverse SRAM pre-charge achieving 0.36TOPs/mm2, 256kB/mm2 and 23. 8TOPs/W | [10.1109/esscirc59616.2023.10268774](https://doi.org/10.1109/esscirc59616.2023.10268774) | ✓ |
| 2023 | ICCAD | Verhelst | Analog or Digital In-Memory Computing? Benchmarking Through Quantitative Modeling | [10.1109/iccad57390.2023.10323763](https://doi.org/10.1109/iccad57390.2023.10323763) | ✓ |
| 2023 | ISCAS | Perrott | High-Linearity High-Bandwidth (>20GHz) T&H Front Ends Using Active Bootstrapping and Heterogeneous SiGe/CMOS Circuit Co-Design | [10.1109/iscas46773.2023.10181490](https://doi.org/10.1109/iscas46773.2023.10181490) | ✓ |
| 2023 | ISSCC | Verhelst/Gielen | A 384-Channel Online-Spike-Sorting IC Using Unsupervised Geo-OSort Clustering and Achieving 0.0013mm2/Ch and $1.78\mu \text{W/ch}$ | [10.1109/isscc42615.2023.10067264](https://doi.org/10.1109/isscc42615.2023.10067264) | ✓ |
| 2023 | JSSC | Verhelst/Gielen | An Online-Spike-Sorting IC Using Unsupervised Geometry-Aware OSort Clustering for Efficient Embedded Neural-Signal Processing | [10.1109/jssc.2023.3303675](https://doi.org/10.1109/jssc.2023.3303675) | ✓ |
| 2023 | JSSC | Verhelst | DepFiN: A 12-nm Depth-First, High-Resolution CNN Processor for IO-Efficient Inference | [10.1109/jssc.2022.3210591](https://doi.org/10.1109/jssc.2022.3210591) | ✓ |
| 2023 | JSSC | Verhelst | DIANA: An End-to-End Hybrid DIgital and ANAlog Neural Network SoC for the Edge | [10.1109/jssc.2022.3214064](https://doi.org/10.1109/jssc.2022.3214064) | ✓ |
| 2023 | JSSC | Verhelst | TinyVers: A Tiny Versatile System-on-Chip With State-Retentive eMRAM for ML Inference at the Extreme Edge | [10.1109/jssc.2023.3236566](https://doi.org/10.1109/jssc.2023.3236566) | ✓ |
| 2023 | TCAD | Gielen | Boosting Latent Defect Coverage in Automotive Mixed-Signal ICs Using SVM Classifiers | [10.1109/tcad.2023.3244892](https://doi.org/10.1109/tcad.2023.3244892) | ✓ |
| 2023 | TCAS-I | Verhelst | A 96-Channel 40nm CMOS Potentiostat for Parallel Experiments on Microbial Electrochemical Systems | [10.1109/tcsi.2022.3214470](https://doi.org/10.1109/tcsi.2022.3214470) | ✓ |
| 2023 | TCAS-I | Gielen | High-Throughput Nanopore-FET Array Readout IC With 5-MHz Bandwidth and Background Offset/Drift Calibration | [10.1109/tcsi.2023.3311145](https://doi.org/10.1109/tcsi.2023.3311145) | ✓ |
| 2023 | TCAS-II | Gielen | Delay Cell for Highly-Linear Current-Controlled Oscillator-Based Analog-to-Digital Conversion | [10.1109/tcsii.2023.3267432](https://doi.org/10.1109/tcsii.2023.3267432) | ✓ |
| 2023 | TVLSI | Verhelst | COAC: Cross-Layer Optimization of Accelerator Configurability for Efficient CNN Processing | [10.1109/tvlsi.2023.3268084](https://doi.org/10.1109/tvlsi.2023.3268084) | ✓ |
| 2023 | VLSI | Sheikholeslami | A 0.32pJ/b 90Gbps PAM4 Optical Receiver Front-End with Automatic Gain Control in 12nm CMOS FinFET | [10.23919/vlsitechnologyandcir57934.2023.10185378](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185378) | ✓ |
| 2023 | VLSI | Gielen | A Fingertip-Mimicking 12×16 200μm-Resolution e-skin Taxel Readout Chip with per-Taxel Spiking Readout and Embedded Receptive Field Processing | [10.23919/vlsitechnologyandcir57934.2023.10185346](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185346) | ✓ |
| 2022 | DATE | Verhelst | A Uniform Latency Model for DNN Accelerators with Diverse Architectures and Dataflows | [10.23919/date54114.2022.9774728](https://doi.org/10.23919/date54114.2022.9774728) | ✓ |
| 2022 | DATE | Verhelst | Discrete Samplers for Approximate Inference in Probabilistic Machine Learning | [10.23919/date54114.2022.9774623](https://doi.org/10.23919/date54114.2022.9774623) | ✓ |
| 2022 | DATE | Gielen | EffiCSense: an Architectural Pathfinding Framework for Energy-Constrained Sensor Applications | [10.23919/date54114.2022.9774500](https://doi.org/10.23919/date54114.2022.9774500) | ✓ |
| 2022 | ESSCIRC | Gielen | A 10.4-ENOB 0.92-5.38 μW Event-Driven Level-Crossing ADC with Adaptive Clocking for Time-Sparse Edge Applications | [10.1109/esscirc55480.2022.9911506](https://doi.org/10.1109/esscirc55480.2022.9911506) | ✓ |
| 2022 | ISSCC | Gielen | A 256-Channel Actively-Multiplexed µECoG Implant with Column-Parallel Incremental $\Delta\Sigma$ ADCs Employing Bulk-DACs in 22-nm FDSOI Technology | [10.1109/isscc42614.2022.9731630](https://doi.org/10.1109/isscc42614.2022.9731630) | ✓ |
| 2022 | ISSCC | Verhelst | DIANA: An End-to-End Energy-Efficient Digital and ANAlog Hybrid Neural Network SoC | [10.1109/isscc42614.2022.9731716](https://doi.org/10.1109/isscc42614.2022.9731716) | ✓ |
| 2022 | JSSC | Gielen | A 96.9-dB-Resolution 109-μW Second-Order Robust Closed-Loop VCO-Based Sensor Interface for Multiplexed Single-Ended Resistance Readout in 180-nm CMOS | [10.1109/jssc.2022.3163284](https://doi.org/10.1109/jssc.2022.3163284) | ✓ |
| 2022 | JSSC | Gielen | Actively Multiplexed μECoG Brain Implant System With Incremental-ΔΣ ADCs Employing Bulk-DACs | [10.1109/jssc.2022.3201704](https://doi.org/10.1109/jssc.2022.3201704) | ✓ |
| 2022 | JSSC | Verhelst | DPU: DAG Processing Unit for Irregular Graphs With Precision-Scalable Posit Arithmetic in 28 nm | [10.1109/jssc.2021.3134897](https://doi.org/10.1109/jssc.2021.3134897) | ✓ |
| 2022 | TCAD | Gielen | DDtM: Increasing Latent Defect Detection in Analog/Mixed-Signal ICs Using the Difference in Distance to Mean Value | [10.1109/tcad.2021.3139311](https://doi.org/10.1109/tcad.2021.3139311) | ✓ |
| 2022 | TCAS-I | Gielen | Methodology for Readout and Ring Oscillator Optimization Toward Energy-Efficient VCO-Based ADCs | [10.1109/tcsi.2021.3129919](https://doi.org/10.1109/tcsi.2021.3129919) | ✓ |
| 2022 | TCAS-I | Verhelst | Taxonomy and Benchmarking of Precision-Scalable MAC Arrays Under Enhanced DNN Dataflow Representation | [10.1109/tcsi.2022.3141519](https://doi.org/10.1109/tcsi.2022.3141519) | ✓ |
| 2022 | TCAS-II | Gielen | A Compact, Low-Power Analog Front-End With Event-Driven Input Biasing for High-Density Neural Recording in 22-nm FDSOI | [10.1109/tcsii.2021.3111257](https://doi.org/10.1109/tcsii.2021.3111257) | ✓ |
| 2022 | TED | Gielen | Experimental Validation of a Compact Pinhole Latent Defect Model for MOS Transistors | [10.1109/ted.2022.3191990](https://doi.org/10.1109/ted.2022.3191990) | ✓ |
| 2022 | VLSI | Sheikholeslami | MAQO: A Scalable Many-Core Annealer for Quadratic Optimization | [10.1109/vlsitechnologyandcir46769.2022.9830468](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830468) | ✓ |
| 2022 | VLSI | Gielen | Scalable 1.4 μW cryo-CMOS SP4T multiplexer operating at 10 mK for high-fidelity superconducting qubit measurements | [10.1109/vlsitechnologyandcir46769.2022.9830396](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830396) | ✓ |
| 2022 | VLSI | Verhelst | TinyVers: A 0.8-17 TOPS/W, 1.7 μW-20 mW, Tiny Versatile System-on-chip with State-Retentive eMRAM for Machine Learning Inference at the Extreme Edge | [10.1109/vlsitechnologyandcir46769.2022.9830409](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830409) | ✓ |
| 2021 | DATE | Gielen | Circuit models for the co-simulation of superconducting quantum computing systems | [10.23919/date51398.2021.9474086](https://doi.org/10.23919/date51398.2021.9474086) | ✓ |
| 2021 | ESSCIRC | Verhelst | A 96-channel 40nm CMOS Fully-Integrated Potentiostat for Electrochemical Monitoring | [10.1109/esscirc53450.2021.9567858](https://doi.org/10.1109/esscirc53450.2021.9567858) | ✓ |
| 2021 | ISSCC | Verhelst | 9.4 PIU: A 248GOPS/W Stream-Based Processor for Irregular Probabilistic Inference Networks Using Precision-Scalable Posit Arithmetic in 28nm | [10.1109/isscc42613.2021.9366061](https://doi.org/10.1109/isscc42613.2021.9366061) | ✓ |
| 2021 | JSSC | Gielen | A 0-dB STF-Peaking 85-MHz BW 74.4-dB SNDR CT ΔΣ ADC With Unary-Approximating DAC Calibration in 28-nm CMOS | [10.1109/jssc.2020.3005817](https://doi.org/10.1109/jssc.2020.3005817) | ✓ |
| 2021 | TCAS-I | Verhelst | A Scalable 128-Channel, Time-Multiplexed Potentiostat for Parallel Electrochemical Experiments | [10.1109/tcsi.2020.3048740](https://doi.org/10.1109/tcsi.2020.3048740) | ✓ |
| 2021 | TCAS-I | Gielen | Analysis and Comparison of Readout Architectures and Analog-to-Digital Converters for 3D-Stacked CMOS Image Sensors | [10.1109/tcsi.2021.3085027](https://doi.org/10.1109/tcsi.2021.3085027) | ✓ |
| 2021 | TVLSI | Verhelst | Efficient Execution of Temporal Convolutional Networks for Embedded Keyword Spotting | [10.1109/tvlsi.2021.3120189](https://doi.org/10.1109/tvlsi.2021.3120189) | ✓ |
| 2021 | TVLSI | Verhelst | High-Utilization, High-Flexibility Depth-First CNN Coprocessor for Image Pixel Processing on FPGA | [10.1109/tvlsi.2020.3046125](https://doi.org/10.1109/tvlsi.2020.3046125) | ✓ |
| 2021 | VLSI | Verhelst | DepFiN: A 12nm, 3.8TOPs depth-first CNN processor for high res. image processing | [10.23919/vlsicircuits52068.2021.9492338](https://doi.org/10.23919/vlsicircuits52068.2021.9492338) | ✓ |
