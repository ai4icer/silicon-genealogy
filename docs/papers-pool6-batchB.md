# 芯谱论文覆盖第六圈批次B（Cho / Sim / Marculescu / Yuan Xie / Lei He / Vivek De）

日期：2026-12-31。基线 commit 1655045。本批只写 `data/papers_extra_pool6B.csv` 与本文件，未改主表/graph/site，未 commit/push。

> **部分完成警告（合并前必读）**：Crossref 请求在第 47 个请求（Lei He 的 TVLSI 定向补召回）返回 HTTP 429，按硬停规则立即停止、未重试、未换端点、未降速续跑。因此：Cho / Sim / Marculescu / Yuan Xie 四人主查询+定向补召回完成；**Lei He 主查询完成、定向仅完成 DAC/ICCAD/DATE/TCAD 4 组，TVLSI/ASP-DAC/TPDS/ISCAS 4 组未查**；**Vivek De 主查询未发出**，入选 1 篇为其他学者查询顺带召回且经 Intel 合著圈确证（不代表其 2021–2026 仅 1 篇）。逐 DOI 复核因硬停未做，151 篇全部标「待」。另：Yuan Xie / Lei He 为高同名，Crossref 相关性排序 rows=1000/300 截断风险高（Yuan Xie 入选年份缺 2024/2026、Lei He 入选仅 2024–2026、Marculescu 仅 2 篇，均疑召回不全），补跑清单见文末，合并入主表前应先补完未查学者/组别与逐 DOI 复核。

## 方法

- Crossref `api.crossref.org/works` 顺序查询、请求间隔 ≥4.5 秒（≥4.2 秒口径），未并行；全部请求带 polite-pool mailto 参数且 User-Agent 含 mailto。每位先 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；再按易漏 venue 做 `query.author` + `query.container-title` 定向补召回 rows=300（Cho JSSC/ISSCC/CICC/ESSCIRC/A-SSCC/TCAS-I/TCAS-II/SSCL/ISCAS/VLSI；Sim JSSC/ISSCC/CICC/ESSCIRC/A-SSCC/TCAS-II/SSCL/VLSI/ISCAS；Marculescu DAC/ICCAD/DATE/TCAD/TVLSI/ASP-DAC/TPDS/TSE/ISCAS；Yuan Xie DAC/ICCAD/DATE/TCAD/TVLSI/ASP-DAC/TPDS/ISCAS/VLSI；Lei He DAC/ICCAD/DATE/TCAD 完成、TVLSI 触发 429、ASP-DAC/TPDS/ISCAS 未查；Vivek De 计划 JSSC/ISSCC/VLSI/CICC/ESSCIRC/TCAS-I/TVLSI/ISCAS 全部未查）。实际成功 46 请求（主查询 5 + 定向 41），第 47 请求 429 硬停。
- venue 口径：`docs/data-model.md` 六档中 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions 识别段（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）。T5/T6 不入：本批 TCSVT（Transactions on Circuits and Systems for Video Technology，不在 T1–T4/专题识别段内）7 篇按 T5 剔除。container-title 归一时 A-SSCC 优先于 ISSCC、ASP-DAC 优先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TBioCAS 只认期刊；另防 IEDM 缩写误判（Informatisation Economic Development and Management 会议同缩写 IEDM，1 篇剔除）。
- 年份取 published-print（无则 published/online/issued），限 2021–2026。目标作者精确匹配（given+family；Cho 认 SeongHwan/Seonghwan/Seong-Hwan，Sim 认 Jae-Yoon/Jae Yoon，入 CSV 用图内 canonical SeongHwan Cho / Jae-Yoon Sim，其余用全名）。排除 editorial/Introduction to Special Section/correction/CAD contest 题面等非研究条目；invited 研究论文与 DAC Late Breaking Results 按先例保留（本批 1 篇 LBR 已在主表、查重剔除）。
- 消歧逐篇核机构署名+合著圈（严核同名）：Cho 须 KAIST 署名或 KAIST 合著圈（Taekwang Jang/Nahmil Koo/Hyojun Kim 等；1 篇 JSSC 署名被误挂 ETH Zürich、合著圈 Yong-Jo Kim/Taekwang Jang 确证保留，该篇已在主表查重剔除）；Sim 须 POSTECH/Pohang 署名或 POSTECH 合著圈，成均馆大学机器人扭矩传感器的 Jae Yoon Sim 同名剔除 2 篇（Sensors Journal 2026、TIE 2022，合著圈 Hyouk Ryeol Choi/Dong-Yeop Seok）；Marculescu 须 UT Austin/CMU 署名；Yuan Xie 须 UCSB/Alibaba DAMO·Hupan/HKUST/清华（Yu Wang 圈）署名或 UCSB/DAMO 合著圈（Ling Liang/Dimin Niu/Yingyan Lin/Yu Wang 等），华东师范大学（计算机视觉）同名剔除 4 篇、广州大学 1 篇、中科院声学所 1 篇，另 TCSVT 4 篇同为华东师大同名且 venue 不在口径内；Lei He 须 UCLA 或 Eastern Institute of Technology（宁波，2024 起与 UCLA 双署名、合著圈 Ting-Jung Lin/Chen Wu/Wei W. Xing）署名或该合著圈确证，中科院计算所同名剔除 2 篇（TCAD 2024、DAC 2021 GCiM）、合肥工业大学 1 篇，另 TCSVT 3 篇为清华车辆学院/湖南科技大学/中南大学同名且 venue 不在口径内；Vivek De 1 篇经 Intel 合著圈（Carlos Tokunaga/Arijit Raychowdhury）确证。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 既有 `data/papers_extra_pool*.csv`（含并行 pool6A）+ `papers_extra_scholar*.csv`：DOI 集合 4,032、归一标题 4,126（去 ISSCC session 编号前缀）。批次内 DOI 无重复；与并行批次的合并去重待合并时再做。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 模型辅助仅作线索，结论以公开元数据核实为准。

## 限流与复核

- 429 情况：**1 次**。前 46 请求全 200（带 mailto 的 polite pool），第 47 请求（Lei He TVLSI 定向）返回 429，随即硬停，未重试、未换端点、未降速续跑；与并行批次共享同一出口是可能原因。
- 逐 DOI 复核 `api.crossref.org/works/{doi}`：**0/151 已复核，151 篇全部待复核**（硬停后未再发请求）。CSV 字段来自 Crossref 检索 API 同一注册库记录（标题/container/年份/作者顺序），evidence_url = DOI 公开页；合并前须补逐 DOI 复核，不一致者剔除。

## 候选 / 剔除 / 入选

- venue 命中 + 目标作者精确匹配候选（唯一 DOI）：**182 篇**；入选 CSV：**151 篇**；剔除 31 篇（已有 10、非研究 3、同名 10、venue 不在口径 7、venue 误判 1）。逐人篇数按合著计，本批无跨目标学者合著，合计与总数一致。
- SeongHwan Cho：候选 43，入选 39（venue JSSC 12、A-SSCC 7、ISSCC 6、VLSI 5、TCAS-I 2、SSCL 2、CICC 1、TCAS-II 1、MWTL 1、TBioCAS 1、ISCAS 1；年份 2021 7、2022 6、2023 7、2024 7、2025 7、2026 5）。剔除已有 3、非研究 1。
- Jae-Yoon Sim：候选 69，入选 65（venue JSSC 12、TCAS-II 11、VLSI 11、ISSCC 8、ESSCIRC 7、TCAS-I 5、TVLSI 5、TBioCAS 2、ASP-DAC 1、SSCL 1、DAC 1、ICCAD 1；年份 2021 5、2022 17、2023 10、2024 6、2025 11、2026 16）。剔除已有 1、非研究 1、同名 2（成均馆扭矩传感器）。
- Diana Marculescu：候选 3，入选 2（venue ISCAS 1、TCAD 1；年份 2022 1、2026 1）。剔除已有 1（DAC 2026）。主查询+9 组定向完成但仅召回 3 篇候选，其产出多在 T1–T4 外 venue（MLSys/NeurIPS/HPCA/MICRO 等不在口径内），召回完整性待补查确认。
- Yuan Xie：候选 39，入选 25（venue TCAD 13、DAC 8、TPDS 3、TCAS-I 1；年份 2021 4、2022 7、2023 8、2025 6）。剔除已有 4、非研究 1（ICCAD CAD Contest 题面）、同名 6、TCSVT 4（同名且 venue 不在口径）。入选缺 2024/2026 年，高同名截断风险高，待机构限定（HKUST/UCSB/DAMO）补查。
- Lei He：候选 27，入选 19（venue DAC 10、TCAD 4、ICCAD 3、ASP-DAC 2；年份 2024 6、2025 3、2026 10）。剔除已有 1、同名 3、TCSVT 3、venue 误判 1（假 IEDM）。定向仅完成 4/8 组，入选仅 2024–2026，2021–2023 UCLA 期产出疑被相关性截断，待补查。
- Vivek De：候选 1，入选 1（venue A-SSCC 1；年份 2021 1）。**主查询未发出**（429 硬停在前）；1 篇为顺带召回、Intel 合著圈确证，覆盖不完整。
- venue 分布：JSSC 24、DAC 19、TCAD 18、VLSI 16、ISSCC 14、TCAS-II 12、TCAS-I 8、A-SSCC 8、ESSCIRC 7、TVLSI 5、ICCAD 4、ASP-DAC 3、TBioCAS 3、TPDS 3、SSCL 3、ISCAS 2、CICC 1、MWTL 1。
- 年份分布：2021 17、2022 31、2023 25、2024 19、2025 27、2026 32。
- topic 分布：digital/EDA 56、sensor/reference 40、analog/mixed-signal 19、transceiver/RF 11、power 6、wireline/optical 5、ADC/DAC 5、PLL 4、VCO/oscillator 3、device 2。

剔除清单：
- 剔除[已有(DOI/归一标题查重命中)] 2026 DAC Can Asymmetric Tile Buffering Be Beneficial?（10.1145/3770743.3804079，Diana Marculescu）
- 剔除[已有(DOI/归一标题查重命中)] 2026 DAC Late Breaking Results: Hybrid-Bonding Architecture with Stage-Aware Mapping for Masked Autoregressive Model Inference（10.1145/3770743.3807731，Yuan Xie）
- 剔除[已有(DOI/归一标题查重命中)] 2026 DAC Mixed-structure Double-sided Redistribution Layer Routing for Glass Interposer-based 5.5D ICs（10.1145/3770743.3804040，Lei He）
- 剔除[venue误判：非IEDM(电子器件会)，为Informatisation Economic Development and Management会议] 2026 IEDM Construction of a Multi-Dimensional Lean Management Model for Provincial Power Grid Enterprises and a Practical Study of Jibei Power Grid（10.2991/978-94-6239-883-2_20，Lei He）
- 剔除[同名剔除：Jae-Yoon Sim:同名：成均馆大学机器人扭矩传感器Jae Yoon Sim] 2026 IEEE Sensors Journal A Compact and High-Stiffness Capacitive Torque Sensor Using Scott–Russell Amplification Mechanism for Robotic Joints（10.1109/jsen.2026.3740061，Jae-Yoon Sim）
- 剔除[同名剔除：Yuan Xie:同名：Yuan Xie: Key Laboratory of Speech Acoustics and Content Understanding, Institute of Acoustics, Beijing, China] 2026 IEEE Sensors Journal A Simplified Reference Sensor-Embedded Low-Noise Fiber-Optic Hydrophone for Improving Deep Learning-Based Underwater Acoustic Perception（10.1109/jsen.2026.3658694，Yuan Xie）
- 剔除[同名剔除：Yuan Xie:同名：Yuan Xie: Guangzhou University] 2026 IEEE Sensors Journal DICAIE-KAN: Small-sample fault diagnosis infusing dual-branch interactive channel attention-based image enhancement and Kolmogorov-Arnold networks（10.1109/jsen.2026.3756729，Yuan Xie）
- 剔除[同名剔除：Lei He:同名：Lei He: Hefei University of Technology] 2026 TCSI BiDepNet: A Bidirectional Enhancement Network for Depression Detection via Facial Expression Analysis（10.1109/tcss.2026.3670016，Lei He）
- 剔除[同名剔除：Yuan Xie:同名：Yuan Xie: School of Computer Science and Technology, East China Normal University, Shanghai, China] 2026 TITS Decoupling 3-D Point Cloud Attributes for Semantic Segmentation via Real-World Prior Exploitation（10.1109/tits.2026.3667155，Yuan Xie）
- 剔除[同名剔除：Yuan Xie:同名：Yuan Xie: East China Normal University] 2026 TKDE Multiplex Network Unsupervised Representation With Adaptive Multi-View Tensor Graph Learning（10.1109/tkde.2026.3717911，Yuan Xie）
- 剔除[已有(DOI/归一标题查重命中)] 2025 ISSCC 19.6 A 60GHz I/Q-Calibrated SSB-Mixer-Based LO with Sub-ns Settling Time and −56dBc Worst-Case Spur Using ILO Filter in 28nm CMOS（10.1109/isscc49661.2025.10904718，SeongHwan Cho）
- 剔除[已有(DOI/归一标题查重命中)] 2025 TCAD Enabling Efficient Sparse Multiplications on GPUs With Heuristic Adaptability（10.1109/tcad.2024.3518413，Yuan Xie）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2025 TCSVT Adaptive Pseudo-Label Purification and Debiasing for Unsupervised Visible-Infrared Person Re-Identification（10.1109/tcsvt.2025.3571976，Yuan Xie）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2025 TCSVT Fusion-Then-Distillation: Toward Cross-Modal Positive Distillation for Domain Adaptive 3D Semantic Segmentation（10.1109/tcsvt.2025.3545971，Yuan Xie）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2025 TCSVT RE-GZSL: Relation Extrapolation for Generalized Zero-Shot Learning（10.1109/tcsvt.2024.3486074，Yuan Xie）
- 剔除[同名剔除：Yuan Xie:同名：Yuan Xie: School of Computer Science and Technology, East China Normal University, Shanghai, China] 2025 TITS GEOcc: Geometrically Enhanced 3D Occupancy Network With Implicit-Explicit Depth Fusion and Contextual Self-Supervision（10.1109/tits.2025.3539627，Yuan Xie）
- 剔除[已有(DOI/归一标题查重命中)] 2024 JSSC A 7.5-GHz Subharmonic Injection-Locked Clock Multiplier Featuring a 120× Multiplying Factor and 92.3-fs RMS Jitter Including Reference Spur（10.1109/jssc.2024.3465436，SeongHwan Cho）
- 剔除[已有(DOI/归一标题查重命中)] 2024 JSSC A Jitter Programmable Digital Bang-Bang PLL Using PVT-Invariant Stochastic Jitter Monitor（10.1109/jssc.2024.3401593，SeongHwan Cho）
- 剔除[同名剔除：Lei He:同名：Lei He: State Key Laboratory of Processors, Institute of Computing Technology, Chinese Academy of Sciences, Beijing, China] 2024 TCAD An Energy-Efficient In-Memory Accelerator for Graph Construction and Updating（10.1109/tcad.2024.3355038，Lei He）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2024 TCSVT FS-Depth: Focal-and-Scale Depth Estimation From a Single Image in Unseen Indoor Scene（10.1109/tcsvt.2024.3411688，Lei He）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2024 TCSVT Iterative Self-Guided Image Filtering（10.1109/tcsvt.2024.3374758，Lei He）
- 剔除[已有(DOI/归一标题查重命中)] 2024 VLSI A $94\text{fs}_{\text{rms}}$-Jitter and −249.3dB FoM 4.0GHz Ring-Oscillator-Based MDLL with Background Calibration of Phase Offset and Injection Slope Mismatch（10.1109/vlsitechnologyandcir46783.2024.10631486，Jae-Yoon Sim）
- 剔除[非研究条目(editorial/correction/contest等)] 2023 JSSC Introduction to the Special Section on the 2022 Asian Solid-State Circuits Conference (A-SSCC)（10.1109/jssc.2023.3295522，SeongHwan Cho）
- 剔除[已有(DOI/归一标题查重命中)] 2023 TCAD MNSIM 2.0: A Behavior-Level Modeling Tool for Processing-In-Memory Architectures（10.1109/tcad.2023.3251696，Yuan Xie）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2023 TCSVT Structure-Preserving Texture Smoothing via Scale-Aware Bilateral Total Variation（10.1109/tcsvt.2022.3214219，Lei He）
- 剔除[非研究条目(editorial/correction/contest等)] 2023 TVLSI Corrections to “Low-Noise Distributed RC Oscillator” [Feb 22 143-152]（10.1109/tvlsi.2022.3229577，Jae-Yoon Sim）
- 剔除[已有(DOI/归一标题查重命中)] 2022 DAC Heuristic adaptability to input dynamics for SpMM on GPUs（10.1145/3489517.3530508，Yuan Xie）
- 剔除[非研究条目(editorial/correction/contest等)] 2022 ICCAD 2022 ICCAD CAD Contest Problem C（10.1145/3508352.3561109，Yuan Xie）
- 剔除[venue不在T1–T4口径(TCSVT为T5)] 2022 TCSVT Dual Mutual Learning for Cross-Modality Person Re-Identification（10.1109/tcsvt.2022.3144775，Yuan Xie）
- 剔除[同名剔除：Jae-Yoon Sim:同名：成均馆扭矩传感器合著圈] 2022 TIE Performance Enhancement of Capacitive-Type Torque Sensor by Using Resonant Circuit（10.1109/tie.2021.3055185，Jae-Yoon Sim）
- 剔除[同名剔除：Lei He:同名：中科院计算所Lei He合著圈] 2021 DAC GCiM: A Near-Data Processing Accelerator for Graph Construction（10.1109/dac18074.2021.9586221，Lei He）

## 补跑清单（429 冷却后）

- Lei He 定向 4 组：TVLSI/ASP-DAC/TPDS/ISCAS；另加机构限定（UCLA/Eastern Institute of Technology）复查 2021–2023。
- Vivek De 主查询 rows=1000 + 定向 8 组：JSSC/ISSCC/VLSI/CICC/ESSCIRC/TCAS-I/TVLSI/ISCAS（须 Intel 署名/合著圈消歧）。
- Yuan Xie 机构限定复查（HKUST/UCSB/Alibaba DAMO），重点 2024/2026；Marculescu 机构限定（UT Austin/CMU）复查召回完整性。
- 本批 151 篇逐 DOI 复核。

## 入选清单（evidence_url = DOI 公开页；复核列：✓ = 逐 DOI 复核通过，待 = 待复核）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | ASP-DAC | Lei He | dLLM-OPU: An FPGA Overlay Processor for Accelerated Diffusion Large Language Models | [10.1109/asp-dac66049.2026.11420284](https://doi.org/10.1109/asp-dac66049.2026.11420284) | 待 |
| 2026 | ASP-DAC | Lei He | VFlow: Discovering Optimal Agentic Workflows for Verilog Generation | [10.1109/asp-dac66049.2026.11420713](https://doi.org/10.1109/asp-dac66049.2026.11420713) | 待 |
| 2026 | CICC | SeongHwan Cho | PersASR: A 2.3-μJ/frame 96.8%-accurate TinyML Automatic Speech Recognition Processor with Data Augmentation-Driven Personalization in 16-nm FinFET | [10.1109/cicc65509.2026.11509499](https://doi.org/10.1109/cicc65509.2026.11509499) | 待 |
| 2026 | DAC | Lei He | From Fluid Dynamics to Chip Design: PDE Foundation Model Address Data Bottleneck in 3D-ICs Thermal Simulation | [10.1145/3770743.3803993](https://doi.org/10.1145/3770743.3803993) | 待 |
| 2026 | DAC | Lei He | LegoTherm: Modular and Reusable Thermal Model for Chiplet-based Heterogeneous Integration | [10.1145/3770743.3803910](https://doi.org/10.1145/3770743.3803910) | 待 |
| 2026 | DAC | Lei He | PCBgen: Self-Evolving LLM Agent for Specification-to-Schematic PCB Design with Parameter Tuning | [10.1145/3770743.3803934](https://doi.org/10.1145/3770743.3803934) | 待 |
| 2026 | DAC | Lei He | PIANO: Physics-Informed Admittance Neural Operator for Fast Power Integrity Analysis in 3D IC | [10.1145/3770743.3804028](https://doi.org/10.1145/3770743.3804028) | 待 |
| 2026 | DAC | Lei He | PowerPath: Internal-Probe-Free Search Interval Reduction for Efficient Statistical Sequential Constraint Characterization | [10.1145/3770743.3803893](https://doi.org/10.1145/3770743.3803893) | 待 |
| 2026 | ESSCIRC | Jae-Yoon Sim | Proactive Supply Management of Digital System by Reinforcement Learning | [10.1109/esserc71398.2026.11782017](https://doi.org/10.1109/esserc71398.2026.11782017) | 待 |
| 2026 | ISCAS | Diana Marculescu | VeriMaAS: Automated Verilog Code Generation with Multi-Agent Reasoning | [10.1109/iscas66217.2026.11562239](https://doi.org/10.1109/iscas66217.2026.11562239) | 待 |
| 2026 | ISSCC | Jae-Yoon Sim | 37.7 A 12.8Gb/s Parallel Receiver with a One-Way Self-Training Scheme for Equalizing ISI and Reflections in Multi-Drop Memory Interfaces | [10.1109/isscc49663.2026.11409228](https://doi.org/10.1109/isscc49663.2026.11409228) | 待 |
| 2026 | ISSCC | Jae-Yoon Sim | A 0.87pJ/b 17Gb/s/pin Parallel Receiver with a Local DQS Recovery for a Supply-Noise-Tolerant DQS Distribution in High-Performance NAND Flash Interfaces | [10.1109/isscc49663.2026.11409032](https://doi.org/10.1109/isscc49663.2026.11409032) | 待 |
| 2026 | JSSC | SeongHwan Cho | A 12-Gb/s Source-Synchronous Single-Ended PAM-4 Transceiver With Background Adaptive Crosstalk Equalization in 28-nm CMOS | [10.1109/jssc.2026.3712021](https://doi.org/10.1109/jssc.2026.3712021) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | A 20-Gb/s/Line Single-Ended Transceiver With Coupling-Balanced Crosstalk-Cancellation for Shield-Less 1.5- <i>μ</i> m-Pitch Interconnect | [10.1109/jssc.2025.3568095](https://doi.org/10.1109/jssc.2025.3568095) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | A 433-MHz Wireless Power and Data Transfer System for Smart Contact Lens With Integrating Receiver Achieving 0.02% Modulation Index | [10.1109/jssc.2026.3656705](https://doi.org/10.1109/jssc.2026.3656705) | 待 |
| 2026 | JSSC | SeongHwan Cho | A 7.5- <i>μ</i> W 35-Keyword End-to-End Keyword Spotting System With Random Augmented On-Chip Training | [10.1109/jssc.2026.3660634](https://doi.org/10.1109/jssc.2026.3660634) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | A 94-fs Jitter and −249.3-dB FoM MDLL With Background Calibration of Injection Phase and Slew-Rate Mismatch | [10.1109/jssc.2025.3648361](https://doi.org/10.1109/jssc.2025.3648361) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | A Cryo-CMOS Qubit State Controller With On-Chip Automated Calibration Engines for LO Quadrature Phase Error and Current-Steering DAC Mismatch | [10.1109/jssc.2026.3747059](https://doi.org/10.1109/jssc.2026.3747059) | 待 |
| 2026 | JSSC | SeongHwan Cho | A Fast-Settling mm-Wave LO With I/Q-Calibrated SSB Mixer and Frequency-Tuned ILO Filter Achieving Sub-ns Settling Time and −56 dBc Spur | [10.1109/jssc.2025.3634591](https://doi.org/10.1109/jssc.2025.3634591) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | A Hybrid BJT–MOS Temperature Sensor With TC Booster Achieving 41-fJ·K <sup>2</sup> Resolution FoM | [10.1109/jssc.2026.3741032](https://doi.org/10.1109/jssc.2026.3741032) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | An <i>R-RC</i> Oscillator Achieving Second-Order Temperature Compensation and Oscillating Independently From the Comparator and Reset Delays | [10.1109/jssc.2025.3587690](https://doi.org/10.1109/jssc.2025.3587690) | 待 |
| 2026 | JSSC | Jae-Yoon Sim | An 8K-Spin Ising Machine IC With Reconfigurable Many-Body Spin Interactions and 1-D Multi-Chip Scalability | [10.1109/jssc.2026.3730399](https://doi.org/10.1109/jssc.2026.3730399) | 待 |
| 2026 | TBioCAS | Jae-Yoon Sim | A VPG-Based Adaptive Windowing PPG Sensor IC for Low-Power Wearable Monitoring | [10.1109/tbcas.2026.3707974](https://doi.org/10.1109/tbcas.2026.3707974) | 待 |
| 2026 | TCAD | Lei He | Automated Recognition and Generation of Abuttable Macros for Analog Layout | [10.1109/tcad.2026.3755984](https://doi.org/10.1109/tcad.2026.3755984) | 待 |
| 2026 | TCAD | Lei He | H <sup>2</sup> -Thermal: High-Resolution Thermal Simulation for Chiplet-based Heterogeneous Integration via Adaptive Hierarchical Modeling | [10.1109/tcad.2026.3713443](https://doi.org/10.1109/tcad.2026.3713443) | 待 |
| 2026 | TCAD | Lei He | HPM-SP: Hierarchical Parasitic Modeling for S-Parameter Prediction in Chiplet Interconnect | [10.1109/tcad.2026.3738030](https://doi.org/10.1109/tcad.2026.3738030) | 待 |
| 2026 | TCAS-I | Jae-Yoon Sim | A 23-Gb/s/line 188-fJ/b Single-Ended Transceiver With Self-Calibrating Coupling-Balanced Crosstalk Cancellation for Ultra-Dense Chiplet Interfaces | [10.1109/tcsi.2026.3724930](https://doi.org/10.1109/tcsi.2026.3724930) | 待 |
| 2026 | TCAS-I | Jae-Yoon Sim | Bayesian Deep-Learning Processor for Real-Time Bio-Applications With Structured Monte Carlo Dropout for High-Volume Sample Generation | [10.1109/tcsi.2026.3682729](https://doi.org/10.1109/tcsi.2026.3682729) | 待 |
| 2026 | TCAS-II | SeongHwan Cho | A Sub-Ranging All-in-One Reference Achieving 8.8 ppm/°C in Voltage and 26.7 ppm/°C in Current From −40 °C to 125 °C | [10.1109/tcsii.2026.3740418](https://doi.org/10.1109/tcsii.2026.3740418) | 待 |
| 2026 | TCAS-II | Jae-Yoon Sim | An Untrimmed Cryogenic Voltage Reference Based on Saturation-to-Linear Transition Achieving 60.3-ppm/K TC and 0.56% Inaccuracy | [10.1109/tcsii.2026.3696631](https://doi.org/10.1109/tcsii.2026.3696631) | 待 |
| 2026 | TVLSI | Jae-Yoon Sim | A Parasitic and Mismatch Tolerant Fully Common-Centroided and Shielded Split-CDAC With Identical Unit Capacitors for SAR-ADC | [10.1109/tvlsi.2025.3619937](https://doi.org/10.1109/tvlsi.2025.3619937) | 待 |
| 2026 | VLSI | Jae-Yoon Sim | A Floating-Inverter Integrator LDO Achieving Near-Zero Line Regulation via Parasitic-Synthesized Supply-Tracking Offset | [10.1109/vlsitechnologyandcir65830.2026.11577588](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577588) | 待 |
| 2025 | A-SSCC | SeongHwan Cho | A 12-Gb/s Source-Synchronous Single-Ended PAM-4 Transceiver with Background Adaptive Crosstalk Equalizer | [10.1109/a-sscc67472.2025.11349600](https://doi.org/10.1109/a-sscc67472.2025.11349600) | 待 |
| 2025 | A-SSCC | SeongHwan Cho | A 3-Bit Offset-Canceled Sense Amplifier Using a Single-Capacitor SAR ADC for 3D DRAM | [10.1109/a-sscc67472.2025.11349640](https://doi.org/10.1109/a-sscc67472.2025.11349640) | 待 |
| 2025 | A-SSCC | SeongHwan Cho | A Dual-Mode Sense Amplifier with Switched-Capacitor Amplification for Bitline Crosstalk Immunity in 3D DRAM | [10.1109/a-sscc67472.2025.11349391](https://doi.org/10.1109/a-sscc67472.2025.11349391) | 待 |
| 2025 | ASP-DAC | Jae-Yoon Sim | PC-Opt: Partition and Conquest-based Optimizer using Multi-Agents for Complex Analog Circuits | [10.1145/3658617.3697603](https://doi.org/10.1145/3658617.3697603) | 待 |
| 2025 | DAC | Lei He | MambaOPU: An FPGA Overlay Processor for State-space-duality-based Mamba Models | [10.1109/dac63849.2025.11132895](https://doi.org/10.1109/dac63849.2025.11132895) | 待 |
| 2025 | DAC | Lei He | NeuralMesh: Neural Network For FEM Mesh Generation in 2.5D/3D Chiplet Thermal Simulation | [10.1109/dac63849.2025.11132601](https://doi.org/10.1109/dac63849.2025.11132601) | 待 |
| 2025 | DAC | Yuan Xie | PHOENIX: Pauli-Based High-Level Optimization Engine for Instruction Execution on NISQ Devices | [10.1109/dac63849.2025.11133028](https://doi.org/10.1109/dac63849.2025.11133028) | 待 |
| 2025 | DAC | Lei He | Self-Attention to Operator Learning-based 3D-IC Thermal Simulation | [10.1109/dac63849.2025.11132988](https://doi.org/10.1109/dac63849.2025.11132988) | 待 |
| 2025 | ESSCIRC | Jae-Yoon Sim | A $20.8 \text{nW}, 41 \text{fJ} \cdot \mathrm{K}^{2}$ Resolution-FoM SAR-Based Temperature Sensor with Temperature Coefficient Amplifier | [10.1109/esserc66193.2025.11214052](https://doi.org/10.1109/esserc66193.2025.11214052) | 待 |
| 2025 | ISSCC | SeongHwan Cho | 37.8 A 13.5µW 35-Keyword End-to-End Keyword Spotting System Featuring Personalized On-Chip Training in 28nm CMOS | [10.1109/isscc49661.2025.10904744](https://doi.org/10.1109/isscc49661.2025.10904744) | 待 |
| 2025 | JSSC | SeongHwan Cho | A Fully Integrated 4:1 DC–DC Converter With Series Transmission and Parallel Reception Through Electromagnetically Coupled Class-D <i>LC</i> Oscillators | [10.1109/jssc.2025.3566479](https://doi.org/10.1109/jssc.2025.3566479) | 待 |
| 2025 | JSSC | Jae-Yoon Sim | A Quantum Controller IC With DRAG Generation in 40-nm Cryo-CMOS for Scalable Superconducting Quantum Computing | [10.1109/jssc.2024.3510032](https://doi.org/10.1109/jssc.2024.3510032) | 待 |
| 2025 | TCAD | Yuan Xie | Klotski v2: Improved DNN Model Orchestration Framework for Dataflow Architecture Accelerators | [10.1109/tcad.2024.3446858](https://doi.org/10.1109/tcad.2024.3446858) | 待 |
| 2025 | TCAD | Yuan Xie | NoCFuzzer: Automating NoC Verification in UVM | [10.1109/tcad.2024.3430195](https://doi.org/10.1109/tcad.2024.3430195) | 待 |
| 2025 | TCAD | Yuan Xie | SAFE: A Scalable Homomorphic Encryption Accelerator for Vertical Federated Learning | [10.1109/tcad.2024.3496836](https://doi.org/10.1109/tcad.2024.3496836) | 待 |
| 2025 | TCAS-I | Jae-Yoon Sim | A 40 nm Cryo-CMOS Homodyne-Demodulation Readout SoC for Superconducting Qubits | [10.1109/tcsi.2024.3518472](https://doi.org/10.1109/tcsi.2024.3518472) | 待 |
| 2025 | TCAS-I | SeongHwan Cho | Energy-Efficient Data Transmitters Achieving Energy Per Bit Beyond <i> CV <sup>2</sup> </i> Limitation | [10.1109/tcsi.2025.3575563](https://doi.org/10.1109/tcsi.2025.3575563) | 待 |
| 2025 | TCAS-II | Jae-Yoon Sim | A 4–400 K CMOS Voltage and Current Reference With Single-Transistor Noise-Suppression Loop | [10.1109/tcsii.2025.3606689](https://doi.org/10.1109/tcsii.2025.3606689) | 待 |
| 2025 | TCAS-II | Jae-Yoon Sim | A 600-V Peak-to-Peak 65-dBc RF Signal Source for Trapped-Ion Quantum Computing | [10.1109/tcsii.2024.3502802](https://doi.org/10.1109/tcsii.2024.3502802) | 待 |
| 2025 | TCAS-II | Jae-Yoon Sim | A Fully Differential Distributed RC Oscillator With a Suppression of Noise and Temperature Sensitivities | [10.1109/tcsii.2025.3574549](https://doi.org/10.1109/tcsii.2025.3574549) | 待 |
| 2025 | TPDS | Yuan Xie | MemTunnel: A CXL-Based Rack-Scale Host Memory Pooling Architecture for Cloud Service | [10.1109/tpds.2025.3598190](https://doi.org/10.1109/tpds.2025.3598190) | 待 |
| 2025 | TPDS | Yuan Xie | Survey on Characterizing and Understanding GNNs From a Computer Architecture Perspective | [10.1109/tpds.2025.3532089](https://doi.org/10.1109/tpds.2025.3532089) | 待 |
| 2025 | TVLSI | Jae-Yoon Sim | A 9.6-nW Wake-Up Timer With <i>RC</i>-Referenced Subharmonic Locking Using Dual Leakage-Based Oscillators | [10.1109/tvlsi.2024.3466850](https://doi.org/10.1109/tvlsi.2024.3466850) | 待 |
| 2025 | VLSI | Jae-Yoon Sim | A 1.7 pJ/bit 10 MHz Calibration-Free PVT Variation and Mismatch Tolerant Latch-Based True Random Number Generator in 4 nm FinFET | [10.23919/vlsitechnologyandcir65189.2025.11075211](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075211) | 待 |
| 2025 | VLSI | Jae-Yoon Sim | A 10.42μW/Ch. PPG Sensor with a Zoomed Sampling Based on Velocity of Blood Flow | [10.23919/vlsitechnologyandcir65189.2025.11074909](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074909) | 待 |
| 2025 | VLSI | SeongHwan Cho | A 12-Gb/s Single-Ended Transmitter with Echo-Canceling FFE for Multi-Drop Bus in 28Nm CMOS | [10.23919/vlsitechnologyandcir65189.2025.11075070](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075070) | 待 |
| 2025 | VLSI | Jae-Yoon Sim | An 8K-Spin Ising Machine IC with Reconfigurable Many-Body Spin Interactions and Limitless Multichip Extension | [10.23919/vlsitechnologyandcir65189.2025.11074989](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074989) | 待 |
| 2024 | A-SSCC | SeongHwan Cho | A Fully Integrated 4:1 DC-DC Converter Using Electromagnetically Coupled Class-D LC Oscillators Achieving 74.5% Peak Efficiency and 0.78W/mm² Peak Power Density | [10.1109/a-sscc60305.2024.10848577](https://doi.org/10.1109/a-sscc60305.2024.10848577) | 待 |
| 2024 | DAC | Lei He | Every Failure Is A Lesson: Utilizing All Failure Samples To Deliver Tuning-Free Efficient Yield Evaluation | [10.1145/3649329.3657381](https://doi.org/10.1145/3649329.3657381) | 待 |
| 2024 | DAC | Lei He | LVF2: A Statistical Timing Model based on Gaussian Mixture for Yield Estimation and Speed Binning | [10.1145/3649329.3655670](https://doi.org/10.1145/3649329.3655670) | 待 |
| 2024 | ESSCIRC | Jae-Yoon Sim | A 0.0102mm<sup>2</sup> 4.62nW Process-Skew and Temperature Compensated Current Reference Operating from –40°C to 125°C with 297ppm/°C | [10.1109/esserc62670.2024.10719531](https://doi.org/10.1109/esserc62670.2024.10719531) | 待 |
| 2024 | ESSCIRC | Jae-Yoon Sim | A 243 KOPS/W Crypto-Processor Supporting Homomorphic Encryption and Post-Quantum Cryptography for IoT Devices | [10.1109/esserc62670.2024.10719565](https://doi.org/10.1109/esserc62670.2024.10719565) | 待 |
| 2024 | ESSCIRC | Jae-Yoon Sim | A Cryo-CMOS 64-Channel Bias Generator IC for Surface Ion Trap | [10.1109/esserc62670.2024.10719474](https://doi.org/10.1109/esserc62670.2024.10719474) | 待 |
| 2024 | ICCAD | Lei He | AESHA: Accelerating Eigen-decomposition-based Sparse Transformer with Hybrid RRAM-SRAM Architecture | [10.1145/3676536.3676660](https://doi.org/10.1145/3676536.3676660) | 待 |
| 2024 | ICCAD | Lei He | Beyond the Yield Barrier: Variational Importance Sampling Yield Analysis | [10.1145/3676536.3676672](https://doi.org/10.1145/3676536.3676672) | 待 |
| 2024 | ICCAD | Lei He | ChatOPU: An FPGA-based Overlay Processor for Large Language Models with Unstructured Sparsity | [10.1145/3676536.3676761](https://doi.org/10.1145/3676536.3676761) | 待 |
| 2024 | ISSCC | SeongHwan Cho | 19.1 A 7.5GHz Subharmonic Injection-Locked Clock Multiplier with a 62.5MHz Reference, -259.7dB FoMJ, and -56.6dBc Reference Spur | [10.1109/isscc49657.2024.10454375](https://doi.org/10.1109/isscc49657.2024.10454375) | 待 |
| 2024 | ISSCC | SeongHwan Cho | 3.1 A PVT-Insensitive Sub-Ranging Current Reference Achieving 11.4ppm/°C from −20°C to 125°C | [10.1109/isscc49657.2024.10454371](https://doi.org/10.1109/isscc49657.2024.10454371) | 待 |
| 2024 | JSSC | SeongHwan Cho | A 44.2-TOPS/W CNN Processor With Variation-Tolerant Analog Datapath and Variation Compensating Circuit | [10.1109/jssc.2023.3321643](https://doi.org/10.1109/jssc.2023.3321643) | 待 |
| 2024 | JSSC | SeongHwan Cho | A PVT-Insensitive Sub-Ranging Current Reference Achieving 11.4-ppm/ ° C From -20 °C to 125 °C | [10.1109/jssc.2024.3450950](https://doi.org/10.1109/jssc.2024.3450950) | 待 |
| 2024 | JSSC | Jae-Yoon Sim | Multipurpose Deep-Learning Accelerator for Arbitrary Quantization With Reduction of Storage, Logic, and Latency Waste | [10.1109/jssc.2023.3312615](https://doi.org/10.1109/jssc.2023.3312615) | 待 |
| 2024 | MWTL | SeongHwan Cho | A Ka-Band Small-Size Differential Four-Way Wilkinson Power Divider With Multicoupled Inductors | [10.1109/lmwt.2024.3426618](https://doi.org/10.1109/lmwt.2024.3426618) | 待 |
| 2024 | SSCL | SeongHwan Cho | A 0.001-mm², 1.15–11-GHz Background Quadrature Phase and Duty-Cycle Error Corrector Using a NAND- Based Phase Detector in 28-nm CMOS | [10.1109/lssc.2024.3452280](https://doi.org/10.1109/lssc.2024.3452280) | 待 |
| 2024 | TCAD | Lei He | Accurate Multi-segment Probability Density Estimation Through Moment Matching | [10.1109/tcad.2016.2562923](https://doi.org/10.1109/tcad.2016.2562923) | 待 |
| 2024 | VLSI | Jae-Yoon Sim | A 246-fJ/b 13.3-Tb/s/mm Single-Ended Current-Mode Transceiver with Crosstalk Cancellation for Shield-Less Short-Reach Interconnect | [10.1109/vlsitechnologyandcir46783.2024.10631466](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631466) | 待 |
| 2024 | VLSI | Jae-Yoon Sim | A Smart Contact Lens System with 433MHz Wireless Power and Data Transfer at a Modulation Index Down to 0.02% | [10.1109/vlsitechnologyandcir46783.2024.10631553](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631553) | 待 |
| 2023 | A-SSCC | SeongHwan Cho | A Jitter-Programmable Bang-Bang Phase-Locked Loop Using PVT Invariant Stochastic Jitter Monitor | [10.1109/a-sscc58667.2023.10347921](https://doi.org/10.1109/a-sscc58667.2023.10347921) | 待 |
| 2023 | DAC | Yuan Xie | CHAM: A Customized Homomorphic Encryption Accelerator for Fast Matrix-Vector Product | [10.1109/dac56929.2023.10247696](https://doi.org/10.1109/dac56929.2023.10247696) | 待 |
| 2023 | DAC | Yuan Xie | Gamora: Graph Learning based Symbolic Reasoning for Large-Scale Boolean Networks | [10.1109/dac56929.2023.10247828](https://doi.org/10.1109/dac56929.2023.10247828) | 待 |
| 2023 | DAC | Yuan Xie | HBP: Hierarchically Balanced Pruning and Accelerator Co-Design for Efficient DNN Inference | [10.1109/dac56929.2023.10247785](https://doi.org/10.1109/dac56929.2023.10247785) | 待 |
| 2023 | ESSCIRC | Jae-Yoon Sim | A 7-10b Programmable Cryo-CMOS TI-SAR ADC for Multichannel Qubit Readout with On-Chip Background Inter-Channel Mismatch Calibrations | [10.1109/esscirc59616.2023.10268785](https://doi.org/10.1109/esscirc59616.2023.10268785) | 待 |
| 2023 | ISSCC | Jae-Yoon Sim | 34.4 A Cryogenic Controller IC for Superconducting Qubits with DRAG Pulse Generation by Direct Synthesis without Using Memory | [10.1109/isscc42615.2023.10067671](https://doi.org/10.1109/isscc42615.2023.10067671) | 待 |
| 2023 | ISSCC | Jae-Yoon Sim | A 127.8TOPS/W Arbitrarily Quantized 1-to-8b Scalable-Precision Accelerator for General-Purpose Deep Learning with Reduction of Storage, Logic and Latency Waste | [10.1109/isscc42615.2023.10067615](https://doi.org/10.1109/isscc42615.2023.10067615) | 待 |
| 2023 | JSSC | SeongHwan Cho | A 3.68 aF<sub>rms</sub> Resolution Continuous-Time Bandpass Δ Σ Capacitance-to-Digital Converter for Full-CMOS Sensors in 0.18 μm CMOS | [10.1109/jssc.2022.3222229](https://doi.org/10.1109/jssc.2022.3222229) | 待 |
| 2023 | JSSC | SeongHwan Cho | A 43.3-μW Biopotential Amplifier With Tolerance to Common-Mode Interference of 18 V <sub>pp</sub> and T-CMRR of 105 dB in 180-nm CMOS | [10.1109/jssc.2022.3185988](https://doi.org/10.1109/jssc.2022.3185988) | 待 |
| 2023 | JSSC | SeongHwan Cho | A Supply-Noise-Induced Jitter Canceling Adaptive Filter for LPDDR5 Mobile DRAM | [10.1109/jssc.2022.3203221](https://doi.org/10.1109/jssc.2022.3203221) | 待 |
| 2023 | SSCL | Jae-Yoon Sim | A Cryo-CMOS Homodyne-Demodulation Qubit Readout IC With Continuous-Time Analog Integration for SNR Improvement | [10.1109/lssc.2023.3307456](https://doi.org/10.1109/lssc.2023.3307456) | 待 |
| 2023 | TBioCAS | SeongHwan Cho | An Adaptive Filter Based Motion Artifact Cancellation Technique Using Multi-Wavelength PPG for Accurate HR Estimation | [10.1109/tbcas.2023.3315297](https://doi.org/10.1109/tbcas.2023.3315297) | 待 |
| 2023 | TCAD | Yuan Xie | Efficient Super-Resolution System With Block-Wise Hybridization and Quantized Winograd on FPGA | [10.1109/tcad.2023.3247621](https://doi.org/10.1109/tcad.2023.3247621) | 待 |
| 2023 | TCAD | Yuan Xie | IronMan-Pro: Multiobjective Design Space Exploration in HLS via Reinforcement Learning and Graph Neural Network-Based Modeling | [10.1109/tcad.2022.3185540](https://doi.org/10.1109/tcad.2022.3185540) | 待 |
| 2023 | TCAD | Yuan Xie | SDP: Co-Designing Algorithm, Dataflow, and Architecture for In-SRAM Sparse NN Acceleration | [10.1109/tcad.2022.3172600](https://doi.org/10.1109/tcad.2022.3172600) | 待 |
| 2023 | TCAS-I | Jae-Yoon Sim | A Reconfigurable LDO-Assisted Physically Unclonable Function Achieving a Zero-BER With 14% Masking | [10.1109/tcsi.2023.3275577](https://doi.org/10.1109/tcsi.2023.3275577) | 待 |
| 2023 | TCAS-I | SeongHwan Cho | An Output-Capacitorless Analog LDO Featuring Frequency Compensation of Four-Stage Amplifier | [10.1109/tcsi.2022.3223236](https://doi.org/10.1109/tcsi.2022.3223236) | 待 |
| 2023 | TCAS-I | Jae-Yoon Sim | Bottleneck-Stationary Compact Model Accelerator With Reduced Requirement on Memory Bandwidth for Edge Applications | [10.1109/tcsi.2022.3222862](https://doi.org/10.1109/tcsi.2022.3222862) | 待 |
| 2023 | TCAS-I | Yuan Xie | SPCIM: Sparsity-Balanced Practical CIM Accelerator With Optimized Spatial-Temporal Multi-Macro Utilization | [10.1109/tcsi.2022.3216735](https://doi.org/10.1109/tcsi.2022.3216735) | 待 |
| 2023 | TPDS | Yuan Xie | Accelerating Distributed GNN Training by Codes | [10.1109/tpds.2023.3295184](https://doi.org/10.1109/tpds.2023.3295184) | 待 |
| 2023 | TVLSI | Jae-Yoon Sim | A Temperature Compensated Ring Oscillator With <i>LC</i>-Based Period Error Detection | [10.1109/tvlsi.2023.3322709](https://doi.org/10.1109/tvlsi.2023.3322709) | 待 |
| 2023 | VLSI | SeongHwan Cho | A 1,024-Channel, 64-Interconnect, Capacitive Neural Interface Using a Cross-Coupled Microelectrode Array and 2-Dimensional Code-Division Multiplexing | [10.23919/vlsitechnologyandcir57934.2023.10185425](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185425) | 待 |
| 2023 | VLSI | Jae-Yoon Sim | A 110dB-TCMRR TDM-based 8-Channel Noncontact ECG Recording IC with Suppression of Motion-Induced Coupling in <0.3s and CMI Cancellation up to 22V<sub>PP</sub> | [10.23919/vlsitechnologyandcir57934.2023.10185276](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185276) | 待 |
| 2023 | VLSI | Jae-Yoon Sim | A 28 nm 66.8 TOPS/W Sparsity-Aware Dynamic-Precision Deep-Learning Processor | [10.23919/vlsitechnologyandcir57934.2023.10185264](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185264) | 待 |
| 2023 | VLSI | Jae-Yoon Sim | A 6.5nW, -73.5dBm Sensitivity, Cryptographic Wake-Up Receiver with a PUF-based OTP and Temperature-Insensitive Code Recovery | [10.23919/vlsitechnologyandcir57934.2023.10185235](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185235) | 待 |
| 2022 | A-SSCC | SeongHwan Cho | A Low-power Sleep Apnea Monitoring IC with a Duty-Recovered Body Channel Communication Receiver | [10.1109/a-sscc56115.2022.9980624](https://doi.org/10.1109/a-sscc56115.2022.9980624) | 待 |
| 2022 | DAC | Jae-Yoon Sim | A fast and scalable qubit-mapping method for noisy intermediate-scale quantum computers | [10.1145/3489517.3530402](https://doi.org/10.1145/3489517.3530402) | 待 |
| 2022 | DAC | Yuan Xie | Alleviating datapath conflicts and design centralization in graph analytics acceleration | [10.1145/3489517.3530524](https://doi.org/10.1145/3489517.3530524) | 待 |
| 2022 | DAC | Yuan Xie | High-level synthesis performance prediction using GNNs | [10.1145/3489517.3530408](https://doi.org/10.1145/3489517.3530408) | 待 |
| 2022 | DAC | Yuan Xie | Shfl-BW | [10.1145/3489517.3530588](https://doi.org/10.1145/3489517.3530588) | 待 |
| 2022 | ESSCIRC | Jae-Yoon Sim | Configurable Energy-Efficient Lattice-Based Post-Quantum Cryptography Processor for IoT Devices | [10.1109/esscirc55480.2022.9911531](https://doi.org/10.1109/esscirc55480.2022.9911531) | 待 |
| 2022 | ICCAD | Jae-Yoon Sim | MCQA | [10.1145/3508352.3549462](https://doi.org/10.1145/3508352.3549462) | 待 |
| 2022 | ISSCC | Jae-Yoon Sim | A Cryo-CMOS Controller IC With Fully Integrated Frequency Generators for Superconducting Qubits | [10.1109/isscc42614.2022.9731574](https://doi.org/10.1109/isscc42614.2022.9731574) | 待 |
| 2022 | ISSCC | Jae-Yoon Sim | A Second-Order Temperature-Compensated On-Chip R-RC Oscillator Achieving 7.93ppm/°C and 3.3pJ/Hz in -40°C to 125°C Temperature Range | [10.1109/isscc42614.2022.9731730](https://doi.org/10.1109/isscc42614.2022.9731730) | 待 |
| 2022 | ISSCC | SeongHwan Cho | A Supply-Noise-Induced Jitter-Cancelling Clock Distribution Network for LPDDR5 Mobile DRAM featuring a 2nd-order Adaptive Filter | [10.1109/isscc42614.2022.9731682](https://doi.org/10.1109/isscc42614.2022.9731682) | 待 |
| 2022 | ISSCC | Jae-Yoon Sim | A Time-Division Multiplexed 8-Channel Non-Contact ECG Recording IC with a Common-Mode Interference Tolerance of $20\mathrm{V}_{\text{PP}}$ | [10.1109/isscc42614.2022.9731667](https://doi.org/10.1109/isscc42614.2022.9731667) | 待 |
| 2022 | ISSCC | SeongHwan Cho | ARCHON: A 332.7TOPS/W 5b Variation-Tolerant Analog CNN Processor Featuring Analog Neuronal Computation Unit and Analog Memory | [10.1109/isscc42614.2022.9731654](https://doi.org/10.1109/isscc42614.2022.9731654) | 待 |
| 2022 | JSSC | Jae-Yoon Sim | A 40-nm Cryo-CMOS Quantum Controller IC for Superconducting Qubit | [10.1109/jssc.2022.3198663](https://doi.org/10.1109/jssc.2022.3198663) | 待 |
| 2022 | JSSC | SeongHwan Cho | A 43 nW, 32 kHz, ±4.2 ppm Piecewise Linear Temperature-Compensated Crystal Oscillator With ΔΣ-Modulated Load Capacitance | [10.1109/jssc.2021.3139649](https://doi.org/10.1109/jssc.2021.3139649) | 待 |
| 2022 | JSSC | Jae-Yoon Sim | A BER-Suppressed PUF With an Amplification of Process Mismatch Effect in an Oscillator Collapse Topology | [10.1109/jssc.2022.3157811](https://doi.org/10.1109/jssc.2022.3157811) | 待 |
| 2022 | SSCL | SeongHwan Cho | Adaptive Clocking Using Supply Tracking Clock Modulator With Background-Calibrated Supply Sensitivity | [10.1109/lssc.2022.3163770](https://doi.org/10.1109/lssc.2022.3163770) | 待 |
| 2022 | TBioCAS | Jae-Yoon Sim | An 18.6-$\mu $W/Ch TDM-Based 8-Channel Noncontact ECG Recording IC With Common-Mode Interference Suppression | [10.1109/tbcas.2022.3229673](https://doi.org/10.1109/tbcas.2022.3229673) | 待 |
| 2022 | TCAD | Diana Marculescu | DeepNVM++: Cross-Layer Modeling and Optimization Framework of Nonvolatile Memories for Deep Learning | [10.1109/tcad.2021.3127148](https://doi.org/10.1109/tcad.2021.3127148) | 待 |
| 2022 | TCAD | Yuan Xie | H2Learn: High-Efficiency Learning Accelerator for High-Accuracy Spiking Neural Networks | [10.1109/tcad.2021.3138347](https://doi.org/10.1109/tcad.2021.3138347) | 待 |
| 2022 | TCAD | Yuan Xie | Hardware-Enabled Efficient Data Processing With Tensor-Train Decomposition | [10.1109/tcad.2021.3058317](https://doi.org/10.1109/tcad.2021.3058317) | 待 |
| 2022 | TCAD | Yuan Xie | Rubik: A Hierarchical Architecture for Efficient Graph Neural Network Training | [10.1109/tcad.2021.3079142](https://doi.org/10.1109/tcad.2021.3079142) | 待 |
| 2022 | TCAD | Yuan Xie | STPAcc: Structural TI-Based Pruning for Accelerating Distance-Related Algorithms on CPU-FPGA Platforms | [10.1109/tcad.2021.3093394](https://doi.org/10.1109/tcad.2021.3093394) | 待 |
| 2022 | TCAS-II | Jae-Yoon Sim | A 12μs-Conversion, 20mK-Resolution Temperature Sensor Based on SAR ADC | [10.1109/tcsii.2021.3107899](https://doi.org/10.1109/tcsii.2021.3107899) | 待 |
| 2022 | TCAS-II | Jae-Yoon Sim | A 384G Output NonZeros/J Graph Convolutional Neural Network Accelerator | [10.1109/tcsii.2022.3188428](https://doi.org/10.1109/tcsii.2022.3188428) | 待 |
| 2022 | TCAS-II | Jae-Yoon Sim | A PVT-Tolerant Oscillation-Collapse-Based True Random Number Generator With an Odd Number of Inverter Stages | [10.1109/tcsii.2022.3184950](https://doi.org/10.1109/tcsii.2022.3184950) | 待 |
| 2022 | TCAS-II | Jae-Yoon Sim | An 8.9–71.3 TOPS/W Deep Learning Accelerator for Arbitrarily Quantized Neural Networks | [10.1109/tcsii.2022.3185184](https://doi.org/10.1109/tcsii.2022.3185184) | 待 |
| 2022 | TCAS-II | Jae-Yoon Sim | An Auto-Configurable Dual-Mode MPPT for Energy Harvesting With 12 nW–180 mW Conversion Range | [10.1109/tcsii.2022.3185495](https://doi.org/10.1109/tcsii.2022.3185495) | 待 |
| 2022 | TVLSI | Jae-Yoon Sim | A 20.5-nW Resistor-Less Bandgap Voltage Reference With Self-Biased Compensation for Process Variations | [10.1109/tvlsi.2022.3158729](https://doi.org/10.1109/tvlsi.2022.3158729) | 待 |
| 2022 | TVLSI | Jae-Yoon Sim | Low-Noise Distributed <i>RC</i> Oscillator | [10.1109/tvlsi.2021.3131170](https://doi.org/10.1109/tvlsi.2021.3131170) | 待 |
| 2022 | VLSI | Jae-Yoon Sim | 13-K T<sub>noise</sub> Cryo-CMOS Parametric Amplifier at 80 mK for Quantum Computers | [10.1109/vlsitechnologyandcir46769.2022.9830358](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830358) | 待 |
| 2022 | VLSI | SeongHwan Cho | A 2.54μJ∙ppm<sup>2</sup>-FOM<sub>S</sub> Supply- and Temperature-Independent Time-Locked ΔΣ Capacitance-to-Digital Converter in 0.18-μm CMOS | [10.1109/vlsitechnologyandcir46769.2022.9830524](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830524) | 待 |
| 2021 | A-SSCC | SeongHwan Cho | An Adaptive Clocking System using Supply Tracking Clock Modulator with Background Calibrated Supply-Sensitivity in 28nm CMOS | [10.1109/a-sscc53895.2021.9634718](https://doi.org/10.1109/a-sscc53895.2021.9634718) | 待 |
| 2021 | A-SSCC | Vivek De | CIM-SECDED: A 40nm 64Kb Compute In-Memory RRAM Macro with ECC Enabling Reliable Operation | [10.1109/a-sscc53895.2021.9634742](https://doi.org/10.1109/a-sscc53895.2021.9634742) | 待 |
| 2021 | DAC | Yuan Xie | SEALing Neural Network Models in Encrypted Deep Learning Accelerators | [10.1109/dac18074.2021.9586199](https://doi.org/10.1109/dac18074.2021.9586199) | 待 |
| 2021 | ISCAS | SeongHwan Cho | An Offset Charge Compensating Biphasic Neuro - stimulation for Faradaic DC-Current Reduction | [10.1109/iscas51556.2021.9401722](https://doi.org/10.1109/iscas51556.2021.9401722) | 待 |
| 2021 | ISSCC | SeongHwan Cho | 28.6 A 22.6µ W Biopotential Amplifier with Adaptive Common-Mode Interference Cancelation Achieving Total-CMRR of 104dB and CMI Tolerance of 15V<sub>pp</sub> in 0.18µm CMOS | [10.1109/isscc42613.2021.9365971](https://doi.org/10.1109/isscc42613.2021.9365971) | 待 |
| 2021 | ISSCC | Jae-Yoon Sim | 36.4 A Physically Unclonable Function Combining a Process Mismatch Amplifier in an Oscillator Collapse Topology | [10.1109/isscc42613.2021.9365829](https://doi.org/10.1109/isscc42613.2021.9365829) | 待 |
| 2021 | JSSC | Jae-Yoon Sim | A 2.5-nW Radio Platform With an Internal Wake-Up Receiver for Smart Contact Lens Using a Single Loop Antenna | [10.1109/jssc.2021.3071300](https://doi.org/10.1109/jssc.2021.3071300) | 待 |
| 2021 | JSSC | SeongHwan Cho | A 24.8-μW Biopotential Amplifier Tolerant to 15-V<sub>PP</sub> Common-Mode Interference for Two-Electrode ECG Recording in 180-nm CMOS | [10.1109/jssc.2020.3005768](https://doi.org/10.1109/jssc.2020.3005768) | 待 |
| 2021 | JSSC | SeongHwan Cho | A Single BJT Bandgap Reference With Frequency Compensation Exploiting Mirror Pole | [10.1109/jssc.2021.3093583](https://doi.org/10.1109/jssc.2021.3093583) | 待 |
| 2021 | TCAD | Yuan Xie | DLUX: A LUT-Based Near-Bank Accelerator for Data Center Deep Learning Training Workloads | [10.1109/tcad.2020.3021336](https://doi.org/10.1109/tcad.2020.3021336) | 待 |
| 2021 | TCAD | Yuan Xie | Practical Attacks on Deep Neural Networks by Memory Trojaning | [10.1109/tcad.2020.2995347](https://doi.org/10.1109/tcad.2020.2995347) | 待 |
| 2021 | TCAD | Yuan Xie | Rescuing RRAM-Based Computing From Static and Dynamic Faults | [10.1109/tcad.2020.3037316](https://doi.org/10.1109/tcad.2020.3037316) | 待 |
| 2021 | TCAS-II | Jae-Yoon Sim | A 26GHz Fractional-N Digital Frequency Synthesizer Leveraging Noise Profiles of Three Functional Stages | [10.1109/tcsii.2021.3094932](https://doi.org/10.1109/tcsii.2021.3094932) | 待 |
| 2021 | TCAS-II | Jae-Yoon Sim | A DFE-Enhanced Phase-Difference Modulation Signaling for Multi-Drop Memory Interfaces | [10.1109/tcsii.2020.3042209](https://doi.org/10.1109/tcsii.2020.3042209) | 待 |
| 2021 | VLSI | SeongHwan Cho | A 3.68aF<sub>rms</sub> Resolution 183dB FoMs 4<sup>th</sup>-order Continuous-Time Bandpass ∆Σ Capacitance-to-Digital Converter in 0.18µm CMOS | [10.23919/vlsicircuits52068.2021.9492366](https://doi.org/10.23919/vlsicircuits52068.2021.9492366) | 待 |
| 2021 | VLSI | Jae-Yoon Sim | A 5.5mW/Channel 2-to-7 GHz Frequency Synthesizable Qubit-Controlling Cryogenic Pulse Modulator for Scalable Quantum Computers | [10.23919/vlsicircuits52068.2021.9492343](https://doi.org/10.23919/vlsicircuits52068.2021.9492343) | 待 |
| 2021 | VLSI | SeongHwan Cho | An Energy-Efficient Voltage Step-up System for 3D NAND Flash using Charge-Compensating Regulator | [10.23919/vlsicircuits52068.2021.9492355](https://doi.org/10.23919/vlsicircuits52068.2021.9492355) | 待 |
