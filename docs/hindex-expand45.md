# h-index expand45 (2027-01-01)

- 基线：HEAD 0fdb90d，graph persons 20,331，图内已有 `h_index` 2,911 人，`data/hindex.csv` 主表 2,910 行。候选 **110 人**（沿用 Expand44 口径：尚无 h 者按 `weighted.score` 降序、同分按姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,572 人，其中有战力分 85 人、score 为空 1,487 人，取前 110 人，即全部 85 名有战力分者（score 14.0→0.6，战力第 2,643–14,021 名）加无分者按姓名升序前 25 人（A. Mordecai Zarem → Akshayaram Srinivasan，多为师承端点、图内无论文，锚点靠 bio 的导师/学位机构）；有分段以 UCI 超维计算/SSDTrain、HKU 忆阻器、Penn State 量子安全、Nokia Bell Labs/Inria 等近年论文作者为主）。结果：填上 **15 人**，已检索留空 **95 人**，限流未检索 **0 人**（填上+留空=110），填充率 15/110≈13.6%（上轮 Expand44 为 12/110≈10.9%；本轮 Andreas F. Molisch h=109、Mohsen Imani h=43、Adam C. Wierman h=42 为前三）。Top1000 候选 0 人（最高战力第 2,643 名），Top1000 覆盖维持 **443/1000（44.3%）**（按当前 graph 重算：weighted.score 降序前 1000 人中已有 h_index 者 443 人）。输出 `data/hindex_expand45.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,910+15=2,925 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 8、alphaXiv 4、AD Scientific Index 2、会议庆典页学者简介 1（15 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 hyperdimensional/SSDTrain/memristor/backscatter/SRAM PUF）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份，或无论文者的导师/学位机构）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 110 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**复核**：15 条填上值全部经独立二次检索/开页核实（Molisch 开庆典页原文核 h=109 与 67,000+ 引用；其余逐条复检数值与锚点论文/机构）；复核剔除 1 条分批初报填上值：Satwik Kundu 的 AD Scientific Index 页存在且身份吻合，但指标段在复核检索/开页中不可见，按「数值须可见」严格口径改留空。个别取舍：Mohsen Imani 旧源 h=38（2023 CV）/41（UCI 页）与 exaly 现行 43 为随时间增长、label 已披露；Tee Hui Teo alphaXiv 24 与 Scopus 口径 18、Adam C. Wierman exaly 42 与 AD Scientific Index 的 Google Scholar 口径更高值均为不同数据库覆盖、label 已披露不裸比；Giacomo Pedretti（19 vs 21 过时冲突）、Tianming Ni（24/25/27）、Guiyun Tian（85 vs 87）、Aditya Parameswaran（37 vs 44+）、Aamod Dinkar Khandekar（H 72 vs D 59 内部冲突）均按冲突规则留空；Aditi Krishnapriyan exaly 22 篇碎片、Salma Elmalaki exaly 碎片、Adel Rahmoune Bohrium 合并记录均留空。自检：15 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（3–109）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 15+留空 95 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/alphaXiv/AD Scientific Index 均为自动生成聚合记录，会议简介为自报口径，覆盖与口径与 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（95 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Junyao Wang | No h-index value was visible for the UC Irvine hyperdimensional-computing author; same-name profiles in other fields |
| Yifan Zhang | No h-index value was visible for the UC Irvine FPGA/LLM-accelerator author; very common name with same-name profiles in other fields |
| Zhicheng Xu | No h-index value was visible for the HKU analogue-computing author; same-name profiles in other fields |
| Hongzheng Tian | No h-index value was visible for the UC Irvine PyAIE author; near-name profile belongs to a different researcher |
| Ye Qiao | No h-index value was visible for the UC Irvine MCU/FPGA accelerator author; same-name profiles in other fields |
| Kun Wu | No h-index value was visible for the NVIDIA/UIUC SSDTrain author; very common name with same-name profiles in other fields |
| Malak Gamal El-Din | No h-index value was visible for the UC Irvine Bern2Edge author |
| Jiawei Liu | No h-index value was visible for the HKU memristor analogue-computing author; very common name with same-name profiles in other fields |
| Jeongmin Brian Park | No h-index value was visible for the UIUC GPU-systems/SSDTrain author |
| Shining Yang | No h-index value was visible for the UC Irvine PyAIE author; same-name/similar-name profiles in other fields |
| Zhiheng Chen | No h-index value was visible for the UC Irvine FPGA/LLM-accelerator author; same-name profile in another field |
| Bo Wen | No h-index value was visible for the HKU analogue in-memory computing author; common name with same-name profiles in other fields |
| Giacomo Pedretti | Conflicting/stale h-index values (19 vs 21 in a 2025-02 exaly snapshot) for the HPE Labs memristor author; no current unambiguous value visible |
| Jim Ignowski | No h-index value was visible for the Hewlett Packard Labs memristor author |
| Kaibin Huang | No h-index value visible for the HKU profile; only same-name records in other fields |
| Mingrui Jiang | Anchor-matched HKU memristor/Ising-machine works appear, but no h-index value is visible |
| Shengbo Wang | Common name; HKU CANLab identity confirmed but no h-index value visible |
| Zefan Li | Inconsistent merged metrics on the visible profile (7 papers, 951 citations); not trustworthy |
| Haocheng Xu | Common name; UC Irvine MicroNAS anchor confirmed but no h-index value visible |
| Satwik Kundu | AD Scientific Index profile exists for the Penn State quantum-ML author but its h-index value was not visible on independent recheck, so no value can be filled |
| Xiaoyu Niu | Common name; Beijing Institute of Technology path-planning anchor confirmed but same-name records in other fields and no matching h-index |
| Mariam Issa | Anchor-matched UC Irvine hyperdimensional-computing works appear, but no h-index value is visible |
| Mert Hidayetoğlu | Conflicting fragmented exaly records for the SSDTrain author (h 3 vs 7) |
| Salma Elmalaki | Fragmented exaly record for the UC Irvine Bern2Edge author (23 articles vs 48 publications elsewhere) |
| Steve Lumetta | Anchor-matched UIUC computer-architecture identity is clear, but no h-index value is visible |
| Vikram Sharma Mailthody | Anchor-matched NVIDIA/UIUC SSDTrain identity is clear, but no h-index value is visible |
| Yasser Shoukry | Anchor-matched UC Irvine Bern2Edge identity is clear, but no h-index value is visible despite publication/citation counts |
| Yoonha Cha | Anchor identity unconfirmed (same-name UC Irvine HCI profile) and no h-index value visible |
| Zhenyu Tang | Common name; only same-name profile in another institution/field, no anchor-matched h-index |
| Bo Yu | Common name; matching profile shows no h-index value |
| Shaoshan Liu | Outdated fragmented exaly record with conflicting h values (10 vs 15) for the autonomous-driving author |
| Tobias Braun | No h-index visible for the Ruhr University Bochum/Fraunhofer FHR automotive-radar author; namesake profile only |
| Woong Choi | Anchor confirmed via Sookmyung VLSI lab publication list but no h-index visible; namesake records present |
| Xiangyang Duan | No anchor-matched profile or h-index found for the SiGe VGA author |
| Xiaofeng Gan | Anchor-matched RFID displacement-sensor works appear, but no h-index value is visible |
| Xiaoman Cui | Anchor confirmed (Southeast University) but no h-index visible |
| Yan Kai | Common name; no institution-matched record for the Class-Phi2 converter author |
| Yanjie Pan | Direction-matched Tianjin microelectronics records appear, but no h-index value is visible |
| Yenan Bie | No anchor-matched profile or h-index found for the SiGe VGA author |
| Yuhong Fu | Anchor confirmed (San Diego State University) but no h-index visible |
| Yunhong Lao | No anchor-matched profile or h-index found for the Class-Phi2 converter author |
| Yuwei Dai | Anchor confirmed (University of Newcastle, Australia) but no h-index visible |
| Zhen Wang | Common name; no anchor-matched record for the CDR author |
| Zhijie Jian | Anchor confirmed (Huazhong University of Science and Technology ROIC author) but no h-index visible; visible h belongs to a namesake |
| Thomas Choi | Profile matched (USC channel measurement/modeling, 41 papers) but h-index not visible in results |
| Yangkun Song | Anchor confirmed (Tianjin University dipole author) but no own h-index visible; visible citations belong to the group leader |
| Ayesha Mayhugh | Anchor confirmed (Texas Instruments ISCAS 2022 author) but no h-index visible |
| Bei Huang | Common name; no anchor-matched record for the crack-monitoring author |
| Cheng Hong Huang | Anchor-matched vital-sign radar work appears, but no h-index value is visible |
| Donghyun Yoon | Anchor confirmed (PAM-4 transceiver author) but no h-index visible; visible h belongs to another person |
| Eleftherios Kampianakis | Anchor-matched Nokia Bell Labs backscatter works appear, but no h-index value is visible |
| Howard Tang | Anchor-matched ISCAS 2026 work appears, but no h-index value is visible |
| Jung-Hwang Choi | Samsung PAM-4 records use the Jung-Hwan spelling and show no h-index value, so identity/value cannot be confirmed |
| Lei Liu | Common name; visible h-index records do not match the Huawei optical-receiver anchor |
| Min Lu | Anchor-matched ZTE RF-VGA work appears, but no h-index value is visible for this common name |
| Peng Lin | Visible h-index profile lacks anchor-paper or affiliation evidence for this common name |
| Qianting Hua | Anchor-matched transceiver work appears, but no h-index value is visible |
| Tianjian Zuo | Anchor-matched Huawei optical works appear, but no h-index value is visible |
| Yanbin Zhang | No h-index profile matching the RFID displacement-sensor anchor was found among same-name results |
| Youngdon Choi | Visible h-index profile is a K-water environmental-modeling namesake, not the Samsung PAM-4 author |
| Zhaoting Liu | Anchor-matched Sichuan University RFID works appear, but no h-index value is visible |
| Cong Zhang | Common name with multiple cryptography namesakes and no anchor-confirmed h-index value |
| Guiyun Tian | Matching Newcastle University profiles conflict on h-index (85 vs 87), so no single value can be filled |
| Hongmei Bai | Anchor-matched foF2 forecasting works appear, but no h-index value is visible |
| Jie Cao | Visible profile is a merged/different-affiliation record and does not match the Guangdong University of Technology anchor |
| Lisen Yang | Anchor-matched Guangdong University of Technology work appears, but no h-index value is visible |
| Ning Ning Yan | Anchor-matched Tianjin University antenna identity is clear, but visible h-index profiles belong to materials-science namesakes |
| Paul Muhlethaler | Anchor-matched Inria identity and TMVS work are confirmed, but no h-index value is visible |
| Tianming Ni | Anchor-matched Anhui Polytechnic University profiles conflict on h-index (24, 25, and 27), so no single value can be filled, left blank per conflict rule |
| Wenxing An | Anchor-matched Tianjin University antenna works appear, but no h-index value is visible |
| Xingjie Liu | Anchor-matched Huazhong University of Science and Technology work appears, but no h-index value is visible for this common name |
| Yu Zheng | No h-index profile matching the radiowave-propagation forecasting anchor was found among same-name results |
| Zhigang Zhang | Anchor-related ionospheric forecasting works appear, but no h-index value is visible for this common name |
| A. Mordecai Zarem | Caltech 1944 PhD identity is confirmed, but no h-index record was found |
| Aamod Dinkar Khandekar | The only visible profile conflicts internally (H-index 72 versus D-index 59), suggesting a merged or unreliable record, left blank per conflict rule |
| Abhishek Garg | Visible h-index profile is a KU Leuven immunology namesake, not the EPFL gene-regulatory-network author, and no h value is visible for the anchor author |
| Abhishek Tiwari | Anchor-matched Caltech control works appear, but no h-index value is visible |
| Abraham A. Dauhajre | Anchor-matched Caltech power-electronics identity is confirmed, but no h-index record was found |
| Adam Garnet Kirk | Anchor-matched UC Berkeley dissertation is confirmed, but no h-index record was found |
| Adam Wade Bargteil | Anchor-matched UC Berkeley/UMBC animation identity is confirmed, but no h-index value is visible |
| Adam Yala | Anchor-matched UC Berkeley identity and Mirai work are confirmed, but no h-index value is visible |
| Adel Rahmoune | The visible Bohrium profile merges EPFL sparse-coding works with unrelated retina and infrastructure papers, so its h-index cannot be filled |
| Adelbert Owyoung | Anchor-matched Caltech/Sandia identity is clear, but no h-index value is visible |
| Aditi Krishnapriyan | The visible exaly profile covers only 22 articles and omits her highly cited PINN work, so it is a fragment and its h-index is not reliable |
| Aditya Parameswaran | Matching profiles conflict on h-index (exaly 37 versus self-reported 44+), so no single value can be filled |
| Aditya Pradeep | Empty bio and common name; the visible h-index profile has no anchor evidence linking it to the graph person |
| Aditya Rajagopal | Anchor-matched Caltech/Scherer identity is clear, but no h-index value is visible |
| Adolph Vincent Mrstik, Jr. | No h-index value was visible for the Caltech/Papas researcher in the search results |
| Adrian Schumacher | Anchor-matched EPFL/Burg mmWave works appear, but no h-index value is visible for this author |
| Adrián Fernández Carnicero | EPFL MAG identity is clear despite empty bio, but no h-index value is visible |
| Ahmed Douik | Anchor-matched Caltech/Hassibi identity is clear, but no h-index value is visible |
| Ahmed Halid Akgiray | Anchor-matched Caltech/Weinreb identity is clear, but the only visible h-index belongs to an unrelated profile |
| Ahmed Yasir Dogan | Anchor-matched EPFL works appear, but no h-index value is visible |
| Ahmet Kirac | Anchor-matched Caltech/Vaidyanathan identity is clear, but no h-index value is visible |
| Ajay Kumar Verma | The visible h-index profile is a respiratory-medicine namesake, not the EPFL arithmetic-circuits author, and no anchor-matched h-index is visible |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 110 人全部完成检索，未触发限流。
