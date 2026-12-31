# h-index expand22 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,529 人（HEAD cd96fd3，graph persons 16,364）。候选 **929 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；战力第 1,028–16,364 名，其中 Top1000 内 0 人）。候选不足目标 1,100 人系候选池已枯竭：全图按此口径未尝试者仅剩 929 人，已全量纳入。结果：填上 **127 人**，留空 **802 人**。输出 `data/hindex_expand22.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,529+127=2,656 人。填充率 127/929≈13.7%。
- 来源分布：exaly 55、AD Scientific Index 18、alphaXiv 15、Bohrium 14、other 12、Top 2% Scientists 6、Research.com 5、Palsberg 名单 2（other 含 PaperPulse/Edgepedia/大学 CV 与学者门户/ScienceDirect Scopus/Wikipedia 等；46 条 label 带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内串行一次一查）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批全程未出现 browser.search 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（个别聚合站 label 注明 OpenAlex/Scopus 口径者为页面自述口径）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、大学 CV）通常高于 exaly/Bohrium 系；Research.com 部分为 D-Index、Palsberg 名单为旧年 Scholar 快照、Top 2% Scientists 为 Scopus career 口径、PaperPulse 等聚合站为派生口径，均在 source_label 标注并带 caution，合并保留不裸比。图内 Oren Eliezer 与 Oren E Eliezer、Ava J. Tan 与 Ava Tan 为同一人两个节点，同源同值（h=5、h=18）两行均保留、待图内别名合并（与 expand21 Pravin Varaiya 先例同处理）。自检：127 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（1–159）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 929 一一对应无遗漏。

## 留空名单及原因（802 人）

下表为候选 929 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Wan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bolin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingye Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haotian Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoshen Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Ho Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung-Sik Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anil K. Kumaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Keun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohit Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christian Baks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Sian Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Chern Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Gil-Su Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Jo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Ming Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junyuan Tu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Tung Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Sheng Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evangeline F.Y. Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pin Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terry Y. T. Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeynep Deniz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin-Jie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Shao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Yu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramon Overwater | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Youl Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Braden Desman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ren Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Sheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hsien Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Kang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Yu Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Sridharan Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ju Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adarsh Kosta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isaac Harris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xupeng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang Heon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laith Shamieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsegereda Kedir Esatu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew M. Bourhis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan-Ting Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Li (Nan Sun circle) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinod K. Jacob | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hesam Ghiasi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taotao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongwei Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bojun Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Glick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Jui Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung Min Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Kyu Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Chang Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung Jun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Shiun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Chiao Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-Ho Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Kyunglok Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Huei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuriel Rozsa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-Kwang Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yulong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongzhao Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Gurkaynak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Yong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Yong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun-Soo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong Sin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Hung Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Yu Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Jer Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Wei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Yen Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Chih Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Ta Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Han Bae | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suraj S. Cheema | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert K.A. Bennett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Chun Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Jiun Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ming Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent D.-H Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent D- H. Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Yun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Yuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Tao Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trevor Odelberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Abdelrahman Elbadry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Abdelrahman B. Elbadry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-En Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Louwsma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rob Bootsman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph T. Costello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyojin D. Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Natalie Ownby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyoung-Jun Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John R Gajadharsing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandeep K. Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas W. Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Chou Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carson R. Dick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nasser Kurd | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan F. Dijkhuis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji-Hoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Yeol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Yeol Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Chan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong Ho Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Ibrahim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenjian Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaodong Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Keng Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Yu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Hui Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Rui Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Hung Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken T. Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Ho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sastry Lakshmi Narasim Garimella | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiwei Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaowu Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae Joon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chien-Hung Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Ki Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Cheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Han Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael P. Beakes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-De Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Hyun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ling Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Joon-Young Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu, Yueh-Hua | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Soo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Whui Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Junghyup Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Soo-Won Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Jeongki Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Namheung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| null Sung-Han Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young-Jin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Su, Chia-Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayan Biswas Pranta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Guo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Seong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ya Fei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao-Xuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang Young Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Ning Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuan-Hao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Ting J. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han-Yi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Cheng Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Bechdolt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| T. Y. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biqi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor J. B. Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liliana Edmonds | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mikhail Shapiro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dieuwert. P. N. Mul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken T Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pranav Prakash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung-Jun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narasimha Kidambi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paras Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todor Mladenov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ofir Degani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian J. Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-Shen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Yu Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhen-Hong Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel Emer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-hyeon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Willenborg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Hsuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aswin Chowdary Undavalli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Si-Wook Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asma Kuriparambil Thekkumpate | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong-II Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evangeline Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Choon-Haw CH Leong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Yokoyama-Martin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bart Thijssen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan E. Proesel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerwin Gelinck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud Khalil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fa Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Seung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Eun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Rogers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan S.-C. Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pi-An Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Wei Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Pang Chao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Po-Yu Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ting Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen-You Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Shun Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yao-Chi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Hung Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaiming Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiasheng Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongli He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingran Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biao Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yize Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaopeng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huan-Sheng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young Jun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung-Woo Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Ming Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tian-Wei Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Wang (An-Yeu Wu circle) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Cheng Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Huai Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Geun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Eric Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Shan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Tao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James C. Greer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-Heng Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Hung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaw Mensah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy G.D. Hester | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Min Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae Wook Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Burhan Mudassar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-Wei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Hess | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joon Woo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Chang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Chin Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arvind Kumar Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Shen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanyi Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longli Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mayukh Nath Nath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin-Ku Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Hsun Hsieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Jen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Yi Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen-Chao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qining Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengtao Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuewei Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhao Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bishnu Prasad Patra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S.T. Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Chia-Shiuan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Hsuan Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohit Braganza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felicia Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao-Yen Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Wen Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Chih Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping-Wai Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher D. Hull | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ting-Ping Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Chun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Francis Bulzacchelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung Bae Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rahul Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang-Min Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Syed Abdullah Nauroze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young Joon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nesara Bethur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ting Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Ting (Jonas) Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-hui Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae Woo Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying-Yu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Bennett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Connor Bailey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Ling Hsueh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung Hyon Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jong-Hoon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tamer A. Mohammed Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang-Ho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shu-Ming Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dae Yeon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vijaya Purushothaman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guglielmo Maria De Filippi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud Mahdipour Pirbazari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang-Jen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Jen Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Hsin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Chyun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Hsin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Chieh Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Joon Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong-Gyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yong-Ru Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Chia Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Liang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Kai Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Syuan Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan-Yu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsung-Han Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiao-Hsing Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Fong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo-Jiun Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Liang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sy-Chuang Hwu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun-Yi Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yan-Wen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Jun Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Kun Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan-Chun Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Young H. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae Sang Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ju Sung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Mostafa Elsayed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Yuan Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seok-Yoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ananda Sankar Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stanley Yuan-Shih Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lars Tatum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tsegereda Esatu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I-Ru Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sung Hwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Eben Ayling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Patrick Bulfer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shawn JiaXiang Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Dong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Forrest G. Sedgwick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hao Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao-Chiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Royal Martin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang Hun Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong-Liang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Chung Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Kihyen Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Ronald Musick, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles C. Carson, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John L. Wyatt, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Kuan Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang-Kuo Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Qing Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Zhijie Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ji Woong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seung Woo Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Yu-Kuwan Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Michael Lanzisera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Han-Shing Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwang-hae Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward T.-Z. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Liang Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph F. A. Ormsby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yow-Gwo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suchit Bhattarai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Chin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lynn Tao-Ning Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marshal Miller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juliet Alison Rubinstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Heinz Clifford | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Peter Ceperley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wojciech Jacob Poppe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Russell McIntyre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunfei Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank E. Gennari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael V. Williamson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas V. Pistor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco A. Zuniga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert H.-F. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Si Chuen Michael Yeung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John J. Helmsen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David M. Newmark | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alfred K.-K. Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander S.-W. Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward W. Scheckler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard A. Ferguson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nelson N.-S. Tam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenny K. H. Toh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wingyu Leung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keunmyung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sharad N. Nandgaonkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael G. Rosenfield | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John L. Reynolds | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi-Ching Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael M. O'Toole | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul I. Hagouel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fredereick M. Tesche | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hassan A. Kalhor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kawthar A. El Hamid Zaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Klawson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Jacobson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianheng Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaosheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jean-Etienne Tremblay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phillip Sandborn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seth Fortuna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alejandro Grine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karen Grutter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tae Joon Seok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Wyrwas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenlu Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arash Jamshidi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Chun Tien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Takami Ohta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erwin K Lau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyuk-Kee Sung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rolando Garcia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Whittaker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yifan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenggang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vikram Sreekanti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Alvaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neil Conway | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tyson Condie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daisy Zhe Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Chiyuan Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandra Meliou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Jay Huebsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frederick Ralph Reiss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehul A. Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcel Kornacker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeanna N. Matthews | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyu Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Bharadwaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Grace Dinh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Orianna DeMasi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rebecca Roelofs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditya Devarakonda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vasily Volkov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erin Carson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Knight | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Gearhart | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edgar Solomonik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Frederick Hoemmen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Riedy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David T. Blackston | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inderjit Singh Dhillon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kendall Swenson Stanley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoye S. Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elizabeth Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arun Ganesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Schild | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tselil Schramm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ka Kit Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nima AhmadiPourAnari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Cook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isabelle Stanton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Giannico Adkins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin C. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kirsten W. Hildrum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Lichtle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arwa AlAnqary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kathy Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangyu Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theophile Cabannes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cathy Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerome Thai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Weekly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rachel Lawrence | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alistair Sinclair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingcheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio Blanca-Pimentel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Piyush Srivastava | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandre Stauffer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dror Weitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve S.-T. Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Joseph Vigoda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lars E. Rasmussen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dana J. Randall | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangjin Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Lan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kay Ousterhout | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justine Sherry | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pasin Manurangsi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luca Trevisan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyed Omid Etesami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Madhur Tulsiani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoe Teck Wee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenji Christopher Obata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrej Bogdanov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan W. Cheung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William G. En | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erin C. Jones | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James S. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunlin Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boon-Khim Liew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hing Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary M. Atkinson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter F. Byrne | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akhil Shetty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory J. Wolodkin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashok A. Tikku | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard J. Fateman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neil Morrell Soiffer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl Glen Ponder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregg S. Foster | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John K. Foderaro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daebum Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory A. Uvieghara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun J. Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joey Doernberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan-Sheng Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joan M. Pendleton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael F. Klein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Pyng J. Tzeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivian W.-K. Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James A. Wilmore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oscar E. Agazzi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert H. McCharles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William C. Black, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bahram Fotouhi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gheorghe Smarandoiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas G. Wilson, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose F. Albarran-Nunez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wing-Yen Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raymond A. Heald | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernard A. Streberger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyuck Choo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl Wei Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert A. Conant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael A. Helmbrecht | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick S. Riehl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kirt R. Williams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert P. Ried | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long-Sheng Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eun S. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Chong Tai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuh Yaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan I. Goicolea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis L. Polla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alan E. Comer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fu-Chieh Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pau-Ling Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Archie F. Lachner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard W. Coen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keming W. Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James E. Schroeder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James T.-C. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Surendra S. Naik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James R. Fiebiger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William M. Gosney, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Conragan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jocelyn T. Nee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Janice A. Hudgings | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David M. Cutrer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonard P. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng-Hsiung Kiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lisa A. Buckman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael J. Daneman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Vassilovski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ta-Chung Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John B. Georges | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Petar K. Pepelijugoski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John K. Gamelin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan X. Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lian K. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| N.K. Shankaranarayanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shahab E. Sheikholeslam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert J. Minnichelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John J. Anagnost | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guntekin M. Kabuli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nazli A. Gündes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shahram Mojaddad-Shahruz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkatachalam Anantharam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-An Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles L. Gustafson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Jeh Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor H.-L. Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward O.-W. Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yung-Terng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| W. S. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Estela S. de Llinás | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumasu Yamada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John F. Barman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiromasa Haneda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shih-Ho Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark J. Shensa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet K. Inan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard F. Estrada | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Behrouz Peikari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-Yen Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth K.-H. Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Tsong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Chazan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eliezer T. Schoen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung T. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lawrence Hasdorff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raphael Sivan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack Wing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shinzo Kodama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Garth H. Wilson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert W. Newcomb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lizhen Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theodore Van Duzer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingguo Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul J.-S. Hung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhong Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kishore V. Seendripu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Uttam S. Ghoshal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jay E. Fleischman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David A. Feld | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vallath Nandakumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guo C. Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David K. Chin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David A. Petersen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karen E. Irwin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Norman F. Raley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John W. Spargo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Yung Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang Hoo Dhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Maah-Sango | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilesanmi Adesida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hugo W.-K. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiang-Liang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wing Y. Lum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Franz Auracher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James S. Greeneich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Y. W. Seto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth P. Weller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark A. Meyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raymond Y.-C. Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rangaiya A. Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akio Sasaki | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niladri R. Mantena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johan W. Klüver | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Yi William Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David G. Messerschmitt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Johnathan M. Reason | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan-Chi Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuanqi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Y.-W. Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wan-T. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis C. M. Yun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Lung Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul E. Haskell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Valerie E. Taylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biswa R. Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Sheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuh-Min R. Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas M. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teresa H.-Y. Meng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mordechay T. Ilovich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amine E. Haoui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wang Ho Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kathleen M. Nichols | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui-Hung Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter L. Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael L. Honig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Kirjner-Neto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam L. Schwartz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas H. Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward J. Wiest | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Limin He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph E. Higgins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ywh-Pyng Harn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Theodore E. Baker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzyh-Lih Wuu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel M. Stimler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suriyan Tishyadhigama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Russell E. Trahan, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ileana T. Gross | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hiroaki Mukai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert W. Klessig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerard G. L. Meyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edwin J. Messerli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael D. Canon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nelson O. Da Cunha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clifton D. Cullum, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwan Y. Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jean-Paul Jacob | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Larsen, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bernard W. Jordan, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oliver Gunther | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eugene Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karel A. A. Youssefi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philippe G. H. Lehot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John P. Lamb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan H. Van Schuppen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tung C. Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierre M. Bremaud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James A. Steppe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank P. Romeo, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael W. Blasgen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Char-Tung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noboru Sugino | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allen Klinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lineu Da Costa Barbosa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William J. Fitzgerald, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donovan L. Moorehead | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucas Jaffe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Corso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Turner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael N Krishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsin-I Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vito Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thinh P. Q. Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen-Ching Cheung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ralph A. Neff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wai-tian Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nelson L. A. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas B. Cobb | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward T. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mariam Motamed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Søren Hein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiguang Qiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin J. Bowers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter J. Mardahl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vahid Vahedi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masaaki Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard M. Searing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan E. Lindgren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hideo Okuda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack A. Byers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao-Yuan Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey I. Frey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronald E. Lundgren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akira Hasegawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William B. Bridges | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laird K. S. Haas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leon Rubin Barrett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Gerard Makin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve Sinha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Edward Bryant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nancy Chih-Lin Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eva H. Mok | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John C. Wendelken | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benedict A. Gomes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David P. Stoutamire | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David R. Bailey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyi Che | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyan Jian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Longxiang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingyan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liyi Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingxue Huo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming Yang (HIT) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingzhi Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chenxu Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinsheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Li (HIT-Weihai) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lizhong Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiquan Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aijun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fenggang Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Liu (HIT-Weihai) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanfeng Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yujie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Zhao (HIT-Weihai) | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gongliang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Libao Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinghua Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
