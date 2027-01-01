# h-index expand29 (2027-01-01)

- 基线：HEAD bc19e2c，graph persons 17,321，图内已有 `h_index` 2,773 人，`data/hindex.csv` 主表 2,772 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 334 人，取前 110 人；其中有战力分 14 人（战力第 1,996–11,997 名，score 1.5–17.0，Top1000 内 0 人），其余 96 人为 score 为空的师承端点（以师承边学位机构、导师与年份为身份锚点，多为 UC Berkeley CS 系谱））。结果：填上 **14 人**，留空 **96 人**，填充率 14/110≈12.7%（上轮 Expand28 为 17/110≈15.5%）。Top1000 内新增 **0 人**（本轮候选无 Top1000 内成员，有战力分 14 人全部留空，填上 14 人均为师承端点）。输出 `data/hindex_expand29.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,772+14=2,786 行。
- 来源分布：exaly 3、alphaXiv 3、Bohrium 2、AD Scientific Index 1、Research.com 1、PaperPulse 1、OpenAlex 派生档案（elamur）1、Cryptographers 引文榜（kodu.ut.ee）1、自报 CV（Google Scholar 口径）1（14 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，冲突个案另做定向复查或打开页面核对；父级对 Doug Tygar 一行另行复核，Bohrium 摘要 h=57/127 篇/20,975 引与 CSV 一致）：仅当机构、方向、论文量/代表作与图内锚点一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（Xiaodong Dawn Song 一行取公开 OpenAlex 派生档案页数值，非批量调用）。
- **填充率偏低主因**：候选前段 14 人多为 2025–2026 新论文青年作者（Waterloo 量子/IQC、RF 能量收集、SSCL 等），身份可确认但公开源无本人 h 数值；后段 96 人为 Berkeley 师承端点，其中相当部分为 1970–1990 年代学位的工业界/已故/低调学者，仅学位或专利记录、无作者级 h；少数知名学者因多源数值冲突（Jonathan Baugh 26/30/33、Andrew Head 22/26、Preslav Ivanov Nakov 48/64/69 等）或仅碎片/过时值（Peter Norvig 34 篇碎片、Shashi Shekhar 2014 年 CV 旧值 h=47）留空不凑数。个别取舍：Xiaodong Dawn Song 取 OpenAlex 口径 116 并在 label 明示与 GS 类档案 172 的差距；Shafi Goldwasser 78 为领域引文榜口径；Jaideep Srivastava 66 为自报 CV 的 Google Scholar 口径；Steven Ray McCanne 33 为 Research.com 学科 D-Index/h 口径；Supriya Chakrabarti 的 exaly h=31 经打开核对为同名者、Rooshabh P. Varaiya 可见 h 值均为 Pravin Varaiya，均留空。自检：14 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（8–121）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：AD Scientific Index（Scholar 系）通常高于 exaly/alphaXiv/Bohrium 系，Research.com 为学科 h，OpenAlex 口径与 Google Scholar 口径差距可达数十，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（96 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Xiaguang Li | anchor papers confirmed but no visible h-index value |
| Rubaya Absar | Waterloo/IQC identity confirmed but no visible h-index value |
| Zach D. Merino | Waterloo identity confirmed but no visible h-index value |
| Qing Miao | common name; no institution-matching h-index record |
| Shaokang Zhao | HKUST identity confirmed but no visible h-index value |
| Chao Yang | common name; visible h-index belongs to a homonym in chemistry |
| Bingjian Du | no anchor-matching h-index record |
| Paul Jonghyuk Park | Waterloo identity confirmed but no visible h-index value |
| Chenao Yuan | no anchor-matching h-index record |
| Dylan Ma | Waterloo paper confirmed but no visible h-index value |
| Johan Alant | Waterloo identity confirmed but no visible h-index value |
| Jonathan Baugh | conflicting values across sources (26/30/33); not settled |
| Tianting Zhao | anchor paper confirmed but no visible h-index value |
| Haxin Song | no anchor-matching record (results mostly Haixin Song spelling) |
| James H. Martin | only value from a likely merged homonym record (351 works) with same-name warning |
| Marc A. Luria | no h-index record found |
| David Ngi Chin | only fragmentary records (1-2 papers, h 1/2 inconsistent) |
| Peter Norvig | only fragmentary source (34 papers, books excluded); coverage far too low |
| Paul Schafran Jacobs | no anchor-matching h-index record |
| Nathaniel Weinman | Berkeley/Hearst identity confirmed but no visible h-index value |
| Andrew Head | conflicting values and paper counts across sources (22/26; 34/63 papers) |
| Christine Robson | Berkeley/Hearst identity confirmed but no visible h-index value |
| Preslav Ivanov Nakov | widely conflicting values across sources (48/64/69 etc.); not settled |
| Melody Y. Ivory | Berkeley/Hearst identity confirmed but no visible h-index value |
| David Fifield | Berkeley/Tygar identity confirmed but no visible h-index value |
| Alex Kantchelian | Berkeley/Tygar identity confirmed but no visible h-index value |
| Bradley Miller | common name; Berkeley 2015/Tygar identity confirmed but no visible h value |
| Marco Antonio Barreno | identity confirmed (Berkeley 2008/Tygar) but no visible h value |
| Yaping Li | common name; identity confirmed (Berkeley 2008/Tygar) but no visible h value |
| Li Zhuang | common name; identity confirmed (Berkeley 2008/Tygar) but no visible h value |
| Jonathan David Traupman | identity confirmed (Berkeley 2007/Tygar) but no visible h value |
| Monica Chew | identity confirmed (Berkeley 2004/Tygar) but no visible h value |
| Geoffrey R. Pike | identity confirmed (Berkeley 2002/Hilfinger) but no visible h value |
| Paul N. Hilfinger | identity confirmed (Berkeley professor); two searches, no visible h value |
| Luigi Semenzato | identity confirmed (Berkeley 1994/Hilfinger) but no visible h value |
| Edward Y.-B. Wang | common name; identity confirmed (Berkeley 1994/Hilfinger) but no visible h value |
| Kinson Ho | identity confirmed (Berkeley 1994/Hilfinger) but no visible h value |
| Alan Dain Samples | identity confirmed (Berkeley 1991/Hilfinger) but no visible h value |
| Kenneth Edward Rimey | identity confirmed (Berkeley 1989/Hilfinger) but no visible h value |
| Benjamin G. Zorn | identity confirmed (Berkeley 1989/Hilfinger, later Microsoft Research); Research.com page opened, no visible value |
| Robert Netzorg | identity confirmed (Berkeley 2026/Bin Yu) but no visible h value |
| Dave Deriso | identity confirmed (Berkeley 2026/Bin Yu) but no visible h value |
| Aliyah Hsu | identity confirmed (Berkeley 2025/Bin Yu) but no visible h value |
| Chandan Singh | common name; identity confirmed (Berkeley 2022/Bin Yu) but no visible h value |
| Orr Paradise | identity confirmed (Berkeley 2025/Goldwasser+Tal); alphaXiv page opened, no metrics/h visible |
| Seri Khoury | identity confirmed (Berkeley 2024/Goldwasser) but no visible h value |
| Jonathan Shafer | identity confirmed (Berkeley 2023/Goldwasser); alphaXiv page opened, no metrics/h visible |
| Manuel Sabin | identity confirmed (Berkeley 2020/Goldwasser) but no visible h value |
| Marc Khoury | identity confirmed (Berkeley 2020/Shewchuk) but no visible h value |
| Bryan Matthew Klingner | anchor identity matches but no visible h value in search snippets |
| Francois Labelle | anchor identity matches but no visible h value in search snippets |
| Ravikrishna B. Kolluri | anchor identity matches but no visible h value in search snippets |
| Sai-Hsueh Grace Chang | only Berkeley/Vetterli degree record; no visible h value |
| Zoran D. Cvetkovic | anchor identity matches; visible h=110 on the page belongs to another scholar, not filled |
| Chittoor V. Ramamoorthy | anchor identity matches but no visible h value |
| Bharghavan Vaduvur | anchor identity matches but no visible h value |
| Chye L. Chee | only Berkeley degree record; no visible h value |
| Vikram Vij | anchor identity matches but no visible h value; homonym chef interference |
| Han-gyu Kim | multiple homonyms (speech/physics/civil etc.); none matching the 1994 Berkeley anchor |
| Claudia Chandra | visible h record belongs to an Ottawa economics homonym, not the Berkeley anchor |
| Michael C. Shebanow | anchor identity matches but no visible h value |
| Luis Miguel | common name; no record matching the 1992 Berkeley anchor |
| Moon H. Kim | only Berkeley degree record; no visible h value |
| Young C. Shim | only Berkeley degree record; no visible h value |
| Chien Chen | common name; no record matching the 1991 Berkeley anchor |
| Shashi Shekhar | only a stale 2014 CV value h=47; newer aggregator profile likely merged with no visible h; not padded |
| Wen-perng Tai | only Berkeley degree record; no visible h value |
| Khosrow Dahi-Taleghani | only Berkeley degree record; no visible h value |
| Vijay K. Garg | Research.com snippet and opened page show no visible h value |
| Joo-Seok Song | anchor identity matches (Yonsei/Berkeley 1988) but no visible h value |
| Yih-Farn Chen | identity matches (AT&T/Berkeley 1987) but no visible h value |
| Wei-Tek Tsai | identity matches (ASU/Berkeley); Research.com page shows no h; Exaly only 6/12-paper fragments vs 400+ papers |
| Chen-Yu Sheu | identity matches (UC Irvine Phillip Sheu) but no visible h value |
| Kuolin Hua | only degree/patent records; no h value |
| Shivaji L. Ganesh | only degree/HP records; no h value |
| Siyi Terry Dong | only degree/standards records; no h value |
| Supriya Chakrabarti | Exaly h=31 opened and verified as an Ulster materials homonym, not the Berkeley 1982 space-physics anchor |
| Yu-King R. Mok | only degree/Bell Labs records; no h value |
| Chung-Hao Jen | only degree record; other results are a homonym surgeon; no h value |
| Chong Woo Nam | only degree record; no h value |
| Yuen-Wah Ma | only degree record; no h value |
| Rooshabh P. Varaiya | only degree record; visible h values belong to Pravin Varaiya, not this person |
| Gary S.-F. Ho | only degree record; no h value |
| Benjamin W.-S. Wah | identity matches (UIUC/CUHK, Berkeley 1979) but no source shows a visible h value |
| Hon Hing So | only degree/patent records; no h value |
| Wu-Hon Francis Leung | identity matches (IIT/Bell Labs) but no visible h value |
| Paulo M. B. Franca | only degree record; no h value |
| Siu-Bun Franklin Ho | only degree record; no h value |
| Tanuku Krishnarao | only degree record; no h value |
| Theodore D. Friedman | only degree/early papers; no h value |
| Pariborz Jahanian | only degree/industry records; no h value |
| Fay Chong, Jr. | only degree/patent records; no h value |
| Alex P. Conn | only degree record; no h value |
| Virgil D. Gligor | identity matches (Maryland/CMU) but Exaly is fragmented (6/20 papers etc.); no complete visible h |
| Yih-Wu Han | only degree/patent records; no h value |
| Hon F. Li | identity matches (Concordia, incl. Ramamoorthy co-authorship) but no visible h value |
