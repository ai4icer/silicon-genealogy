# h-index expand12 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,192 人（`data/graph.json` persons 14,542 人，`data/stats.json` hindex_records 1,192 / hindex_nodes 1,193）。本批只写 `data/hindex_expand12.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,120 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 250–6,317 名，其中 Top1000 内仅 1 人，其余 Top1000 无 h 者历批已尝试留空）。
- 结果：填上 **119 人**，留空 **910 人**，限流未检索 **91 人**（119+910+91=1120）。输出 `data/hindex_expand12.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,192+119=1,311 人；本批填上者无一在战力 Top1000 内，Top1000 有 h 者维持 438/1000（43.8%）。自检：119 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（1–130）、URL/label 非空、date 全为 2026-12-31、填上+留空+未检索与候选 1120 一一对应无遗漏。
- 来源分布：exaly（含 huf.us 镜像）54 人、alphaXiv 24 人、Bohrium 15 人、AD Scientific Index 10 人、Research.com 6 人、PaperPulse 4 人、官方主页/CV 2 人、ScienceDirect/Scopus 1 人、CORE 2026 submission 1 人、ResearchID 1 人、Top 2% Scientists (Scopus) 1 人。

## 方法与口径警告

- 逐人公开源检索（子代理分批，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。
- 首轮 14 批并行检索多批遇检索服务 429（填 32/留空 309/未检索 779）；其后改 4 路严格串行（批内一次一查）分两波重试未检索池，未遇或仅末批再遇 429，累计填至 119，未检索余 91 人如实列文末，下轮可重试。未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6–11 同口径，token 0）。OpenAlex 无可用 key 且此前 429，未采用；Crossref 不提供 h，未用。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse、官方页引 Scholar）通常高于 exaly/Bohrium 系；Research.com 6 条均为 D-index 学科 h 非 total h（Diederik Verkest、Christian Menolfi、Vincent Tung、Joshua R. Smith、Nicola Donato、Shaojun Wei），label 已明标；ScienceDirect/Scopus 与 Top 2% Scientists 为 Scopus 口径；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（多条 exaly 2025-02-01 快照、AD collaborator 列表 2 条为合作者页数值：Junyoung Maeng、Weiwei Shan，把握相对最低，label 已标）。
- 过程事故（不影响数值）：检索中途 /tmp 首轮批次文件被清理，首轮填值行已从子代理汇报逐行恢复，候选表按同一规则重建后逐名核对（填/空/未检索合计 1120 无遗漏）才合并。

## Top 5（本批新高）

1. Saad Mekhilef — h=130（alphaXiv profile）
2. Thomas D. Anthopoulos — h=111（exaly）
3. Lian-Mao Peng — h=97（AD Scientific Index total h）
4. Suman Datta — h=81（exaly；其 CV 口径 102，label 已注）
5. Joshua R. Smith — h=78（Research.com D-index (discipline h-index, not total)）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（910 人）

下表为候选 1120 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Hanyue Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jixuan Mou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giorgio Cristiano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mathieu Coustans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hannu Korpela | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhong Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akshit Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heesoo Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katheryn A. Flynn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huayang Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhoufeng Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joonhoi Hur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoichi Nakagawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Murji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesse Pasterkamp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahender Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Haesler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert A. Stingel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Preston Myers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leo Jen-Chieh Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyuan Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John R. Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Y. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerry A. Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Yan Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Mei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minn-Tsong Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Denis Bechdolt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaryan Oberoi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerben Doornbos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddhartha Nath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tamer Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Surin Gweon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alec Vercruysse | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nam Woo Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingjun Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongsup Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minwo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longxi Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiqi Zhi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-June Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangwon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunggu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harm van Rumpt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiakai Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiale Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peishan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Strohman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanren Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pablo Aguirre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florencia Ferrer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sina Haji Alizad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhua Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhangwei Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyu Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sundaramoorthy Sridhar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Bocchetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Antipa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Lopez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laura Waller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajia Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiren D. Thacker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francisco Cardenas Beltran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fahim Foysal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingzhuo Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seonghyeon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ari Noori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tom Haselhorst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emma Erickson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Demsky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Kaus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy Davies | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott M. Willenborg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Domenico Maria Lombardo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Chun Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arthur Admiraal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yusuke Uemichi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehyub Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siuchuang Ivan Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ajaypat Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woorim Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaohua Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianguo Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Fox | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shawn D. Chambers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafijur Rahman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongming Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratibha Kumari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyu Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhao Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonard F. Register | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Winkel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hwan-Seok Yeo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scheir, Karen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Hua Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiliang Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Om Prakash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiepeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Asami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaming Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenlong He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruogu Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihao Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaize Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhinan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hieu Minh Pham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxiao Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueli Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adarsh Kumar Kosta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahe Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Fong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parikha Mehrotra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengkai Rui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxi Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuang Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leyang Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lixue Kuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaojin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sahan Gamage | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenshen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaobin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lang Tong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naoki Noguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Kamisuki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reza Navid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroko Ota | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoko Nakabayashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huizheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyang Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bonan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunmeng Dou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Hansryd | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Gongye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junkang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdelrahman Ayman Fathallah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiago Knorst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Min Shieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarika Madhvapathy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baishakhi Rani Biswas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cosimo Aprile | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangbu Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reza Mounesi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huifeng Ke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ritvik Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fredrik Kjolstad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdul Rakib Hossain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabian Peddinghaus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff Setter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kavya Sreedhar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Bhagdikar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brandon D’Agostino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranil Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Uran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Krithika Rathinam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Yan Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Y. Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaole Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gennady Feygin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranav Dayal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tienyu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruoyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William N. Carr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunping Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linqi Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kehan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jee, DW | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Wuk Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Jen Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nawreen Khan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsuan-Jung Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Sadegh Jalali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao-Yao Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Matsuda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David K. Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitsuji Okada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Ruegg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph T. Kennedy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Wei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Yu-Cheng Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheema, Hammad M. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Tsun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Rui He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wimol San-Um | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang-Neng Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaemo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chakravartula Shashank Nallani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huaide Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Won-Young Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ming Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timo Speeti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongtao Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Jin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Shih-Chun Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hae-Soo Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raffaella Genesi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehdi Khanpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Hung Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Rung Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Régis Roubadia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Chenxiao Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-jen Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingo Nakanishi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sooho Cha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H.-D. Wohlmuth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingxuan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixi Jing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Han Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilaria Ferrari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Pang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Kurylak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ho Won Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xie He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongyi Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiyuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Hsuan Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanghong Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuoxiong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Conor Power | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Ta Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinpeng Gui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sidharth Thomas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qishen Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junde Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsi-Kai Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Yuan Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Llorenç Fanals | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arvind Singh Rawat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchen Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandro Binsfeld Ferreira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Fish | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanie Ghaedrahmati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas Chauvaux | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Barrie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bangda Bender Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zonghao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jarno Groenesteijn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Foad Arvani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingyang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengrui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Han Hsia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimple Vijay Kochar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyu Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhen Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Richter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Rai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yitu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viola Schaffer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruming Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sirou Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingrui Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianhong Xiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoting Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Behrooz Abiri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Letian Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiazhi Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weidong Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbin He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shilong Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Cong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew O'Shaughnessy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Panigada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oscar Elisio Mattia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Borremans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Crols | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengfeng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leidy Mabel Alvero-Gonzalez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. S. P. Giraldo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyang Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyao Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longbiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanshu Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungwoo Chae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Sheen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xue Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deshan Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Gaonkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Foy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Mekkawy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuojun Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhao Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanting Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linfeng Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yannick Stade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| X. Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungmin Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carlos A. Polanco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Beauchamp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narasinga Rao Miniskar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zefu Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Sheng Pang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keren Stern | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianli Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hadi Esmaeilzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sourav Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Bartolo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenkai Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Woods | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Ghazizadeh Ghalati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bardia Pezeshki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeongseok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saghar Seyedabbaszadehesfahlani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Srivastava | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joris Lambrecht | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satya Narayana Ganta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Udita Mukherjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiarong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viviana Centritto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anmol Kachroo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raj S. Mukkamala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hideaki Ishida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoran He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziqiang Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yabin Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven P. Bulfer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoqun Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songtao Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lan Mei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhichao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangchao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanbo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pinakin M. Padalia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pufan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdulaziz Alshaya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chelsea Y. Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lennart De Jong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang'ao Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bruno Sá | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiazhang Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaoya Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linghan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinzi Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenqi Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| You Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuo Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Riduan Khaddam-Aljameh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felicia B. Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihao Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanxiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qixuan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengyao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minkyo Shim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixin A. Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Janani Ramamoorthy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaewon Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hwan-Seok Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Crafton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sooeun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mainakh Mukherjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arani Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chamika Mihiranga Liyanagedera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesse Coulon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wouter T. Overeem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daesik Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyoung Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moon-Chul Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sibo Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Waqar Ahmed Qureshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liuxue Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renzhen Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Ting Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiansu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingxin Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haohao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Bruce Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjie Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qihui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Eli Miller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haixu Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Martinez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaejin Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhui Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Wouda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiandong Zang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianrui Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vladimir Pešić | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Porter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ata S. Nazhad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakshith Saligram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthick Ramu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martijn Hoogelander | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsik Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hengbo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Riya Varma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sifan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maya Lassiter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nagaraj Ananthapad Manabhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhinav Kumar Vinod | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haidong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kruttidipta Samal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick S. Goley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Tessema Ersumo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergio Pires | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alicia Klinefelter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianjun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enhan Mai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Schiferl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenbing Qu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengzhe Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zane Gunn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasir Ahmad Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ritavash Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charishma Routhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baolong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiming He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ananya Senapati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karunanidhan Pandey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guigang Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Gatti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florian De Roose | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjun Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aswani Kumar Unnam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianhui Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Hur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nahid Aslani-Amoli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jooeun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ya-Jie Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. J. E. Hueting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antik Mallick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hunter Jensen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoonsoo Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gwangsik Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongkie Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chithra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Imon Mondal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Yi Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nilabh Basu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Di | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjia Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haochun Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuriel N. M. Rozsa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guendalina Simoncini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianren Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonardo Papale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Bellemo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luigi Capogrosso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jisu Yook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyi Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaqian Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Eom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiwei Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanwei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kshama Lakshmi Ranganatha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rob J Bootsman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venu Bhagavatula | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ce Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuming Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruixi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongtao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyu Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Tan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianhao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanxi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arijit Karmakar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Shane Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Firman Mangasa Simanjuntak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyao Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhong Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofei Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbo Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian Jie Ern Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Larry Singer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangbo Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoqiang Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tengfei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan P. Martinez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuibi Gomi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sotir Ouzounov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongyuan Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangkil Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony K. Quach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fernando Garcia-Redondo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehyung Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hen-Wai Tsao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Bin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Batuhan Keskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqiang Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiewen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fahd A. Mohiyaddin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanze Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Yang Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongping Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guan-Yu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sih-Ying Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bao Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jamie How Peng Yong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chee Cheow Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis M. Andrade Miceli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nai Shyan Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanbo Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tuo Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shang-Lin Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungwon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Hersche | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiancui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narasimha Vasishta Kidambi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Julian Moosmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeheon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ao Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liujiang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ganbing Shang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khurram Muhammad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwandong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-Hyun Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Seok Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Woo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunyoung Seok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihuai Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengying Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanshi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingkang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minshuo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takuya Fujimura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanhua Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaydeep P. Kulkarni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhong-Jie Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Praveen Dwivedi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Guermandi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sizhen Bian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergio Fabian Almeida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sihoon Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel Montalban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjie Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdelrahman Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chulmin Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul P. Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl W. Fuller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prem Sinha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul W. Mola | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Ting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songbai He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghang Zhi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikita Petrov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjie Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daofa Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C.-J. Richard Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Strom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P. Rosno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Frolov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| C. Baks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Underwood | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaituo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajie Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikola Ivanisevic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Yi Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Berdondini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanyi Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minoru Fujishima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhyung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minjae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Bauernfeind | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Springer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Hisayasu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pedram Mousavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daquan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-An Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaishav Desai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhong-Ting Jian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Hung Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seuk Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linus Maurer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouhei Kousai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongdo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryuichi FUJIMOTO | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. Soumyanath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Bereza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heinz Jäckel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Kromer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyung Ki Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haecheon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Chul Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Brunero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuzhi Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed E. Hegazi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jintark Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Keun Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas W. Kenny | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurav Bahl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binzhi Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiafei Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihao Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyuan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanlei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenggang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linzhi Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinrui Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cunxi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaahin Angizi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunfei Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-Ting Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingyan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuhan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhou Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Gugliandolo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Crupi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayan Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaming Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Andraud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danny Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiqiang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fuyuan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhicheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seonghyeon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aslan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Chuan Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sin-Yue Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Cheng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jui-Han Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Hsien Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deyuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anni Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rock-Hyun Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiung-Yuan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumukh Pinge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geert Hellings | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieming Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianwei Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ravi Goel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chieh-Ling Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Chun Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiao-Yen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huan-Yu Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohanalingam Kathaperumal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kambiz Samadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deniz Onural | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miloš A. Popović | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Austin Katzin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiwei Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gijin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Fiorentino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raymond Beausoleil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gernot Hueber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Reents | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shane Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Bena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quan Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangkang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gamze Islamoglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subramanian S. Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minh Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jone F. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dian Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guojie Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanheng Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiguang Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Jie Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiansong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanghang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofu Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingqiang Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changzheng Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leibo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quanyuan Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimin Cheon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danbi Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hee Young Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenxiu Jian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonis Olziersky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marilyne Sousa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamed Fallah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Claudio Bruschini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Doong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donglai Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bishnu Patra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fred van Rijs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maolong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Costello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyang Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonwon Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghyun Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maolin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyang Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengyuan Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Hua Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luhong Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lihao Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui-Ling Zhen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangliang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rana Altay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ismail Emre Araci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Praveen Pal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiancheng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingjun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingshan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gangjun Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Somnath Bhowmick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuei-Ann Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Schuddinck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doyoung Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bilal Chehab | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stanislav Lukashov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuichiro Yamaguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinchang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheyu Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haijun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanfu Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wim F. Cops | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhangrui Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binhao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningmei Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiwei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichong Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinxin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guran Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoping Ouyang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yehong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuliang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. C. Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Greenlaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geert Thys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuo Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Proesel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baoping Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Beakes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Kurth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed A. Nauroze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Holger Eisenreich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sewook Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongsun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian-Ming Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhao Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehdi Tahoori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengfei Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihan Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vikram Gopalakrishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Garrett J. Blair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philipp Schilk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cristian Cioflan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xing Mou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tibor Schneider | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihang Luan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manish Nagaraj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dooyeoun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yubo Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caitlinn R. Ellis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yexin Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shulin Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jifei Sang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arpan Thakkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Leitner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunyang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsuyoshi Miura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Lambalot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Amidei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shovan Maity | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changhun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ge Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuqiang Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianshui Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiyuan Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byungki Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kefeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liangjian Lyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Litao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiong Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxuan Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiushi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haisheng Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqi Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingpeng Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangwei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenxiu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Qiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongming Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie-Hong R. Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Darren Abramson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |

## 限流未检索名单（91 人，下轮可重试，不计入留空）

检索服务 429/配额限流导致以下候选本轮未完成检索，未重试绕过：

Sang-Sun Yoo, Lan-Chou Cho, Koichi Hamashita, Torjus Kallerud, Xinyu Wu, Dae Hyun Kwon, Gordon W. Roberts, Sébastien Dedieu, HongJin Kim, Mark Morgan, Jae-Sung Rieh, Gyu-Seob Jeong, Calvin Plett, Jinghong Chen, Xiongchuan Huang, Jingshown Wu, Seungsoo Kim, Yun Seong Eo, Wooseung Choo, Changsik Yoo, Hyunsoo Chae, Zhongguang Xu, Jintae Kim, Ruiyong Xiang, Xian Tang, Xiaochuan Duo, Zhan Gao, Pratap Narayan Singh, Xiangqu Fu, Zhihong Liu, Andreas Burg, Xiaoning Zhang, Nuo Xu, Shiwei Wang, Bogdan Govoreanu, Yuzhou Chen, Jens Bornemann, Deisy Formiga Mamedes, Junbin Ouyang, Seungtae Kim, Sungho Kang, C. W. Liu, Zifan He, Volker Kubrak, Mingchun Tang, Manu Komalan, Jianming Tong, Tanay Karnik, Mehdi Asheghi, Kangsik Kim, Zonghoon Lee, Brian Cline, Mingyu Woo, Mark Nelson, Behzad Yektakhah, Chunlei Liu, Michael Lustig, Shi Chen, Mingye Fu, Mehmet Berkay On, Dedeepya Annabattuni, David Scott, Robert Patti, Yang-Hang Fan, S. J. Ben Yoo, Sandeep Gupta, Anand Kannan, Zenghui Li, Victor Jean-Baptiste Jung, Corey Lammie, Irem Boybat, Dabin Wu, Massimo Poncino, Nuria Pazos, Xinsong Sheng, Liang Zhao, Tanvi Sharma, Xiaoguang Liu, Yunhong Kim, Kauna Lei, Longhua Lin, Wei Xi, Ji Bian, Shaofei Wu, Deao Wu, Xiangyi Deng, Lu Li, Feida Wang, John Gajadharsing, Yonatan Shoshan, Ruitao Ma
