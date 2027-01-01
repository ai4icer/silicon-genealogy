# 简介扩围 expand40（bios_expand40.csv）

日期：2027-01-01。产物：`data/bios_expand40.csv`（220 条），本说明 `docs/expand40-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD d990879、当前 `data/graph.json`；本轮 expand40 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 3,010 人（其中论文 ≥1 篇者 34 人、0 篇者 2,976 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Chung-Ching Lin（11 篇，weighted 51.1）；第 220 名 Koen Mertens（0 篇，weighted 0）；第 221 名 Koen Uyttenhove（0 篇，weighted 0）未入选。
- 前 220 论文数分布：11 篇 1 人、7 篇 1 人、6 篇 1 人、5 篇 3 人、4 篇 3 人、3 篇 9 人、2 篇 14 人、1 篇 2 人、0 篇 186 人。本批构成：论文作者 34 人，0 篇师承端点（stub）186 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand39 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 34 人沿 expand39 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 186 人无合著聚类可写，沿 expand39 口径据图内 `advisor_edges` 写师承记录：仅学生端 172 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 14 人（「指导过 N 名学生（学位机构包括 …）」；其中图内学位机构缺失者 0 人）、两端皆有 0 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 34 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 152 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand39 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand39 验证：在当前 graph 上按同口径重选（排除 `bios_expand39.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 3,230 人（原批 3,100 人，其中论文 ≥1 篇者 45 人、原批 11 人，差为 expand39 合并提交 d990879 的 graph 变化：pool42 论文 +40 篇、师承边 +100 条等，新论文作者与新诨号 stub 入池），前 220 与原批共同 138 人（仅复现多 Chung-Ching Lin, Sreeni Poolakkal, Huan Hu, Qiuyan Xu, Soumen Mohapatra, Erfan Ghaderi, Aditya Wadaskar, Veljko Boljanovic, Han Yan, Hesam Abbasi, Jialin Liu, Xichen Li, Kun-Da Chu, Yi-Hsiang Huang, Bo Qiao, Arpit Rao, Chase Puglisi, Foad Beheshti, Arindam Mandal, Diego Pena-Colaiocco, Adam Slater, Ahmed R. Aboulsaad, Ajinkya Kharalkar, Shubham Jain, Sumit Khalapure, Dipan Kar, Po-Hao Cheng, Ajmal Vadakkan Kayyil, Daniel Mazidi, Forrest Pape, Rajesh Zele, Fucheng Yin, Lei Li, Wei Gao, A. Mordecai Zarem, Abhishek Tiwari, Ahmed Halid Akgiray, Albert William Atwood Jr., Alvin William Trivelpiece, Amir Atiya, Angela Colleen Tooker, Armeen Taeb, Arthur Elliot Harrison, Athanasios Sideris, Bedri Cag Cetin, Bor-Yeu Tsaur, Canran Wang, Carl Elliot Patton III, Charles H. Wilts, Christopher Henry Bajorek, Christopher SungWook Chang, Damon Stuart Russell, Dan Raphaeli, Davut Kavranoglu, Deniz Karapetian Armani, Derek H. Fender, Derek Leong, Dhiraj Kumar Sharma, Dimitrios Antsos, Dominic Jeffrey Yurk, Edward Bushnell Doll, Eriabu Lugujjo, Eric Paul Ostby, Floyd Bernard Humphrey, Gaetan Joseph St-Cyr, Gary Delane Boyd, George Wood Beeler, Glenn Evans Jones, Gordon Oliver Johnson, Harry Albert Atwater, Hector P. Rotstein, James Dillon Cobine, James Walter Mayer, James Walter Sedin, Jerome Pine, Jesse Edward Hobson, Jiahong Li, Joel Wakeman Burdick, John Robinson Pierce, Jonas Zmuidzinas, Joseph Cheney Bardin, Joseph Shao-Ying Feng、原批多 João Ramos, Ju Sung Kim, Juan B. Porcar, Juan Duarte, Juan I. Goicolea, Juan Llinas, Juan Perdomo, Judy Hoffman, Juhwan Yoo, Julie A. Kenrow, Julien Piet, Juliet Alison Rubinstein, Julio A. De Moraes Coutinho, Jun Xie, Jun-Yan Zhu, Junda Liu, Jung-Chih Chiao, Jung-Dong Park, Jung-Fu Cheng, Jung-Ho Ahn, Jungwoo Joh, Jungwook Choi, Junhua Shen, Junlei Zhao, Junming Yin, Junsik Yoon, Junwei Bao, Junzhe Geng, Justin Fu, Justin Hsia, Justin K Valley, Justin Kang, Justin Kyungryun Kim, Justin Phelps Black, Justin Scott Boland, Justin Wong, Justin Yim, Justin Young-Hyun Kim, Justine Sherry, Jyh-Shing Jang, Jyuo-Min Shyu, Jérémie Chabloz, Jérémy Schlachter, Jürgen Deveugele, Ka Kit Lam, Ka-Ping Yee, Kai Chen, Kai Miao, Kai-Chun Lin, Kai-Yap Toh, Kai-hui Chang, Kaifei Chen, Kaifeng Wang, Kailiang Chen, Kainlu Low, Kalyanaraman Shankari, Kam H. Chan, Kam Y. Lau, Kam-Weng Tam, Kam-Yin Lau, Kamalika Chaudhuri, Kambiz Hadipour Abkenar, Kameshwar Poolla, Kamil Nar, Kang Cheng, Kang Ning, Kanghoon Jeon, Kangwook Lee, Kannan Ramchandran, Kanwar J. Singh, Kanyu Cao, Kapali P. Eswaran, Kar-Ming Cheung, Karan Sohal, Karel A. A. Youssefi, Karen E. Irwin, Karen Grutter, Karl F. Petty, Karl Krauth, Karl Ryszard Skucha, Karl-Magnus Persson, Kartavya Agarwal，系合并后新入池者——新增论文作者 34 人与新诨号 stub 48 人——排序靠前、挤出原批尾部）；共同者 828 个单元格逐字一致 822 个，差异 2 行（按列：bio_zh 2、bio_en 2、evidence_note 2），均为合并后 graph 变化所致：Jun DEGUCHI 图内论文 2→3 篇（最高权重合著者与主题随之变化）、Edward C. Posner 图内学生 11→14 名；其余 136 人逐字一致，生成逻辑与 expand39 复现一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 27、rf 33、digital 12、rfic 29、eda 16、device 7、power 2、adc 2、serdes 0、pll 2、trx 1、rfid 0；另 152 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 34 人直接采用（stub 34 人按图内序，论文作者 0 人按 topics 顺序重排）；`fields` 为空的论文作者 34 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 0 人），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand39.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 68 人全部在十二领域内、每人 1–4 个；留空 152 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 52–179 字。
