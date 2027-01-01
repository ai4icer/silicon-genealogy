# h-index expand38 (2027-01-01)

- 基线：HEAD 1e8f22c（Expand37 并入后），graph persons 19,116，图内已有 `h_index` 2,844 人，`data/hindex.csv` 主表 2,843 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式；只认 `## 留空` 开头章节，expand10–12 的「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,107 人，其中有战力分 62 人、score 为空师承端点 1,045 人，取前 110 人；62 人有战力分（战力第 2,371–13,379 名，score 0.9–15.0，其中 Top1000 内 0 人），其余 48 人为 score 为空的师承端点（persons 数组序，紧接 Expand37 末位 James C. Kemp 的 Singer 组之后：Amnon Yariv、Armando Fox 组、Thomas F. Budinger 组、Edwin R. Lewis 组、Angjoo Kanazawa 组、Avishay Tal 组、Edward L. Keller 组、Stella Yu/Michael Lustig 组、Jack Gallant 组、William G. Oldham 组，以师承边学位机构/年份为身份锚点）；有战力分段构成以 SKKU 无线充电/PMIC、Tokyo Tech/Murata/DISCO interposer 与 MEMS 加速度计等群作者为主）。结果：填上 **14 人**，留空 **96 人**，填充率 14/110≈12.7%（上轮 Expand37 为 15/110≈13.6%）；有战力分段填上 4/62，师承端点段填上 10/48。Top1000 内新增 **0 人**（候选 Top1000 内 0 人），Top1000 覆盖现为 441/1000（44.1%，并入后不变）。输出 `data/hindex_expand38.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,843+14=2,857 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 4（含 huf.us 镜像 PDF 1）、Top 2% Scientists Lookup（Scopus 口径）2、alphaXiv 2、College Monte Carlo 2、Bohrium 1、AD Scientific Index 1、Research.com 1、Scholar Feed 1（14 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（串行一次一查，资深/冲突个案补查 Bohrium/exaly/alphaXiv/AD 定向查询或打开页面核对，如 Amnon Yariv、Edward L. Keller、Stella Yu、Xin Lyu、Michael J. Murray III、Hongxun Wu）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份或师承边学位机构/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或限流，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（额度耗尽）。
- **填充率 12.7%，与上轮接近**：师承端点段含多位资深学者（Amnon Yariv exaly 主记录 h=103、Angjoo Kanazawa AD h=65、Jack Gallant h=58、Edward L. Keller Research.com h=52、Armando Fox 与 Thomas F. Budinger Scopus 口径 h=47 等）；有战力分段填上 4 人（Katsuyuki Machida h=12、Parthojit Chakraborty h=9、Jim Bartels h=6、Pervesh Kumar h=3）。身份可确认但数值不可见者留空（如 Ludovico Minati 200+ 篇、Takayuki Ohba、Masato Sone 342+ 篇、Avishay Tal、Patricia D. Daniels）；可见 h 为同名/合并/碎片者亦留空（如 Sungwoo Moon 合并记录 h=6、Masato Sone exaly 29 篇碎片行、Yoshihiro Miyake Research.com 合并记录、Michael J. Murray III 营养医学同名 h=15、Xin Lyu exaly 99 篇合并 h=21、Stella Yu Scopus 碎片 h=24/73 篇与其 210 篇记录矛盾、Edwin R. Lewis exaly 芯片无 h 数值）。个别取舍：Amnon Yariv 取 exaly 主记录 h=103（碎片子记录 h=42–80 已在 label 标注）；Angjoo Kanazawa 取 AD/Google Scholar 口径 h=65 而非 Scopus 口径 h=22（CS 会议论文低估，label 已标注）；Edward L. Keller 的 Research.com 记录 overview 含少量异领域合并条目，但核心 96 篇神经科学记录与代表作、Smith-Kettlewell 机构均吻合，label 已标注 caution。图内拆分同一人两对（ByeongGi Jang / Byeong-Gi Jang、Yeonjae Jung / Yeon Jae Jung）均在留空表注明。自检：14 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（3–103）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：Bohrium/exaly/alphaXiv/AD Scientific Index/Research.com/Scholar Feed/College Monte Carlo 覆盖各异，Top 2% 为 Scopus 快照口径（对 CS 会议论文系统性低估），均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（96 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Ju-Won Oh | The SKKU identity behind the TCAS-I 2025 boost-converter anchor is confirmed, but no visible h-index record was found |
| Jong Wan Jo | The SKKU wireless-charging/energy-harvesting group identity is confirmed, but no matching h-index record was visible |
| Ludovico Minati | The Trento/Tokyo Tech/UESTC chaotic-oscillator researcher (200+ papers) is clearly identified across three searches, but his Research.com page showed no h value and exaly/Bohrium yielded no visible h |
| Arash Hejazi | The SKKU wireless-power identity is confirmed, but no h-index record was visible |
| Danial Khan | The SKKU PhD 2020 / KAUST postdoc identity is confirmed, but no h-index record was visible |
| Kyosuke Kobinata | The Tokyo Tech/DISCO interposer identity is confirmed, but no h-index record was visible |
| ByeongGi Jang | The SKKU identity is confirmed but no h value was visible; this appears to be the same person as candidate Byeong-Gi Jang, split in the graph |
| Qurat ul Ain | The SKKU PhD 2023 / NUST assistant-professor identity is confirmed and her homepage links Google Scholar, but no h value was visible (Scholar returned 403 and was not retried); a same-name pharmacology h=10 record was not used |
| Sung-Jae Lee | The SKKU PMIC doctoral-student identity is confirmed, but this common name yielded no attributable h value |
| Yeonjae Jung | The SKKU/SKAIChips identity is confirmed but no h value was visible (same-name bioinformatics hits aside); this appears to be the same person as candidate Yeon Jae Jung, split in the graph |
| Hansol Kim | This very common name yielded no h record that could be tied to the ISSCC 2025 wireless-charging anchor |
| Syed Adil Ali Shah | The SKKU identity is confirmed, but no h-index record was visible |
| Muhammad Basim | The SKKU doctoral-student identity is confirmed, but no h-index record was visible |
| Kazuki Maari | Only the NS Solutions anchor paper surfaced, with no h-index record |
| Tatsuya Funaki | The Murata/Tokyo Tech interposer identity is confirmed, but no h-index record was visible |
| Reza E. Rad | The SKKU/SKAIChips identity is confirmed, but no h-index record was visible |
| Seokkee Kim | The SKKU/SKAIChips identity is confirmed but no h value was visible, and a same-name SNU 2001 record makes merging doubtful |
| Joon-Mo Yoo | The SKKU/SKAIChips identity is confirmed, but no h-index record was visible |
| Khuram Shehzad | The SKKU PhD 2021 / SKAIChips chief-engineer identity is confirmed, but no h value for him was visible; a same-name ecology h=27 record was not used |
| Deeksha Verma | The SKKU ADC identity is confirmed, but no h-index record was visible |
| Byeong-Gi Jang | Same person as candidate ByeongGi Jang (graph split); no h value was visible |
| Muhammad Asif | The SKKU LDO identity is confirmed, but the visible h records are namesakes (exaly chemistry h=39, alphaXiv KFUPM h=55) and were not used |
| Ryo Onishi | Only the ASP-DAC 2021 capacitive-sensor anchor surfaced; the visible 182-paper alphaXiv record is a same-name Tokyo Tech fluid-mechanics professor and was not used |
| Kohei Shibata | The Tokyo Tech MEMS accelerometer-group identity is confirmed, but no h-index record was visible |
| Hyunsu Kim | The ISSCC 2025 wireless-charging anchor identity is confirmed, but the visible Bohrium h=7 record is a same-name Bucketplace computer-vision researcher and was not used |
| Gyeongho Namgoong | The UNIST wireless-power identity (Franklin Bien group) is confirmed, but no h-index record was visible |
| Woojin Park | The UNIST wireless-power identity is confirmed, but the visible AD Scientific Index h=26 record is a same-name KAUST graphene researcher and was not used; no h for the anchor author was visible |
| Sangbeom Heo | The ISSCC 2025 wireless-charging coauthor identity is confirmed, but no matching h record was visible (same-name hits are in law/philosophy) |
| Jaekyu Kim | The ISSCC 2025 wireless-charging coauthor identity is confirmed, but no h-index record was visible |
| Sungwoo Moon | Likely the Samsung WPT engineer (ISSCC 2015 receiver, Colorado Boulder PhD under Maksimovic), but the only visible h record (RankScience h=6, 59 papers, institution mislabeled Parahyangan) is a merged record and was not used |
| Dae-Han Yu | The TPEL 2023 thermoelectric boost-converter (SKKU group) identity is confirmed, but no h-index record was visible |
| Yeong-Hun Kim | The SKKU MS/PhD PMIC student identity (BS Suwon 2021) is confirmed, but no h-index record was visible |
| Yun-Gwan Kim | The SKKU ECE identity is confirmed with a 4-work ORCID record, but no h value was visible |
| Youn-Goo Yang | The SKKU professor identity (LNA/power) is confirmed across two searches including a Bohrium-targeted check, but no visible h value was found |
| Behnam S. Rikan | The full-name Behnam Samadpoor Rikan SKKU/Oslo ADC identity is confirmed, but no h-index record was visible |
| Yoshiaki Satake | The Murata/Tokyo Tech interposer identity is confirmed, but no h-index record was visible |
| Hitoshi Matsuno | The Murata/Tokyo Tech interposer identity is confirmed, but no h-index record was visible |
| Seiji Hidaka | The Murata interposer/IBIS identity is confirmed, but no h-index record was visible |
| Shunsuke Abe | The Murata capacitor/interposer manager identity is confirmed, but the h=80 in the search summary belonged to a different speaker, not Abe |
| Chih-Cheng Hsiao | The ITRI packaging identity is confirmed, but no h-index record was visible |
| Youngsuk Kim | The DISCO interposer identity is confirmed, but the visible h records are namesakes (UC Irvine reading research h=77, exaly materials h=23/h=40) and were not used |
| Takayuki Ohba | The Tokyo Tech/Science Tokyo professor and WOW Alliance BBCube identity is confirmed across three searches including Bohrium/exaly-targeted checks, but no visible h value was found |
| Koki Miyamoto | Only the ASP-DAC 2021 capacitive-sensor anchor surfaced, with no h-index record |
| Aran Hagihara | The Tokyo Tech Ito-group identity is confirmed, but no h-index record was visible |
| Akihiro Uchiyama | The Tokyo Tech MEMS accelerometer identity is confirmed, but no h-index record was visible |
| Yeon Jae Jung | Same person as candidate Yeonjae Jung (graph split), SKKU/SKAIChips; no h value was visible |
| Hyungki Huh | The SKKU/SKAIChips identity is confirmed, but no h-index record was visible |
| Sung-Gyu Kim | The SKKU identity is confirmed with a single-work ORCID record (TVLSI 2026 BLE SoC), but no h value was visible |
| Shungo Ohkubo | The Tokyo Tech TVLSI direct-conversion analyzer identity is confirmed, but no h-index record was visible |
| Masamoto Fukawa | The Tokyo Tech cattle-accelerometer identity is confirmed, but no h-index record was visible |
| A Sihan | The Tokyo Tech Nano Sensing identity (Sihan A) is confirmed, but no h-index record was visible |
| Ken-Ichi Takeda | The Shinshu University agriculture professor identity (86 papers) is confirmed, but no visible h value was found, including a Bohrium-targeted check |
| Akira Onishi | The Tokyo Tech MEMS accelerometer identity is confirmed, but no h-index record was visible |
| Shin-Ichi Iida | The Tokyo Tech MEMS accelerometer identity is confirmed, but no h-index record was visible |
| Toshifumi Konishi | The NTT Advanced Technology/Tokyo Tech MEMS identity is confirmed, but no h-index record was visible |
| Masato Sone | The Science Tokyo professor identity (342+ papers) is confirmed, but Bohrium had no match and the exaly department-table row is a 29-paper fragment with unclear columns, so no value was used |
| Yoshihiro Miyake | The Tokyo Tech MEMS identity is confirmed, but the Research.com record merges a same-name Nagoya chemistry researcher and the opened page showed no h value |
| Yasser Mohammadi Qaragoez | The SKKU to KU Leuven senior-researcher SWIPT identity is confirmed, but no h value for him was visible; a same-name agriculture h=10 record was not used |
| Joey Ann Kimdon | Budinger doctoral student (2007); no matching h-index record was found |
| Jonathan S. Maltz | The Berkeley PhD 1999 (Budinger student) / LBNL and GE HealthCare medical-imaging identity is confirmed, but no visible h value was found |
| Nandini Rajan | The Berkeley PhD 1995 (Budinger student) / MIT Lincoln Laboratory identity is confirmed, but no visible h value was found |
| Paul W. Hughett | The UPenn neuropsychiatry identity is confirmed, but no visible h value was found |
| Joshua M. Lack | No matching h-index record was found |
| Winston Y. Sun | The Berkeley PhD / industry systems-architect identity is confirmed, but no visible h value was found |
| John R. Baker | This common name yielded no institution-matching h record for the Berkeley PhD 1991 (Budinger student, tomography) anchor |
| Violet Barghe-Sharghi | Only the Berkeley PhD 1985 (Budinger student) degree record surfaced, with no h-index record |
| William L. Greenberg | The Berkeley PhD 1980 (Budinger student) identity is confirmed, but the exaly 'Bill Greenberg' h=36 record could not be verified as the same person and was not used |
| Edwin R. Lewis | The Berkeley EECS professor-emeritus identity (auditory neurobiology) is confirmed, but the exaly author chip showed only 90 publications / 2.8K citations with no h value |
| Bennett H. Bonham | Lewis doctoral student (1994); no matching h-index record was found |
| Bruce R. Parnas | The industry/ATE identity is confirmed, but no visible h value was found |
| Richard A. Baird | The Berkeley PhD 1982 (Lewis student) identity is confirmed, but the visible AD h=44 record is a same-name Cambridge oncology researcher and was not used |
| Nasser A. Farahbakhsh | Only the Berkeley PhD 1982 (Lewis student) degree record surfaced, with no h-index record |
| Cheuk W. Li | The Lewis-group identity (bullfrog inner-ear hair bundles) is confirmed, but all visible h values belong to namesakes (e.g. Cheuk Ting Li in information theory, Baowen Li h=89 in phononics) and were not used |
| Keh-Lon Lee | Only the Berkeley PhD 1973 (Lewis student) degree record surfaced, with no h-index record |
| Michael Hassul | The Berkeley PhD 1973 (Lewis student) / CSULB textbook-author identity is confirmed, but no visible h value was found |
| Michael J. Murray III | The Berkeley PhD 1972 (Lewis student, sea-slug biology) identity is confirmed, but the exaly 'Michael J Murray' h=15 / 37-paper record was opened and is a same-name nutrition-medicine researcher, so it was not used |
| Hang Gao | The Berkeley PhD 2025 (Kanazawa student) identity is confirmed, but no h value for him was visible; the alphaXiv h=3 record is a same-name Jilin University autonomous-driving researcher and was not used |
| Ethan Weber | The Berkeley PhD 2025 (Kanazawa student, Nerfstudio) identity is confirmed, but no visible h value was found |
| Vickie Ye | The Berkeley PhD 2024 (Kanazawa student, gsplat) identity is confirmed, but no visible h value was found |
| Hongxun Wu | The Berkeley PhD 2026 (Tal/Nelson student, theoretical CS) identity is confirmed; his alphaXiv page (22 papers) was opened but showed no metrics |
| Avishay Tal | The Berkeley EECS associate-professor identity (theoretical CS) is confirmed across two searches including an alphaXiv-targeted check, but no visible h value was found |
| Xin Lyu | The Berkeley PhD 2026 (Tal/Nelson student) identity is confirmed, but the exaly 'Xin Lyu' record (99 publications, h=21) contradicts the 29-paper alphaXiv record and appears to merge namesakes; the alphaXiv page showed no metrics, so no value was used |
| Kewen Wu | The Berkeley PhD 2025 (Tal student) / IAS postdoc and Caltech assistant-professor identity is confirmed, but no visible h value was found (alphaXiv 35 papers, no metrics; 'Ke (Kevin) Wu' records are a different person) |
| Don C. Deno | Keller doctoral student (1991); search surfaced only same-name/related GE electric-field-measurement material with no institution-matching h value |
| Keith R. Sherman | Keller doctoral student (1985); no matching h-index record was found |
| Jefim Goldberg | The Berkeley PhD 1980 (Keller student) / Baylor College of Medicine identity is confirmed, but no visible h value was found |
| Patricia D. Daniels | The Seattle University professor-emerita / UW affiliate identity (Berkeley PhD 1974 under Keller) is confirmed, but no visible h value was found |
| Alfredo De Goyeneche Macaya | The Berkeley PhD 2026 (Yu/Lustig student, ML for MRI) identity is confirmed, but no visible h value was found |
| Stella Yu | The Berkeley/ICSI to Michigan computer-vision professor identity is confirmed, but the only visible h (Top 2% Scopus 2020, h=24 over 73 papers / 2,233 citations) is fragmentary against her 210-paper alphaXiv record, and her Research.com page showed no h value, so no value was used |
| Ke Wang | The Berkeley PhD 2023 (Yu/Lustig student) / Adobe identity is confirmed, but this common name yielded no attributable h value |
| Yijian Chen | The Berkeley PhD 2004 (Oldham student, micromirrors for maskless lithography) identity is confirmed, but no visible h value was found (ZTE patent hits are a namesake) |
| Yashesh A. Shroff | The Berkeley/Oldham EUV-lithography identity is confirmed (ResearchGate 31 publications), but no h value was shown |
| Charles H. Fields | The Berkeley PhD 1997 (Oldham student, EUV aerial-image monitoring) identity is confirmed, but this common name yielded no matching h value |
| Richard E. Schenker | The Intel lithography identity (Berkeley PhD 1997 under Oldham) is confirmed, but no visible h value was found |
| John M. Hutchinson | The Berkeley PhD 1994 / Intel and Aurrion photonics identity is confirmed, but the visible h values belong to namesakes (solid-mechanics h=114, Harvard exaly h=17) and were not used |
| William N. Partlo | The Cymer EUV-laser identity (Berkeley PhD 1992 under Oldham) is confirmed, but no visible h value was found |
