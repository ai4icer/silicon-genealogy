# 简介扩围 expand43（bios_expand43.csv）

日期：2027-01-01。产物：`data/bios_expand43.csv`（220 条），本说明 `docs/expand43-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD 9fedbfd、当前 `data/graph.json`；本轮 expand43 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 2,818 人（其中论文 ≥1 篇者 60 人、0 篇者 2,758 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Seong-Jin Kim（25 篇，weighted 63.9）；第 220 名 Marie-Ange Naida Eyoum（0 篇，weighted 0）；第 221 名 Marie-Anne K. Neimat（0 篇，weighted 0）未入选。
- 前 220 论文数分布：25 篇 1 人、11 篇 1 人、7 篇 3 人、6 篇 1 人、5 篇 3 人、4 篇 5 人、3 篇 10 人、2 篇 27 人、1 篇 9 人、0 篇 160 人。本批构成：论文作者 60 人，0 篇师承端点（stub）160 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand42 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 60 人沿 expand42 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 160 人无合著聚类可写，沿 expand42 口径据图内 `advisor_edges` 写师承记录：仅学生端 154 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 6 人（「指导过 N 名学生（学位机构包括 …）」；其中图内学位机构缺失者 0 人）、两端皆有 0 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 34 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 126 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand42 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand42 验证：在当前 graph 上按同口径重选（排除 `bios_expand42.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 3,038 人（原批 2,908 人，其中论文 ≥1 篇者 188 人、原批 127 人，差为 expand42 合并提交 9fedbfd 的 graph 变化：pool45 论文 +76 篇、师承边 +100 条等，新论文作者与新诨号 stub 入池），前 220 与原批共同 142 人（仅复现多 Abhishek Garg, Ahmed Hamza, Alessandro Tempia Calvino, Ali Meimandi, Amar Kapic, Andrada Alexandra Muntean, Andrea Cavallini, Andrea Costamagna, Andrei Ardelean, Arin Can Ülkü, Ata Golparvar, Aya Mohamed Naguib Ahmed Ibrahim, Baris Can Efe, Binbin Chen, Bo Gao, Bruno Schmitt Antunes, Bumjun Kim, C. -J. Richard Shi, Camilla Baj-Rossi, Canxing Piao, Chufan Zhou, Ciprian Seiculescu, Claudio Favi, Cristiano Niclass, Cristina Boero, Fu-Kang Wang, Gihwan Cho, Heesung Lee, Heyu Ren, Houk Lee, Hyeongjin Kim, Hyeongseok Seo, Insang Son, Jae-Woo Park, Jaenam Kim, Jie Sun, Jihoon Park, Jinpyo Han, Jiuxuan Zhao, Jubin Kang, Jun Huang, Jung-Hye Hwang, Jungwoo Kim, Junhan Bae, Junhee Cho, Junsang Bae, Junyeong Lee, Kieop Hong, Lin Du, Lizhen Zhang, Luyang Chen, Mattia Balutto, Meng-Che Sung, Minkyung Kim, Paul Mos, Pouyan Keshavarzian, Preethi Padmanabhan, Rongjin Xu, Sandro Carrara, Seong-Jin Kim, Seonghyeok Park, Sirou Li, Songhyeon Kim, Stefano Michelis, Stefano Saggini, Su-Hyun Han, Taehoon Jeon, Tommaso Milanese, Tzyy-Sheng Horng, Wei-Lung Wu, Weiqiang Liu, Wenjun Gong, Wonjong Roh, Woosung Park, Xu Jin, Xuefan Jin, Yongjae Park, Yongjia Li、原批多 Denis Sallin, Donald S. Clark, Elliot Neil Pinson, Evgenia Voulgari, Fabrizio Lo Conte, Fai Ho Mok, Francis J. Mullin, Francis William Maxstadt, Frank Cheung Tao So, Frank Lee Vernon, François Pierre Gaugaz, Fred Ichiro Shimabukuro, Fred Peter Adler, Georg Rossbach, Guillaume Lanz, Haluk Sankur, Hans Wolfgang Liepmann, Harold Leon Levinton, Henry Victor Neher, Howard Baller, Ian Rousseau, Ira Nagel, Jack Steele Anderson, Jacques J. de Barbeyrac Saint-Maurice, James Oeland McCaldin, Joachim Ciers, John Albert Stallkamp, John H. Seinfeld, Laurent Fabre, Lihong Wang, Lijuan Luo, Lili Yu, Lillian Chu, Lillian Ratliff, Limin He, Limin Hu, Lin Dong, Lin Zhu, Linbo Shan, Linda A. Kamas, Linda G. Bushnell, Linda Liu, Linda S. Milor, Linda T. Parker, Lineu Da Costa Barbosa, Ling Huang, Ling Li, Ling Xia, Lingjie Li, Lingkai Kong, Lingqi Wu, Lingqi Yan, Lingwen Gan, Linhai He, Linyuan Gong, Lionel Joseph Skidmore, Liren Yang, Lisa A. Buckman, Lisa Dunlap, Lisa Hellerstein, Lisa Hendricks, Lisa M. Guerra, Lisa Su, Lita Yang, Liu Chen, Liu Nuo, Lixia Zhou, Lixin Su, Lizhen Zheng, Lizhi C. Zhong, Lizhong Zheng, Ljubisa D. Stevanovic, Lloyd Brown, Lloyd Edward Swedlund, Logan Horowitz, Loman Rensink, Long Cheng, Long Lian，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 852 个单元格逐字一致 848 个，差异 1 行（按列：bio_en 1、bio_zh 1、evidence_note 1、field_suggest 1）（Giacomo Ripamonti，均系合并后 graph 数据变化（论文池/师承边/领域标签增补改变图内论文数、年份、师承记录或领域）所致，非生成逻辑变化）。

## 领域分布（field_suggest 计数，一人可多标）

analog 41、rf 24、digital 7、rfic 24、eda 6、device 5、power 9、adc 9、serdes 9、pll 7、trx 5、rfid 2；另 126 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 35 人直接采用（stub 34 人按图内序，论文作者 1 人按 topics 顺序重排）；`fields` 为空的论文作者 59 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 1 人（Rongjin Xu）），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand42.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 94 人全部在十二领域内、每人 1–4 个；留空 126 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 48–186 字。
