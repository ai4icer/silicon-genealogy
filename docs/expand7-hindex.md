# h-index expand7 (2026-12-31)

- 基线：`data/hindex.csv` 主表 630 人（`data/graph.json` persons 12,613 人，其中已有 `h_index` 630 人）。本批只写 `data/hindex_expand7.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：520 人 = `graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者。Top1000 内尚无 h 且未尝试者仅 23 人（其余 Top1000 无 h 者历批已尝试留空），故按战力续排至战力第 1590 名补足 520 人（与 expand6 扩至 605 人同理）。
- 结果：填上 **104 人**，留空 **416 人**（104+416=520）。输出 `data/hindex_expand7.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。并入主表后覆盖将达 630+104=734 人。自检：104 行、无重复姓名、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（2–73）、URL 非空。
- 来源分布：exaly（含 huf.us mirror）69 人、alphaXiv 10 人、AD Scientific Index 10 人、Bohrium 9 人、官方 CV 3 人、Penn State Pure 官方页 1 人、IEEE MTT-S 官方页 1 人、IQT 讲者简介 1 人。

## 方法与口径警告

- 逐人公开源检索（子代理分 8 批 + 429 限流未检索者补查 2 批，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL。
- 未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6 同口径）；未调用 OpenAlex/Semantic Scholar API。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、官方 CV 引 Scholar）通常高于 exaly/Bohrium 系；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（Wen-Hao Chang 2024-06 Scholar 口径、Rabia Tugce Yazicigil 2024-11 CV、Federico Alimenti MTT-S Scopus 旧页、Robert Rutten/Fabio Padovan exaly 2025-02 快照）。
- 个别取舍：Alessio Burrello 弃 exaly h=31（疑膨胀/合并）取官方 CV Scopus h=17；Chun-Huat Heng 取 alphaXiv h=41（exaly 34 已注明）；Georgios C. Dogiamis 取 exaly documents h=8（PR h=7 已注明）；Gert Cauwenberghs 取 exaly 全档案 h=54（拆分档案 h=16 弃用）；Huiyong Hu 取 exaly h=11（Scopus 口径 20 已注明）；Robin Garg、Jackson Melchert 机构未在来源页显示、方向与论文量一致，label 已如实标注。

## Top 5（本批新高）

1. Charles R. Sullivan — h=73（alphaXiv, Dartmouth Thayer record）
2. Michele Magno — h=61（AD Scientific Index, ETH Zurich record）
3. Gert Cauwenberghs — h=54（exaly, UC San Diego record）
4. Wen-Hao Chang — h=47（IQT 2024 bio citing Google Scholar, caution stale）
5. Chun-Huat Heng — h=41（alphaXiv, NUS record）；Yongpan Liu — h=41（exaly, Tsinghua record）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（416 人）

下表为候选 520 人中未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Muhammed Bolatkale | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudipto Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Mai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heng Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qilong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Agata Iesurum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Tien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimin Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoxing Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subhajit Ray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Yeck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeroen Ponte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan-Ting Hsiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Ang Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaokai Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bufan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurav Kumar K | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jierui Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chia Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mir Mohammad Shayoub | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Julie R. Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuming He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Van Hoof | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Nianxiong Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matteo Perotti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-En Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oguz Kazan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Xuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunsu Chae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucas Moura Santana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiwen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emiel Zijlma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mayukh Nath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronghua Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiming Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianxian Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sidney Buchbinder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mir H. Mahmud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoran Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Aghighi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuojian Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingke Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofeng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangchao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manxin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghyeok Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haibin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yining Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daehyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nimit Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianmarco Ottavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patchara Sawakewang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumya Mahapatra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Souradip Poddar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Yin (KU Leuven) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utsav Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akash Levy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Yueh James Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youssef O. Hassan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seongchan Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Can Livanelioglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohsen Ghorbanpoor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emily Naviasky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yannan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minah Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guolong Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajesh Inti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingcheng Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yudong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongsheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishanth Basavaraj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaofeng Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tino Copani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuyang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Khorshidian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongtae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clara Nieto Taladriz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucrezia Navarin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leilei Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linjie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ritwik Vatsyayan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Serhat Erdogan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shivendra Kumar Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liming Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nirmaan Shanker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob Breiholz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taewoong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pouya Houshmand | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihao Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramon W. J. Overwater | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chanmin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| San-Lin Liew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeong-Ha Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsiang-Chun Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaji Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suoping Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ningning Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Ottaviano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teruki Someya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Jen Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicola Da Dalt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheonhoo Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raghvendra Dangi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziang Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengbin Tu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junseok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anil Korkmaz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabio Quadrelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shanyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sigang Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Mahdi Ghahramani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giacomo Venturini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shufan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Iff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengju Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Han Peter Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengchu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yating Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyu Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Mangraviti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhirui Zong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lukas Schulthess | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yann Donnelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Jheng Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trevor J. Odelberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Manente | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi-Heng Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Venerus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiyuan Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongmin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin M. Correll | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seah Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyeonho Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Ching Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaël Pillonnet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyuan Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shun Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard C. Ruby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tushar Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Dermit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Binaie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristof Vaesen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Mukherjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Santosh Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Puneet Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yakun Sophia Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nima Baniasadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangyeop Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juntao Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omar A. B. Abdelatty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amr I. Eissa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinfa Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niccolò Villaggi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwook Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyuan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahdi Forghani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingchao Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas J. Hoen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangjian Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bongjin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarang Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pietro Caragiulo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuo-Ken Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aoyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joep Zanen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunlong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shousheng Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byeong-Taek Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangil Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fazil Ahmad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Viki Szortyka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akshay Visweswaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Michael Fischette | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feifei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arash Akhoundi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atharav | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sander Crols | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingping Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antroy Roy Chowdhury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongbeom Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jismal Jamal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyuk-Jin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-O Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeonwook Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengze Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abraham Akinin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed Nabih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mattia Sinigaglia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yumei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sajjad Sabbaghi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guojin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danfeng Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoungtae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tumay Kanar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theodore W. Callis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Hsin Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Will Farrell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Owens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinge Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiming Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Te-Wen Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ibrahim Petricli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhixing Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lars Prospero Tatum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mustafa Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shahabeddin Mohin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Yu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lisheng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang Won Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Byunghak Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchen Mei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyang Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shulin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keito Yuasa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangwoo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingchu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Van Winckel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinjie Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng-Wei Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shravan S. Nagam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luhua Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Helal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makar Chand Snai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lai Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyu Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Musaib Rafiq | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongjian Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shulin Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| José A. Tierno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alfio Di Mauro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Romberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihyun F. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juncheng Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Botao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fujiang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Jen Tien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuecheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Yong Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myeongho Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pingchuan Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengkun Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elisa Sacco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heungsik Eum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harshit Naman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunchul Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zahra Mohseni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R. S. Ashwin Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinsuke Hara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Feng Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunwoo Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yejoong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gilad Zeevi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Demba Komma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yushen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungjin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengqian Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kailash Chandrashekar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tohru Kaneko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Azizi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeyanandh Paramesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiyoshi Yanagisawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heyue Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivia Angel Yong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Hun Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roel Plompen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jenlung Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Fischer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiabing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawei Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anyi Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyungmin Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Colagrande | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qing Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengyu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungwoo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Calvin Yoji Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zonghui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eythan Familier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhon Gomez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rishika Agarwala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qihao Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chewnpu Jou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Win-San Khwa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Jin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihao Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher J. Lukas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooseok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongyao Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kea-Tiong Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Makoto Higaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jumpei Sudo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shantanu Chakrabartty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingchao Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Supeng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc Jaikissoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wan-Hsuan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaying Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Ruffieux | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayushi Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Hyun Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gianluca Zoppo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniil Frolov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khurram Waheed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kshitiz Tyagi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishant Patil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilong Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Javad Gorji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Job van Staveren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yudeng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maxime Feyerick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew R. Belz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongqi Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nenad Pavlović | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sachin Kalia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Staffan Ek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lianbo Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Ting Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dhon-Gue Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhirup Lahiri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed M. Elsayed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jelle Van Rethy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pyoungwon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masafumi Kondou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Salvatore Drago | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yevhenii Mormul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuliang Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiyao Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saion K. Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhao Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Cheng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongyunshen Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qijun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haisu Ju | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoxiang Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umut Celik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Sutardja | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aurojyoti Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Che Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangmin Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
