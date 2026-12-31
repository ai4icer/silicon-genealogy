# h-index expand10 (2026-12-31)

- 基线：`data/hindex.csv` 主表 976 人（`data/graph.json` persons 14,200 人，`data/stats.json` hindex_records 976 / hindex_nodes 977）。本批只写 `data/hindex_expand10.csv` 与本文件，未改主表/`graph.json`/site，未 build，未 commit/push。
- 候选：1,120 人（`graph.json` persons 按 `weighted.score` 降序尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 161–4548 名，其中 Top1000 内仅 3 人，其余 Top1000 无 h 者历批已尝试留空）。检索中多批遇检索服务 429/配额限流，166 人未完成检索（见文末单独名单，不计入留空表，下轮可重试）。
- 结果：填上 **102 人**，留空 **852 人**，限流未检索 **166 人**（102+852+166=1120）。输出 `data/hindex_expand10.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 976+102=1,078 人；战力 Top1000 内本批填上 1 人（Baoxing Duan 第161名），合并后 Top1000 有 h 者 437+1=438/1000（43.8%）。自检：102 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（1–95）、URL/label 非空、date 全为 2026-12-31、填上+留空+未检索与候选 1120 一一对应无遗漏。
- 来源分布：exaly（含 huf.us 镜像）54 人、alphaXiv 20 人、官方主页/CV/bio/机构学者页 11 人、AD Scientific Index 9 人、Bohrium 5 人、Research.com D-index 2 人、Synapse 1 人。

## 方法与口径警告

- 逐人公开源检索（子代理分 14 批，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。
- 未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6/7/8/9 同口径，token 0）。Semantic Scholar 作者 API 试探 25 人时多次 429 且作者记录碎片化（同名多条、机构字段为空），按限流硬停未继续、未采用其数值；OpenAlex 无可用 key 且此前 429，未调用。Crossref 不提供 h，未用。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、官方 CV 引 Scholar）通常高于 exaly/Bohrium 系；Research.com 两条（Yejun He、Woo-Young Choi）为 D-index 学科 h 非 total h，label 已明标；机构学者页为 Scopus 口径（Liang Gao、Yongxin Guo、Andrea Ballo）；exaly 有 PR h 与 documents h 两档时取 documents h 并在 `source_label` 标注；过期记录逐行标 caution stale（多条 exaly 2025-02-01 快照、Brian A. Floyd 为 2024 CV、Didier Belot 为 2014–2016 候选人档案、Peng Gu 为约 2021 CV、Barry Merriman 为 ISSCC 2022 bio）。
- 个别取舍：Huang, Ping-Chen 的 alphaXiv 画像（UC Berkeley）与检索中 NTU 同名 RF 作者消歧不清，降为留空（初填 103 人剔除此 1 人）；F. Ellinger 画像论文数疑膨胀但 Frank Ellinger / TU Dresden 身份无歧义，label 已标 caution；Ahmet Inci 的 exaly 记录仅覆盖子集（4 篇），身份由 DeepNVM/QUIDAM+CMU 确认，label 已标 subset record caution；Oscar Castaieda 为图内拼写，exaly 作 Oscar Castaneda，label 已注明；Andrea Ballo 取官方主页 Scopus h=18，未取 exaly 的 19。

## Top 5（本批新高）

1. Wei D. Lu — h=95（官方 CV）
2. Lieven M. K. Vandersypen — h=76（exaly）
3. Yongxin Guo — h=75（机构学者页 Scopus）
4. Leonov, Gennady A. — h=64（alphaXiv）
5. Kiat Seng Yeo — h=57（alphaXiv）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（852 人）

下表为候选 1120 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Chenghao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongdong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Chen Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elbert Bechthum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiwei Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changmin An | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Lynch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yandong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Kai Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Siang Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoxi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xianglong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Vis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingzhe Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Konijnenburg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hsiang Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arjan Breeschoten | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunqi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haojie Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaming Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Chen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammad Nummer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Chang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Licheng Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tom Eeckelaert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Khang Ooi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changqing Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Tso Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Geun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan Dijkhuis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujun Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zifan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minye Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Babak Zamanlooy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Cheng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fu Qi Chua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keisuke Ueda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Ming Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Yang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianli Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luoyun Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pepijn Boer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martijn Hijdra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohieddine El Soussi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Heung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramon W.J. Overwater | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Dickson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoliang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanwen Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jon Strange | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoran Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aasish Boora | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haixia Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yucai Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangdon Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dawei Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed Feruz Syed Farooq | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianwei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nitin Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Mao Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefei Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alan N. Willson Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed M. Abdul-Latif | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hans Danneels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Rong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Hart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anant S. Kamath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woojae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing-Hong Conan Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Sheng Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Lung Ti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eun-Yung Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanqing Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Bertolini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy O. Dickson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Bulzacchelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Safa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Wun Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sai-Wang Tam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhua Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy Ekman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Black | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yo Yamaguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph A. Glick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Blake R. Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noman Hai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Ge Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad-Mahdi Mohsenpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marc-Andre LaCroix | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dmitry Petrov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Haroun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alif Zaman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haitao Mei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carlos Carvalho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuja Andrabi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shujiang Ji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eugene Koskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| In-Young Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wim Sijbers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chirag Garg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Perez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiuhuan Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haowei Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paramita Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donglai Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Chul Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Woosong Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youngwoo Jo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luns Tee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hidenori Okuni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Da Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhiram Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiyang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yee-Chyan Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yawende Landbrug | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Çağil Köroğlu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Çağıl Köroğlu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Melchiorre Bruccoleri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Laufer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baoyi Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Catania | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Wei-Ting Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon M. Louwsma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamed Abbasi Zadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingcheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles D. Hess | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Giordano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhail Basalama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingnan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghyun Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Gasparini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenquan Che | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Quan Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiguang Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anupam Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Balaji Swaminathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srikanth Srihari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feiyang Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uday Kamal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biswadeep Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiacheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weichu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhannad Bakir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunhua Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Lodi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Wei Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Heng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Piao Chuu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent D.-H. Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Aseeri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zerui Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Buyun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mithlesh Shrivas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dima Nikiforov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaesuk Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guanru Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunseong Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Barrow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ankita Nayak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hailin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R.-H. Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haodong Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghoon Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Ren Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Poras T. Balsara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charlotte Frenkel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zirui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose R. L. Ruiz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songyuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongwon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amirhossein Kiamarzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunji Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin’An Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenliang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaao Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jared Mercier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parham Davami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiwei Zong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Ho Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoying Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ofir B. Degani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Hsiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R.E. Bishop | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junlin Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maddy Hays | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Miguel Jimenez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanbir Haque | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijie Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingyun Bi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaurav Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiuzhi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Ho Boo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehyeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaohua Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuting Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinhyeok Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haram Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuexiaozhou Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peidi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Ting Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanzhen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fanfan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajiv Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Valente | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yueqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dingwei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthik Tripurari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Fei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mi-Jeong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srikanth Gondi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sabbir A. Osmany | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard R. Spencer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aodi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lutong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zachary Colter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyi Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunjung Cha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingzheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boyang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youlin Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Seon Paek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pieter Weckx | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Villani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniele Vogrig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laurent Berti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianji Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanzhang Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyu Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Tang Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andres Asprilla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiwon Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangtao Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Zandieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junning Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gong, J. (author) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongjin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haixiang Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Na Xi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammed Abdulaziz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmed R. Fridi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng-Hong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Che-Wei Tien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dai-En Jhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyong Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Hsiang Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nagarajan Mahalingam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdel Martinez Alonso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lorenzo Pedala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Bizzarri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| De Luca, G. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minuk Heo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masoud Moslehi Bajestan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| V. Ravinuthula | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali, Ehsan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Namhyung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph D. Cali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Yu Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Osama Elhadidy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samira Bashiri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anders Jakobsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Chang Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Navneet Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kangyeop Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saman Saeedi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Shuan Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Silver | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Hsien Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ru, Z. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingjing Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dandan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eldar Zianbetov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mezyad Amourah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinghang Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tang-Nian Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthik Natarajan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yusuke Niki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyung-Gu Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammad Faisal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Tsung Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pen-Li You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Massoud Tohidian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liu, Gang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theodore R. Blank | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Hoon Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenta Sogo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shang-Kee Ting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ngoya, Edouard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Shao Jerry Shiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ioannis Sarkas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjeev K. Maheshwari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin J. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Hsien-Ku Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chembiyan Thambidurai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alborz Jooyaie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Goel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Crossley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriele Devita | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Hao Tarng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Won Namgoong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diptendu Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-Hsuan Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narasimha Lanka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Bashir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierluigi Nuzzo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Vareljian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Ueno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiva Hedayati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deng, P.-Y. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chan-Young Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Mahdi Kashmiri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Choi, KH | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J.L.G. Jimenez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Kai Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiheng Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sander Gierkink | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuefeng Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T. Chalvatzis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanping Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoungho Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingcheng Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Firooz Aflatouni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Hyun Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ioannis L. Syllaios | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroshi Kodama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroaki Hoshino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chabloz, J. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Muenker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhang, C. (author) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Koji Ishibashi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Myeungsu Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenting Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-ming Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukhwan Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shi, Xintian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byong-chan Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D.L. Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| F.H. Gebara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P.J. Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M.A.I. Mostafa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Remco van de Beek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Marletta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huang, Ping-Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| P. Raha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| D. Boerstler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Hung-Ming Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Toyama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R.S. Rana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John G. Maneatis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Axel Dominique Berny | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| H. Jacobsson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyokjae Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pin-Yuan Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Min Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiju Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiexi Weng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuezhen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| MikkiHow-Wen Loo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaowei Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takuma Komaba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangxiao Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingrun Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linlin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutong Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-En Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dengjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinshuo Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jida Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eren Aydin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dhruv Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Mehrotra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjin Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenxi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deepak Vungarala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziming Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Gierlach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zekai Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingran Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongkun Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruisi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Javier de Mena Pacheco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Savannah R. Eisner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minhui Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingbo Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkata S Rayudu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibai Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junzhe Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joon-Hyung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Davis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Petar Barac | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiyoon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changtian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyutae Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaochen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghui Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weijie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bowen Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuechen Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shihan Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shehroze Amir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Puneet Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaowu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elham Sadeghabadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiwen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingwei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yin-Da Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chandrakanth Choppa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rafael Perez Martinez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evelyn Ware | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed-Mehrdad Babamir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Augusto Villamizar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahdi Zabihpour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergio Massaioli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesco Lorenzelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aitor Rivero-Cortazar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenxiang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nihat Akkan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonas Borgmans | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas Callens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weidong Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liao Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipu Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruxuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tongjing Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Ran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamidreza Afzal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaming Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fude Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Kuan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xun Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuohao Ping | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Musaibh Farooq Dar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuan-Hsiang Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keming Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wajid Manzoor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isha M. Datye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Kyu Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emanuel Ber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Sik Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-En Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Wei Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anyu Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Elgamal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose Guajardo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Giorgis Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruocheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kourosh Hakhamaneshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaveh Hosseini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| K Gaurav Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abraham Gonzalez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Koop-Brinkmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kemal Vural | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David del Rio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Ershadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Arsalan Kiavar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed A. Elbadry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Snoeijs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Bo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijia Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaimeng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilker Polat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gyeong-Gu Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nohgyeom Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron M. Graham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuye Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. A. Montazerolghaem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saptadeep Pal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soyeon Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanke He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lukang Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meiran Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiting Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ethan Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenghan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keertana Settaluri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Beom Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaohui Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiyang Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| KuyYoun Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geunyong Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Krishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ao Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaobing Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungyeob Baik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyunsik Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumyadeep Chandra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric J. Carlson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarada Krithivasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robin Lohuis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suyoung Chon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonseon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Remon Cents | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junwen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyue Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runjia Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peiyuan Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mozhgan Hosseinzadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hangyi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongen Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanghyuck Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Yen Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johar Abdekhoda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiuxuan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Saad-Falcon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanqiang Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soroush Veisee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoxiang Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Burns | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giordano Cicioni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giacomo Schiavolini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jamin Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Wayne | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingyao Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nguyen Hoai Ngo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Brihuega | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Najme Ebrahimi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hieu M. Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyuan He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manoj Pal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuya Nemoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eunji Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanlong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongchuan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rico Jossel Maestro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yimeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tapalina Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wonsuk Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sareh Banavdi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arun Sankar Eenhakkattu Mana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhili Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dajun Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsien-Yang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yixin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shixin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bob Vanhoof | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Cheng Lai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiqi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gian Marco Zampa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gaofeng Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaonan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui-Chieh Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaochuan Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinyong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaichen Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maarten Baert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunfeng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyang Kou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sami Salamin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| MD Arafat Kabir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Mai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghwan So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tobias Welling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po Chun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sneha Deb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Davide Pecile | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yining Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| R.V. Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vida Ilderem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| PingLi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianqi Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyu Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhua Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff Shih-Chieh Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| N. Landsberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lichen Zhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leyi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiuxia Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yahui Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zekun Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ailing Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William J. Lambert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hisashi Inoue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaya Deepthi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He-Teng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yonghui Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yousri Ahmed Tantawy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyyed-Amir Ayati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Torben Onselaere | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lixiao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saeed Alzahrani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiazhen Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl Bryant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaopeng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shi Kai Yau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junqin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeynep Toprak-Deniz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. Serdar Yonar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhao Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Bruschi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy J. Schmerbeck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arne Symons | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heungdong Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Yin Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Chih Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huabing Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoqing Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weike Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kimihiko Imura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangle Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wanlin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaijie Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Murat Eskiyerli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriel Virbila | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haipeng Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daigao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xueting Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhang Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eilam Yalon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranav Ramesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asmaysinh Gharia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyu Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhao Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xincai Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nugaira Gahan Mim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Parenzan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Ruzzu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Menghan Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongliang Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Qu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dejian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walker J. Turner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runpeng Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergei Vostrikov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuqing Lou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xie Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinming Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yihan Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daehyun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumit Dash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wubo Qin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yibo Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsutomu Yoshimura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Pepe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyoung Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhongyuan Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paolo Aliberti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Ying Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enrico Monaco | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emerson S. Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Da Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chua-Chin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qibang Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed Muhammad Abubakar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rachel Selina Rajarathnam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wentao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Bajor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laurenz Kulmer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Kubicka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han-Wen Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zainulabideen Khalifa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyoung-Jung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pujia Xing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingqian Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spyridon Nektarios Daskalakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanna Muller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aishwarya Gunaputi Sreenivasulu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pasquale Davide Schiavone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changde Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seunghun Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wachirawit Ponghiran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zexin Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangouk Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunyao Bu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Borun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhilasha Kamboj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengyue Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mandovi Mukherjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shizhan Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcel J. M. Pelgrom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adalberto Cantoni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyang Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giovanni Boi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhentong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaotao Jing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsien-Yuan Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bastian Mohr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aytac Atac | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ralf Wunderlich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mun-Yang Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lin Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shulin Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ulrich L. Rohde | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runsheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Ni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wim Dobbelaere | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronny Vanhooren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anthony Coyette | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoming Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qizhou Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuo Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Kaveh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramzi Darraji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rongmei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lang Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuzhong Jiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongdong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchen Qian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shunyu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuxin Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Cochet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mounir Meghelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungyoung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lihe Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pan Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongzhen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hai-Bao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Kwon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nader Fathy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yasushi Hotta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Imran Bashir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanhao Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaojian Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengwei Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Meng Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Ming | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han Nie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofan Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengrong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Diego Serrano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akhilesh Balasingam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiuh-Hua Wood Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianxin Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifeng Kuai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Riccardo Dell'Orto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Eitel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Shahraini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Mix | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen Au | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rotem Banin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nanshu Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |

## 限流未检索名单（166 人，下轮可重试，不计入留空）

检索服务 429/配额限流导致以下候选本轮未完成检索，未重试绕过：

Kanika Dheman, Amr Lotfy, Meng-Hung Shen, Kwang-Chun Choi, Chao-Wen Tzeng, Takafumi Yamaji, Heesoo Song, Wen-Chi Huang, Guanzhe Hu, Shengping Lv, Zelu Luo, Qian Chen, Sanghee Lee, Ming Yang, Hajime Shibata, Jesus Maldonado, Cancheng Xiao, Robert Balas, Geethan Karunaratne, Ahmed Elnaqib, Kuy Youn Chung, Giwoo Lee, Anil K. Kumaran, Siddharth Thakur, Taylor Barton, Shea Smith, Katheryn A. Flynn, Zhen He, Huayang Cai, Seongwoo Han, Saverio Trotta, Salma Elabd, Herbert Knapp, Chuancheng Wu, Xianghe Meng, Heyi Li, Zhoufeng Ying, Xiu Yin Zhang, Zongming Duan, Yucheng Wang, Tao Chen, Daihang Liu, Duane S. Boning, Matthias Brändli, Mingchen Zhang, Evgenii Tiurin, Gururaja Kasanadi Ramachandra, Shun Nagata, Honglan Jiang, Joonhoi Hur, Tien-Chien Huang, Ruibing Dong, Hasnain Lakdawala, Frank Wang, Rui Liu, Guoyu Li, Hyunjun Song, Seohyeon Kwak, Guohe Zhang, Yue Liu, John Burns, Jiawei Li, Ken Takahashi, Tomoki Abe, Tomohiro Murata, Yoichi Nakagawa, Hiroshi Taneda, Kei Murayama, Makoto Tsukahara, Zhikuang Cai, Yufeng Guo, Qiaoyu Wang, Kefeng Han, Bangqi Xu, Kamal Sarabandi, Kai-Yuan Chao, Shubham Sahay, Christian Baks, Nicholas Gangi, Fabian Schuiki, Fengjun Chen, Ching-Wen Chiang, Lei Liao, Xiaoming Liu, Danish A. Baig, Changhao Yan, Nusrat Jahan, Yuan Yuan, Siyuan Miao, Xinfeng Xie, Joseph Letner, Zihao Xuan, Zhongrui Wang, Zhiwen Yu, Amit Agarwal, Masayuki Yoshiyama, J. Timmerwilke, Florian Zaruba, Eduard Alarcón, Mingyi Chen, Saeromi Chung, Hongyang Zhang, Henrik Sjoland, Gabriele Manganaro, Seoyoon Jang, Mohit Gupta, Hongzhong Zheng, Dimitrios Stathis, Ahmed Hemani, Dongsuk Jeon, Dengke Xu, Bowen Zhu, Mohamed Abdel-moneum, Kunnong Zeng, Tzuen-Hsi Huang, Songyao Tan, Jingyuan Zhang, Akshit Agarwal, Stefan Mach, Biao Tang, Sungsik Park, Huajin Sun, Shekher Kummari, Eduardo Alban, Dongsheng Liu, Visvesh S. Sathe, Haixin Song, Kwang-Hee Choi, Jin-Hyeok Choi, Sangwook Han, Ikkyun Jo, Juyoung Han, Daehyeon Kwon, Chulho Kim, Amrutha Iyer, Sherif Abdalla, Bo Shen, Per Torstein Røine, Fan Zhang, Li Lin, Tuan Thanh Ta, Masanori Furuta, Pedro Emiliano Paro Filho, Taeho Lee, Jungeun Shin, Thomas Santa, Young-Ho Kwak, Tatsuya Kamimura, Oren E. Eliezer, Paul C. P. Liang, Gregoìre Le Grand de Mercey, Tony Wong, Mahnaz Hassibi, Alireza Sharif Bakhtiar, Tianzuo Xi, R. Murji, G. Konstanznig, Yan Liao, Dasom Lee, Hongyu Tian, Raghavasimhan Thirunarayanan, Po-Hsuan Wei, Ryan W. Grady, Alexander Stepko, Stefano Traferro, Di Li
