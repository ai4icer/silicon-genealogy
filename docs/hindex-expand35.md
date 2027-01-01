# h-index expand35 (2027-01-01)

- 基线：HEAD cec600b，graph persons 18,635，图内已有 `h_index` 2,813 人，`data/hindex.csv` 主表 2,812 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 968 人（其中有战力分 195 人），取前 110 人；110 人全部有战力分，战力第 2,540–12,636 名，score 1.5–14.0，其中 Top1000 内 0 人；构成以 pool37 新入图作者为主：Samsung HBM4/HBM 接口群、Intel PAM-4/耦合振荡器群、TSMC PIM 群、NTU 雷达/超构器件群、Ericsson/Linköping ADC 群及 TED GaN/Ga2O3/InP 器件单篇作者（图内 1 篇者 103 人、score=2.1 者 66 人，机构字段均为空，以代表作标题与方向为身份锚点））。结果：填上 **11 人**，留空 **99 人**，填充率 11/110=10.0%（上轮 Expand34 为 3/110≈2.7%）。Top1000 内新增 **0 人**（候选 Top1000 内 0 人），Top1000 覆盖 438/1000 → 并入后仍 438/1000（43.8%）。输出 `data/hindex_expand35.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,812+11=2,823 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 8（含 huf.us 镜像 2）、alphaXiv 2、AD Scientific Index 1（11 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/28/28/26、批内串行一次一查，资深/冲突个案补查或打开页面核对，William G. Vandenberghe 由主批打开 exaly 页面复核）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（额度耗尽、429）。
- **填充率回升至 10.0%**：本轮候选虽仍以单篇作者为主（103/110），但含多位资深学者（Mark Tehranipoor、Dmitri Nikonov、William G. Vandenberghe、Hao Chi Zhang、Shoushun Chen、Gregory K. Chen、Liter Siek 等），公开源有本人作者级 h 数值；其余多为身份可由锚点确认但无公开 h 数值（Samsung HBM 群、TSMC PIM 群、Broadcom SerDes 群），或可见 h 值为同名者（Dongwoo Kang 运动肿瘤学 exaly h=17、Ali Nazemi 水文 alphaXiv h=29、Peng-Fei Wang 复旦 GaN 同名 h=21、Hyung-Rok Do 首尔大航空 h=33、Ji-Young Kim 合并记录 h=42 等）或合并/碎片记录（Ian Young 472 篇合并医学记录 h=77、Sinho Lee 1 篇碎片 h=1、Christer Jansson 读出 IC 碎片 h=3/7 不含锚点），均留空不凑数。个别取舍：William G. Vandenberghe 取 exaly documents 口径 h=37（打开页面显示 156 篇；检索摘要 peer-reviewed 档 h=33，label 已标注两档）；Sunghwan Joo 4 为 exaly（huf.us 镜像）口径，记录含 HBM3 JSSC 2023 论文与锚点同作者链、但不含 2026 HBM4 锚点论文本身，label 已标注，把握相对最低。自检：11 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（4–94）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：AD Scientific Index 为 Scholar 系、alphaXiv 为 Scholar 镜像系、exaly 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（99 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Tsung-Che Lu | No h-index record found; results show the TSMC/NYCU circuit author and a same-name English-literature scholar, but no matching metric profile |
| Dongwoo Kang | The exaly record found (85 publications, h=17) matches the exercise-oncology Dong-Woo Kang, not the PAM-3 on-chip-link author |
| Jeonghyeon Lee | Only same-name records in nano-bio/chemistry and other fields were found, with no HBM-receiver author profile or h-index |
| David E. Duarte | The Intel temperature-sensor author was confirmed (47 publications on ResearchGate) but no visible h-index was found |
| Gibran Limi Jaya | NTU thesis and anchor-paper records were found, but no author profile with an h-index |
| Haoru Xing | The only named profile found is a computer-science Haoru Xing, not the GaN switch author, and no matching h-index record appeared |
| Hoyeon Cho | Results point to same-name medical and other-field authors, with no HBM-interface profile or h-index |
| Jinyeon Kim | The alphaXiv profile found (h=3) is an embodied-AI researcher, not the HBM4 DRAM coauthor |
| Ho-Joon Shin | The exaly-listed Ho-Joon Shin is an Ajou microbiology author (27 articles), not the HBM DQ-receiver coauthor |
| Chang-Soo Yoon | SNU resonant-clock authorship was confirmed, but no h-index profile was found |
| Sinho Lee | The exaly record is a 1-article fragment (h=1, 2024 digital CDR) that does not contain either anchor paper |
| James Ayers | Intel coupled-oscillator authorship was confirmed, but no matching h-index profile was found |
| Helen Zhang | The exaly record found is Hao Helen Zhang in statistics (h=24), a common-name mismatch for the 5G transmitter author |
| Jun-Soo Park | The alphaXiv profile found (h=2) is an NLP researcher, not the PAM-3 on-chip-link coauthor |
| Bolin Ji | The exaly record (58 publications, h=18) is in materials/chemistry, not the GaN SPST switch work |
| Ji-Young Kim | The exaly record (257 articles, h=42) is a merged common-name profile with no HBM anchor match |
| Youngsik Lee | No matching HBM author profile or h-index was found; results were same-name authors in other fields |
| Yong-Min Kim | The AD Scientific Index profile found (h=25) is a plant-science researcher, not the HBM4 coauthor |
| ChiSung Oh | Samsung HBM authorship was confirmed from earlier HBM papers, but no h-index profile was found |
| Kyu-Ha Shim | No h-index profile was found; only the HBM4 author listing and an unrelated image-sensor record appeared |
| Haesuk Lee | Samsung HBM3/FIM-DRAM authorship was confirmed, but no h-index profile was found |
| Young-Yong Byun | Samsung HBM2E/HBM3 authorship was confirmed; the only exaly h-index nearby was for Yong-Hoon Byun in geotechnical engineering (h=16) |
| ChangHyun Bae | No matching HBM author profile or h-index was found; results were same-name authors in other fields |
| Joohwan Kim | No matching HBM author profile or h-index was found; results were same-name authors in EUV, display, and plant science |
| Je-Min Ryu | Samsung HBM authorship was confirmed; the exaly record found is Jae-Min Ryu in biomedicine (4 articles, h=3) |
| Shin-haeng Kang | Samsung HBM-PIM authorship was confirmed, but no h-index profile was found |
| Young-Uk Chang | No author profile or h-index was found beyond the HBM4 author listing |
| JaeKyung Lee | Only exaly record found is an education researcher (56 articles, h=19); no Samsung/HBM DRAM record with an h-index |
| JongTae Hwang | No h-index record found; hits are EMC/VCO stripline papers and unrelated namesakes, with no anchor-matching profile |
| Daehwan Seo | No h-index record found; search returned only unrelated namesakes and no DRAM author profile |
| Ki-Heon Na | No h-index record found; only a dblp person listing and the HBM4 anchor reference appeared |
| Kyung-Soo Ha | Samsung DRAM/HBM identity confirmed (LPDDR5 JSSC 2020, HBM leadership), but no public h-index value was visible; other hits are medical namesakes |
| Sang-Joon Hwang | Samsung Memory/DRAM/HBM executive identity confirmed, but no public h-index record was found; a genetics namesake also appeared |
| Zhi Huang | Common name with no institution/direction-matching h-index record for the fractional-divider author |
| Ali Nazemi | h-index records found belong to a Concordia hydrology researcher (alphaXiv h=29; exaly h=17), not the Broadcom/SerDes author |
| Jun Cao | Broadcom serial-link identity confirmed via co-authorship with Afshin Momtaz, but h-index records found are for energy/metamaterial namesakes (h=10, h=27, h=4) |
| Afshin Momtaz | Broadcom senior SerDes identity confirmed (36 publications on researchr), but no public h-index value was visible |
| Xin Ding | Common name; no QVCO/PGA-matching h-index record found, hits are medical/AI namesakes |
| Pengru Yan | Xidian Ga2O3/Mist-CVD identity confirmed, but no h-index record was found |
| Peng-Fei Wang | Exaly h=21 (82 articles) is the Fudan GaN HEMT professor; the anchor author co-authors with Xidian's Min-Han Mi, so this is a same-field namesake and was not used |
| Min-Han Mi | Xidian AlGaN/GaN HEMT identity confirmed, but no h-index record was found |
| Hang-Bo Yue | No h-index record found for the InP HEMT author; hits are unrelated namesakes |
| Yong-Bo Su | Institute of Microelectronics CAS InP HEMT identity confirmed, but no h-index value was visible |
| Xiao-Lin Hu | Anchor IMPATT paper confirmed in search results, but no matching h-index record was found |
| Wen-Lu Yang | Xidian GaN HEMT identity confirmed; the only exaly h=21 record is for Weilu Yang in environmental catalysis, a different person |
| Anupreetham Anupreetham | Cornell Tech identity and anchor co-authorship confirmed, but no h-index record was found (ACM shows only 2 publications, no h) |
| Pragnya Sudershan Nalla | University of Minnesota/chiplet identity and anchor co-authorship confirmed, but no h-index record was found |
| Jeong-Eun Song | No die-to-die/interface-matching h-index record; hits are polymer/biomaterials and medical namesakes |
| Honggyoo Ahn | SNU/SK hynix interface identity and anchor co-authorship confirmed, but no h-index record was found |
| Minchang Kim | Only h-index record found is a recommender-systems namesake (alphaXiv, 3 papers, h=1), not the SNU interface author |
| Kevin Lee | Columbia STAR-SRAM identity confirmed (Kevin C. Lee), but h-index hits are for medical/biology namesakes with no circuit-matching record |
| Rinkle Jain | Intel/Portland RF identity suggested by UWB transceiver co-authorship, but no h-index record was found |
| Christer Jansson | Plant-biology namesake has h=33-51; a possible readout-IC fragment (3 articles, h=3; 18 docs, h=7) lacks the anchor ADC paper, so no value was used |
| Erik Backenius | Linköping/Ericsson mixed-signal identity confirmed, but no h-index record was found |
| Mikael Normark | No h-index record found for the Ericsson ADC author; hits are unrelated |
| Prakash Harikumar | ADC papers at Linköping found but no h-index value visible in search results |
| Andreas Leidenhed | No matching author record found; results were similarly named Andreas researchers in other fields |
| Sunny Sharma | Common name; SAR ADC papers found but no h-index record with anchor match visible |
| Peter Sjögren | Same-name mathematics record at Chalmers found, no ADC author h-index record |
| Hyunkyu Park | Same-name tactile sensing record h=10 at Samsung Advanced Institute of Technology, not the HBM transceiver author |
| Gyeongha Ryu | Hanyang/Samsung memory papers found but no h-index value visible |
| Wenjuan Fan | Common name with ceramics/neurobiology records, no avalanche photodiode author h-index record |
| Thomas Tsai | Common name; finance/health/other Tsai records found, no BAW oscillator author h-index record |
| Hyung-Rok Do | Same-name Seoul National University aerospace professor h=33, not the CDR author |
| Hadi M Kamali | Identity confirmed as UCF hardware-security assistant professor with 115 alphaXiv papers, but no h-index value visible in search or opened page |
| Farimah Farahmandi | Identity confirmed as University of Florida hardware-security professor, but no h-index value visible in search results |
| Joon-Seok Kwon | ORCID shows only the anchor TCAS-I 2026 paper at Hanyang University, no h-index record; other same-name record is urology |
| Jihoon Jang | Common name; no KWS-CIM author h-index record with anchor match found |
| Andreas Mai | SiGe/mm-wave papers found but no h-index value visible for this author |
| Stephen Kim | Common name; Intel PAM-4 related author traces found but no h-index record with anchor match |
| Matthew Clark | Common name; spectrum-sharing Aerospace Corporation record found, no Intel PAM-4 transmitter h-index record |
| Afonso Teles | No matching transmitter author record; results were judoka and unrelated Portuguese researchers |
| Rushdy Saba | PAM4/optical transceiver papers found but no h-index value visible |
| Doohee Son | SPAD papers in Yonsei ADS Lab found but no h-index record visible |
| Eo-Jin Kim | Yonsei/KIST SPAD graduate-student papers found but no h-index record; same-name pathology professor record rejected |
| Hanseung Lee | Same-name visual analytics record h=11 found, not the SPAD author; no SPAD h-index record |
| Jaehyung Jang | Senior materials/energy researcher Jae-Hyung Jang h=44 found, not matching the SPAD author record |
| Kyung-Do Kim | SK hynix SPAD collaborator traces found but no h-index record; same-name plant/urology records rejected |
| Jongchae Kim | SK hynix SPAD papers found but no h-index value visible |
| Sangjin Pack | No matching h-index record found; results were an unrelated neuroscience author and a company profile |
| Changwon Jung | No matching h-index record found; results were unrelated medical and other same-name records |
| Ian Young | Exaly record with 472 publications and h=77 is a merged medical/laboratory-medicine record, and the Intel-matching Research.com page showed no h value |
| Ivan Siuchuang Lu | Samsung 5G/RF papers were found, but no h-index record matching the anchor was visible |
| Kyugun Kim | No matching h-index record found; exaly results were for differently named authors |
| Mengda Mao | NTU GaN power-amplifier papers were found, but no matching h-index value was visible |
| Pilsoon Choi | NTU/MIT GaN papers were found, but no matching h-index value was visible |
| Ziwen Huang | Results were dominated by a Fermilab superconducting-qubit researcher and other same-name authors, with no h record for the NTU GaN metadevice author |
| Wei-Hsiang Wang | TSMC anchor affiliation was visible, but h-index results were for same-name CFD, physics, and wireless researchers |
| Fred Kuo | No TSMC-matching h-index record found; results were unrelated authors |
| King-Ho Tam | TSMC patents and packaging papers were found, but no matching h-index value was visible |
| Tom Chen | Exaly record with 30 peer-reviewed articles and h=9 belongs to a Colorado State VLSI/biosensor professor, not the TSMC PIM author |
| Mei Wong | No TSMC-matching record found; exaly results were for Mei Lie Wong, Mee Lian Wong, and other unrelated authors |
| Wei-Pin Changchien | Patents and test papers were found, but no matching h-index value was visible |
| Frank Lee | Exaly record with 6 articles and h=6 is for 2D-materials research, not the TSMC 3D-IC author |
| Andrii Sokolov | Bohrium record with 5 papers and h=3 is for a Ukraine quantum-optics author and does not include the Equal1/UCD CMOS quantum anchor papers |
| Chao Liu | Common-name exaly records were medical, dental, chemistry, and other fields, and a Shandong University GaN supplement search showed no h value |
| Yuanyuan Xie | Exaly record with 6 articles and h=4 is University of Utah neuroscience, not the Xidian GaN author |
| Yuchuan Ma | GaN vertical MOSFET papers were found, but no matching h-index value was visible |
| Changfa Sun | No matching h-index record found; results mixed biomedical same-name papers with the GaN anchor |
