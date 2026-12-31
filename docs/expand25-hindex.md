# h-index expand25 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,690 人（HEAD cf84b1b，graph persons 16,843，图内已有 `h_index` 2,691 人）。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对，含表格与列表两种留空格式）；全图按此口径未尝试者共 258 人，取前 110 人，战力第 3,702–16,662 名，其中 Top1000 内 0 人；构成：前 41 人为图内 1–3 篇论文的天线/RF/ISAC 合著者（score 0.6–8.5，机构字段多为空，以代表作标题与方向为身份锚点），后 69 人为 score 为空的师承端点（UC Berkeley 数据库/安全/理论 CS 三组，Stonebraker、David Wagner、Manuel Blum 的导师/学生，以师承边学位机构与方向为身份锚点））。结果：填上 **27 人**，留空 **83 人**。输出 `data/hindex_expand25.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,690+27=2,717 人。填充率 27/110≈24.5%。
- 来源分布：exaly 10、alphaXiv 6、AD Scientific Index 4、Research.com D-Index 1、Official CV citing Google Scholar 1、Palsberg CS h-index list 1、CollegeMonteCarlo 1、Elamur 1、Top 2% Scientists Lookup 1、Bohrium 1（27 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内串行一次一查）：仅当机构、方向、论文量/代表作与图内信息一致时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批全程未出现 browser.search 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（exaly/Elamur/CollegeMonteCarlo 等 label 注明 OpenAlex 口径者为页面自述口径）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、Bohrium、Palsberg 名单、官方 CV 引 Scholar）通常高于 exaly/Elamur/CollegeMonteCarlo（OpenAlex）系，Research.com 为 D-Index 学科 h（Paul M. Aoki 34，非 total h）、Top 2% 为 Scopus 口径（Manuel Blum 34，2021 年 career-long 旧值），均在 source_label 标注并带 caution，合并保留不裸比。个别取舍：Derrick Wing Kwan Ng exaly h=107 与 UNSW 官方页 2022 年 Scholar h=64 差距大，label 已标明；David Wagner h=107 取 AD Scientific Index 协作者栏数值，label 已标明；Sunita Sarawagi h=52 为 2021 年官方 CV 引 Scholar 旧值、Michael J. Carey h=48 为 Palsberg 2020 年名单旧值，均已标注 stale；Shuai Wang 的 AD 记录字段标签为 Mechanical Engineering，靠代表作吻合填入并标 extra caution；Bo-Yu Sima 与图内已填 Boyu Sima（expand24，h=10）为不同节点、本节点代表作不同，身份未独立确证，留空。自检：27 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（6–118）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。

## 留空名单及原因（83 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Menghu Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongchen Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maoxuan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rayleigh R. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xian-Long Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haowei Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenguang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oskar Bjorkqvist | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yin-Hua Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yafei Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang-Yun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lanxin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng-Chao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyuan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiantian Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zibo Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhendong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangji Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijie Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyu Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangying Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijun Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jindong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuefei Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziqing Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bentong Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaode Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhang Ju Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Yu Sima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiao Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allison G. Woodruff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey P. Sidell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Olken | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Margo Ilene Seltzer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark P. Sullivan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spyridon J. Potamianos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anant D. Jhingran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Curtis P. Kolovson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anupam K. Bhide | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William B. Rubenstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric N. Hanson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Margaret Helen Butler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert E. McCord | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marguerite C. Murphy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonin Guttman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marion D. Skeen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert S. Epstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paula B. Hawthorn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel R. Ries | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jenn-Hann Liou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nancy H. McDonald | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert M. Pecherer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerald D. Held | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Julien Piet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Conor Gilsenan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikita Samarin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chawin Sitawarin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noura Alomar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Grant Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rebecca Portnoff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Thompson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thurston Dang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jethro Beekman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian Mettler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrienne Porter Felt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arel Lee Cordero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Alexander Molnar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris K. Karlof | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ka-Ping Yee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naveen K. Sastry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umesh Shankar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Timothy Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose M. Gonzalez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Troy A. Shahoumian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hal Wasserman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elizabeth A. Sweedyk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diane Hernek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William S. Evans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter S. Gemmell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simeon Naor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
