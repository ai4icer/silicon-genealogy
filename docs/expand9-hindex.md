# h-index expand9 (2026-12-31)

- 基线：`data/hindex.csv` 主表 850 人（`data/graph.json` persons 13,807 人，`data/stats.json` hindex_records 850 / hindex_nodes 851）。本批只写 `data/hindex_expand9.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,120 人 = 首轮 700 人 + 扩围 420 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 314–3446 名）。首轮填率偏低（约 10%），故扩围 420 人达约 100 目标。扩围批次中 21 人检索遇 429 限流未完成（见文末单独名单，不计入留空表，下轮可重试）。
- 结果：填上 **126 人**，留空 **973 人**，限流未检索 **21 人**（126+973+21=1120）。输出 `data/hindex_expand9.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。并入主表后覆盖将达 850+126=976 人；战力 Top1000 内本批填上 2 人（Xufeng Kou 第525、Hokeun Lee 第752），合并后 Top1000 有 h 者 436+2=438/1000（43.8%，其余多为历批已尝试留空者）。自检：126 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（1–116）、URL/label 非空、date 全为 2026-12-31、填上+留空+未检索与候选 1120 一一对应无遗漏。
- 来源分布：exaly 82 人、alphaXiv 18 人、AD Scientific Index 8 人、Bohrium 7 人、官方主页/bio/会议bio 6 人、Research.com 4 人、PaperPulse 1 人。

## 方法与口径警告

- 逐人公开源检索（子代理分 16 批，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。
- 未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6/7/8 同口径）；未调用 OpenAlex/Semantic Scholar API（个别 alphaXiv/Bohrium 等聚合页除外）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse、官方 bio 引 Scholar）通常高于 exaly/Bohrium 系；Research.com D-index 为学科 h 非 total h，逐行 label 已明标（Li-Rong Zheng、Chung-Yu Wu、Genquan Han 等，Scott K. Reynolds 取 Research.com H-index 并注明 D-index）；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（多条 exaly 2025-02-01 快照、R. Stanley Williams 为 2021 年 Scholar 数据、Vivek De 为 2024 bio）。
- 个别取舍：R. Stanley Williams h=116 为 Texas A&M 2021 页引 Google Scholar，过期已标注；Kang L. Wang h=92 为 exaly articles 档；Bill Lin 来源为 UC San Diego ECE faculty listing 聚合页，把握相对最低；Feibo Du 的 exaly 记录 URL slug 为 fei-du，方向（ESD/SCR）匹配后收录。

## Top 5（本批新高）

1. R. Stanley Williams — h=116（官方主页/bio/会议bio）
2. Kang L. Wang — h=92（exaly）
3. Vivek De — h=87（官方主页/bio/会议bio）
4. Anand Raghunathan — h=77（官方主页/bio/会议bio）
5. Johan H. Huijsing — h=59（AD Scientific Index）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（973 人）

下表为候选 1120 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Byeonghun Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keun-Mok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiazheng Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongwon Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping Gui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ling Hao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyo-Ryeong Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinho Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hafiz Usman Mahmood | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianshan Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiju Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thinh Tran-Dinh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bangqi Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenqian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weizhong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Seok Noh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jusung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhe Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Waleed Khalil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zehao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Won-Jong Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sihao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaqi He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evangeline F. Y. Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Phil Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shashank Alevoor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhidong Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Puyang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdul Qahir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zexue Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyeongha Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiyu Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Abbott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qijing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingzhe Sha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Suk Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yumeng Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renhe Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Il Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jincheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sayfe Kiaei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cicero S. Vaucher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuo Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bentian Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-Yong Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-tung Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daeyeal Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bohan Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John W. Kustin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omid Malekzadeh-Arasteh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bochen Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhamed Allam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingi Yeo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyu Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junghyup Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siying Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiye Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryoya Shibata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueke Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyman Shanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Didem Turker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shayan Farahvash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeongbeom Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyuan Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hugo J.-Y. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haris Suhail | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bagas Prabowo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeong-Chan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob Mack | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Yang Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inhee Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy G. D. Hester | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zewei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Natalie B. Ownby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qirui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoran Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinman Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Motz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Sheng Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ritesh Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Salvatore Finocchiaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cong Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amlan Nag | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Chi Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhou Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyoungkyu Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Bhat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongil Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amer Samarah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joung-Wook Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deyun Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Hung Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Pang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nima Soltani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaozhou Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moo-young Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Bin Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Kee Yong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohith Acharya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Gyu Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Hsiang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Chun Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tyler James Blundo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunmo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Toubar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lara Novaresi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ehsan Shokrolahzade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elena Ferro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiquan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peizhuo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghye Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunseon Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shrihari Sridharan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Yadav | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maikel Huiskamp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inbal Stanger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bao H. Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Bootsman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeonseung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongyuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiqing Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangdong Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Han You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neeraj Mishra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingyu Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philipp Mayer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanmitra Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guolin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher T. Coen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baher Haroun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiamin Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujiro Tojo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyeong-Jun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huan-Neng Ron Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyang Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Massimo Giordano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woorham Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruofei Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangbo Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changhua Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixian Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanchen Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lihong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianxi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makihiko Katsuragi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunjae Suh, | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Selvakumar Mariappan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lidong Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherif S. Ahmed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Giraldo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan K. Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Cooman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georg Rutishauser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junseuk Suh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunhee Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heqi Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weitian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenny Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaokang Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaopeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruida Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy Hester | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Ting Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoqi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunwon Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruibin Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huilin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ray Richetta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bryce Snell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Breslin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerd Spalink | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sraavan R. Mundlapudi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunal Godbole | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongrong Zuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Konstantinos Manetakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunchu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanyu Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijing Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naveen Verma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Quinlan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tongxin Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongseok Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingche Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingjun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaoyuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sui-An Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiva Kiran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoming Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianling Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utkarsh Saxena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juntao Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jincheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Su Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanghua Shu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuo Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rujian Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianping Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory V. Junek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Hammoud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaichang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoel Krupnik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Kühne | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoqiang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Yeh Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karl Norling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianjun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun C. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-Seok Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongwei Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linsheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixiao Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Hong Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tutu Ajayi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongjun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruei-Pin Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang-Hung Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsieh-Hung Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaowei Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soohyun Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingxin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianle Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjay Raman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carlos Ornelas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rapinoja, Tapio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyue Dang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiankai Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey S. Walling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zizheng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Baum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zizheng Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Soo Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonseok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergio Mazzola | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Barzgari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deguang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiting Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingying Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyuan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Loan Pham-Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Kyu Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chul Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Ingels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufei Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshit Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jos Verlinden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jer-Fu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel H. Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asish Koruprolu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giusy Spacone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingying Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayate Okuhara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Gi Seok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Wagner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerasimos Vlachogiannakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Yang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruixin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sadok Aouini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daisuke Miyashita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alan W. L. Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Hin To | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vishal P. Trivedi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakibul Islam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heyang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yushen Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oren S. Mizrahi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heyi Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianjun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Amine Hamdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liqiang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zizhang Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangyeol Mun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaohui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiqi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Qu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuke Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dieuwert P. N. Mul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert J. Bootsman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokchul Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamad Mahdi Rajaei Rizi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lancheng Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunfei En | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang-Yoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenzhong Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengnan Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leliang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karim M. Megawer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guopei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kathleen Philips | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong Joong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin L. Schmatz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takumi Kojima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naoki Oshima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinichi Hori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiwei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ran An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangkang Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiegang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao-Wei Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paras R. Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gedeon Nyengele | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Moertl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Davies | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Georgi Radulov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhijie Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tonglong Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingbo Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuemin Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakshit Dambe Nayak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bindi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fredrik Jonsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunxiao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qirui Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sihao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haibo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Zhan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Goutham Arutchelvan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengwu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph G. Letner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doyoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Cheng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaxin Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erwin Allebes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fang Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu Date | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngmin Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingbing Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeonggon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ava Jiang Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukriti Shaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanhong Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Dash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshit Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaize Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ke Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyogyoung An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeong-Seok Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Cheng Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zakaria El Alaoui Ismaili | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Likai Chai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Han Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peilin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sriharsha Vasadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Lu Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Huan Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guobi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangwoo Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Kang Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Strandberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvin Leng Sun Loke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Yu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adnan Gundel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dominic DiClemente | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tincheng Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingxin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Esmailiyan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyu Che | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhe-En Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilu Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhao Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weidong Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Jalili | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utkarsh Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohan Doshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiu Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Horacio Londoño-Ramírez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingkun Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danyu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhyeong Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Hoffmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Binh Q. Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wahid Rahman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasir Al-Theyabi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohit Julian Braganza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bahlakoana Mabetha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renxu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruihua Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viviane Potocnik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudipta Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangao Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hazem Mohammed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingqian Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyunghoon Pyo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongseop Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Goeun Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zilin Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jelle H. T. Bakker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafa Besirli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Remy Lassalle-Balier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boxuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher R. Snyder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhavika Mani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Valencia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy M. Ford | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuo Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhibang Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilgwon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunshi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Bos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingshuang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siheon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edoardo Baiesi Fietta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zanfeng Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziteng Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akira Matsuoka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaya Deepthi Bandarupalli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edwin Thaller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanyang Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiu-Hsien Ting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jorge Marin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xun Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peyman Nazari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Coombs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xingqiang Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Sievert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ismail Nasr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Hossein Masnadi Shirazi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Hyeon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Hekmat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Marucci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taegeun Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mu-Shan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrico Mammei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Kai Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heragu, A. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungkee Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Huei Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingchieh Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liming Xiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Han Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathaniel J. August | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Opteynde | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Park, PW Park, Pyoung-Won | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Vercesi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan F. Osorio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lechang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivier Richard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Reutemann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuying Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan, W.L. (author) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Chi-Yao Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco M. De Paola | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ekaterina Laskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Gang Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| L.M. Franca-Neto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| B. Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nhat M. Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rishabh Gurbaxani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaochen Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyuan Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xincheng Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxiang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feiyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Atef Shehata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karimeldeen Mohamed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Floris J. P. van Mourik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matheus Pimenta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Preetinder Garcha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehoon Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Ayling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omar El-Aassar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weibo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tso-Wei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen Weinreich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanrong Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandip Uprety | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Lawrence Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Remple | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yicheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack W. Holloway | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Vaziri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander J. Gabourie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihui Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhamed Fouad Allam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bart Moeneclaey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony Chan Carusone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farhad Bozorgi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Yu Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Carboni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Geun Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangpeng Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luis Portilla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Kimionis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Won Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erwin Hardeveld | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anojh Kumaran Rajendra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vijaya Kumar Purushothaman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bart J. Thijssen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sajad Golabighezelahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joeri B. Lechevallier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunmin Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lele Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan P. Burns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huizhu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zexin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hwan SeoI | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pouyan Keshavarzian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiahan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milad Kalantari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mietek Dabrowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chakravarti Bheemisetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roel Uytterhoeven | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Swindlehurst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Can Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dieuwert Peter Nicolaas Mul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Fritsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun-Da Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fenghua Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Kyoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mo’Men Mansour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Gautam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanbin Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanuj Sen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K. Tien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Depeng Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongjian Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suraj Cheema | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xichuan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maurits Ortmanns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ge Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dimin Niu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaxin Liu (UESTC) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Ming Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Can Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangsoo Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sim, JY | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingxing Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shitu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimin Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yidan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ni Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dirk Leipold | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ravi Varadarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mattia Orlandi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Fattori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaoqi Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryuji Kinugawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isaac B. Harris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greg LaCaille | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Braden E. Desman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arzu Ergintav | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| SeongJin Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biman Chattopadhyay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongsik Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jieyun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhe Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinwei Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sooryeong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Hsuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laith A. Shamieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gye-Tae Gil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mutee ur Rehman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanyu Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongkwon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongwoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiheng Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhou Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Mateman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Siu-Chuang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bejoy Sikder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sushmit Hossain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ella Schwarz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seokho Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zane Lewis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Farrell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Menghao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Baks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masahiro Fujita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yudi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangkun Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woo-Rham Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Soo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farshid Aryanfar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yohei Morishita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hung-Li Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alon Amid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangdong Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinghao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ralph Mason | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Henning Mueller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungrock Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pragya Kushwaha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dharma Paladugu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maciej Besta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Niu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuguang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Socrates D. Vamvakos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chethan Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Jan Emery Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lincoln L. K. Leung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walter Fergusson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George von Büren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| In-Chul Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyue Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arman Roohi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qihao Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoyu Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wangbo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumya Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-De Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junjong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Gruber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Wade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lorenzo Leone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shihong Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueqi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongmin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jilan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengfei Zuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sourav Sanyal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Mi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaohui Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenghan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zepeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuoyang Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunyan Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Namun Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Ray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongbo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eugenio Cantatore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Korkut Kaan Tokgoz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengpeng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taotao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengkai Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastian Höppner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Chambers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ichiro Fujimori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kazuki Sobue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jen-Chieh Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyang Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingao Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cailian Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soichiro Inoue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takashi Eishima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunggeun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth E. Kolodziej | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Datsko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kamala Raghavan Sadagopan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lexie Drackley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gadi Ori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Udi Virobnik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ariel Cohen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amartya Basak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Margriet van Riggelen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiwon Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinod Kurian Jacob | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhouchen Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Dezzani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranav Raj Prakash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makoto Yasuda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masaru Kawaminami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranav Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Brekelmans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernard Burdiek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuanhai Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunhe Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utku Kumbul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bixuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keer Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Li (Macau/UESTC oscillator circle) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dragomir Milojevic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheqing Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei W. Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yukui Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Libo Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junying Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feiyang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanli Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuwei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jintao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xizhu Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Brebels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoliang Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingwen Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An H. Do | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zoran Nenadic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huang-Chung Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juho Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parag G. Patil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sai Gautham Ravipati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanyan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Eun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zecheng Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Oduoza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheikh Aamir Ahsan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeiyoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongwook Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akihiro Egami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junren Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanpeng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael A. Laun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nitin Rathi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nannan Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengpeng Shang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Depan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyu Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongjian Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Thomas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick van Mourik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengmeng Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuowei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elena Blokhina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipeng Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Ballini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giulia Orecchini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Divya Duvvuri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yo Kumano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jue Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weichen Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruey-Bin Sheen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixiang Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anshul Verma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haonan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Xun Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filippo Schembari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kezhuo Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel Francisco Gandara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyoung Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyu Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongchan Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jurui Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minjia Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Fogleman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cédric Caron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuwen Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayoung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linghao Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Vaziri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Hao Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdullah Alghaihab | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hayward Melton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oriol Pietx-Casas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoyue Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsegereda K. Esatu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeji Min | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuliang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungil Chae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeonghwa Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Sheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenhui Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gordy Carichner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minchang Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael I. Jordan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lakshmi Narasimha Vijay Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianyi Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hehe Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhibo Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiyu Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuguang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinshi Zang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Yeck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongfang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei W Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianlong Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weihua Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peipei Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianfu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Rogenmoser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolei Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rena Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lilan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyang An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueying Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungjae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni R. Trotta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nasser A. Kurd | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Griffin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen Brookes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Shelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanjun Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huy Cu Ngo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongping Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maarten Kuijk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Madoglio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fikret Dulger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrice Garcia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mounir Bohsali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noam Familia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Choongyeun Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takeshi Ota | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroshi Takizawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masashi Shirakura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pulkit Tandon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixuan Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianchen Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Kadota | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Alu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T.Y. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Chung Kei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elisa Vianello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alice Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dieuwert Mul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoyu Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruichen Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haohui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changwoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |

## 限流未检索名单（21 人，下轮可重试，不算已尝试）

检索遇 429 限流未完成，未填也未判留空：Fei Feng、Yucai Zhang、Sangdon Jung、Dawei Ye、Syed Feruz Syed Farooq、Tianwei Liu、Nitin Gupta、Jung-Mao Lin、Xuefei Bai、Alan N. Willson Jr.、Mohammed M. Abdul-Latif、Hans Danneels、Liang Rong、Adam Hart、Anant S. Kamath、Woojae Lee、Jing-Hong Conan Zhan、Ting-Sheng Chao、Ching-Lung Ti、Wanqing Wu、Alessandro Bertolini。
