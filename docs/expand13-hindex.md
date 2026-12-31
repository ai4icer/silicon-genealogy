# h-index expand13 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,311 人（`data/graph.json` persons 14,758 人，`data/stats.json` hindex_records 1,311 / hindex_nodes 1,312，HEAD 23c6a82 Expand12）。本批只写 `data/hindex_expand13.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,120 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 159–7,383 名，其中 Top1000 内 12 人，为 Expand12 新入图作者，未尝试；Expand12 限流未检索 91 人在本批候选内）。
- 结果：填上 **125 人**，留空 **995 人**，限流未检索 **0 人**（125+995=1120；检索初填 126 人，合并复核剔除 R.P. Martins 1 人——与主表已有 Rui P. Martins 为同一人变体名、h 同为 70，计入留空）。输出 `data/hindex_expand13.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,311+125=1,436 人；本批填上者 7 人在战力 Top1000 内（Hoi-jun Yoo 第159、Dongseok Im 第346、Gwangtae Park 第519、Soyeon Kim 第707、Juhyoung Lee 第714、Seokchan Song 第735、Sanghoon Kang 第907），Top1000 有 h 者由当前图口径 437/1000（43.7%，Expand12 汇报的 438 为其并入前图口径）升至 444/1000（44.4%）。自检：125 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（2–112）、URL/label 非空、date 全为 2026-12-31、填上+留空与候选 1120 一一对应无遗漏。
- 来源分布：exaly（含 huf.us 镜像）63 人、alphaXiv 30 人、AD Scientific Index 9 人、Bohrium 6 人、Research.com 4 人、PaperPulse 1 人、ScienceDirect/Scopus 1 人、OpenAlex 1 人、官方/会议/机构页等其他 10 人。

## 方法与口径警告

- 逐人公开源检索（4 路子代理交错分批、批内严格串行一次一查，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。本轮四批均未遇 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6–12 同口径，token 0）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse）通常高于 exaly/Bohrium 系；Research.com 4 条均为 D-index 学科 h 非 total h（Hoi-jun Yoo、Andreas Burg、Kuznetsov, Nikolay、Bryan Casper），label 已明标；ScienceDirect/Scopus 与 OpenAlex 各 1 条为其各自口径；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注，仅 articles/PR 口径者 label 明标 documents h 未显示；过期记录逐行标 caution stale（多条 exaly 2025-02-01 快照等）；AD collaborator 列表 1 条为合作者页数值（Bogdan Govoreanu），把握相对最低，label 已标。

## Top 5（本批新高）

1. Korneel Rabaey — h=112（alphaXiv profile）
2. M. Jamal Deen — h=93（IEEE congress bio 引 Google Scholar）
3. Wen-Mei W. Hwu — h=82（ACM 2024 授奖公告，caution stale）
4. Farrokh Ayazi — h=68（alphaXiv profile）
5. Hoi-jun Yoo — h=67（Research.com D-index 学科口径，非 total）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（995 人）

下表为候选 1120 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录），R.P. Martins 为与主表已有者同一人变体名。

| name | reason |
|---|---|
| Sangyeob Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangjin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junha Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jueun Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geonho Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runtao Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bokyoung Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roland Van Wegberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xunying Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangwoo Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonhoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanling Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinsu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hankyul Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyunghwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungbin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiwen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weihao Jie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan-Hong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wuyoung Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanyuan Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shize Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongjun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngjin Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaodong Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingxuan Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byungho Yook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vojkan Mihajlovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geert Langereis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benoît W. Denkinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Rashidi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saebyeok Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arianna Rubino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Sang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongseok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongmin Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beomseok Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungnam Joo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonkang Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Euiyoung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungsoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junho Huh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yelim Youn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Konstantinos Petkos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shrishail Patki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolo Rossetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Fichman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moaaz Fayumy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungmin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taesu Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeonggyu So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangmyoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Geun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joomyoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiwon Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruitao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruitao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiqi Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Refik Bilgic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Sun Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lan-Chou Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Torjus Kallerud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dae Hyun Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sébastien Dedieu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| HongJin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Morgan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Sung Rieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gyu-Seob Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Calvin Plett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinghong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiongchuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingshown Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungsoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Seong Eo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooseung Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunsoo Chae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongguang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jintae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiyong Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xian Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaochuan Duo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratap Narayan Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leeban Morgan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet G. Say | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud Elbeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Meier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yogesh Ramadass | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khalil B. Ramadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel Voldman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoning Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuo Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiwei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhou Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deisy Formiga Mamedes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junbin Ouyang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungtae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungho Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. W. Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zifan He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Volker Kubrak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingchun Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manu Komalan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianming Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangsik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zonghoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Cline | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Nelson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Behzad Yektakhah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingye Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Berkay On | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dedeepya Annabattuni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Scott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Patti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang-Hang Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandeep Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Kannan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zenghui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Jean-Baptiste Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Irem Boybat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dabin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuria Pazos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinsong Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunhong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kauna Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longhua Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Xi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji Bian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaofei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyi Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feida Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Gajadharsing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonatan Shoshan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoav Weizman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haotian Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subin Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonseob Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rupert Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Md. Fahim Foysal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samit Hasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Z. Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huilong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaosheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouan Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningjie Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kailong Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaqing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiun-Yun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinzhe Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahui Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fang Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siqi Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mo Guang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiwen Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peijun Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyin Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weimin Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenze Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lomash Chandra Acharya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruisi Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haitao Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul van Zeijl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Petrov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jochem Govers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sharada Prasad Shantharam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivo Marques | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Marshall | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenhui Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Majid Ahadi Dolatsara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuqiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Te-Yen Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vladislav Dyachenko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joonghyun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrik Karlsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoungjoon Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shai Bonen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanwei Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Kiaei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tongbei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Osama Shana'a | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Therese Forsberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Silvio Waldmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byungki Ham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adebabay Bekele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yisheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Praamsma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinwoong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angelo Brambilla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bolcato, P. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghyun Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marvin H. White | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anugerah Firdauzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hubert Attah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emmanuel Chataigner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-I Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangmann, Christian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiryong Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Curtis M. Grens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ickes, Nathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Mei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adriana Serban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeon-Jung Seong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Boecker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Liang Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kannan A. Sankaragomathi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaon-Ming Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geraedts, P. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiyang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haigang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandeep Krishnegowda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viral Parikh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyin Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Hung Evelyn Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Fischer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Han Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juri Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Fitzgibbon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan-Hung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jen-Hao Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Amir Reza Ahmadi Mehr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshiya Uozumi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trasser, Andreas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philipp Basedau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junren Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungho Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akihiro Toya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danijela Cabric | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Chuai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang, Bo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Min Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Markus Treml | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Sian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Lanzisera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Qiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Tao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Naviasky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Yu Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alan Chi Wai Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. M. IPPOLITO | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| LORENZON L | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Huang Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lee, Yuan-Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stewart S. Taylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David T. Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingbu Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satwik A. Patnaik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Moussavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tetsuya Asai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiang, J.-F. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Pang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Ho Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shin, JB | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Barras | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Jung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| F. Bade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Yao Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Babak Javid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hwayeal Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ding-Shiuan Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Hao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Lu Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dehan, M. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T. O. Dickson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongyun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshihiko Mori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. F. Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingjin Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroyuki Okada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryoichi Tachibana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwidong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mizuki Motoyoshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T.J. Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charlotte Y. Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| E. Zuffetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungkyu Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Imfeld, Kilian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| In-joon Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dai-Yuan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T.H. Teo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seebastien Dedieu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J.D. Schaub | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Kyoum Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C.K. Quek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K.K. O | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. Miki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Han-Il Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| G. Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A.C. Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Yong-Sik Youn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Hansson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangho Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyuan Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Apisak Worapishet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liangqi Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyue Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongqiang Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinji Takeda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixian Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takeshi Inoue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenke Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abbas Nasri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naiqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Van Hoek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiran Pang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asser Tantawi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Md Hasibul Amin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Jhih Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinting Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyemin S. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angxin Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaomeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungjoo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan M. Carrillo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zahra N. Heussen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Kozlowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyen Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edlyn V. Levine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhilin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongshi Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Hyeok Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuhan Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Wang (UCSD) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob S. Schalch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonghoon Myeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunchul Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Berktug Ustundag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cong Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianhui Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keying Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyue Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nanyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaqi Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Hossein Khazani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingyue Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Baumgartner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengxuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aimin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanpeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhun Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Ouyang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinmeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiwei Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamdi Mani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shumin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingzheng Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiheng Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Lefebvre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kelly Hunter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Lappas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco F. Carlino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joan Aymerich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koen Martens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinmo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xurui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolu Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Dania | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyu Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dariskhem Pyngrope | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mary Vaughan Petty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhih-Yuan Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoran Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gagan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jen-Hao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neha Prakriya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yogendra Machhiwar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aloke K. Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Ting Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjia Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anant Singhal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lauren Hoang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeehyun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Kuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fredo Chavez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert K. A. Bennett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daewoong Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ibukun Momson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adib Y. Nashashibi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manuj Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcel Nassar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Boley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhong Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edwin Kok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kelsey Horace-Herron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Lasserre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nagabhushana Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Kearns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lauren Pelan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhu Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hadi Lotfi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tommaso Bonato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Run Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenhuan Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengxiang Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myeongha Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soohyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faraz Adin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjie Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haris Charalampidis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaojian Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eashwar Thiagarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangfan Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jasmine Angle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingyun Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinho Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin HaiYang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianjia Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongmi Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yubin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun Jin Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daeyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyuan Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeryoung Seol | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Da Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amod Holla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Surya Selvam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Lyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongwei Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Klaas de Haan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaonan Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuorui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teawoong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan Young Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyuan Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peihe Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungjun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiqian Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingmeng Suo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zi-Xuan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parin Senta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashfakh Huluvallay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuance Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tommaso Milanese | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lianbo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manno Versluis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiacheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peixuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehua Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengyang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingtao Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Austin Wiechmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongxian Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujie Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashwin Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinyu Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Tamrakar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junming Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takeharu Goji Etoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud Abdelaziz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farzan Jazaeri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingzi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Dickgießer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beichen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Purnendu Bhattaru | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunchae Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shixi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jierui Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingjing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Merken | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Priya Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albi Mema | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umer Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyang Di | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungju Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Al-Juwhari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pragna Bhaskar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navajit Singh Baban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jindong Tu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueru Cen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Kilgore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dipanjan Basu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Cheng Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianyu Congzhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanchen Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sri Laxmi Ganna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bang-Ren Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Wen Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Athos Sonara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongquan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paramita Maity | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanveer Kaur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaomeng Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoung-Sik Jack Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Callen Votzke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan-Yi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawen Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghua Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atom Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Yi Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georgios Zervakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ananda S. Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karishma Qureshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghoon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weishiun Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhizheng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seojin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Starke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chandrashekhar Gaikwad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zitao Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Senyue Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Gambarucci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zong-Jun Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duran Ckristian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhong Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caiyu Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samrat Dey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Gordon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyang You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danning Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongxia Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changjuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bolun Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todor M Mladenov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroto Tamura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nam Nguyen-Dac | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehua Pei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xufeng Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jen-Chieh Hsueh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangshan Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaël Jongbloet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dantong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jintao Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minqing Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manel Collados | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunsoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingpeng Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoichang Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junchao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lantian Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xupeng Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahui Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenhao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mariska Van Der Struijk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Baltus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy Guichemerre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel Peón-Quirós | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shancheng Luan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingcun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haotong Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Quan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed H. Ahmed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lifei Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanbo Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changhyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongming Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kee-Won Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiucheng Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Mayr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwangho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Hua Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuqiang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lujie Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binjie Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianglong Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linzhen Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wangyang Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel De Araujo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas E. Wallace | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas S. Winterberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George F. Kokai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiran Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingsong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyue Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhekan Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingchen Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Chun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bing-Yue Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mikhail D. Lukin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hugh T. Blair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingyu Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenfei Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Su-in Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aniruddha Sriram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxiang Nan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Naeim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Nadalini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R.P. Martins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunmin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianchan Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marek S. Rylko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byounghan Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Hyu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Jin Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Mattavelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diego Barrettino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guodong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunjie Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph A. Caezza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isha Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zizhe Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weitan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixiong Di | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyang Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinuo Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Hsiang Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Burhan Ahmad Mudassar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brianna McColm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyu Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddhant Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yirong Kan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivia Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangmin Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Ponton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngbin Tchoe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akshay Paul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Agnieszka D'Antonio-Chronowska | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengqing Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyun Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyue Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghui Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huiyao Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bochao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peixian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingcheng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Honglong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longfei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weican Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongfeng Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hua-Peng Liaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qixian Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shijie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Li Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mou Tzou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Li Hsueh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanlin Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiyi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Micheál Scully | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niall McDermott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Veerle Derudder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thao Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Lake | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Yamamoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pablo Dato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Yun Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ya-Tin Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanchang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Savyasaachi Keshava Murthy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evgeny Shumaker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aryeh Farber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergey Bershansky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nir Geron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jasmin Kadry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gil Horovitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Krassnitzer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Duller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Torta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Elzinga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kamran Azadet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siegfred D. Balon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anirudh Praveen Kankuppe Raghavendra Swamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kailin Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siliang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bart Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Litian Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leon Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanganagouda Patil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ciaran Curtin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrey Mezhiba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Su-Yeon Doo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsu Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Jae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Geun Do | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gun-Hee Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Koo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Sung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghoon Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hak Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kihun Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chulhee Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Sun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Hyun Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keon-Woo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Ho Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan-Yong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam-Young Bang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Younsik Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seouk-Kyu Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung-Cheol Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gong-Heum Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyuk-Jun Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Hwan Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Soo Sohn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-Il Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Jin Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gyoyoung Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkata Rajesh Pamula | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naveen John | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunmin Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haidong Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bob Verbruggen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaojun Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brendan Farley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Elgaard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anders Carlsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Axholt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anna-Karin Stenman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mazen Soliman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guo Ming Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An Ping Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aurangozeb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Elzeftawi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinuo Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theodore Reck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Colombo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giuseppe Martino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Clerici | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernd-Ulrich Klepser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zdravko Boos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doris Schmitt-Landsiedel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haisong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cao-Thong Tu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafa Yayla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sining Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Randy Tsang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang, K | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungsik Ju | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashutosh Baheti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Noppeney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jagjit S. Bal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maciej Wojnowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hakim Raja | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaime Lien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Poupyrev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Lightbody | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hormoz Djahanshahi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Arash Mirhaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Hsien Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Kawashima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yubo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arvind Anumula Paramanandam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anuranjan Jha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Norman Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edwin Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Ge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hendra Kwantono | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vijay P. Gadde | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pradeep Dhadda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghee Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsien-Sheng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Chang Yeoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Chun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Ming Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Fang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tze-Chiang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saman Adham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Wu Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashok Mehta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stanley Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wayne Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jafar Savoj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungreal Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-fu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Cheng Ong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minggui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsien-Hsiang Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Ashburn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Chang Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Chun-Hsien Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Hsi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Wei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Cheng Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiachi Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chauchin Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Vandepas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rachael J. Parker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shigehito Saigusa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Osamu Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yorgos Palaskas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fernando De Bernardinis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudheer K. Vemulapalli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John L. Wallberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sami Hyvonen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ian A. Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bill Huff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edwin van der Heijden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric G. Hoffman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouvik Mukherjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cathy Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sathi Perumal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Soto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niveditha Arumugam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bruno W. Garlepp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael M. Oshima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bruce Andrew Doyle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roland Bakalski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Thiruvengadam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Lin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroshi Yamazaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| O. Kobayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jake Easter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rachel Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cedric Dehos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cedric Dufis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierre Busson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierre Vincent | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pascal Urard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srenik S. Mehta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masaki Kitsunezuka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tadashi Maeda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muneo Fukaishi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kameswaran Giannini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fran Keyser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Bergkvist | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Dreps | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James E. Jaussi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ganesh Balamurugan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clark Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Randy Mooney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Björn Debaillie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wim Van Thillo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiu-Ming (Sherman) Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas R. M. Weiss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Buchmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woo-Hyeong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Rim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josef Hausner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ricardo Andres Aroca | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith K. W. Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christine Norris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Ahlgren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Zhendong Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Qing Ouyang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Zhongyuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Hsueh Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Suttorp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Simburger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longxiang Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixuan Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaosen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanlin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bodong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuncai Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayoon Ru | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimiao Sang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuhang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bibhu Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joe Pampanin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Brubaker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luyi Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yumeng Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lushuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Na Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zebin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minggui Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunxia Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zaize Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenshan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aozhe Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhicheng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijun Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kam Man Shum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianglong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hou Ian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuwei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongsheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P. K. Shihabudeen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Rong Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haitao Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Na Yan (uncertain) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haruto Tanaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masayuki Kikuchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongdong Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiuyu Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixian Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jialiang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. J. Phillips | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunjin Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunqi Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nahoka Kawaguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masaya Nitta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Lanzoni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeehoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyang Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eldwin J. Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ranick Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurav Malhotra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Amirkhany | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takeshi Nakamura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atsuhiro Kawaguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunichiro Masaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daisuke Yamazaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |

## 限流未检索名单（0 人）

本轮四批检索均未遇 429/限流，无未检索者。
