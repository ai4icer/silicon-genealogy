# h-index expand30 (2027-01-01)

- 基线：HEAD 3200f4d，graph persons 17,488，图内已有 `h_index` 2,787 人，`data/hindex.csv` 主表 2,786 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 391 人，取前 110 人；其中有战力分 69 人（战力第 2,412–12,556 名，score 0.9–14.0，Top1000 内 0 人），其余 41 人为 score 为空的师承端点（多为 UC Berkeley Turin/Gonzalez/Dragan 系谱，以师承边学位机构、导师与年份为身份锚点））。结果：填上 **5 人**，留空 **105 人**，填充率 5/110≈4.5%（上轮 Expand29 为 14/110≈12.7%）。Top1000 内新增 **0 人**（本轮候选无 Top1000 内成员）。输出 `data/hindex_expand30.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,786+5=2,791 行。本轮未改主表、未 commit；并行批次的未跟踪文件未触碰。
- 来源分布：AD Scientific Index 2、Research.com 1、自报 CV（Google Scholar 口径）1、OpenAlex 派生档案（People of Superintelligence）1（5 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，资深/冲突个案补查或打开页面核对；父级对 Sergii Yakunin 另行定向复查，仍无数值）：仅当机构、方向、论文量/代表作与图内锚点一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（Erik Jones 一行取公开 OpenAlex 派生档案页数值，非批量调用）。
- **填充率显著偏低主因**：候选前段 69 人绝大多数为图内仅 1 篇论文的青年/工业界作者（ETH perovskite、CSEM、Yonsei 神经接口、清华生物医学等 2023–2026 新论文），身份多可确认但公开源无本人 h 数值；后段 41 人为 Berkeley 师承端点，其中相当部分为 1963–1991 年代学位的工业界/已故/低调学者，仅学位或专利记录、无作者级 h。少数知名学者因多源数值冲突（Anca Dragan 44/51/83）或碎片记录（Rajiv Ramaswami exaly 18 篇双值 13/16、Leonardus de Vreede 28 篇碎片 vs 180+ 篇量级、Alvin Wan 合并档案）留空不凑数。个别取舍：Tobi Delbruck 64 为 Research.com 学科 D-Index/h 口径；Shih-Chii Liu 58 为 AD Scientific Index 排名页摘要值、页面抓取约 295 天前可能滞后，label 已明示；Joseph Gonzalez 112 为自报 CV 的 Google Scholar 口径；Erik Jones 11 为 OpenAlex 口径。自检：5 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（11–126）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：AD Scientific Index（Scholar 系）通常高于 Research.com 学科 h 与 OpenAlex 口径，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（105 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Suyang Song | No h-index value visible for the DC-DC converter author |
| Abdullah Serdar Yonar | Anchor matches IBM/ETH ADC work, but no h-index value visible |
| Jiaxiang Li | Common name; no h-index value tied to the digital-transmitter anchor |
| Tianyi Zhang | Common name; no h-index value tied to the temperature-sensor anchor |
| Kyuik Cho | No h-index value visible for the ETH perovskite image-sensor author |
| Jingshu Zhou | No h-index value visible for the GaTe photodetector author |
| Wendi Yang | No h-index value visible for the Tsinghua ECG author |
| Nellie Laleni | No h-index value visible for the FeFET in-memory-computing author |
| Jacob Byers | No h-index value visible; same-name records in other fields |
| Zimu Li | No h-index value visible; multiple same-name researchers |
| Yihao Yang | Common name; no h-index value tied to the TIA anchor |
| Zehua Lan | No h-index value visible for the Tsinghua implantable-sensor author |
| Mingju Chen | Same-name records in other areas; no anchor-matched h-index value |
| Jiahua Shi | Common name; no h-index value tied to the Tsinghua biomedical anchor |
| Juehan Yang | No h-index value visible for the Institute of Semiconductors photodetector author |
| Yue-Yang Liu | No h-index value visible for the photodetector author |
| Arturo di Girolamo | Same-name records in unrelated fields; no anchor-matched h-index value |
| Sergey Tsarev | No h-index value visible for the ETH/Empa perovskite author |
| Alejandro D. Fernandez Schrunder | Only an outdated fragmentary record (4 documents, 2025-02-01 version) found |
| Tao Xiong | Common name; no h-index value tied to the GaTe photodetector anchor |
| Suhyeon Nam | No h-index value visible for the neural-interface author |
| Changgu Yan | No h-index value visible for the Fudan digital-transmitter author |
| Haoran Long | No h-index value visible for the GeSe photodetector author |
| Xinkai Xu | Common name with many unrelated records; no anchor-matched h-index value |
| Quang Lung | No h-index value visible for the ETH perovskite author |
| Erfu Wu | No h-index value visible for the ETH/Empa perovskite author |
| Sergii Yakunin | ETH Zurich profile matches anchor (163 publications), but no numeric h-index visible in snippet or opened page; parent recheck also found none |
| Ivan Shorubalko | Empa identity matches, but no numeric h-index visible; only fragmentary article counts found |
| Daniel Keller | Common name; no anchor-matched h-index profile found (CSEM/ETH ExG paper only) |
| Renil Ravanilla | CSEM anchor confirmed via ESSERC 2026 paper, but no h-index value in sources |
| Komail Badami | Senior CSEM analog IC engineer anchor confirmed, but no h-index value in sources |
| Wannian Wang | No anchor-matched profile or h-index value found for the cryo-CMOS paper author |
| Zhengfeng Guo | HUST optical-anisotropy anchor confirmed, but no h-index value in sources |
| Kaiyao Xin | CAS Institute of Semiconductors anchor confirmed, but no h-index value in sources |
| Honggang Gu | HUST anchor confirmed, but no h-index value in sources |
| Hamza Nachouane | TU Delft/Chalmers mm-wave anchor confirmed, but no h-index value in sources |
| Leonardus Cornelis Nicolaas de Vreede | Fragmented record only (28 papers in one index vs. 180+ IEEE publications per TU Delft); no reliable total h-index found |
| Sun-woong Byun | Only the VLSI 2026 neural-interface paper listing found; no h-index profile |
| Pietro Velcich | ETH MSc graduate (2025) / scientific assistant; no h-index profile found |
| Shinil Cho | Yonsei neural-interface anchor confirmed, but namesake risk and no h-index value found |
| Chanwoo Lee | Common name with multiple namesakes; Yonsei PhD candidate has no matched h-index profile |
| Enrico Brugnolotto | Possible namesakes (Glasgow/IBM nanowires vs. Padova Raman work); no anchor-matched h-index found |
| Eunkyu Hwang | Yonsei University College of Medicine anchor confirmed, but no h-index value in sources |
| Dongseok Seo | Yonsei University College of Medicine anchor confirmed, but no h-index value in sources |
| Eunee Lee | Yonsei assistant professor anchor confirmed, but no h-index value in sources |
| Yali Yu | Common name; GeSe photodetector anchor confirmed (CAS/Beijing Jiaotong) but no matched h-index profile |
| Ziqi Zhou | CAS Institute of Semiconductors anchor confirmed, but no h-index value in sources |
| Xinyu Ren | Common name; no anchor-matched profile found for the sub-THz chirp generator paper |
| Sahana Padma | Only the ISCAS 2024 FeFET ADC paper found; no h-index profile |
| Riley Stuermer | Only the JEDS 2026 cryogenic MOSFET paper found; no h-index profile |
| Adam Corazza | No anchor-matched h-index profile found |
| Diego Kienle | Quantum-transport identity plausible (Purdue/Sandia), but no h-index value in sources |
| Mani Vaidyanathan | University of Alberta professor anchor confirmed, but no h-index value found in two searches |
| Gain Kim | EPFL PhD / DGIST associate professor anchor confirmed, but no h-index value found in two searches |
| Jiayue Hao | No h-index value found; only the single 2026 TBioCAS implantable-sensor paper surfaced, no author profile matched |
| Liang Liang | Common name; no profile matching the 2026 TBioCAS spiking-processor paper found |
| Xinpeng Liu | Common name; search hits are namesakes (plant imaging, physics), none matches the 2024 ECG anomaly-detector paper |
| Haoran Gao | No h-index value found; related SNN papers surfaced but no matched author profile with h value |
| Jiapeng Li | Common name; no profile matching the 2024 temperature-sensor paper found |
| Linfeng Wei | Only h value found (6, Bohrium) is a namesake in crowd sensing at Jinan University, field mismatch |
| Jingzhong Ma | No h-index value found for the 2021 coupled-inductor DC-DC converter author |
| Yi Chen | Very common name; no profile matching the 2026 TVLSI neuromorphic-processor paper found |
| Yanhu Wang | Only h values found (31-32, exaly) belong to a namesake in photoelectrochemical sensing, field mismatch |
| Shichong Zhai | Identity confirmed via temperature-sensor papers, but no matched h-index value; the Scopus h=6 snippet is an unidentified EM-shielding author |
| Cao Wan | Name appears reversed as Wan Cao (NTU Singapore) on the 2026 ISCAS chirp-generator paper; no h-index profile found |
| Sheng Zhou | Identity confirmed (ETH Zurich/UZH, DeltaKWS) but no h-index value in any matched source; common name elsewhere |
| Mahmoud Tabandeh | Only h value found (12, exaly, 34 papers 2007-2024, Sharif University) is a younger namesake, not the 1974 Berkeley PhD |
| David A. Pessel | Only the 1974 Berkeley dissertation record found; no h-index profile |
| Kittur S. Shankar | Only the 1973 Berkeley dissertation record found; h values in results belong to namesakes |
| Ravi Subramanian | Identity confirmed (Berkeley PhD 1991, Synopsys) but no matched h value; h=16 found is a Georgia Tech operations-management namesake |
| George L. Turin | Identity fully confirmed (Berkeley EECS, 1930-2014) but no h-index value in any source |
| Limin Hu | Identity confirmed (Berkeley PhD 1990, IBM packet-radio papers) but no h-index value; common name |
| Rajiv Ramaswami | Fragmented exaly record only (18 articles, dual values h=13/h=16 by population, 2025-02 snapshot) far below his actual output incl. book; conflicting/fragmented, left blank |
| Stuart Sechrest | Only Berkeley dissertation/tech reports found; no h-index profile |
| Vijaya R. R. Kolavennu | Only the 1987 Berkeley dissertation record found; no h-index profile |
| Tarek Makansi | Only dissertation and brief bio (IBM) found; no h-index profile |
| Audrey M. Viterbi | Identity confirmed (Berkeley PhD 1985, Qualcomm CDMA papers) but no h-index value; ACM record is a 4-paper fragment |
| Chia-Chi Huang | Identity confirmed (Berkeley PhD 1984, NCTU professor) but no h-index value found |
| Christopher Flores | Common name; h values found (4, 24) belong to transportation/neuroscience namesakes, not the 1983 Berkeley PhD |
| Mohammad A. Kamil | No h-index value found for the Berkeley/Turin 1981 anchor; only thesis records surfaced |
| Leefang Wei | Identity anchored (Berkeley PhD 1980, Bell Labs, trellis-coded modulation) but no explicit h-index value in results |
| Nachum Shacham | Identity anchored (Berkeley PhD 1980, SRI/Teradata) but no explicit h-index value in results |
| Wing-Po Yung | No h-index value found for the Berkeley/Turin 1978 anchor; only thesis/patent records surfaced |
| Homayoun Hashemi | Identity anchored (Berkeley PhD 1977, wireless propagation) but no explicit h-index value; same-name medical records excluded |
| Jin-Fu J. Chang | Identity anchored (Berkeley PhD 1977 under Turin, NTU) but no explicit h-index value in results |
| Gideon Levita | Identity anchored (Berkeley/Turin 1977, radar) but no explicit h-index value in results |
| Tong L. Lim | No h-index value found for the Berkeley/Turin 1976 anchor; only thesis records surfaced |
| Hirofumi Suzuki | Common name; no h-index value tied to the Berkeley/Turin 1975 anchor, other same-name researchers excluded |
| Uri Charash | No h-index value found for the Berkeley/Turin 1974 anchor; only thesis records surfaced |
| Bruce A. Black | Common name; no h-index value tied to the Berkeley/Turin 1971 anchor |
| Frederick E. Glave | Identity anchored (Berkeley/Turin 1970) but no explicit h-index value in results |
| Tah-Tschen Fang | No h-index value found for the Berkeley/Turin 1970 anchor; only thesis records surfaced |
| Shingo Nishikawa | No h-index value tied to the Berkeley/Turin 1969 anchor; same-name medical/animation records excluded |
| Norman P. Shein | No h-index value found for the Berkeley/Turin 1969 anchor; only thesis/publication records surfaced |
| Adnan A. Al-Shalchi | No h-index value found for the Berkeley/Turin 1966 anchor; similar-name records excluded |
| Stephen B. Weinstein | Identity anchored (Berkeley PhD 1966, OFDM/Bell Labs) but no explicit h-index value in results |
| Jeremiah F. Hayes | Identity anchored (Berkeley PhD 1966 under Turin, Concordia) but no explicit h-index value in results |
| Henry J. Scudder II | No h-index value tied to the Berkeley/Turin 1964 anchor; results dominated by same-name non-academic records |
| Albert E. Brooks | Common name; no h-index value tied to the Berkeley/Turin 1963 anchor |
| Charles Packer | Identity anchored (Berkeley PhD 2024 under Gonzalez, MemGPT) but no explicit h-index value in results |
| Daniel Rothchild | Identity anchored (Berkeley PhD 2023 under Gonzalez) but no explicit h-index value in results |
| Alvin Wan | Conflicting/fragmented records: OpenAlex record shows extraneous affiliations suggesting a merged profile, and another source gives a far lower fragment value; left blank |
| Daniel Crankshaw | Identity anchored (Berkeley PhD 2019 under Gonzalez, Clipper/GraphX) but no explicit h-index value in results |
| Anca Dragan | Unresolved multi-source conflict: h-index reported as 44, 51, and 83 across sources with very different citation totals; left blank |
| Zhiyang He | Identity anchored (Berkeley PhD 2024 under Dragan) but no explicit h-index value in results; same-name MIT record excluded |
