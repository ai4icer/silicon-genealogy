# h-index expand15 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,515 人（`data/graph.json` persons 15,055 人，`data/stats.json` hindex_records 1,515 / hindex_nodes 1,516，HEAD c4bc301）。本批只写 `data/hindex_expand15.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,100 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 191–9,736 名，Top1000 内 7 人）。
- 结果：填上 **152 人**，留空 **948 人**，限流未检索 **0 人**（152+948=1100）。输出 `data/hindex_expand15.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,515+152=1,667 人；本批 Top1000 内候选 7 人中填上 1 人（Bingzheng Yang，第 191 名），Top1000 有 h 者由当前图 443/1000 升至 444/1000（44.4%），距 80% 判据还差 356 人。自检：152 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（2–141）、URL/label 非空、date 全为 2026-12-31、填上+留空与候选 1100 一一对应无遗漏。
- 来源分布：exaly（含 huf.us 镜像） 90 人、alphaXiv 19 人、AD Scientific Index 14 人、Bohrium 11 人、Research.com 10 人、官方/会议/机构/个人页等其他 6 人、ScienceDirect/Scopus 2 人。

## 方法与口径警告

- 逐人公开源检索（4 路子代理交错分批、批内严格串行一次一查，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。本轮四批均未遇 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6–14 同口径，token 0）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv）通常高于 exaly/Bohrium 系；Research.com 10 条均为 D-index 学科 h 非 total h，label 已明标；ScienceDirect/Scopus 2 条与 Stanford Top2% 的 Scopus 1 条（Kristofer S. J. Pister，2021 快照）为 Scopus 口径；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（如 Klara Nahrstedt 2020 名单、Qixing Huang 2022-08-26 CV、Stephen Neuendorffer FCCM 2023 自报、若干 exaly 2025-02 快照）；AD 合作者页/学科榜页数值 2 条（Odysseas Zografos、Zidong Du）与 AD 榜单 PDF 1 条（Jiashi Feng）把握相对最低，label 已标；Jill Becker 为 Google Scholar 经网关镜像的数值，label 已标；M. Rofougaran、S. Gevorgian 为缩写名对应全名记录，Ali Ninkejad 图内拼写疑为 Niknejad 之误，均在 label 标注。

## Top 5（本批新高）

1. Jiashi Feng — h=141（AD Scientific Index）
2. Davide Scaramuzza — h=139（官方/会议/机构/个人页等其他）
3. Ion Stoica — h=105（exaly（含 huf.us 镜像））
4. Stacey F. Bent — h=90（Research.com）
5. Vijaykrishnan Narayanan — h=87（AD Scientific Index）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（948 人）

下表为候选 1100 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Ruitao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuliang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiping Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenguang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxiang Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuchen Men | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renwei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xichen Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Congrui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongxin Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhoutong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tongtong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daisuke Miyazaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyu Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazunori Hasebe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingze Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shulan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingshu Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunbo Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasushi Katayama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuki Yagishita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianbing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takuya Nagasawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changting Pi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhikai Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mika Takasaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takeru Nogamida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenbo Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanlin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixing Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingfeng Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keqing Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunxin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinichirou Etou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yudai Abe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazutoshi Tomita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshiyuki Kikkawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Yoshizawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atsuya Suzuki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soichi Kato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takahiro Naito | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongxu Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruolan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aldo Bottelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jawji Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaole Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prashant Choudhary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuo-Chiang Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Jennings | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haidang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Pechiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Yeung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Ting Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johann Wuertele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He, X. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Wei Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deyuan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huiying Zhuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongjin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoontaek Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhujia Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lijiang Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-rui Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| François Anceau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Javidan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuan Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anton Korniienko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Éric Colinet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. M. Akrea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Morgan Whately | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomas Motos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Indu Prathapan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Krishnaswamy Nagaraj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oddgeir Fikstvedt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srividya Sundar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muh-Dey Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Schleyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nai-Chen Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duncan G. Elliott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reinhard Feger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rainer Stuhlberger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Stelzer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-A Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Hyeong Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Austin Harney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Hung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hua Hsiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung Yen Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryo Endo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tetsuya Heima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hisayasu Sato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joo-Myoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongming Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung-Hun Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Schumacher, Hermann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Markus Helfenstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangjian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Imamura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan-Tore Marienborg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joerg Ackermann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward P. Coleman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel A. Zolnier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Bulla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P. Kristoffersen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walter A. Budziak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Seem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Faison | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arne Nettum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiang-Hua Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali H. Sayed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoru Tanoi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingting Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Chia-Wei Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreea Balteanu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Schinko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erich Kolmhofer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Matzinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georg Strasser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jurgen Minichshofer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun DEGUCHI | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjeev K. Aggarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satyasai Evani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthik Subburaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byonghoon Mhin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing-Shiuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong Ok Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahbuba Sheba Ullah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Margaret Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T. Tetzlaff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Sajadieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Kasparidis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P. Corbishley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alison J. Burdett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Paddan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| GEROSA, ANDREA | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vidojkovic, Vojkan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vandebriel, Roeland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soens, Charlotte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ho-Hsian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Chan Chueh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Ching Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulin Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yin Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Foster F. Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiran Ivatury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naveed Khan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nirav Gala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zulfiqar Mohammed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles E. Berndt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoshihito Amemiya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kerem Ok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaunisto, Risto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pärssinen, Aarno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Ger Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Klaus Schmalz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wolfgang Winkler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Podrebersek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rudiger Follmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heinz-Volker Heyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Huber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Ji Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Martineau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Ronald Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-You Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouli Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongtae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George English | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bing-Yu Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. David Irwin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyoung-Seok Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seonghan Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongjin Keum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongsam Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daeyun Shim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tad A. Kwasniewski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghwa Ok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiromu Ishikawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akio Tanaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshiya Mitomo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naoko Ono | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoshiaki Yoshihara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Kee Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongdae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vouilloz, A. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tortori, P. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengg, F. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muller, C. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naoki Kobayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Yongil Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Joonhyung Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Sang-Gyu Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I. Bietti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dojin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihoon Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinkyung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juneyoung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanner, Steve | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ansorge, Michael | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farine, Pierre-André | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-soo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuk-tae Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Bin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Yeung Bun Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Wooi Gan Yeoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivier Sename | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A.J. Drake | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K.J. Nowka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Okamoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuji Yamada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazuaki Sogawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bong-Joon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Namhoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. El Moznine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Romney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Walker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. Tran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| N. King | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Koupal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerard van der Weide | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Pulvirenti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Cavallaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Terryn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P. Filoramo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Iardino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| V. Spalma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Cosentino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei, Ming-Fong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang, Chia-Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| E. Hailu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Kihara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| E. Lukes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Peter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Pettengill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Yoshida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Ibrahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Lijun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W.J. Kaiser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Baumberger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Biber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Je-Kwang Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Kyung-Suc Nah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| G. Sialm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| L. Rodoni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| N. Yanagisawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iain McClatchie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manjusha Shankaradas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Berg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Miyakawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeonwoo Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mooil Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shangmin Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoqi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emad Hegazi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiqi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Kenney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael StGermain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tissana Kijsanayotin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanjun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangnan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoxun Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixuan Miao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wuerkaixi Nuerbolati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenwei Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengkang Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanqi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianguo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masatoshi Suzuki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Hernández-Escobar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuta Takahashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Motoki Moritani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sora Kanamaru | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sota Kume | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuhei Koike | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haruki Hagiwara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunosuke Saito | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinya Tamura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuki Takeda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazuki Nagai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuta Ando | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atsuki Ochi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Delburg Mitchao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| So Tanaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masanori Matsushita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuki Takao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akihito Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Kiyoshi Sugihara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiraku Sakamoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingzhe Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liangjiang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongyun Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juntak Chun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junqing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amirmahdi Joudi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiheng Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Icare Sakr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thibault Collin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Rouanne | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henri Lorach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shijie Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengxuan Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanlin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengjiao Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benhao Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenglei Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Ruoxin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasuto Narukiyo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroki Hayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yubin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hojun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Xu (uncertain) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeliang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Yousefi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengyan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongsu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chitian Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yirui Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Wang (Nan Sun circle) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jueping Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyuan Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaolei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angqi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zekun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhansaya Makhambetova | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niora Fabian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benedict Laidlaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luis Romero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Endri Taka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony Nowatzki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranathi Vasireddy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Melber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivier Tardieu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alaa S. Youssef | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tamar Eilam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengkang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arnob Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolong Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbo Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patricia Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Mohamed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingxian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teng Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bosun Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenheng Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laurent Perron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frédéric Didier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad Islam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pingcheng Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghao Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gi-Moon Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergio Cordero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Fadil Isamotu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshad Surdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary W. Hunter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daquan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suquan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyang Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manvi Jha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengfei Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jay Reddy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzofnat Greenberg-Toledo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junlong Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengmei Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hubertus Franke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liuzheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyang Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuecang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shihai Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juejian Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eiji Yagyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shisong Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengrui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunmin Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Volodymyr Kindratenko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiantao Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elizabeth Diamond | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierce Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shugao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuecheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weng-Fai Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shounak Dhar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zaiwei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Seok Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Despoina Petousi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad Abdelsalam Afifi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Mathis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Honglei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimitrios Baltimas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Chien Hsueh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Wagner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung-Wook Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafa Sayginer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takuma Torii | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shintaro Shinjo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junfeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiguang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixiong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhinan Jing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Houhu Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongxin Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjian Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubo Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kequan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keyan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeping Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongbing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haolan Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaochen Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronglin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ze Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yicheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyi Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiming Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengchuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linqizi Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Killian Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingnuo Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siqing Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lulu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duoduo Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoqiang Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhang Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinru Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulong Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningwei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xusheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peigen Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunjin Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoosam Na | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngsik Hur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhao Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiuping Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanqiu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick McCommons | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noah Leonardo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yahya Naveed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Knowlton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Olah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhidong Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spencer Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristopher Ngo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihwan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tara Porter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victoria Catalán Pastor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eugene Zailer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahesh Subedar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Trapp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jelin Leslin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bogdan Raducanu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yari Nowicki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christina Avdikou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anne S Verhulst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nazareno Bruschi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David H. Villamor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sybren Santermans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lijun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Adami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inci Rüya Temel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Rombouts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dirk Lootens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Farzad Mousavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kouichi Kanda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hirotaka Tamura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeroen Verjauw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsvetan Ivanov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Massimo Mongillo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zonglin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuaipeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijia Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuo Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aotian Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongsheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhigang Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipeng Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingchen Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boran Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangxin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yansong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Congyang Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenpeng He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuei Jih Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zengqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Won Joon Sohn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cameron Hill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ismael Youssef | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengwei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiansheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziying Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack C. Evans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aylee A Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunhao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Heng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Ying Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Chung Ke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Chen Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Shuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Y.-C. Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Qi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jui-Yu Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie-Ni Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| YanJyun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Hui Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi-En Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Ming Mei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Hao Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Wen Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiarui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Faillace | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lixian Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Didem Dede | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Balreen Saini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Hartanto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ethan Boneh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Hsin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaitlyn Leitherer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul C. McIntyre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghwan Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minchan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gunryeol Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunmin Yeou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Kai Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marvin M.-F. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Hao Chih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Tsun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| His-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sara Achour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuliano Sisto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungjun Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chul-Hong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maximilian Treiber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nisha Manzoor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy Guy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satyasuresh Choppalli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anamika Singh Pratiyush | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungyoun Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joyce X Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walker Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiang-Chi Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Jeff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ravi Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ram Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Rinebold | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Heo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Seung Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Saifur Rahman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Szuya Sandy Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greg Yeric | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngki Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghwan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byoungjun Won | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nilotpal Choudhury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shin-Wei Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin-Yun Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Szuya Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| E. Ray Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Hua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weier Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jui-Han Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ratul Kundu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Awani Khodkumbhe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Said Rami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Sadeghi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mariano Phielipp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Abbeel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucas Duncan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Megan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luke Duncan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergey Y. Shumarayev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allen Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songtao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Radek Roucka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minh Mac | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Pin Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thungoc Tran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kumar Abhishek Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangeeta Raman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanjing Ke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Fan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paulo Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fernando Luna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoqian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Tri Hoang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arnab Sarkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asako Toda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nitin Deshpande | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Conor O’Keeffe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uma Krishnamoorthy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Madden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Korpan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anton Sorokin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sirisha Kale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mani Yalamanchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramya Yarlagadda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Flannigan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Larry Abramowitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anatol Khilo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lily L Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keshu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giulia Usai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byungchae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mason Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Derek Van Orden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shahab Ardalan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chandarasekaran Ramamurthy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Behrooz Beheshtian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anatoly Khilo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Rust | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Forrest Sedgwick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roy Meade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiho Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khaled Hassan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Janakiraman Seetharaman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaerin Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongkwan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheolmin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minho Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Yeon Won | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaemoo Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samantha Mcdonnell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Will Gouty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwei Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chong-Fatt Law | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rolando Torres | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andoni Irizar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pascal Roux | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesus de Cos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Giovanni Luigi Frecassetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maurizio Moretto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Pallotta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vladimir Ermolov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Gys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Terenzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Ottaviani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Ugo Ghisu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabio Quaglia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Stuart Savoia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cyrill Durrer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diyou Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaming Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-U Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae-Heon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Young Yim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Boesch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanbo Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiale Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenji Capannelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maximilian Rimbach-Russ | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahdi Abdollahpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Denitsa G. Dimitrova | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Horim Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeongjin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luigi Ghionda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Riccardo Tedeschi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aurora Di Giampietro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangbing Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ze Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Kwao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xihui Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yida Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiamin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Ying Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Bompani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jishnu Sen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Alex Kaylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| L. Alberto Campos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faisal Mubarak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongwei Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elisabetta Farella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Cebry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakesh Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Armin Razavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rabia Saeed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maurizo Denna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenqiang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajiv Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erhan Hancioglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Regis Cattenoz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Engin Turetken | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephane Emery | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofa Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianyu Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengqun Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiageng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianglong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahsa Sadeghi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miles Rusch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lux Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Lovell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingguo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Coleman Hooper | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucy Revina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob Leigh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenda Darwin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naichen Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tushar Goyal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael McCulloch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Lomax | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jessica Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mihai Tudor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rachel Lowe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ted Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nico Castaneda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anto Kam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felicity Aktan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Connor Dang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shichen Qiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vedang Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bryan Ngo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viansa Schmulbach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Jha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Kehlet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Derek Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nayiri Krzysztofowicz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Izraelevitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rishubh Khurana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arash Mirhaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajeev Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ameer Haj-Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Steffl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Ragan-Kelley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuan-Tung Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phil Knag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongming Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Wenkai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhangqi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhao Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinmei Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hojin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichen Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentai Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longbin Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyu Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Bin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dekang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhou Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenghong Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianxin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenkai Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muxi Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youwei Zhuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shijian Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongyeon Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bogyeong Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijian Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihui Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keumhyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyegoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srinivas Bodapati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Si-Youl Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung Hee Pyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxing Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujuan Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sicheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Weaver | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tilman Schlotter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehyun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhyuk Kweon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mo Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minghai Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaodong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujie Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abanti Basak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gushu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minki Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangseop Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehwan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geunha Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arup K. George | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuangchen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gahyun Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sun-Kyung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jisoo Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonuk Chong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesca Iacopi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trishit Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunguang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sakshi Choudhary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianchi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ju Young Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Won Gi Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seonghun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minkyoung Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yerin Youn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonjun Pi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henk De Vree | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minyoung Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daerl Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungwoo Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooryeol Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan Moya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongfang Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenjie Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwei Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxun Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwen Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Ling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyang Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianze Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajun Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yicun Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyang Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sijun Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiqin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuhang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gefu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runhui Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinlong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keqin Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengxu Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuseppe Mazzarella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongpeng Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walter Disharoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang-Hui Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yukun Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Ashfakh Ali Huluvallay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jayeon Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chieh-Shen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Alexander Stankovich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Lentz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Stockton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Friel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Trickey-Glassman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myeongsu Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Khreishah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung Do | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caitlyn Sutherland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Kapit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Nicholson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Miskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minghao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liz Murray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthik Gopalan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weimin Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunlin Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
