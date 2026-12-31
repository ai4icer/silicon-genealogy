# h-index expand16 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,667 人（`data/graph.json` persons 15,204 人，`data/stats.json` hindex_records 1,667 / hindex_nodes 1,668，HEAD 3d8ec19）。本批只写 `data/hindex_expand16.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,100 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 781–10,892 名，Top1000 内 1 人）。候选池未扩（1,100 人已达填上目标）。
- 结果：填上 **131 人**，留空 **969 人**，限流未检索 **0 人**（131+969=1100）。输出 `data/hindex_expand16.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,667+131=1,798 人；本批 Top1000 内候选 1 人（Kaitian Yang，第 781 名）未填上，Top1000 有 h 者维持当前图 442/1000（44.2%），距 80% 判据还差 358 人。自检：131 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（2–164）、URL/label 非空、date 全为 2026-12-31、填上+留空与候选 1100 一一对应无遗漏。
- 来源分布：exaly（含 huf.us 镜像） 67 人、alphaXiv 19 人、官方/会议/机构/个人页等其他 19 人、AD Scientific Index 15 人、Research.com 5 人、Bohrium 4 人、ScienceDirect/Scopus 2 人。

## 方法与口径警告

- 逐人公开源检索（4 路子代理交错分批、批内严格串行一次一查，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。本轮四批均未遇 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6–15 同口径，token 0）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv）通常高于 exaly/Bohrium 系；Research.com 5 条均为 D-index 学科 h 非 total h，label 已明标；Scopus 口径 5 条（ScienceDirect 2、CityUHK Scholars 2、Keio Researchers Information System 1，label 已标；另 2 条 label 提及 Scopus 仅作对照、取值非 Scopus 口径）；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注（21 条 label 提及 documents h）；过期/快照记录逐行标 caution stale（42 条 label 含 caution）；合作者页间接列示数值把握相对最低（7 条 label 含 collaborator/indirect，如 Qing Huo Liu 的 AD 合作者页列示，同 expand15 口径）；`Roermund, van, A.H.M.` 与 `van Roermund, Arthur` 为图内同一人两种 canonical 形式，两节点均填 h=54 并在 label 注明；György Buzsáki h=164 为 exaly 全覆盖口径、明显高于其 PR h=123/documents h=142 窄覆盖档，label 已披露取舍。

## Top 5（本批新高）

1. György Buzsáki — h=164（exaly（含 huf.us 镜像））
2. Licheng Jiao — h=90（官方/会议/机构/个人页等其他）
3. Pin-Yu Chen — h=82（官方/会议/机构/个人页等其他）
4. Niraj K. Jha — h=82（官方/会议/机构/个人页等其他）
5. Qing Huo Liu — h=81（AD Scientific Index）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（969 人）

下表为候选 1100 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Kaitian Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuo Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bihong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hua Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sichen Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qixuan Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changqi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhui Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyu Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chufan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zedong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangxu Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiuheng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi C. Yip | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sai Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanhao Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiyuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rangharajan Venkatesan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mary Bokuchava | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reza Sarvari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eng-huat Toh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Pelk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdul Raheem Qureshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Jungemann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiqing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongqi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sara Shoori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naarendharan Meenakshi Sundaram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zoe Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shrikant Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boris Vaisband | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pardis Sadeghi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianyu Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruili Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Castaneda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mats Alexanderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhu Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Zhul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjay Wadhwa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Beltramello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Loppi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simone Pauletto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Adamo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Sesto Gorella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Dogo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Manià | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Fragiacomo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jayanta Mukherjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rob Heeres | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongzheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zekun Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Mos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xixi Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazuhiro Shimonomura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoshiyuki Matsunaga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takayoshi Shimura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hideki Mutoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianfu Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ce Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rob M. Heeres | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanghao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenghao Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mila Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew T. Holden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan de Ridder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio D'Amico | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Gebara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huifang Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Nicholls | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khawaja Qasim Maqbool | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uppili S. Raghunathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jackson P. Moody | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianxin Jing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan-Dan Teng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trenton Elliott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhou Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qunsong Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyuan Allen Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abigail Aleshire | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ammar Ali Ratnani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinay Nadig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvaro Urain Echart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Honghyun Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongmo Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunguk Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehwan Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingbing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qining Leo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingzhen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhan She | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoman Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Darong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luis Costero | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinkai Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengkun Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunyu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sizhao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwunhang Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zikang Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bonghyuk Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshitha S. Kotian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shruti Rahul Dhariya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudip Maity | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Dünkel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sven Beyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunlei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woohyun Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changhoon Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Yong Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huaicheng Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiuyuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Mo Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongpil Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allen Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pullabhatla Smriti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianzhi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahin Ahamed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeb Flemming | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Al-Juwhari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arhison Bharathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Jin Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengchuan Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Pang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xijun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wilson Wang Kit Thong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Kuznietsov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andries Deroo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin-Chyi Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Li Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geng Yen Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manu Perumkunnil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Dhiman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sathisha Nanjunde Gowda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amey Walke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Fantini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farrukh Yasin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gouri Sankar Kar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elif Kaya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Hsiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Wen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Mencarelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Pierantoni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hardly Joseph Christopher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhibo Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Jordan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Qi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sajjad Sabbaghi Saber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Verma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manish Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amitava Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christina Avidikou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhonglan Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zineb Benameur-El Youbi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Javad Bagherzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pouyan Bassirian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Devarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zachary Myers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rick Bahr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixin Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yier Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Magnus Morton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael O'Boyle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Palermo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Ravichandran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazuyoshi Takagi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucy Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanglong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijin Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weixiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hua Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianqiu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Schmerbeck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Zettles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Jing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kishor Kunal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huijeong Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongmin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yejin Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seoyoon Chae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nianxiong Nick Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Bredendiek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tobias T. Braun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Balram Pillai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linsheng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ray Robertazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher DeSantis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Henriksen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young Kwark | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Seskar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuma Okuyama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Natarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoran Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Daniel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marios Neofytou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utku Soylu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Letian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiang Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Kokorovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Fagan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiu-Cheng Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang-In Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masahiro Ishida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| G. Zettles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Willenborg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B.R. Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Wack | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Allison | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Yilma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A.V. Garcia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shushi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoya Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanzhao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Bulzacchelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Richetta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T. Schmerbeck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Glick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Robertazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Carter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Snell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Ramirez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. Inoue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Wisnieff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Moertl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Betke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Lekuch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Davies | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Tschanz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xitong Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenglin Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolong Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xue Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haisheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanpeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingcong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sizhi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianqiang Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianze Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanhao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Futian Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinzhe Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyi Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taeyoung Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kim Kiu Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hou-Shin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kee-Bong Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| O. Asaf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| N. Weisman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. Ben-Atar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Levin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Nahmanny | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lishuo Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningfeng Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faju Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ninghua Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianyi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyun Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengman Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takahiro J. Yamaguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youjun Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaopeng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zexiang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Litao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shouchen Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunfu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuechao Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengqi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yitong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiayue Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanshuo Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vazgen Melikyan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wuying Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dinghe Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quanxu Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huimei Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huantao Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boxuan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zou Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingshuang Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhezhe Cong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhouning Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhan Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyue Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taixu Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyan Si | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongbo Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghui Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanmei Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binbin Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxing Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenhui Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiangui You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengyi Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanhua Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianzhen Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hailong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bofeng Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimin Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sri Chaitra J. Chavali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Seul Nam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marwan Abu-Mahaimed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| G. Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| U. Roh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Molloy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S.-K. Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lester Lampert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nancy K Robinson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeanette Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Ekbote | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| N. Stevens-Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ai Kitoh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gouhei Tanaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qipan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aoxi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhi Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenkun Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihe Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan-Gyu Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan-Keng Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyu Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruijia Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuyuan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nianjuan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilgweon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dale Shane Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Pigott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Goodfellow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Can Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitchell A. Thornton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph D. Rutkowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Troy Stockstad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baolin Nan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terry Mayhugh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kieran De Bruyn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marijn Werbrouck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jasper Jans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simone Cammarata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan Bauwelinck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishant Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunxiao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongjia Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqiang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyoryeong Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooyong Keum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Naguib | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramy Tantawy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Medi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tah-seen Shakir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fah-mida Brishty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenlei Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcel Kessel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanpeng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinrong Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufeng Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefan Cloudt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherwin Gatchalian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evgenii Turin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Abdeljelil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Fowers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Hassan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Ivory-Cave | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimitris Nalbantis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Levine Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johoo Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongmin Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teck Seong Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kian Kit Cheah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xudong Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajia Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haifeng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiaowei Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biao Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaoliang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuping Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenxi Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jialiang Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziming Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yachao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruikai Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haokun Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangqian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyang Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergey Rylov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Troy Beukema | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byoung-Joo Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyoungbae Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Hyuk Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gunil Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyo-Gyuem Rhew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Soyuer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongshin Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oscar Toomey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Zulqarnain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehan Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziqian Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Da Ming | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjie Zuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Winston Schilp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roy Verbeek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Setareh Kazemzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Auke Jisk Kronemeijer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Khodaee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Widmer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wensi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fergal Kilgannon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Derek Shaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Panassaya Ounsawatdipong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinghao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinsong Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungyoon Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haozhe Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boran Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongru Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaofu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masahisa Tamura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hironori Nakahara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junxiang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianxin Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zelong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taiki Iguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroyuki Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haobin He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuojun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianbo Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Chai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi Chung Yip | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiuzhou Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jichen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyang Ming | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianrui Qiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujie Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi Yuk Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patnam Hanumantha Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aggraj Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shawn Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kexiao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianluca Bellocchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dónal Patrick Lynch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woohyeok Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabio Montagna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Florian Glaser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongsheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanhong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy E. Amish | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Braeden C. Benedict | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaebaek Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen A. Zekany | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fatima A. Asadallah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhehao Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naren Viswanathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pallepogu Prasanna Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ajay Kumar Bellamkonda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jasper Dijks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuanfeng Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Szczeszynski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen Allen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David M. Giuliano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John G. Hayes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David J. Perreault | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vineet Bansal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zipeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroyasu Yamahara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Munetoshi Seki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianlong Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yecheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runcong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghe Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingwen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingjiang Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianhu Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianjin Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiho Seong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae-Hyeok Eom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Soub Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ju Eon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony Tae-Hyoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Urs Hecht | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iksoo Eo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bontae Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossameldin A. Ibrahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang-Yu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhizhang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ximing Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hak Seong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huan Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thinh Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luan Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cuong Huynh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Un Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shin-Hyun Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhennan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilong Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjian Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeeshan Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shalabh Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinyu Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luhong Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngjun Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Oefelein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeonho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bohui Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khalil Yousef | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Esmaili | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Yu Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiefu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunqi Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jichao Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liangxiao Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deukhyoun Heo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-Woo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Jeong Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Chan Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Goodlin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zachary Hughes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ernest Ting-Ta Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Markus Dietl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Puneet Sareen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| G. Rombach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sotirios Tambouris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Hsuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johannes Borngräber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Kuang Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Hyeong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ishiang Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Chi Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runhua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jorgen Christiansen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paulo Moreira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| CheolHo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| WooSeob Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukkyun Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Norman M. Filiol | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John W. M. Rogers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takao Kihara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martti Voutilainen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huang, X. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Yuan Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiou-Ching Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Tien Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Yi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changku Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| King C. Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkatram Krishnaswamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kalon Holdbrook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinuk Luke Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofeng He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lim, SJ Lim, Sun-Jae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bae, HM Bae, Hyeon-Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhum-Cheol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georg Ellguth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Walter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| René Schüffny | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyi Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Te Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Chieh Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan-Chien Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Jen Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Wei Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Norifumi Kanemaru | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayun Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyutae Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-En Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Fonte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Le Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Hsiang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-Ming Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dohyung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eum-Chan Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longxing Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. L. Eddie Law | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dae-Suk Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young Jun Ku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung-Kwon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-Gyeom Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Jun Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaejin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Joo Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chorng-Kuang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Hsing Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Van Zeijl, Paul T.M. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An-Yeu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Hung Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao-Jen Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Ting Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawn Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Hyunsoo Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinke Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ende Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todd Rasmus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stacy Garvin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clay Cranford | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guy Cathébras | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huang, C.F. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chern, J.G.J. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yih-Long Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wun-Ji Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ron Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastien Rieubon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thiery Divel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Cerisier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroshi Makino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hirofumi Shinohara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Hyun Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joongsik Kih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufei Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiacong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingpeng Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liuxin Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fábio Passos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenghe Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyi Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Wan Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gangxu Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wensong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhu Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qidong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David J. Redmond | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaolin Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenguo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinfei Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixiang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomas Sarapas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. F. Wan Muhamad Hatta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruixuan Pei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yange Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiquan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songping Mai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanxing Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenglong Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuzhi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narendra Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiyuan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Crovetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eoin Faust | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongying Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhisheng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianfeng Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dengyun Lei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huan Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaodong You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengyi Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siqi Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taimo Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoge Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anqiang Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaodi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyuan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Posch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Limeng Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changyou Men | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Krotnev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhican Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiancai Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renze Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiuping Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengen Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiuhong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song Hang Chai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siying Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zuodong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Meyers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Selin Yildirim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nirmal R. Saxena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Hukerikar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srivi Dhruvanarayan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taejin Paik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoon Hyeok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shutong Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajun Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hairuo Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhonghao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinchang Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanfeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ethan G. Arnault | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamza Raniwala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aya G. Amer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Leary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tengxuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Smart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangsheng Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harrison Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwen Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changcheng Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenhui Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yukio Miyasaka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinpei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingyang Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guilherme B. Manske | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matheus F. Pontes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leomar S. da Rosa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paulo F. Butzen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Chun Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoa-Ren Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brunno A. de Abreu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isac de Souza Campos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cristina Meinhardt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mateus Grellert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rasit O. Topaloglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jordan Dotzel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Valerio Tenace | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierre-Emmanuel Gaillardon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satrajit Chatterjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyuan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhina Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Li (Fudan) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiyun Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjun Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianhui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gioele Mirabelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulin Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengjiao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongming Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinlin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Depeng Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanfei Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenbo Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanghui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhan Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanli Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moufu Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yalun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yisen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongxing Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noureddine Outaleb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuofan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhonghao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biao Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiebin Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yimin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youjiang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayushman Tripathi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harsh Khandeparkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Wans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwoo Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunjin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan-Hsuan Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johannes Daniel Scharwies | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose R. Dinneny | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arvind Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maarten Rosmeulen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Swaraj Bandhu Mahato | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rishabh Kishore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subhali Subhechha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sara Farfalha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Sanchez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tobias Grosser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Geilen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Friedemann Zenke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Davidson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherif Eissa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Ainsworth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ouassim Karrakchou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Güneysu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andre Guntoro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Ekin Sumbul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beatrice Miccoli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanghui Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengcheng He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yande Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huiquan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guangda Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xia Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lifeng Bian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyi He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Canlin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijia Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaojie Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Varma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wong H. S. Philip | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxuan Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunyou Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Afzal Ahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jake Ke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinming Ge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bob Peddenpohl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huairuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weikai Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongyue Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaojie Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navneeth Ravichandran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieun Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nhan Tran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farah Fahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengdi Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michelle E. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Wen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Ren Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Kelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhouchangwan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yair Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor N. Kravets | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yih-Lang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Ashraf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shekhar Borkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyu Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Susmita Dey Manasi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edwin Mascarenhas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brahmendra Reddy Yatham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ariel Habshush | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Rashidian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toshifumi Nakatani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Mosallaei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Stepko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Peltekov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roderick S. Bayliss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prashansa Mukim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian D. Hoskins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongtian Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehdi Javanmard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanghwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Udit Rawat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanbo He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dana Weinstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roy Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
