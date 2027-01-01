# h-index expand36 (2027-01-01)

- 基线：HEAD 3dae117，graph persons 18,787，图内已有 `h_index` 2,824 人，`data/hindex.csv` 主表 2,823 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 1,009 人（其中有战力分 129 人），取前 110 人；110 人全部有战力分，战力第 847–12,750 名，score 1.5–35.2，其中 Top1000 内 1 人（Changjae Moon 第 847 名）；构成以新入图单篇作者为主：POSTECH HBC/单端收发器群、NYCU SRAM 存算与 PAM-4/接收机群、Xidian GaN/Ga2O3 器件群及 EDL/MWTL/TPEL 器件单篇作者（图内 1 篇者 98 人、score=1.5 者 72 人，机构字段均为空，以代表作标题与方向为身份锚点））。结果：填上 **5 人**，留空 **105 人**，填充率 5/110≈4.5%（上轮 Expand35 为 11/110=10.0%）。Top1000 内新增 **0 人**（候选 Top1000 内 1 人 Changjae Moon 留空），Top1000 覆盖 440/1000 → 并入后仍 440/1000（44.0%）。输出 `data/hindex_expand36.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,823+5=2,828 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 2、Bohrium 2、CityUHK Scholars（Scopus 口径）1（5 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/28/27/27、批内串行一次一查，资深/冲突个案补查或打开页面核对）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（额度耗尽、429）。
- **填充率降至 4.5%**：本轮候选单篇作者占比更高（98/110），且多为年轻作者，公开源无作者级 h 数值；填上者含资深学者 Tian-Sheuan Chang（exaly h=29，188 篇）与器件方向 Feng Zhu（CityUHK Scopus h=7）、Qinglong Yan（exaly h=8）、Yanjing He（Bohrium h=7，记录含锚点论文本身）、Mengyang Kang（Bohrium h=1，6 篇，把握相对最低，label 已标注）。身份可确认但数值不可见者留空（如 Alexander Koelpin TU Hamburg 资深教授 300+ 篇但无可见 h、Chien-Nan Liu NYCU 教授记录合并原子物理同名、Weitao Pan alphaXiv 66 篇无 h 值）；可见 h 为同名者亦留空（如 Yu-Hsiang Chen MD Anderson 分子生物 h=5、Waleed Ahmad 环境催化 h=5、Domingo Garcia 医学/天体物理 h=14/76、Mohsin Tarar 合并碎片 h=4、Anupreetham 单名 alphaXiv h=8 无锚点论文无法确认同一人）。自检：5 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（1–29）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：CityUHK Scholars 为 Scopus 口径、Bohrium/exaly 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（105 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Changjae Moon | POSTECH HBC-transceiver identity confirmed in a supplement search, but no matching aggregator record with a visible h-index was found |
| Myungguk Lee | No matching exaly/alphaXiv/AD Scientific Index record with a visible h-index was returned |
| Iksu Jang | Only a condensed-matter physics namesake at National Tsing Hua University appeared; no HBC-transceiver record with an h-index was found |
| Yu-Ping Huang | Results were namesakes in quantum optics, biomechanics and other fields (e.g. Yongping Huang exaly h=51, a different person); no circuit-design record with an h-index was found |
| Won Joon Choi | Only an exaly co-author row (1 article, 20 citations) inside a merged Jeong-Ho Chae profile with no h value shown, plus Samsung-executive and chemistry namesakes; no usable h-index |
| Wei-Jhih Jian | Anchor paper confirmed (VLSI 2022 phase-noise circuit with Wei-Zen Chen), but no aggregator record with a visible h-index was found |
| Hyoseok Song | No matching record with a visible h-index was returned |
| Kwangmin Kim | Only namesakes in medicine, history and chemistry appeared; no analog-optimization record with an h-index was found |
| Yu-Sian Liao | No matching record with a visible h-index was returned |
| Jaehyun Ko | Only namesakes in medicine and gas sensing appeared; no HBC-transceiver record with an h-index was found |
| Shih-Hang Kao | Identity confirmed via co-author alphaXiv pages listing the anchor SRAM paper, but his own h-index is not shown (h=28/h=22 there belong to co-authors) |
| Sungyu Jeong | No matching record with a visible h-index was returned |
| Hao-Kai Mo | No matching record with a visible h-index was returned |
| Ding-Hao Wang | No matching record; results split into unrelated Ding/Hao Wang namesakes with no ADC record or h-index |
| Jun-Seok Beom | No matching record; only unrelated exaly surgery pages and other Jun-Seok namesakes appeared |
| Junung Choi | No matching record; Injun Choi (alphaXiv h=18) and Hyunjun Choi (h=7) are different people |
| Yuan-Sheng Lee | Only a microfluidics namesake appeared; no receiver/CDR record with an h-index was found |
| Yu-Hsiang Chen | AD Scientific Index hit is a molecular-biology namesake at MD Anderson with h=5, not the CDR receiver author |
| You-Cheng Tu | No matching record with a visible h-index was returned |
| Jaeik Cho | Only namesakes (poker player, IBM Korea, railway engineering) appeared; no circuit-design record with an h-index was found |
| Siou-Sian Lin | No search results at all for an aggregator record |
| Yu-Ting Lin | Anchor PAM-4 transmitter paper confirmed, but only namesakes (e.g. plasma-fusion Yu-Ting Lin) otherwise; no h-index record found |
| Yi-Wei Chang | alphaXiv hit is a UPenn cryo-ET biochemistry namesake with 116 papers; no receiver-author record with an h-index was found |
| Yang-Chan Hung | Identity confirmed via co-author alphaXiv pages listing the anchor SRAM paper, but his own h-index is not shown |
| Puneet Kanwar Kaur | Only INO instrumentation-physics mentions appeared with no h-index, and identity versus the anchor paper could not be confirmed |
| Shawn Ming | No matching record; Xiaoming (Shawn) He (alphaXiv h=64, bioengineering) and a nanomedicine Shawn (h=205) are namesakes |
| Shih-Yu Chen | Only namesakes in mathematics and medicine appeared; no phase-interpolator layout record with an h-index was found |
| Ting-Wei Xu | No matching record; Ting Xu (neuroscience) and Ling Xu (exaly h=59) are different people |
| Shawn Min | No anchor-matching exaly, alphaXiv, or AD Scientific Index profile with a visible h-index was found for the CDR receiver author |
| Jihoon Park | Search results pointed to unrelated robotics and human-body-communication authors, with no anchor-matching profile showing an h-index |
| I-Wen Wang | Only coauthors' alphaXiv profiles were found; no profile for this SRAM author with a visible h-index appeared |
| Bing-Han Liu | Only coauthors' alphaXiv profiles were found; no profile for this SRAM author with a visible h-index appeared |
| Yu-Chia Chen | The visible alphaXiv profile is an NLP/OpenAI researcher, not the subthreshold SRAM author, so the identity does not match the anchor |
| Chien-Nan Liu | The NYCU professor identity matches, but neither search showed a visible h-index, and one aggregator record merges him with an atomic-physics homonym |
| Anik Biswas | The analog-layout paper was found, but no author profile with a visible h-index was returned |
| Jiyun Lee | The visible exaly profile covers oncology publications and is a homonym or merged record, not the single-ended transceiver author |
| Seungho Han | Search results pointed to a Kyoto University neutrino-physics homonym, with no anchor-matching h-index profile |
| Dongguo Fan | The Xidian University GaN trench MOSFET author was confirmed, but no profile with a visible h-index was returned |
| Guoliang Peng | No anchor-matching profile with a visible h-index was found for the Xidian GaN author |
| Maojun Wang | The Peking University GaN MOSFET professor was confirmed, but no exaly or AD Scientific Index record with a visible h-index was returned |
| Jianghan Zhao | The β-Ga2O3 device author was found in related papers, but no profile with a visible h-index appeared |
| Zhen Yuan | The AlScN memcapacitor paper was found, but no author profile with a visible h-index was returned |
| Wenjun Liu | The Xidian University GaN HEMT author was confirmed, but no profile with a visible h-index was returned |
| Sihan Sun | No anchor-matching profile with a visible h-index was found for the Ga2O3 heterojunction FET author |
| Wenqi Zhang | Search results mixed several perovskite and non-perovskite homonyms, with no anchor-matching profile showing an h-index |
| Qin Lu | No anchor-matching profile with a visible h-index was found for the wide-bandgap perovskite solar author |
| Junyi Ma | No anchor-matching profile with a visible h-index was found for the Ga2O3 heterojunction diode author |
| Jun Yuan | Visible h-index records belong to organic-solar-cell and materials-physics homonyms, not the Ga2O3 diode author |
| Ruoshi Peng | No anchor-matching profile with a visible h-index was found for the Ga2O3 heterojunction diode author |
| Shaodong Xu | The only visible exaly record was for Xiaodong Xu, a different person, and no anchor-matching h-index profile appeared |
| Xiaojin Chen | Search results returned Xiaojuan Chen and unrelated AlN/GaN work, with no anchor-matching profile showing an h-index |
| Lei Xie | The Xidian GaN author appears in related papers, but visible h-index records belong to homonyms and none matches the anchor |
| Xinhao Wang | The Xidian GaN p-FET author was confirmed in related papers, but no profile with a visible h-index was returned |
| Xue Shen | No anchor-matching profile with a visible h-index was found for the AlGaN/GaN HEMT van der Waals epitaxy author |
| Yaning Zhang | No anchor-matching h-index record was visible; returned results concerned other AlGaN/GaN HEMT authors |
| Ziyan Wan | No matching record was found; the visible exaly profile was for the differently named Ziyan Wang and unrelated biomedical work |
| Lu Yu | The name is highly ambiguous and no GaN-HEMT profile matching the anchor was visible |
| Xiaoyan Li | The visible h-index profile belonged to a Tsinghua solid-mechanics researcher, not the microwave GaN HEMT author |
| Liaoliang Zhu | Diamond-device papers were visible, but no author profile with a visible h-index matching the anchor was returned |
| Jintao Meng | Visible h-index profiles concerned computing, protein-ligand, and data-mining researchers rather than the diamond-MOSFET author |
| Yaoyu Han | No h-index record matching the CsPbBr3 X-ray-detection anchor was visible |
| Zhuangjie Xu | Anchor-matching CsPbBr3 detector papers were visible, but no corresponding h-index profile was returned |
| Fuhui Bai | No h-index profile matching the Xidian perovskite-detector anchor was visible |
| Yunlong Zhang | Returned profiles and papers concerned other researchers or fields, with no anchor-matching h-index visible |
| Wei Hu | The visible h-index profile was for a UCLA dielectric-elastomer researcher and did not match the ferroelectric-transistor anchor |
| Linyue Liu | Diamond-radiation-detector papers matched the field, but no author h-index record was visible |
| Leming Jiao | Ferroelectric-memory papers matched the field, but no corresponding h-index profile was returned |
| Pierre Bisiaux | The anchor paper was visible, but no author profile with a visible h-index was returned |
| Hélène Esch | No h-index record matching the hybrid-PLL anchor was visible |
| Yunzhao Shi | No h-index profile matching the GaN microwave-limiter anchor was visible |
| Mingyuan Weng | No matching record was found; the visible h-index result was for Minghang Weng in another field |
| Qu Zhang | No h-index profile matching the ultrawideband continuous-mode power-amplifier anchor was visible |
| Peiyao Liu | Visible records concerned several unrelated researchers and fields, none matching the power-amplifier anchor |
| Ziyan Wang | The visible exaly profile covered biomedical, environmental, and health-economics work, not the power-amplifier anchor |
| Chaoqun Zhang | The visible exaly profile was for a Jilin University materials researcher and did not match the GaN rectifier anchor |
| Zhilin Qiu | GaN-rectifier papers were visible, but no corresponding author h-index record was returned |
| Chun-Zhou Shi | No h-index record matching the GaAs power-amplifier anchor was visible |
| Shao-Hua Yang | Visible records concerned unrelated biomedical and other researchers, with no GaAs power-amplifier h-index profile found |
| Kangqi Li | No exaly/alphaXiv/AD Scientific Index profile matching the GaN power-module anchor was returned; results were for other researchers/topics |
| Qiao Du | No matching profile was returned; visible h-index records were for Xingdu Qiao (optics, h=13) and other Du authors, not the GaN-module coauthor |
| Xintong Qu | No author profile or visible h-index matching the β-Ga2O3 rectifier anchor was returned |
| Hongjin Liu | No h-index profile for this Hongjin Liu was returned; results covered other hardware-Trojan/GNN papers and authors |
| Jiangyi Shi | No matching profile was returned; the only Scopus h=6 snippet was an unnamed Wuhan marine-equipment author, inconsistent with the Xidian/hardware-Trojan context, and other Shi records were different people |
| Weitao Pan | The alphaXiv profile matches Xidian University and lists 66 papers including GNN/hardware work, but no h-index value was visible in the search snippet or on the opened page |
| Eunji Song | No matching profile was returned; visible Eunji Song results concerned wolf introgression and Russian humanities, not memory-interface modeling |
| Jack Blauert | No exaly/alphaXiv/AD Scientific Index profile or visible h-index for Jack Blauert was returned |
| Waleed Ahmad | The AD Scientific Index Waleed Ahmad (h=5) is in environmental catalysis at Korea University of Science and Technology, inconsistent with the contactless-communication anchor; other Ahmad records were also different people/fields |
| Domingo Garcia | Visible records were Garcia-Domingo M. in medical/health sciences (h=14) and Domingo Aníbal García Hernández in astrophysics (h=76), neither matching the IMS contactless-link anchor |
| Hassan Ali | Multiple same-name records were returned (e.g. Portugal engineering h=6, Memphis power-systems h=44, Ali Hassan exaly records), none matching the IMS 2021 contactless-link author |
| Anupreetham | The single-name alphaXiv profile shows h=8 and 11 papers on FPGA/AI acceleration, SNNs and Torch2Chip, but shows no affiliation or the SSCL 2024 3-D in-sensor DVS anchor paper, so identity with the anchor author cannot be confirmed |
| Hyun-Bae Lee | No h-index profile matching the PAM4 memory-testing anchor was returned; results included Samsung semiconductor patents and unrelated CMP/PLL items |
| Byeongseon Ko | Essentially no relevant results and no h-index profile matching the anchor were returned |
| Jeonghyeon Han | No author profile or visible h-index matching the 48-Gb/s PAM-4 transceiver anchor was returned |
| Alexander Koelpin | Identity as the senior TU Hamburg high-frequency professor with 300+ publications is confirmed, but no h-index value was visible in either search; the exaly Brandenburg listing (80 publications) is only an affiliation fragment without an h value |
| Ook Kim | No Ook Kim profile was returned; visible records were Dae-Ok Kim, Deok Ho Kim and other different Kim authors |
| Kevin E. Drenkhahn | No exaly/alphaXiv/AD Scientific Index profile or visible h-index was returned |
| Anna Peczek | Peczek appears as a SiGe BiCMOS/microwave-photonic coauthor consistent with the anchor, but no h-index profile/value was returned |
| Mohsin Tarar | The exaly Mohsin M Tarar record (h=4, 12 articles) lists CMOS distributed power amplifiers, does not contain the IMS 2021 optoelectronic-oscillator anchor paper, and includes an unrelated perovskite-solar-cell article, indicating a merged/fragmented record |
| Geunyong Kim | No matching profile was returned; visible Geun-Young/Geun-Yong Kim results concerned currency-internationalization politics, not the cryogenic LNA |
| Insu Jeon | Visible Insu Jeon results concerned interfacial mechanics/thin films and an LLM-debate paper, with no cryogenic-LNA h-index profile |
| Jaeho Shin | Visible Jaeho Shin results were in helium physics, materials, biotechnology and toxicology, with no profile matching the cryogenic CMOS LNA anchor |
| Hui-Dong Gwon | No search results and no h-index profile were returned |
| Thiemo Herbel | Herbel appears in the Ulm/Kissinger high-frequency context consistent with the anchor, but no h-index profile/value was returned |
| In-Woo Jang | Visible In-Woo Jang results were in medicine and Korean cinema, with no digital-PLL h-index profile |
| Dongjun Lee | A Hanyang University VCO/PLL affiliation hint for Dongjun Lee was returned, but no exaly/alphaXiv/AD Scientific Index h-index value was visible, and the name is common |
