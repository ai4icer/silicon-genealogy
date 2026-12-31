# h-index expand21 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,236 人（HEAD c5f4d97，graph persons 16,215）。候选 1,100 人（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 4,675–15,811 名，其中 Top1000 内 0 人）。结果：填上 **293 人**，留空 **807 人**。输出 `data/hindex_expand21.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,236+293=2529 人。填充率 293/1100≈26.6%。
- 来源分布：other 101、exaly 86、AD Scientific Index 42、alphaXiv 35、Bohrium 15、Research.com 14（other 含 College Monte Carlo/elamur/PaperPulse/Palsberg 名单/Top 2% Scientists/CV 等；135 条 label 带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内分段）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。本批候选图内锚点弱（绝大多数 paper_count=0、无 institutions/bio），消歧靠唯一姓名加检索结果机构/方向/代表作与谱系吻合，常见名无吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批全程未出现 browser.search 429，无因 429 未查者；batch3 有 2 人检索 tool_failure（Justin Kang、Mohini Bariya），父级已串行补查：Justin Kang 无可隔离 h 留空，Mohini Bariya 填 exaly h=5。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。OpenAlex 共享额度 0，未批量调用（个别聚合站 label 注明 OpenAlex 口径者为页面自述口径，非批量调用）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv）通常高于 exaly/Bohrium 系；Research.com 部分为 D-Index、Palsberg 名单为 2017/2020 年 Scholar 快照、Top 2% Scientists 为 Scopus career 口径、College Monte Carlo/elamur 等聚合站为 OpenAlex 派生口径，均在 source_label 标注并带 caution，合并保留不裸比。个别提示：Lotfi Zadeh exaly 记录明显不完整未采用、改 Palsberg 2020 名单 h=92；Perry L. McCarty, Jr. 系教授之子、非学者本人，留空未填其父数值，若图内实际指教授本人须先修正 canonical。图内 Pravin Varaiya 与 Pravin P. Varaiya 为同一人两个节点，同源同值 h=68 两行均保留、待图内别名合并。

## 留空名单及原因（807 人）

下表为候选 1,100 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Yongkuo Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Heng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zixing Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichen Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei You | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minghao Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lanxin Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongda Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi Wan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyu Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tingting Yao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vasileios Adamopoulos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Dario Castro Miller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob Sporrer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew McPhail | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishita Deka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jake Sadie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle Braam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rungrot Kitsomboonloha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Feng Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lakshmi Jagannathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huai-Yuan Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teymur T Bakhishev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Benjamin Soltman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shong Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Jason Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alejandro De la Fuente Vornbrock | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel C Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kin-Yip Phoa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qintao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Alexander Mattis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josephine Bea Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Howard Redinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Edward Molesa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul C.-M. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Celio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Nothaft | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristal Curtis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Armbrust | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Anthony Poggio | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Bodik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Archana Sulochana Ganapathi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Webb Williams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph James Gebis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David L. Oppenheimer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Baeten Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric A. Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satoshi Asami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nisha Darshi Talagala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Remzi H. Arpaci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Yung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Donald Dahlin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Corinna Grace Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Ming-Chien Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George S. Taylor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shing Ip Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Mark Hansen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bidyut Kumar Bose | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Donald Hill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Michael Ungar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert D. Selinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| I K M Reaz Rahman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meshal Alawein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivian Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Chia Tai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehdi Jamei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gil Lederman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hokeun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ilge Akkaya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Shaver | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Zimmer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christos Stergiou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dai Bui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isaac Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Lickly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eleftherios Matsikoudis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Huining Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Slobodan Matic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elaine Cheong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haiyang Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Adam Cataldo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaojun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuhong Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John S. Davis II | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bilung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael C. Williamson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael M. Goodwin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Praveen K. Murthy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas M. Parks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sundararajan Sriram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Asawaree P. Kalavade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Bitar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph T. Buck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gilbert C. Sih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ho-Ping Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tyler Reichanadter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Lambson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Carlton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheuk Chi Lo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiying Xiong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael D. Shumway | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jakub T. Kedzierski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nen-Wen Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward W. Budiarto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ravneet Bajwa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinayak Prabhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex A. Kurzhanskiy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanming Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duke Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hidayet T. Simsek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanfeng Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard J. Edell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soheila V. Bana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kirill S. Mostov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karl F. Petty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farokh H. Eskafi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sonia R. Sachs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aleks O. Göllü | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anuj Puri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akash R. Deshpande | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles A. Brooks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad R. Shaikh Bahai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James C.-S. Yee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael K.-H. Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jennifer A. McManis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas W. Gedra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Woo Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Randall A. Cieslak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ayman S. Fawaz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lester F. Ludwig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fathi M. Abdel Salam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas A. Tsolas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Constantin A. Courcoubetis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hemant Desai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rene K. Boel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dhananjay R. Paranjpe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario D. Ripper | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark H. A. Davis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dominique G. Decavèle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wladimir Borgest | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arthur I. Cohen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Walter A. Burkhard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jai P. Verma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiguan Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonard J. Forys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis J. Eggert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Son | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lloyd Brown | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aisha Mushtaq | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James McCauley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Radhika Mittal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aurojit Panda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Colin Butler Scott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yahel Ben David | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrey Ermolinskiy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Anatolyevich Ganichev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junda Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daekyeong Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arsalan Tavakoli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Tien Ee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudeep Kamath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baosen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guy Bresler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leonard Henry Grokop | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raul Hernan Etkin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ye Xia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lizhong Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yigit Efe Erginbas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nived Rajaraman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianhao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Avishek Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vipul Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Orhan Ocal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dong Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nihar Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rashmi Vinayak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nebojsa Milosavljevic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkatesan Ekambaram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Krish Eswaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Animesh Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Hillel Schonberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dragan R. Petrovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhik Majumdar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim C. Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandeep Pradhan Sadanandarao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vignesh Subramanian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vidya Muthukumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vasuki Narasimha Swamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kate Harrison | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristen Ann Woyach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harikrishna R Palaiyanur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pulkit Grover | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Yim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anusha Nagabandi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ethan Schaler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Austin Buchan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cameron Rose | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fernando L. Garcia Bermudez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Peterson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stanley Seunghoon Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bryan Edward Schubert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Edward Steltz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srinath Avadhanula | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ranjana Sahai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriel Moy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth H. Chiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward J. Nicolson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew D. Berkemeier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marsalis Gibson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chinmay Maheshwari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victoria Tuck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ritwik Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kshitij Kulkarni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Yuan Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tyler Westenbroek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David McPherson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Mazumdar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Achiam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Menke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dexter Scobee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Calderone | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roy Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Naikal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Humberto Gonzalez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bonnie Xia Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tolga Gokce Goktekin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milosh Drezgich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todd Templeton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phoebus Wei-Chih Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tanya Gazelle Roosta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marci Lenore Meingast | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parvez Ahammad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shawn Michael Schaffert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyan Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianghai Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Omid Shakernia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Takkuen John Koo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonia E. Lindsey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles P. Coleman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve R. Burgett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dattaprabodh N. Godbole | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory C. Walsh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raja R. Kadiyala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ping Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saman Behtash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Chen Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Er-Wei Bai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bradley E. Paden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Efthimios Kappos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramon I. Silva-Madriz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Pemberton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joao Menezes Carreira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kalyanaraman Shankari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neeraja Yadwadkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaifei Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Zats | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Konwinski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gunho Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ariel Rabkin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Porter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weidong Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fang Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tal I. Lavian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sridhar Machiraju | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mukund Seshadri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam M. Costello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Melvin M.-C. Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shelly Q. Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy Ssu-Ging Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuoqing Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhaskaran Raman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todd D. Hodes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Angela M. Schuett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tina Han-Ting Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Richard Stemm | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas R. Henderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venkata Narayana Padmanabhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elan Amir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael J. Carlton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mario Jorge Silva | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fred W. Obermeier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ellis E. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christos-Alexandros Psomas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Wilkens | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rafael Frongillo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Valiant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaron Singer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Fabrikant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James R. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felix T.-S. Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David A. Gibson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edouard L. Servan-Schreiber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shreyas Kapur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanlin Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Kumar Siththaranjan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Emmons | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Filan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Dennis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paria Rashidinejad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thanard Kurutach | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dylan Hadfield-Menell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohin Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Hay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaunak Chatterjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nimar S Arora | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Wolfe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Donnell Lawrence | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Christopher Milch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark A. Paskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanna M. Pasula | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Andre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vassilis A. Papavassiliou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin P. Murphy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey R. N. Forbes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikunj C. Oza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy T.-M. Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronald E. Parr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geoffrey G. Zweig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew E. Mayer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary Hayato Ogasawara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marie Ellen desJardins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paula Gradu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ezinne Nwankwo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baihe Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reese Pathak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meena Jagadeesan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Banghua Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Serena Lutong Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaodong Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anastasios Angelopoulos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Akosua Busia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tijana Zrnic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyi Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clara Wong-Fannjiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erin Grant | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Esther Rolf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huseyin Elibol | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lydia Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karl Krauth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenshuo Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Romain Lopez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Max Simchowitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitchell Stern | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng Xiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Horia Mania | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Nishihara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philipp Moritz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maxim Rabinovich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinghao Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Virginia Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuchen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andre Wibisono | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teodor Moldovan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabian Wauthier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ariel Jacob Kleiner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kurt Miller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Yu Jen Shyr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junming Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aleksandr Simma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandre Bouchard-Cote | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Lacoste-Julien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Romain Jean Thibaux | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Norman Blum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuanlong Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barbara Elizabeth Engelhardt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian K. Vogel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alice X. Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Toru Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vongani Maluleke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neerja Thakkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haozhi Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerome Quenum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jathushan Rajasegaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jasmine Collins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Goel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karttikeya Mangalam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sasha Sax | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhe Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei-Cheng Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Panna Felsen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shubham Tulsiani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Kar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chunhui Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Jackson Culpepper | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lubomir Bourdev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashley Michelle Eden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Randolph Maire | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan White | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andras D. Ferencz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander C. Berg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhou Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas K.-H. Leung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christoph Bregler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul E. Debevec | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clark F. Olson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruth E. Rosenholtz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph W. Weber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziv Gigus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niklas K. Nordstrom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul R. Kube | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devin Guillory | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Grace Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjay Subramanian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long Lian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baifeng Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evonne Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivia Watkins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shizhan Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Medhini Gulganjalli Narasimhan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seth Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dequan Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parsa Mahmoudieh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huazhe Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samaneh Azadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Coline Devin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evan Shelhamer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lisa Hendricks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sergey Karayev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun Oh Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gur-Eyal Sela | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Audrey Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinamra Benara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Schafhalter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Luan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuohan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Wooders | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukrit Kalra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyuan Zhuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lianmin Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emma Dauterman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhanghao Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shishir Patil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Romil Bhardwaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephanie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paras Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ankur Dave | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenting Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anurag Khandelwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Padmanabha Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qifan Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shivaram Venkataraman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Bailis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sameer Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ganesh Ananthanarayanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gautam Altekar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Brighten Godfrey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jayanth Kumar Kannan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dilip Antony Joseph | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rodrigo Fonseca | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthik Kalambur Lakshminarayanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ananth Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Michael Geels | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Boon Thau Loo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael P Andersen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arka Bhattacharya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jorge Ortiz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prashanth Mohan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William TC Kramer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Szewczyk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph R. Polastre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alec L. C. Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frederick C. B. Wong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason L. Hill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Buonadonna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Drew S. Roselli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brent N. Chun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Paul Martin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alan M. Mainwaring | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Sam Lumetta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Klaus Erik Schauser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bruce K. Holmer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth R. Crounse | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose M. Cruz-Moreno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chai W. Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher P. Silva | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuen-Cher Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Greg M. Bernstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas S. Parker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| An-Chang Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaw-Shing Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ellan W.-C. Szeto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuen-Wah Sing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wesley J. Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robin L.-P. Ying | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel W. Gannett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niantsu N. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas N. Green | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert J. Schilling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hari Prasanna Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utkarsha Agwan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wendy Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucas Spangher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruoxi Jia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Qiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhaoyi Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae Yeon (Claire) Baek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dekong Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Ben | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qian Ying Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kedar Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul David Friedberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason P. Cain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Runzi Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junwei Bao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haolin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mason L. Freed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nickhil H. Jakatdar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinhui Niu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| A. M. Ison | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roa Wen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Crid Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sovarong Leang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric D. Boskin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raymond L. Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherry F. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Norman H. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Zakka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangchen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuba Grudzien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amy Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ademiloluwa Adeniji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherry Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wilson Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philipp Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Mishra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ajay Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xue Bin Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Kahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ignasi Clavera Gilaberte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carlos Florensa Campo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Tobin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tuomas Haarnoja | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rocky Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy Maitin-Shepard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Hunter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aude Hofleitner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Warren Hoburg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ren Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yossi Gandelsman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dave Epstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Brooks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bill Peebles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allan Jabri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taesung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiry Ginosar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Homer Walke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Black | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laura Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dibya Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katie Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Janner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinyang Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Reddy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frederik Ebert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashvin Nair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kelvin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marvin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| JD Co-Reyes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Avi Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kate Rakelly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoyuan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devesh Rathee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiancheng Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Nair | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Hendrycks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lun Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitar Milutinovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Warren He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Noah Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devdatta Akhawe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia Yuan Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel Weinberger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve Hanna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Bethencourt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sara Pohland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sampada Deglurkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriel Colon-Reyes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaylene Stocking | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingqi Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Lim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marius Wiggert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith Moffat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ellis Ratner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Fridovich-Keil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Margaret Chapman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anayo Akametalu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roel Dobbe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qie Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maximilian Balandat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerry Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Devon Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soham Phade | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Payam Delgosha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barlas Oguz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Aminzadeh Gohari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Libin Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron B. Wagner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Payam Pakzad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jin Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pramod Viswanath | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard J. La | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vijay Kamble | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Assane Gueye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nikhil Gopinath Shetty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hoi-Sheung Wilson So | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teresa Sheausan Tung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonios Dimakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajarshi Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linhai He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew K. Siler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spyros N. Papadakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivy P.-S. Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kumud K. Sanwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gustavo A. de Veciana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott A. Jordan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Panagiotis Konstantopoulos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pantelis G. Tsoucas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shyam P. Parekh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soon-Ju Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shi-Chuan Tu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thiago Bergamaschi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhaskar Roberts | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunchao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chinmay Nirkhe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bryan O'Gorman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Christiano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonah Sherman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anupam Prakash | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoming Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anindya De | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Ciprian Preda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Vidick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott J. Aaronson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lawrence P. H. Ip | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iordanis Kerenidis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashwin V. Nayak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ethan J. Bernstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjeev Arora | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Isabella Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laura Hallock | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carolyn Matl | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron Bestick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Shia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Matthew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyu Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ram Vasudevan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandra Constantin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sumitra Ganesh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cynthia Maxwell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ishaq Aden-Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenlong Mou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Juan Perdomo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeshwanth Cherapanamjeri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kush Bhatia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alan Malek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin I. P. Rubinstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Devonport | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stanley Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mindy Perkins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Hsia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ana Sofia Rufino Ferreira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Coogan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Melissa Erin Summers | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Forest Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geoffrey Negiar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Armin Askari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fangda Gu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chia-Yin Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vu Pham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gia Vinh Anh Pham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dapo Omidiran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Christopher Gawalt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josh Hug | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youwei Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pierre Jerome Garrigues | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Onureena Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter William Kassakian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arnab Nilim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Goldberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Letian Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huang Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Hoque | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Danielczuk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Laskey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Haas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeremy Ryan Schiff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lydia Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Kilberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hani Gomez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Craig Schindler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Burnett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bradley Wheeler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Greenspun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Drew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Lorek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subramaniam Venkatraman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Elizabeth Bergbreiter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frank Zendejas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Walter Cook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew E. Last | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian S. Leibowitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lance R. Doherty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lixia Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brett A. Warneke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ezekiel J. J. Kruglick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Phelps Black | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roger W. Doering | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amy W.-Y. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard M. Moroney III | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stuart W. Wenzel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leslie A. Field | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan J. Bernstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ching-Te K. Chuang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sze-Hon Kwan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terry I. Chappell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Hwa Hsu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert E. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umit Tarakci | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary W. Hughes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Frederic W. Voltmer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary Y. Robinson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shrinivas G. Joshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Chong Tseng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alok Tripathy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giulia Guidi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Brock | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marquita Ellis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Driscoll | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phitchaya Phothilimthana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Penporn Koanantakool | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evangelos Georganas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shoaib Ashraf Kamil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amir Ashraf Kamil | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jimmy Zhigang Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaushik Datta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eun-Jin Im | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Deborah K. Weisser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Po Wen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith B. Vanderveen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael H. Smith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratap S. Khedkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jyh-Shing Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ralph P. Sobek | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soumitra Dutta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chuen-Chien Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lung Albert Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael H. Cohen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yung-Yaw Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shao-Hung Gerald Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Perry L. McCarty, Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard L.-C. Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ey-Chih Chow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael F. Deering | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ming-Chien Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donald P. Clements | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Azad Bolour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rowland R. Johnson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David C.-W. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeff N. Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun-Chung Cho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kapali P. Eswaran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Valiollah Tahani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeong-Chung E. Lien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nagib A. Badre | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronald M. Bass | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith L. Doty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard E. Mortensen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Gluss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josef Raviv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James H. Eaton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Glenn C. Bacon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barry H. Whalen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
