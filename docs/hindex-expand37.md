# h-index expand37 (2027-01-01)

- 基线：HEAD d1c6cb9（`git pull --ff-only` 因多分支提示未执行，`git fetch` 后确认 master 与 origin/master 同为 d1c6cb9、工作区当时干净），graph persons 18,955，图内已有 `h_index` 2,829 人，`data/hindex.csv` 主表 2,828 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 1,061 人（其中有战力分 77 人），取前 110 人；77 人有战力分（战力第 2,117–13,315 名，score 0.9–17.0，其中 Top1000 内 0 人），其余 33 人为 score 为空的师承端点（UC Berkeley Anca Dragan / Michael A. Harrison / Jerome R. Singer 组博士与导师本人，以师承边学位机构/年份为身份锚点）；构成以 NTU/NTHU 时钟与电源、NICT 265-GHz 接收机、Intel 224Gb/s 收发器、Samsung PAM4/相噪测量等群单篇作者（图内 1 篇者 61 人、2–3 篇者 16 人，机构字段均为空，以代表作标题与方向为身份锚点）加 Berkeley 师承端点为主）。结果：填上 **15 人**，留空 **95 人**，填充率 15/110≈13.6%（上轮 Expand36 为 5/110≈4.5%）。Top1000 内新增 **0 人**（候选 Top1000 内 0 人），Top1000 覆盖现为 441/1000（44.1%，并入后不变）。输出 `data/hindex_expand37.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,828+15=2,843 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 11（含 arioB 镜像 PDF 1）、Bohrium 4（15 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/28/27/27、批内串行一次一查，资深/冲突个案补查或打开页面核对；主批另复核 Duo Sheng Bohrium 页与 Chih-Ting Lin exaly 页）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份或师承边学位机构/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（额度耗尽、429）。
- **填充率回升至 13.6%**：本轮 33 位无战力分师承端点含多位资深学者（James N. Gray exaly h=41、Oscar H. Ibarra h=37、Walter L. Ruzzo h=36、James C. Kemp h=20、Arnaldo V. Moura Bohrium h=16、Smitha Milli h=14 等），公开源有本人作者级 h 数值；有战力分候选填上 7 人（Jeongjin Roh h=23、Chih-Ting Lin h=23、Reza Nikandish h=17、Kunio Sakakibara h=10、Duo Sheng h=10、Hyungdong Roh h=8、Yoojin Jung h=2，Yoojin Jung 记录含锚点论文本身）。身份可确认但数值不可见者留空（如 Mike Peng Li Intel Fellow 约 110 篇、Kemal Aygun Intel Fellow 90+ 篇、Norihiko Sekine NICT、Michael A. Harrison exaly 仅 44 篇碎片 h=16 未用、Andreea Bobu exaly 3 篇碎片 h=2 未用）；可见 h 为同名/合并者亦留空（如 Jun-Yu Yang 流体力学 exaly h=8、Satoshi Miura 医用机器人 alphaXiv h=10、Jenny Xiaohong Jiang Research.com 合并记录 D-index 33、Mohamed H. Mubarak 与化学家 Mohammad S. Mubarak h=57/65 混淆、Jerome R. Singer 与心理学家 Jerome L. Singer 混淆）。个别取舍：Duo Sheng 的 Bohrium 页眉缩写误作 D. Y. Sheng，但页内论文均为 Duo Sheng 本人著作（主批打开页面复核），label 已标注；Chih-Ting Lin exaly 记录疑含少量同名合并条目，label 已标注 caution；Reza Nikandish 取 Bohrium h=17（alphaXiv h=19，label 已标注两档）。自检：15 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（2–41）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：Bohrium/exaly 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（95 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Chia-Hsi Fang | The anchor author is confirmed at National Taiwan University for the analog TCXO work, but no matching h-index record was visible and the exaly hits were for differently named Fang authors |
| Mao-Ling Chiu | The buck-converter author is confirmed from National Taiwan University and now listed at National Taiwan University of Science and Technology, but the AD Scientific Index page showed no visible h value |
| Jun-Yu Yang | The visible exaly h=8 record is a fluid-mechanics/multiphase-flow author, not the TCAD fault-tolerant DLL author, for whom no h value was visible |
| I-Fang Lo | The National Taiwan University buck-converter identity is confirmed, but no h value was visible and a same-name nursing/orthopaedics author also appears |
| Yung-Chuan Su | The National Tsing Hua University DLL/TDC identity is confirmed, but no matching h-index record was visible |
| Yutao Liu | This is a very common name with homonyms in operating systems, medicine, mathematics and other fields, and no h record could be tied to the 224 Gb/s transceiver author |
| Chieh-Ju Tsai | The National Taiwan University power-converter identity is confirmed, but no h value was visible and same-name hits include a Lands' End executive and an ECG/LLM author |
| Chi Lai | The anchor author is Chi Kong Lai at National Tsing Hua University, but this short common name yielded no visible matching h-index record |
| Lin Liu | The National Tsing Hua University Reed–Solomon author is confirmed, but the name is extremely common and available author pages are explicitly disambiguation/merged records with no attributable h value |
| Ho-Jun Kim | DRAM-interface papers under this name were found, but no h value was visible and prominent homonyms include a Hanyang University plasma researcher and medical authors |
| Yu-Wei Huang | The National Taiwan University 32.768-kHz clock-generator identity is confirmed, but no h value was visible and homonyms appear in solar physics and medicine |
| Shuan Yang | The National Taiwan University reference-clock/TCXO identity is confirmed, but no h value was visible and a same-name medical author appears in enterovirus papers |
| Shan-Chih Tsou | The MediaTek analog/mixed-signal identity behind the TCXO anchor is confirmed, but no matching h-index record was visible |
| Shon-Hang Wen | The MediaTek amplifier/oscillator identity behind the TCXO anchor is confirmed across two searches, but no visible h value was found |
| Naoya Toshida | The Nagoya Institute of Technology identity on the 265-GHz receiver anchor is confirmed, but no matching h-index record was visible |
| Matthew Beach | No h record could be tied to the 224 Gb/s transceiver author, while visible same-name people include an English-literature scholar and finance/infrastructure executives |
| Toyoyuki Hagiwara | The Tokyo University of Science identity on the 258-GHz transmitter anchor is confirmed, but no matching h-index record was visible |
| Yi-Cheng Liu | The National Taiwan University mm-wave VCO/oscillator identity is confirmed, but no h value was visible and a same-name economics author also appears |
| Wei-En Lee | ADC papers under this name were found, but no visible h value could be attributed to the TCAS-II SAR ADC author |
| Min-Kyun Chae | The POSTECH high-speed I/O and DRAM-interface identity is confirmed, but no matching h-index record was visible |
| Chen-Yu Huang | The National Tsing Hua University TSV self-repair identity is confirmed, but no matching h-index record was visible for this common name |
| Shu-Yu Chang | The National Tsing Hua University multiphase DLL identity is confirmed with a single-work ORCID record, but no h value was visible and a same-name ultrafast-optics author appears |
| Ko-Hong Lin | Visible records under this name are dominated by a UTHealth Houston biomedical-informatics/drug-repurposing researcher, with no h value attributable to the chiplet frequency-doubling author |
| Shunichi Kubo | The THine identity on the 265-GHz receiver anchor is confirmed, but no h value was visible and a same-name Tohoku University semiotics/media scholar appears |
| Satoshi Miura | The THine identity on the anchor is confirmed, but the visible alphaXiv h=10 record belongs to an Institute of Science Tokyo medical-robotics associate professor, not the circuit author |
| Yohtaro Umeda | The Tokyo University of Science professor identity and roughly 100-paper record are confirmed across two searches, but no visible h value for him was found |
| Lai Chi | This appears to be the reversed name order of the same National Tsing Hua University Chi Lai/Chi Kong Lai author, and no visible matching h-index record was found |
| Ryotaro Sugimoto | Only the Tokyo Tech TMTT 2023 anchor paper and unrelated namesakes (actor, carbon-nanotube chemist) surfaced, with no h-index record for the microwave author |
| Chia-Hsiang Chang | Search returned namesakes in astronomy and neurobiology only, with no metric record matching the TFT VCO-ADC anchor |
| Hung-Che Chien | The only exaly hit was a physiology/biophysics namesake (9 articles in that department list), not the NTU TCXO author, and no h value for the anchor author was visible |
| Bong Chan Kim | Identity confirmed as Intel (Purdue PhD 2017, Hillsboro) via ORCID and the JSSC 2022 anchor, but no public h-index value was visible |
| Natsu Yamaki | Only Tokyo University of Science / Tokyo Tech publication lists containing the IMS 2021 anchor appeared, with no h-index record |
| Pei-Hsuan Wang | The NTU 40-nm VCO author was confirmed, but h-index hits belonged to other people (e.g. Pei Wang, Pei-Hsun Wang in silicon photonics), so no matching value exists |
| Ont-Derh Lin | Only the NTHU aging-sensor affiliation record appeared; all h-index hits were for other Lins, with no metric for this author |
| Ching-Jan Chen | NTU buck-converter identity confirmed across two searches, but no h-index value for him was visible in any result |
| Tatsuo Hagino | NICT terahertz identity and the A-SSCC 2021 anchor confirmed, but no h-index record surfaced |
| Mohamed H. Mubarak | NICT identity confirmed, but the only h-index hits were for Mohammad S. Mubarak (Jordan, chemistry, h=57/65), a different person |
| Norihiko Sekine | NICT terahertz research-manager identity confirmed across two searches, but no h-index value was visible |
| Mike Peng Li | Confirmed as the Intel Fellow signal-integrity expert (~110 papers, IEEE Fellow 2012) across two searches, but no public h-index value was visible |
| Hsinho Wu | Intel principal-engineer identity confirmed, but no h-index record surfaced |
| Masashi Shimanouchi | Intel design-engineer identity confirmed via DesignCon bios and patents, but no h-index record surfaced |
| Jenny Xiaohong Jiang | Intel identity confirmed, but the only metric record (Research.com "Xiaohong Jiang", 487 publications, D-index 33) is an obvious multi-namesake merge and cannot be used |
| Zhiguo Qian | Intel packaging identity confirmed via ORCID, but no h-index value for him was visible (hits were Zhiyun/Xingguo Qian) |
| Kemal Aygun | Confirmed as Intel Fellow in advanced packaging (>90–100 publications) across two searches, but no h-index value was visible, and a hematology namesake pollutes the name |
| Ka-Yi Yeh | ITRI identity confirmed via ORCID/OpenAlex for the TCAD anchor, but no h-index record surfaced |
| Tae-Young Oh | Samsung DRAM identity hinted by ISSCC 2024 GDDR7 coauthorship, but h-index hits were biomedical namesakes and no matching metric was visible |
| Ryoko Kishikawa | AIST/NMIJ metrology identity confirmed, but no h-index record surfaced |
| Hariprasath Venkataraman | Only the VLSI 2021 anchor listing appeared, with all metric hits belonging to unrelated namesakes |
| Hojin Kim | Common name with radiation-oncology, plasma and chemistry namesakes; no h-index record matching the Samsung phase-noise TDC anchor was found |
| Youngjae Cho | Samsung ADC identity and the TCAS-II 2024 anchor confirmed via researchr (16 publications), but no h-index value was visible and namesakes dominate the name |
| Byung-Jun Kang | SNU circuits identity confirmed via the TCAS-II 2021 anchor, but a same-university plasma-physics namesake dominates results and no h-index for the circuits author was visible |
| Tzu-Chuan Lin | Only the DATE 2025 anchor listing appeared; other hits were music-ML and media-conservation namesakes, with no h-index record |
| Rui-Yong Kuo | Search results confirm the ISCAS 2025 PAM-4 paper but show no h-index record for this author |
| Kyunghwan Park | Results mix several same-name researchers in mechanics, ETRI, and R&D policy with no h-index tied to the 2025 phase-shifter paper |
| Sungmin Lim | The only exaly record found lists 2018 in-memory computing papers with no evidence linking it to the TCAS-II 2024 PAM4 transmitter author |
| Yaejoon Huh | No h-index record was found for this name, only unrelated Huh profiles in neuroscience and other fields |
| Byeongcheol Lee | Results are dominated by same-name researchers in astronomy, software engineering, medicine, and computer vision, with no h-index matching the TVLSI 2023 analog optimization paper |
| Koki Sekine | The 258-GHz transmitter authorship is confirmed in Tokyo Tech listings, but no h-index profile for him was found |
| Hajime Sakai | The exaly record found merges older optics and chemistry publications and does not match the 2021 CMOS transmitter author |
| Kenta Sahara | The 258-GHz transmitter authorship is confirmed, but no h-index profile for him was found |
| Pang-Cheng Chen | The ISCAS 2024 author is at National Taiwan University, but no h-index record for him was found and other results concern a management researcher of the same name |
| Yu-Yuan Huang | All h-index records found belong to same-name researchers in neurology, chemistry, or environmental science, not the mm-wave oscillator author |
| Shisuke Hara | The name appears to be a variant of Shinsuke Hara, whose records are fragmented and conflicting across wireless-communications and NICT profiles, so no reliable h-index could be assigned |
| Philippe Level | Only STMicroelectronics PLL patent records were found for him, with no h-index profile |
| Jean-Loup Margerin | The ISCAS 2026 hybrid PLL authorship is confirmed in the proceedings table of contents, but no h-index profile for him was found |
| Xutong Wu | Results are dominated by a same-name geography researcher, and no h-index record was found for the UCD cryogenic quantum-dot controller author |
| Anna Koziol | H-index records found belong to same-name researchers in chemistry and materials, not the UCD/AGH quantum-dot controller author |
| Shouzheng Zhang | Results mix same-name researchers in statistics, materials, and mathematics, with no h-index matching the TIE 2026 PCB-embedded inductor paper |
| Yongjin Ji | The Yonsei silicon-photonics author has no h-index profile in the results, which instead show a same-name medical researcher |
| Hsiang-Chi Cheng | The ISCAS 2024 author is at AU Optronics and earlier VCO-based converter work exists, but no visible h-index value was found for him |
| Andreea Bobu | The exaly record is a fragment covering only 3 peer-reviewed articles (h=2) and conflicts with other indications of a much larger record, so it was not used |
| Brian M. Dennis | The UC Berkeley 1998 PhD under Michael A. Harrison is confirmed, but the only h-index profiles found belong to a same-name ecology professor |
| Michael A. Harrison | The exaly record covering only 44 documents (h=16) is a fragment of a career with over 200 publications, so it was not used |
| Vance Maverick | No h-index profile was found for the UC Berkeley 1997 PhD, only his later software and music activity |
| Wayne Alfred Christopher | The UC Berkeley 1994 PhD under Michael A. Harrison is confirmed, but no h-index profile for him was found |
| Pehong Chen | The only exaly h-index hit was for Peihong Chen in medicine, while the Berkeley MakeIndex author had no matching h-index record |
| Kimberly N. King | No h-index record matching the 1980 Berkeley formal-languages PhD was found, and the visible King records were other people |
| John C. Beatty | The exaly record appears corrupted by merged ACM Transactions on Graphics issue articles not authored by Beatty, so its h-index cannot be trusted for the Waterloo graphics scholar |
| Matthew M Geller | No h-index record was found for the 1975 Berkeley deterministic-parsing PhD, whose visible publications are a small 1970s theory set |
| Ivan M. Havel | No h-index record was found for the Czech theoretical computer scientist and Charles University Center for Theoretical Study figure |
| Mario Schkolnick | No h-index record was found for the database-systems researcher known for B-tree lock coupling and secondary-index optimization |
| Hervé J. P. Gallaire | No h-index record was found in two searches for the logic-programming/deductive-databases pioneer, despite clear Berkeley 1968 identity evidence |
| Donald R. Deuel | No h-index record was found for the 1967 Berkeley sequential-machines PhD |
| An H. Nguyen | The visible h-index records were for other Nguyen researchers in Vietnam, Colorado, and unrelated fields, with no institution or topic match to the 1993 Singer PhD |
| Jerome R. Singer | The visible Jerome Singer h-index records belong to Jerome L. Singer in psychology, not the UC Berkeley MRI pioneer |
| Joel Libove | No h-index record was found for the Berkeley 1981 NMR-imaging PhD and later Furaxa/Ultraview engineer |
| Joseph A. Murphy-Boesch | No h-index record was found for the distinctive NIH NMR/MRI instrumentation researcher and 1979 Singer PhD |
| Benjamin Zee | No h-index record was found for the 1977 Berkeley semiconductor-laser PhD, and the visible exaly hit was Benjamin Zeeb in food chemistry |
| Thomas P. Grover | No h-index record was found for the 1971 Berkeley NMR spin-echo flow-measurement PhD |
| Oliver C. Morse III | No h-index record was found for the 1970 Berkeley NMR blood-flow PhD |
| Alan S. Pine | No visible h-index value was found for the NIST/Alpine Technologies spectroscopy researcher, despite a matching 67-article ScienceDirect author record |
| Lawrence H. C. Lin | The visible Lawrence Lin exaly records were a biostatistician and a one-paper biomedical author, neither matching the 1965 Berkeley optical-discharge PhD |
| Istvan Gorog | No h-index record was found for the RCA/Sarnoff optics and holography researcher with a 1964 Berkeley PhD |
| Joseph Wakabayashi | No h-index record was found for the 1962 Berkeley maser-materials PhD under Jerome R. Singer |
| Leslie K. Wanlass | No h-index record was found for the 1961 Berkeley spin-echo memory PhD |
