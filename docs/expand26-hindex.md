# h-index expand26 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,717 人（HEAD e93c110，graph persons 16,948，图内已有 `h_index` 2,718 人）。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 253 人（Expand25 新增师承端点使余量高于此前预估的约 148 人），取前 110 人，战力第 7,335–16,774 名，其中 Top1000 内 0 人；构成：前 5 人为图内 1 篇论文的合著者（score 2.1–3.5，机构字段为空，以代表作标题与方向为身份锚点，其中 O Kenneth / K. O Kenneth 为已填 Kenneth O 的重复节点），后 105 人为 score 为空的 UC Berkeley 师承端点（Manuel Blum 理论 CS/密码、Nelson Morgan 语音、Susan L. Graham 编译器、Carlo H. Séquin 图形学/CAD、Martin Wainwright 统计/ML 五组，以师承边学位机构与方向为身份锚点））。结果：填上 **25 人**，留空 **85 人**。输出 `data/hindex_expand26.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,717+25=2,742 人。填充率 25/110≈22.7%。
- 来源分布：exaly 6、Research.com 4、AD Scientific Index 3、CollegeMonteCarlo 3、Elamur 3、kodu.ut.ee 密码学家名单 2、官方 CV 2、alphaXiv 1、Top 2% Scientists Lookup 1（25 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内串行一次一查）：仅当机构、方向、论文量/代表作与图内信息一致时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批全程未出现 browser.search 429，限流未检索 0 人（实际检索 108 人，O Kenneth / K. O Kenneth 两重复节点未检索直接留空）。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（exaly/Elamur 等 label 注明 OpenAlex 口径者为页面自述口径）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、kodu.ut.ee 名单、官方 CV 引 Scholar）通常高于 exaly/Elamur/CollegeMonteCarlo（OpenAlex/派生）系，Research.com 中 Brian E. D. Kingsbury 58 与 David Francis Bacon 46 为 D-Index 学科 h（非 total h）、Top 2% 为 Scopus 口径（Carlo H. Séquin 28，2023 年 career-long），均在 source_label 标注并带 caution，合并保留不裸比。个别取舍：O Kenneth 与 K. O Kenneth 为已填 Kenneth O（h=16）的重复图节点（首/末 token 归一化未命中故入候选），留空不重复计数；Ashwin Pananjady Martin 经学位论文作者名与导师链确认与 Georgia Tech 的 Ashwin Pananjady 为同一人后填入；Marshall Kirk McKusick exaly 记录仅 15 篇为部分记录、h=10 标 lower bound；Daniel Jacob Gillick Elamur 记录 29 works 可能偏碎片、John E. Fosler-Lussier 为 CollegeMonteCarlo demo 聚合站，均标 caution；Jeff A. Bilmes 身份吻合但唯一可见 h 的聚合记录自相矛盾（18 篇/h=60）、Susan L. Graham 的 Research.com 记录为合并记录，均留空。自检：25 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（10–113）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。

## 留空名单及原因（85 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录），重复节点单独注明。

| name | reason |
|---|---|
| Hongcheng Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| O Kenneth | duplicate graph entry of Kenneth O (same person, h already recorded) |
| K. O Kenneth | duplicate graph entry of Kenneth O (same person, h already recorded) |
| Ji-Xin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baoguo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Rudich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| René C. Peralta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Eric Bach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joan B. Plumstead | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William J. Sakoda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard P. Katseff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan da Costa Marques | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsun S. Chow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy N.-C. Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ion S. Filotti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suman Ravuri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arlo Faria | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mary Tai Knox | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Battenberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James G Fung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lara Lynn Stoll | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard Hao Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kofi Agyeman Boakye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Gelbart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Oliver Hatch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barry Yue Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam L. Janin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuangyu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Lee Shire | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Warner Warren III | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff A. Bilmes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naghmeh N. Mirghafori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Su-Lin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yochai Konig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marat Boshernitsan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Susan L. Graham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caroline Mae Tice | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William H. Maddox III | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim A. Wagner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Tang Boyland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oliver Joseph Sharp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Lucco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Lee Van De Vanter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas R. Grundman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Donald Farnum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Alan Ballance | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phillip Edward Garrison | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eduardo Pelegri-Llopart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Paul Corbett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Bernard Kessler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Rettig Henry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Polle T. Zellweger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel C. Halbert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark R. Horton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivier M. Roubine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert S. Glanville | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey M. Barth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven P. Rhodes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Andrews | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raphael Linus Levien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pushkar Prakash Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jordan P. Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laura M. Downs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard William Bukowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maryann Simmons | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sara Anne McMains | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reed D. Clay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Glenn David Adams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chedsada Chinrungrueng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-San Tzeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry Packard Moreton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leon A. Shirman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Young Koh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Gordon Segal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David E. Wallace | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Bin Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric A. Bier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuval Tamir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Warren Sherburne, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel T. Fitzpatrick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raaz Dwivedi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanny Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nima Noorshams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
