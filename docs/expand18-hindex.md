# h-index expand18 (2026-12-31)

- 基线：`data/hindex.csv` 主表 1,947 人（开工时 HEAD 9588bbd，graph persons 15,736；并行批次其后推进 HEAD，本批候选/名次按开工时图口径）。候选 1,100 人（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者；战力第 162–13,266 名，其中 Top1000 内 6 人）。结果：填上 **124 人**，留空 **976 人**，限流未检索 0 人（124+976=1100）。输出 `data/hindex_expand18.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31，按战力名次排序。并入主表后覆盖将达 1,947+124=2,071 人；本批 Top1000 内填上 3 人（Fengshi Tian 第162、Chaoming Fang 第305、Ziyang Shen 第667），Top1000 有 h 者由开工图口径 441/1000 升至 444/1000（44.4%），距 80% 判据还差 356 人。自检：124 行、无重复姓名、无归一化重复、与既有 `hindex*.csv` 零重叠（归一化）、h 均为正整数（1–113）、URL/label 非空、date 全为 2026-12-31、填上+留空与候选 1100 一一对应无遗漏。
- 来源分布：exaly（含镜像） 71、alphaXiv 25、AD Scientific Index 13、Bohrium 6、Research.com 4、Top Italian Scientists 2、官方/机构/个人页等其他 3。

## 方法与口径警告

- 逐人公开源检索（4 路子代理交错分批、批内严格串行一次一查，每人 1–2 类查询）：仅当机构、方向、论文量/代表作与图内信息一致时填值，同名存疑/合并/碎片记录留空。`source_url` 逐字抄检索结果给出的完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。本轮四批均未遇 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，与 expand6–17 同口径，token 0）。OpenAlex 共享额度 0、无 key，未批量调用；检索中浮现的 OpenAlex 衍生数值未采用。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、Top Italian Scientists）通常高于 exaly/Bohrium 系；Research.com 4 条（Willy M. C. Sansen、Gabriel Robins、Charles J. Alpert、Fariborz Assaderaghi）均为 D-index 学科 h 非 total h，label 已明标；过期/快照/碎片/拼写变体等逐行标 caution（53 条 label 含 caution）；合作者页间接列示数值 1 条（label 已标，含 Changzeng Fu 经 AD 合作者页列示），把握相对最低。本批候选多为图内 pc=0 的师承/合作端点，无图内论文量可比，靠机构/方向/代表作消歧，存疑一律留空（故填充率 124/1100≈11.3%，低于 expand17 的 149/1100）。

## Top 5（本批新高）

1. Giovanni De Micheli — h=113（Top Italian Scientists）
2. Derong Liu — h=102（alphaXiv）
3. Willy M. C. Sansen — h=84（Research.com）
4. Yee-Chia Yeo — h=84（alphaXiv）
5. Deji Akinwande — h=83（AD Scientific Index）

注意 Scholar 系与 exaly 系口径不同，不可裸比。

## 留空名单及原因（976 人）

下表为候选 1100 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Jinbo Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shiqi Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjun Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipeng Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiakun Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kunming Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yutao Mao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jian Luan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kewei Xin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qirui Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siyu Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiming Hou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junzhe Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooseok Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bosung Suh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Heeyong Yoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beomyu Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inhyo Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hojung Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danbi Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongjong Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huijung Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xihao Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziqi Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Geng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunsheng Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuliang Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingqi Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tuoru Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanrui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sitan Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeyeon Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungyoon Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoonki Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zihui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sibo Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tengjun Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaomin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziyi Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongyong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sirui Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianlong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaeeun Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minchul Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zongsheng Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John H. Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dae-Young Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jan Stuijt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucas Lindeboom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Evelien Hermeling | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peibin Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuting Cai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haojiang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuejiao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liquan Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liangyong Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruixiao Kuai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bolin Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruotian Yin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengjie Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jun-Seong Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianyang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingwen Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hassam Ali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shengjie Qi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangnan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yijun Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mostafa Katebi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weidong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nazek El-Atab | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaile Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhengbin Pang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaolong Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenchen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hanwen Lv | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xurong Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenyao Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hemmings Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengkai Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lihua Zhong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weiwei Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengjun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zushu Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fujian Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chak Fong Cheang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iman Madadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| L.A. Enthoven | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jawad Hussain Qureshi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emil Totev | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mauro Marchetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tuan Minh Vo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Brenna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Babak Soltanian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junhua Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiping Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kshitij Yadav | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baradwaj Vigraham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jayanth Kuppambatti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kentaro Yamamoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yaohua Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tawfiq Amin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He-Gong Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sio-Weng Ting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vai Mang I | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheong Ngai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Derui Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nevena Rakuljic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kok Lim Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianxun Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Mangal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarthak Kalani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chengrui Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Teng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yikun Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seyedeh Sedigheh Hashemi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bibhudatta Sahoo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucas Calderin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Townley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sajjad Moazeni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| NaiChung Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Krishna Settaluri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehwan Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Alexandrov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sohum Datta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alisha Menon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dan Fritchman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Moreno | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benyuanyi Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danielius Kramnik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Youbin Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Sutardja | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seobin Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pengpeng Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio Puglielli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thura Lin Naing | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yida Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alberto Puggelli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingkai Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Rigge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven Bailey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ben Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katerina Papadopoulou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sameet Ramakrishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiao Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Weiner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chaoying Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milos Jorgovanovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dusan Stepanovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vinayak Nagpal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seng Oon Toh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Renaldi Winoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheongyuen (Bill) Tsang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liang Teck Pang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Radu Zlatanovici | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Engling Yeo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Burak Eminoglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pramod Murali | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Izyumin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitchell Kline | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Przybyla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karl Ryszard Skucha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Octavian Florescu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Turgut Sefket Aytur | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chinwuba David Ezekwe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth E. Wojciechowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baris Cagdaser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vladimir P. Petkov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuesong Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naiyavudhi Wongkomet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph A. Heanue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiutong Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xintian Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alper Ozgurluk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruonan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jalal Naghsh Nilchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Turker Beyazoglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry Barrow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Schneider | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingqi Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Akgul | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Naghavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-Sun Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew R. Guthaus | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fatemeh Akbar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jia-Shiang Fu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xinen Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaehyuk Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Azadeh Ansari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meghdad Hajimorad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| King Chun Tsai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey A. Weldon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yun Chiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey J. Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramakrishna S. Narayanaswami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Chien | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keith K. Onodera | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew M. Abo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todd C. Weigandt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arnold R. Feldman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert McKinstry Neff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David W. Cline | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cormac S. G. Conroy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy H.-T. Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gani Jusuf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory T. Uehara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken A. Nishimura | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lee-Chung Yiu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Beomsup Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sehat Sutarja | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bosco H.-C. Leung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haideh Khorramabadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Chung Shih | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ronald T. Kaneshiro | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert C.-T. Yen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bang-Sup Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jesus A. Guinea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Senderowicz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khen-Sang Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ricardo E. Suárez-Gärtner | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James L. McCreary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hakan Dogan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry C.-H. Jen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Burcin Baytekin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emmanouil T. Terrovitis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keng L. Fong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cynthia D. Keys | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuang-Lu Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John W. Fattaruso | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai-Yap Toh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David C.-F. Soo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sik K. Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph F. Kukielka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kam H. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gift Nyikayaramba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qianyun Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vlad Kesler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Bankman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nishit Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christopher Young | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Fischer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lita Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Omid-Zohoor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Si Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Man-Chia Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Boesch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Spaulding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Doug Adams | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mahmoud Sadaat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Krämer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vaibhav Tripathi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yang Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ross Walker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siddharth Seth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Dastgheib | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghyun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pedram Lajevardi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ray Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yoonyoung Chun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Justin Kyungryun Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clay Daigle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Parastoo Nikaeen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manu Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yangjin Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Echere Iroaga | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nasrin Jaffari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert J. Drost | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katayoun Falakshahi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph Michael Ingino Jr. | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian Karl Ong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ning Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christos Vezyrtzis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maria Kurchuk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ari Klein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Schell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atsushi Yoshizawa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nebojsa Stanic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaorui Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehmet Ozgun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanjeev Ranganathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Palaskas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dandan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giorgos Efthivoulidis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Spyros Pipilos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kostis Vavelidis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stamatis Bouras | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Srinagesh Satyanarayana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Venu Gopinathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lih-Jiuan Pu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken Suyama | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Khoury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Vallancourt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehran Bagheri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mihai Banu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| San-Chin Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Edward Meninger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew A. Z. Straayer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Belal Moheedin Helal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Jeremiah Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jose L. Bohorquez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tania Khanna | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ivan Nausieda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kailiang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Grant Anderson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joohyun Seo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sabino Pietrangelo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todd C. Sepke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lunal Khuon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iliana L. Fujimori | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Chin-Hoa Chow | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Jack Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Payam Lajevardi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Hsu Ting Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungwon Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sushmit Goswami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunghyuk Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mariana Markova | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyun Ho Boo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Do Yeon Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Harneet Singh Khurana | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lane Gearle Brooks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohamed Radwan Abdelhamid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sirma Orguc | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bonnie K. Y. Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nachiket Desai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gilad Yahalom | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dina El-Damak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcus Yip | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurav Bandyopadhyay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joyce Kwong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Denis C. Daly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nisha Checka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vadim Gutnik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajeevan Amirtharajah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sanquan Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhipeng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiang Guan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaushik Dasgupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amirreza Safaripour Tabbalvandani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Daffern Hong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Hao-Yu Pai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Siragusa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jared Welz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henrik Jensen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-Hsiang Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ozan Dogan Gurbuz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chirag D. Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason W. May | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Ming-Jiang Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hojr Sedaghat Pisheh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sultan Awad Ali Alqarni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abdullah J. Alazemi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Chin Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alex Grichener | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bagher Rabet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Thomas Theilmann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sataporn Pornpromlikit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Varish Diddi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul J. Draxler | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alireza Kheirkhahi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Myoungbo Kwak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan C. Jensen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongmin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Bergman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Minsik Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jo Bito | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungho Beck | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sang Hyun Woo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shenggang Dong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ibukunoluwa Momson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farhat Abbas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oscar Medina | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adnan Patwary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianwang Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pedram Payandehnia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunteng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emanuel Caceres | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Allen Waters | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taehwan Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hossein Mirzaie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamidreza Maghami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. F. Witte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohan Sehgal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Caspar van Vroonhoven | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjia Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Mendrela | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rashmi Nanda | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaimie Swartz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Liou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle Brady | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongjun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Gerber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Miao He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Achintya Madduri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Wai-Shan Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Douglas Seeman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Artin Der Minassians | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianhui Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gabriel Eirea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew K. Senesky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Perry I-Pei Tsao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinwen Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| J. Mark Noworolski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linda A. Kamas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Densie M. Wolf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesca Giardine | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rod Bayliss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sahana Krishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Logan Horowitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yicheng Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sam Coday | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kelly Fernandez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Brooks | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maggie Blackwell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zitao Liao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Derek Chou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Pallo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jing Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhidong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongkyung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiwen Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengmeng Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Song Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mohammad Al-Shyoukh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umaira Ikram | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Duryea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seong-Ryong Ryu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofan Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Zan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sijia Geng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Fisher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jennifer Marley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anna K. Stuhlmacher | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fei Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xunwei Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengfeng Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yingyi Yan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yipeng Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pei-Hsin Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiucheng Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yadong Lyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhihong Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhou Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyu Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hemant Bishnoi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yue Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruxi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy N. Thacker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sungjae Ohn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keyao Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Erik Hertz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangfei Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Cvetkovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuebing Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Owen Jong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhi Ruan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kartavya Agarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zexian Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luke Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeffrey Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Behzad Dehlaghi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Banovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dustin Dunwell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Bichan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ahmad Darabiha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faisal Musa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingnan Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danny Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danial Mohammadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nadeesha Amarasinghe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Masumi Shibata | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Victor Kozlov | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alain Rousson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hemesh Yasotharan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony Kao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Horace Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jennifer Pham | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adesh Garg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan Sewter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuai Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nijwm Wary | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcus Henricus van Ierssel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Oleksiy Tyshchenko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clifford Ting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Siamak Sarvari | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tina Tahmoureszadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sayeh Sharifymoghaddam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| ChunChen Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tzu-Fan Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jaewon Nam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Long Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenqing Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Louis Albert Williams III | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tallis Blalack | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sangwoong Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Raghavan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| JinSung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sunitha Venkataraman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Adam Bushyager | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bo Pan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amin Rida | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vasileios Lakafosis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trang Thuy Thai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rushi Vyas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Cooper | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Taoran Le | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wenjing Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong-Hong Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bijan Tehrani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Alreshaid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiku Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arya Reais-Parsi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Josh Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tan Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joshua Adkins | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qijing Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Martin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon Scott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shaoyi Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adam Megacz Joseph | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terry Esther Filiba | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marghoob Mohiyuddin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yury Markovskiy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph C. Yeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eylon Caspi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Randy R.-F. Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas C. Weaver | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy J. Callahan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John R. Hauser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stylianos Perissakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gino T. Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul C. de Dood | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sagar Karandikar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayeol Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Love | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donggyu Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Martin Maas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry Cook | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Beamer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Bird | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhangxi Tan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yen-Sheng Ho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Long | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu-Yun Dai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mike Case | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shauki Elassaad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron P. Hurst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philip Chong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yinghua Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fan Mo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunjian Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subarnarekha Sinha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mukul Ranjan Prasad | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adrian J. Isles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Szu-Tsung Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Serdar Tasiran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sriram C. Krishnan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuji Kukimoto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajeev K. Ranjan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramin Hojati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adnan Aziz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huey-yih Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gitanjali M. Swamy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Timothy Y.-K. Kam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yosinori Watanabe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul R. Stephan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William K.-C. Lam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hamid Savoj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antony P.-C. Ng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cho W. Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William R. Bush | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexander Saldanha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Herve J. Touati | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick C. McGeer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mehdi B. Kermani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yatish Turakhia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nic McDonald | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Milad Mohammadi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nan Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Curt Harting | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Becker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Michelogiannakis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jongsoo Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Balfour | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiyoung Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manman Ren | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Black-Schaffer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhishek Das | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tim Knight | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Gupta | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jung-Ho Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mattan Erez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nuwan Jayasena | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrew Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arjun Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kelly Shaw | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sarah Harris | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian Towles | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ujval Kapasi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peipei Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peng Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hui Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Zou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kirill Minkovich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yiping Fan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoling Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michail Romesis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xin Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chin-Chih Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tianming Kong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Fang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Songjie Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chang Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Madden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cheng-Kok Koh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mo Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sen Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob Minz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faik Baskaya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Healy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Krit Athikulwongse | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shreepad Panth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandeep Samal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramprasad Ravichandran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hemant Sane | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neela Lohith | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakesh Perumal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandra Shaji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Limbrick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Junsik Yoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yi Shan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sheng-Jung Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Edward Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangyu Yue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Inigo Incer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Baihong Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shromona Ghosh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Antonio Iannopollo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Liangpeng Guo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Wei Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Lee McKelvin Jr | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xuening Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arkadeb Ghosal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alessandro Pinto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanmei Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haibo Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Trevor Conrad Meyerowitz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guoqiang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas Michael Densmore | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhijit Davare | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvise Bonivento | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Claudio Pinello | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Sgroi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ken D. Yamaguchi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bassam Tabbara | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wilsin Gosti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mireille E. Broucke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Iason Vassiliou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Mehrotra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Narayan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alper Demir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Desmond A. Kirkpatrick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas R. Shiple | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jagesh V. Sanghavi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry S.-W. Sheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric J. Felt | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tiziano Villa | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Henry C. Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric R. Tomacruz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arlindo M. Limede de Oliveira | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felice Balarin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John M. Beardslee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajeev Murgai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narendra V. Shenoy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linda S. Milor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanwar J. Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Umakanta Choudhury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andrea Casotto | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert R. R. Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard L. Rudell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabio I. Romeo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth S. Kundert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hi-Keung Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tammy T.-C. Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hormoz Yaghutiel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Giorgio Casinovi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jyuo-Min Shyu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David C. Riley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Carl M. Sechen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyungchul Shin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Howard F.-H. Ko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruey-Sing Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jacob K. White | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William T. Nye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| V. Visvanathan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ekachai Lelarasmee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| (Cody) Hao Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhuan Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karthik Gururaj | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bingjun Xiao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenton Sze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yizhou Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Gang Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yeanyow Hwang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eugene Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyuan Ruan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kelly Tsota | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wei Ye | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joydeep Mitra | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaojiao Ou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subhendu Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yilin Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiwoo Pak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jhih-Rong (Jerrica) Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samuel Ward | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duo Ding | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongchan (James) Ban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jae-seok Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wooyoung Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashutosh Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Yuan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean Xiaokang Shi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anand Ramalingam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gang Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| You Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yunfei Sun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jagmohan Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suhail Ahmed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen (Rein) Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anurag Kumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kiwoon Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tony Quan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Katrina Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Varsha Dadlani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emiliano Lozano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy Havlir | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lars Hagen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kenneth D. Boese | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sudhakar Muddu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Wen Albert Tsao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Jen-Hsin Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kei Masuko | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bao Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefanus Mantik | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qinke Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Puneet Sharma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Swamy Muddu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwangok Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiajia Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hyein Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kwangsoo Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vaishnav Srinivas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arathi Ramani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saurabh Adya | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George Viamontes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jarrod Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dongjin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hector J. Garcia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen M. Plaza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiawen Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiqiang Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuyang Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dingcheng Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xu Feng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lingjie Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingye Song | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan Zeng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiren Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongchuan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aidong Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenyi Gao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haoyuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhezhao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kuangya Zhai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiming Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kang Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chao Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lanzhou Zheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fang Gong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wangyang Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mengsheng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hong Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shan Shen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chun Wing Yeung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sriramkumar Venugopalan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanghoon Jeon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jemin Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anupama Bowonder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratik Ashvin Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chung-Hsun Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daewon Ha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Leland Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kanyu Cao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiang Lu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin J. Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Igor Polishchuk | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles C. Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen H. S. Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaodong Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nick Lindert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael E. Orshansky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Wen-Chin Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kaustav Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kai Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bruce W. McGaughy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donggun Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| S. Sundar Kumar Iyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bin Yu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dennis Sinitsky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hsing-Jen C. Wann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert H. Tu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chih-chieh King | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiang Tao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Klaus F. Schuegraf | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric R. Minami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Khandker N. Quader | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reza Moazzami | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James E. Moon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter George | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Giandomenico | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James D. Burnett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James E. Chung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yupin K. Fong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jack C.-Y. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tong-Chern Ong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert T.-T. Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tung-Yi P. Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jeong Y. Choi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ih-Chin Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Di-Son Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephen E. Holland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bing J. Sheu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kyle W. Terrill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mong-Song Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Simon M.-K. Tam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Clifford I. Drowley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Min-hwa Chi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jie Deng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gael F. Close | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yuan Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Albert Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lan Wei | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Saeroonter Oh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li-Wen Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arash Hazeghi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cara Beasley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marissa Caldwell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jenny Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byoungil Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soogine Chong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiale Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jason Parker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rakesh Jeyasingh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| He Yi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chiyui Ahn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kokab Baghbani Parizi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chi-Shuen Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Fong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sukru Burc Eryilmaz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ling Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joon Sohn | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaolin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ziwen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chris Neumann | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zizhen Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rebecca Park | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Maryann Tung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stella Tang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daesung Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duygu Kuzum | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kerem Akarvardar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Karl-Magnus Persson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rui Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jihun Rho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tejas Krishnamohan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanjie Shao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Niamh Waldron | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anita Villanueva | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joyce Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Fiorenza | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roxann Broughton-Blanchard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Usha Gogineni | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jungwoo Joh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donghyun Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jianqiang Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shireen Warnock | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yufei Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sefa Demirtas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lisa Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ankit Jain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sambit Palit | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sourabh Dongaonkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruiyi Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Changwook Jeong | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonghyun Go | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Muhammad Masuduzzaman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shuaib Salamat | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiaqi Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dhanoop Varghese | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Satish K. Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kun Hyuk Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haldun Kufluoglu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dhanya Varghese | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Richey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alvin Joseph | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bill Ansley | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Suraj Mathew | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Sheridan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ying Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhiyun Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenrong Jin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| QingQing Liang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Bavisi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Enhai Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jon Comeau | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lance Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ramkumar Krithivasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chendong Zhu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bhaskar Banerjee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiangtao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel Andrews | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Bellini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laleh Najafizadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tom Cheng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anuj Madan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| John Poh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steve Horst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kurt Moen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sachin Seth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rajan Arora | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stan Phillips | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Subu Shankar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prabir Saha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ryan Diestelhorst | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Duane Howard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Troy England | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Farzad Inanlou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rob Schmid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Partha Chakraborty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungwoo Jung | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
