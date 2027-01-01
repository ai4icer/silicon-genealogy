# h-index expand39 (2027-01-01)

- 基线：HEAD 22f9c50（Expand38 并入后），graph persons 19,255，图内已有 `h_index` 2,858 人，`data/hindex.csv` 主表 2,857 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式；只认 `## 留空` 开头章节，expand10–12 的「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,135 人，其中有战力分 30 人、score 为空师承端点 1,105 人，取前 110 人；30 人有战力分（战力第 647–13,409 名，score 0.9–42.5，其中 Top1000 内 1 人 Mohamed Megahed 第 647 名，系 pool41 新论文带入），其余 80 人为 score 为空的师承端点（persons 数组序，学位机构均为 UC Berkeley：William G. Oldham 组 21 人、Eric Brewer 组 20 人、John R. Whinnery 组 33 人、Thomas A. Henzinger 组 6 人，以师承边学位机构/年份为身份锚点）；有战力分段构成以 Oregon State wireline、Kioxia 接口/CDR、NYCU DBS/ADC、Fraunhofer EMFT、Hongik 等群作者为主）。结果：填上 **13 人**，留空 **97 人**，填充率 13/110≈11.8%（上轮 Expand38 为 14/110≈12.7%）；有战力分段填上 2/30，师承端点段填上 11/80（Oldham 组 0/21、Brewer 组 4/20、Whinnery 组 4/33、Henzinger 组 3/6）。Top1000 内新增 **0 人**（唯一 Top1000 候选 Mohamed Megahed 已检索留空），Top1000 覆盖现为 441/1000（44.1%，并入后不变）。输出 `data/hindex_expand39.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,857+13=2,870 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 9、College Monte Carlo 2、Bohrium 1、AD Scientific Index 1（13 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（串行一次一查，资深/冲突个案补查定向查询或打开页面核对，如 Mohamed Megahed、Ming-Dou Ker、Jen-Chung Lou、Kwang-Leei K. Young、Hirohisa Kawamoto、Kurtis Heimerl、Nikita Borisov、Yen-Yang M. Chen、Steven D. Gribble、Ian A. Goldberg、Mordehai Heiblum、Shih Yuan Wang、Omar Teschke、Erich P. Ippen）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份或师承边学位机构/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或限流，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。
- **填充率 11.8%，与上轮接近**：有战力分段仅填上 Bella Bose（h=22）与 Ming-Dou Ker（h=42，打开 PDF 核实 621 篇，旧摘要 h=26/35 已取代）；师承端点段填上 Yen-Yang M. Chen（即 Mike Y. Chen，AD h=49）、Erich P. Ippen（h=96）、Mordehai Heiblum（h=64）、Rupak Majumdar（h=49）、Krishnendu Chatterjee（h=44）、Ranjit Jhala（h=43）、Omar Teschke（h=26）、Shih Yuan Wang（h=24，打开 PDF 核实 113 篇）、Kurtis Heimerl（h=17）、Noah Klugman（h=11）、Shaddi Hasan（h=7）。Oldham 组 21 人多为产业界高管/工程师，0 填上。身份可确认但数值不可见或仅碎片/合并记录者留空（如 Nikita Borisov 与 Steven D. Gribble 的 Research.com 合并记录、Ian A. Goldberg exaly 69/115+ 篇碎片 h=30、Marvin B. Klein exaly 17/209 篇碎片 h=6、Sergiu Nedevschi 的 Cluj 同名 h、Ali Bahraman/Bahrami 混淆、Ghulam Hasnain 植物学同名 h=13）。个别取舍：Noah Klugman 取 Bohrium h=11 而非 alphaXiv h=13（label 已标注）；Kurtis Heimerl 与 Erich P. Ippen 为单一聚合源数值，label 强 caution（Ippen 另有 exaly 604 篇/41.6K 引总量佐证量级）；Shaddi Hasan 的 exaly URL 文件名与人名不符但页面内容确为本人，逐字保留并在 label 注明。自检：13 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（7–96）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/Bohrium/AD Scientific Index（Google Scholar 口径）/College Monte Carlo 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（97 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Mohamed Megahed | Oregon State PhD 2022, now MediaTek; identity confirmed but no visible h, and the Bohrium h=8 record is a corrosion/heritage-conservation namesake, not used (sole Top1000 candidate this round) |
| Ramin Javadi | Oregon State doctoral student (Tejasvi Anand group); no h-index record visible |
| Xiaohui Lin | Oregon State doctoral student; no h-index record visible |
| Yusang Chun | Oregon State PhD 2020, now MediaTek; no h-index record visible |
| Zhiping Wang | Oregon State student; this common name yielded no attributable h value |
| Takashi Toi | Kioxia interface-circuit author; no h-index record visible |
| Chi-Wei Huang | NYCU DBS SoC author; no h-index record visible |
| Chin-Kai Lai | NYCU DBS SoC author; no h-index record visible |
| Junji Wadatsumi | Kioxia/Toshiba CDR author; no h-index record visible |
| Donghun Kim | Hongik doctoral student; visible h records are namesakes (AD Scientific Index KIST record, alphaXiv health-informatics h=9) and were not used |
| Pai-Hsiang Hsu | NYCU ADC author; no h-index record visible |
| Andrew Ensinger | Oregon State CTLE author; the alphaXiv h=3 record (9 ML-hardware/sparse-tensor papers) could not be tied to the anchor and was not used |
| Harshitha Basavaraju | Fraunhofer EMFT / Universitaet der Bundeswehr Muenchen author; no h-index record visible |
| Yutaka Shimizu | Kioxia author; the exaly h=6 record is a merged haptics/HCI namesake record and was not used |
| Yuji Satoh | Kioxia author; search hits are mostly a string-theory namesake, no attributable h |
| Makoto Morimoto | Kioxia author; no h-index record visible |
| Rui Ito | Kioxia/Toshiba author (18 papers on researchr) but no h value visible |
| Mitsuyuki Ashida | Kioxia/Toshiba author; no h-index record visible |
| Yuta Tsubouchi | Kioxia author; hits are a rehabilitation-medicine namesake, no attributable h |
| Mai Nozawa | Kioxia/Toshiba author; no h-index record visible |
| Go Urakawa | Kioxia author; hits are a disaster-resilience namesake professor, no attributable h |
| Ashwin Ramachandran | Oregon State MS 2017, later Texas Instruments; the Bohrium h=11 record is a Stanford aerospace namesake and was not used |
| Yongseung Lee | Hongik GaN buck-converter author; no h-index record visible |
| Yueh-Ru Lee | NYCU ADC author; only the anchor paper surfaced, no h-index record |
| David Borggreve | Fraunhofer EMFT circuit-design group leader; no h-index record visible |
| Yu-Wei Chen | NYCU DBS author; this common name yielded no attributable h value |
| Frank Vanselow | Fraunhofer EMFT IC-design head (formerly TI); no h-index record visible |
| Erkan Nevzat Isa | Fraunhofer EMFT author; no h-index record visible |
| Jen-Chung Lou | Berkeley PhD 1991 under Oldham (low-temperature selective silicon epitaxy), later NCTU/PKU with 92 ResearchGate papers; the opened exaly page showed no h value |
| Carl J. Galewski | Berkeley PhD 1990 under Oldham (hot-wall silicon epitaxy), later Genus/Aixtron patent author; no h value visible |
| Ginetto Addiego | Berkeley PhD under Oldham (graph 1989, public sources 1990), Novellus/Applied Materials executive; no h value visible |
| Pantas Sutardja | Marvell co-founder and former CTO (Berkeley PhD under Oldham); no h-index record visible |
| Pei-Lin Pai | Berkeley PhD 1987 under Oldham, later Nanya/Winbond CTO; no h value visible |
| Kwang-Leei K. Young | Berkeley PhD 1986 under Oldham (thin nitride-oxide dielectrics); two searches found no attributable h |
| Seyed M. R. Kazerounian | Berkeley PhD 1985 under Oldham, i.e. Reza Kazerounian, Alif Semiconductor co-founder; no h value visible |
| Deok J. Kim | Berkeley PhD 1984 under Oldham (positive photoresist modelling); no h value visible |
| John G.-J. Chern | Berkeley PhD 1984 under Oldham (Al+Si/Si contact electromigration); no h value visible |
| Tzu-Yin Chiu | Berkeley PhD 1983 under Oldham, former SMIC CEO with 30+ technical articles reported publicly but no h value visible |
| Chi-Hung Hui | Berkeley PhD 1983 under Oldham, Pericom VP of technology; no h value visible |
| Te-Yin M. Liu | Berkeley PhD 1983 under Oldham (shallow-junction technology); no attributable h |
| Siu-Weng S. Wong | Simon Siu-Weng Wong, Pericom executive (Berkeley PhD under Oldham); no h value visible |
| Cornelis D. Hartgring | Berkeley PhD 1981 under Oldham, PDF Solutions VP; no h value visible |
| Jiunn-Yau Liou | Berkeley PhD 1976 under Oldham (GaAs optical gain), later Fujitsu packaging; no h value visible |
| Eng T. Gaw | Berkeley PhD 1975 under Oldham (irradiated MOSFETs); no h value visible |
| Hsing-hsien Kung | Berkeley PhD 1975 under Oldham (PbTe Schottky diodes), later InnoLight chairman; no h value visible |
| Madan M. Sanga | Berkeley PhD 1973 under Oldham (neutron-irradiated silicon minority-carrier lifetime); no attributable h |
| Ali Bahraman | Berkeley PhD 1970 under Oldham (GaAs LEDs), later Northrop infrared imaging; exaly h=16/17 records are Ali Bahrami, a different person, not used |
| Hirohisa Kawamoto | Berkeley PhD 1970 under Oldham, IEEE Fellow and LCD-history authority, Nara Institute professor; two searches found no visible h |
| Reid R. Samuelson | Berkeley 1969 Oldham student; hits are mostly a same-name real-estate person, no attributable h |
| Jordan Freitas | Berkeley PhD 2019 under Brewer (data-driven development engineering); no h-index record visible |
| Kevin Klues | Berkeley PhD 2015 under Brewer, now NVIDIA distinguished engineer; no h value visible |
| Barret Rhoden | Berkeley PhD 2014 under Brewer, later Google; no h value visible |
| Zachary Ryan Anderson | Berkeley PhD 2010 under Brewer (SharC/SafeDrive); this common name yielded no attributable h |
| Bill McCloskey | Berkeley PhD 2010 under Brewer (shape analysis), later Mozilla; no h value visible |
| Rabin Krushnachandra Patra | Berkeley PhD 2009 under Brewer, Tarana Wireless co-founder; no h value visible |
| Bowei Du | Berkeley PhD 2009 under Brewer (DTN storage), later Aster Data; no h value visible |
| Sonesh Surana | Berkeley PhD 2009 under Brewer (rural wireless networks), later startups/NGO; no h value visible |
| Russell C Sears | Berkeley PhD 2009 under Brewer (Stasis), later Yahoo! Research; no h value visible |
| Michael Demmer | Berkeley PhD 2008 under Brewer (DTN architecture), later Riverbed; no h value visible |
| Sergiu Nedevschi | Berkeley PhD 2008 under Brewer (long-distance wireless), Tarana co-founder; visible h values (WoS 19/Scopus 23/Scholar 30) belong to a same-name Cluj-Napoca computer-vision professor born 1951 and were not used |
| Nikita Borisov | Berkeley PhD 2005 under Brewer, UIUC ECE professor and OTR coauthor; identity confirmed but the Research.com record merges concrete/building-materials namesake papers and showed no h, exaly is a 0-document fragment, and AD/Bohrium/alphaXiv checks found no clean value |
| Barbara Ann Hohlt | Berkeley PhD 2005 (sensor-network power scheduling, Brewer/Culler/Wright); no h-index record visible |
| Steven D. Gribble | Berkeley PhD 2000 under Brewer, later UW professor and Google distinguished engineer, ACM Fellow 2020; identity confirmed but the Research.com record merges genetics/education namesake papers and showed no h, and exaly/Bohrium/AD/College Monte Carlo checks found no clean value |
| Ian A. Goldberg | Berkeley PhD 2000 under Brewer, Waterloo professor (privacy-enhancing technologies/OTR), ACM Fellow 2023, 115+ papers and 12700+ Scholar citations reported publicly; the exaly record (69 publications, 3.1K citations, h=30) is a clear fragment and was not used, AD check empty |
| Yatin D. Chawathe | Berkeley PhD 2000 under Brewer, later AT&T Labs/Intel Research (DHT/P2P); no h-index record visible |
| Xin Xin Wu | Berkeley PhD 1993 (MBE regrowth/superlattice optical modulators, Smith and Whinnery); this common name's visible h records are namesakes (Wayne State, CityUHK, BIT) and were not used |
| Wei Hsin | Berkeley PhD 1990 (phase-locked diode-laser arrays/surface-emitting lasers, Whinnery and Shyh Wang); no h record, Wei-Hsin Chen/Liao hits are different people |
| Homayoon Ansari | Berkeley PhD 1988 under Whinnery (semiconductor-laser short pulses), later JPL; no h-index record visible |
| Ghulam Hasnain | Berkeley PhD 1987 under Whinnery (doped-superlattice tunable emitters), later Bandwidth10/Berxel VCSELs; the exaly h=13 record is a plant-biology namesake and was not used |
| Yihjye Twu | Berkeley PhD 1985 under Whinnery (phase-locked semiconductor-laser arrays), later Agere Systems patent author; no h record visible |
| Gnanalingam Arjavalingam | Berkeley PhD 1983 under Whinnery (dye-laser passive mode-locking), later IBM Watson picosecond optoelectronics; no h record visible |
| John A. Buck | Berkeley PhD 1982 under Whinnery (dye four-wave mixing), later Georgia Tech ECE professor and optical-fiber textbook author; two searches found no visible h value |
| Etan Bourkoff | Berkeley PhD 1979 (CW dye-laser double mode-locking, Whinnery group), later Baruch College professor; no h record visible |
| Young S. Kwon | Berkeley PhD 1977 under Whinnery (liquid-crystal integrated-optics devices); no h record visible |
| Leonard W. Braverman | Berkeley PhD 1975 under Whinnery, later Universal Voltronics CEO; no h record visible |
| Sang K. Sheem | Berkeley PhD 1975 under Whinnery (curved-surface waveguides); no attributable record or h found |
| Youssef Kohanzadeh | Berkeley PhD 1973 under Whinnery (laser thermal-acoustic interactions), later Rocketdyne/SPIE chair; no h record visible |
| Roderick E. Thorne | Berkeley PhD 1973 under Whinnery (stimulated Brillouin scattering in piezoelectric semiconductors); no h record visible |
| Suachun Chang | Berkeley PhD 1973 under Whinnery (thin-film dye-laser acousto-optic tuning); no h record visible |
| Thomas A. DeTemple | Berkeley PhD 1972 under Whinnery; hits are unrelated namesakes, no attributable h |
| Ronald V. Schmidt | Berkeley PhD 1971 under Whinnery (graph 1971, obituary 1970; SAW optical probing), later Bell Labs, Xerox PARC and SynOptics co-founder, died 2022; no h record visible |
| Marvin B. Klein | Berkeley PhD 1969 under Whinnery (pulsed ion-laser radiation trapping), later Intelligent Optical Systems/Optech Ventures laser-ultrasound manager; the exaly record (17 articles, 142 citations, h=6) is a fragment against 209 publications/3835 citations on ResearchGate and was not used |
| Franklin W. Dabby | Berkeley PhD 1969 under Whinnery; no matching h-index record found |
| Gay W. Hong | Berkeley PhD 1968 under Whinnery (mode switching for information transmission); no h-index record visible |
| William M. Clark, Jr. | Berkeley PhD 1968 under Whinnery (helium-neon laser pumping); this common name yielded no attributable h |
| Martin A. Pollack | Berkeley PhD 1963 under Whinnery (noise transport in crossed-field electron streams); no h-index record visible |
| Howard R. Jory | Berkeley PhD 1960 under Whinnery (backward-wave amplifier noise), later Varian/CPI gyrotron work; no h value visible |
| Robert L. Hess | Berkeley PhD 1960 under Whinnery (traveling-wave-tube large-signal theory); no h value visible, Africa-bibliography hits are a namesake |
| Armand Staprans | Berkeley PhD 1959 under Whinnery (space-charge waves in periodic electron beams), IEEE Fellow and electronics executive; no h value visible |
| Glenn A. Gray | Berkeley PhD 1959 under Whinnery (microwave re-entrant beam tube); no h value visible, philosophy hits are a namesake |
| William M. Mueller | Berkeley PhD 1958 under Whinnery (electrostatically focused electron beams); no attributable h, X-ray-analysis editor hits are a namesake |
| Wilbur H. Watson | Berkeley PhD 1957 under Whinnery (cascade traveling-wave-tube space harmonics); no h value visible, gerontology hits are a namesake |
| Malcolm R. Currie | Berkeley PhD 1954 under Whinnery, later Hughes Aircraft chairman/CEO; identity confirmed but no h value visible |
| Sriramamurti V. Yadavalli | Berkeley PhD 1953 (Whinnery and Black; tube noise under large transit-time conditions); no h value visible, the AD h=10 record is Yadavalli Basavaraj, a different person |
| Arindam Chakrabarti | Berkeley PhD 2007 under Henzinger (compositional design/interface automata); no h-index record visible |
| Benjamin Horowitz | Berkeley PhD 2003 under Henzinger (Giotto time-triggered language); no h-index record visible |
| Freddy Y. C. Mang | Berkeley PhD 2002 under Henzinger (games in open-systems verification); no h-index record visible |
