# h-index expand6 (2026-12-31)

- 基线：`data/hindex.csv` 主表 510 人（`data/graph.json` persons 12,205 人，其中已有 `h_index` 510 人）。本批只写 `data/hindex_expand6.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：605 人 = 尚无 h 的导师端点 3 人（Tsu-Jae King Liu 47 学生、Azita Emami 13、David B. Rutledge 1）+ `graph.json` persons 按 `weighted.score` 降序尚无 h 者补足至 #605。排除：图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者。本轮填充率低（新入图学者多无作者级公开记录），故候选由首批 165 扩至 605 才填满约 100。
- 结果：填上 **120 人**，留空 **485 人**（120+485=605）。导师端点 3 人填 2（Tsu-Jae King Liu h=100、Azita Emami h=23）、空 1（David B. Rutledge）。输出 `data/hindex_expand6.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。并入主表后覆盖将达 510+120=630 人。自检：120 行、无重复姓名（exact 与归一化均无）、与既有 `hindex*.csv` 零重叠、h 均为正整数（3–100）、URL 非空。
- 存疑剔除 6 人（子批初填后复核剔除，计入留空）：Tejasvi Anand（仅 demo 站来源）、Madhavan Swaminathan（AD 协作者列表 h=54 与 2022 年 Scholar h=79 冲突）、Alexander V. Rylyakov（Research.com 仅 D-index 非总 h）、Nathan M. Monroe 与 Carrel da Gomez（仅 2 篇碎片记录）、Iuliana Radu（与 Iuliana P. Radu 同一 exaly 记录重复）。

## 方法与口径警告

- 逐人公开源检索（每人 2–3 类查询：exaly / alphaXiv·Bohrium·AD·Scilit 等 / 带机构 h-index，资深留空者深挖复核一轮）：exaly 74 人 + exaly mirror（huf.us）1 人、alphaXiv 23 人、AD Scientific Index 9 人、Bohrium 8 人、Scilit / UC Berkeley 官方 CV / CORE 投稿文件引 Scholar / Bologna 官方 CV / Michigan 官方晋升材料各 1 人；仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL。
- OpenAlex API 与 Semantic Scholar API 本批各首次调用即 429，均硬停未再重试；未用 Magpie（数值须逐页核实，模型线索不作证据，派活给子代理逐人检索核页）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv Google Scholar metrics、官方 CV 引 Scholar）通常高于 exaly/Bohrium/Scilit 系；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注（取 PR h 的亦已标注）；拆分/部分/疑合并/过期记录逐行标注（partial、caution、stale、记录机构），逐行以来源与日期为准。Angelo Garofalo（2022 年 CV）与 Zhengya Zhang（约 2021 年晋升材料）为过期值，已标 caution stale。
- 个别取舍：Tsu-Jae King Liu 取 UC Berkeley 官方 CV h=100；Tsung-Yi Ho 取 CORE 2026 投稿文件引 Google Scholar h=47；Deog-Kyoon Jeong 取 exaly h=40（Scholar 口径 59 已在 label 注明）；Bangan Liu 取 AD h=20（Qualcomm 记录）；Takashi Tomura 取 AD 协作者列表 h=19（label 已注明）；Hussam Amrouch 取 Bohrium h=33 并标 partial（记录论文数与已知量不一致）；Harikrishnan Ramiah 取 alphaXiv h=34（exaly 30 已注明）。Songcheol Hong、Sai-Weng Sin、Bei Yu、Priyanka Raina、Nagendra Krishnapura、Meng-Fan Chang、Omeed Momeni、Lei He、Davide Rossi、Lianxi Liu、Xiaoyang Zeng 等资深学者深挖后仍无可隔离的作者级 h 数值，留空不猜。

## Top 5（本批新高）

1. Tsu-Jae King Liu — h=100（UC Berkeley official CV, Google Scholar-linked）
2. Iuliana P. Radu — h=56（exaly, TSMC/imec record）
3. Tsung-Yi Ho — h=47（CORE submission citing Google Scholar, CUHK record）
4. Yan Lu — h=47（alphaXiv Google Scholar metrics, Tsinghua record）
5. Kris Myny — h=46（alphaXiv Google Scholar metrics, KU Leuven/imec record）

其后：Yogesh Singh Chauhan h=45、Yuandan Dong h=43、Deog-Kyoon Jeong h=40、Chirn Chye Boon h=39、Nick Van Helleputte h=35。注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（485 人）

下表为候选 #1–605 中未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录），存疑剔除 6 人原因见上。

| name | reason |
|---|---|
| David B. Rutledge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songcheol Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sai-Weng Sin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bei Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongliang Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwei Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingqiang Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinjian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyuan Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nilesh Pandey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Madhavan Swaminathan | conflicting values 54 vs 79, collaborator listing only |
| Nagendra Krishnapura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Priyanka Raina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kareem Rashed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinseok Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungchan Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheol So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anjali Agrawal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Han Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Cheng Kuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kartik Prabhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akiyoshi Tanaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huiyan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runzhou Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanghui He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tejasvi Anand | demo-site source only |
| Xingchen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiang-Wen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amr Khashaba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pradyot Yadav | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingjie Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Il-Min Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ce Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ja-Yol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Fanori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoming Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongxin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woojun Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongho Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuhao Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Rossi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianting Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qijun Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoling Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siwei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Chieh Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lianxi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Morteza Fayazi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Kai Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nilanjan Pal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gourab Barik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinlin Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenfei Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shen Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weichen Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cem Yalcin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinshan Yue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Y. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuze Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongjiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthias Passlack | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junlong Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maitreyi Ashok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seonjeong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sho Ikeda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donggyu Minn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masaru Osada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Ting Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dragan Simic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woo-Seok Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eun-Taek Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunzhao Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dengfeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyang Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jooeun Bang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huihua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shirui Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yigi Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyojin Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangbo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saleh Karman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doohwan Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyu-Jin Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roberto Nonis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jixuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luigi Grimaldi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hwan Seol | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyan Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Fan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhuo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quan Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Waleed Madany | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jill Mayeda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hesham Beshary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Ghaedi Bardeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenqiang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tailong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pangi Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aswin Undavalli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omeed Momeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Man Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seojin Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Dang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Ricci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-June Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fa Foster Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaqian Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruilin Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Damiano Fagotti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Avallone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Bertuletti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoqi Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yueduo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijie Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huaiyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyan Bi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Yuan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Marzin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chongyun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sundeep Javvaji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongseok Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sujin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tuur Van Daele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander V. Rylyakov | Research.com D-index only, not total h |
| Carlo Gilardi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanfeng Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-Ying Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zonglin Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junheng Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kishalay Datta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omar Hassan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoxin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inhyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fule Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tenghao Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaitanya Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kalhan Koul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Chun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Osama Selim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyung-Sik Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuchu Mu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Pitner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angelo Parisi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengqi Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrique Alvarez-Fontecilla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nahmil Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghwan Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriele Atzeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Tuan Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan A. Angevare | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saransh Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yudhajit Ray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonah Van Assche | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farzad Khoeini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Ching Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yahia Ibrahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luya Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuow-Zun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Lall | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arya Moradinia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghyeon Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yumeng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriele Zanoletti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gökhan Gültepe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaopeng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Chen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibo Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuang Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Kondo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenda Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan M. Monroe | only 2 documents indexed, fragmentary |
| Fengen Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donguk Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sasank Garikapati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nimish Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuekai Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Pelgrims | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Debayan Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guo Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Bilato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyumin Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hsien Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zipeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Craig Ives | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaoyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dexuan Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bahareh Hadidian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kathleen Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrico Temporiti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ernest So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashoke Ravi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuying Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christos Adamopoulos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Lun Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oluwaseyi Akinwande | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokhyeon Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seohee Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger Zamparette | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Essawy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kejian Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiyu Leng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Werner Grollitsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Munjae Chae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seheon Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Onur Memioglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bram Veraverbeke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayden Bialek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josef Heel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaogang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kexin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heesung Roh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xufeng Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeonghyun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ran Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangqian Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juzheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Herzel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanrui Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terry Y.T. Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Kai Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruichen Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumaiya Wahid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ang-Sheng Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Xi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel J. Friedman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hojin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linxiao Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Armagan Dascurcu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ethan Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Hsueh Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heein Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han-Gyeol Mun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anil Kumar Kumaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feifan Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanquan Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Saxena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Antonio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carolina Mora Lopez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Chi Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lorenzo Iotti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Bejarano-Carbo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carrel da Gomez | only 2 documents indexed, fragmentary |
| Hyun-Seung Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hai Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Seok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anhang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chawin Khongprasongsiri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liheng Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianna Paulin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangxun Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditi Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milad Moosavifar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Colin Schmidt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jussi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongyu Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeha Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jahyun Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minge Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Liang Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongtaek Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Ahmadzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherif Ghozzy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunsoo Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaewook Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyu Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Zanuso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongseok Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Saad Aly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Benz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Shueh Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tetsuya Iizuka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuyang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Athanasios Ramkaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deniz Umut Yildirim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Rahmanian Kooshkaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sohail Ahasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongseok Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao-Hsiang Hsiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunli Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhikai Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanghoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriele Bè | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanqing Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingjun Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongsoo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zisong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nader Sherif Kassem Fathy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsoo Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonsub Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruibo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao-Hung Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rozhan Rabbani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanchao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daeik D. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ariane De Vroede | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaorui Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey W. Teng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjie Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samyadip Sarkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mekhail Anwar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhehong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Kuei Kuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johannes Rimmelspacher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuchul Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyu Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristof Dens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sijun Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixiao Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myung-Jae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taejune Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Debashish Nandi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sai Pentapati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongseok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinwoong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuba Raczkowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeho Im | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhai Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Kuan Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhong Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud M. Pirbazari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuo-Hsing Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changle Zhi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanbo Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiyang Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iuliana Radu | duplicate of Iuliana P. Radu (same exaly record) |
| Jing Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiuyang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeongjin Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyung Seok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viet Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Debjit Sarkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenning Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Mortazavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeduk Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokhyeong Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longsheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pin-En Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Panagiotis Zarkos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongjun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qixian Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed I. Ibrahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinglong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad Reza Danesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jilin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianghui Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minseob Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeyeon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heejin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaewon Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Chieh Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyang Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Hsien Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aviral Pandey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zilu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuguo Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Liangge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Genaro Soto-Valle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao-Yu Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cagri Gurleyuk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Ayesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Senne Gielen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alwin Daus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramy Rady | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michele Rocco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takaya Uchino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Sajid Nazir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaw A. Mensah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongping Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziying Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linwei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eslam Helal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| DongArm Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anjana Dissanayake | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dirk Pfaff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl D'heer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rundao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milad Haghi Kashani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sastry Garimella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sriram Balamurali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rob A. Damsteegt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongling Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Riedel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longhao Kuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minghao Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taikun Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiefu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
