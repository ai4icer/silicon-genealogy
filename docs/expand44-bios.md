# 简介扩围 expand44（bios_expand44.csv）

日期：2027-01-01。产物：`data/bios_expand44.csv`（220 条），本说明 `docs/expand44-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD 3952cd2、当前 `data/graph.json`；本轮 expand44 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 2,726 人（其中论文 ≥1 篇者 37 人、0 篇者 2,689 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Taewhan Kim（6 篇，weighted 10.6）；第 220 名 Medhini Gulganjalli Narasimhan（0 篇，weighted 0）；第 221 名 Meena Jagadeesan（0 篇，weighted 0）未入选。
- 前 220 论文数分布：6 篇 1 人、3 篇 10 人、2 篇 21 人、1 篇 5 人、0 篇 183 人。本批构成：论文作者 37 人，0 篇师承端点（stub）183 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand43 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 37 人沿 expand43 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 183 人无合著聚类可写，沿 expand43 口径据图内 `advisor_edges` 写师承记录：仅学生端 178 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 5 人（「指导过 N 名学生（学位机构包括 …）」；其中图内学位机构缺失者 0 人）、两端皆有 0 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 19 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 164 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand43 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand43 验证：在当前 graph 上按同口径重选（排除 `bios_expand43.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 2,946 人（原批 2,818 人，其中论文 ≥1 篇者 97 人、原批 60 人，差为 expand43 合并提交 3952cd2 的 graph 变化：pool46 论文 +39 篇、师承边 +100 条、诨号 +128 条等，新论文作者与新诨号 stub 入池），前 220 与原批共同 126 人（仅复现多 Adrian Schumacher, Ahmed Yasir Dogan, Ajay Kumar Verma, Alessandro Cevrero, Alessandro Floriduz, Alexios Balatsoukas Stimming, Ali Galip Bayrak, Ali Pahlevan, Alireza Amirshahi, Amr W. Hassan, Ana Petkovska, Andrea Bonetti, Andreas Toftegaard Kristensen, Andrew James Becker, Arman Iranfar, Armin Jafari, Arvind Sridhar, Ayatallah Elakhras, Aydin Ilker Karsilayan, Ayça Akkaya, Bartu Karakurt, Benoît Walter Denkinger, Berktug Ustundag, Canberk Sönmez, Carl Christian Sten Dominic Senning, Catherine Erine, Chaoqun Zhang, Christoph Thomas Müller, Dadian Zhou, Darong Huang, David C. Burnett, Dionisije Sopic, Duygu Kostak, Elisabetta De Giovanni, Elison Matioli, Eunsol Jeong, Fabio Isidoro Tiberio Dell'Agnola, Farnaz Forooghifar, Firat Çelik, Flavio Ponzina, Frédéric Worm, Giovanni Santoruvo, Giulio Masinelli, Grace Zgheib, Grégoire Surrel, Gyumin Kim, Hadi Parandeh Afshar, Haidou Wang, Halima Najibi, Hazar Yüksel, Hojjat Karami, Hongkeng Zhu, Hossein Mamaghanian, Hossein Taji, Ikkyum Kim, Ivan Beretta, Jaehoon Ahn, Jeremy Hugues-Felix Constantin, Jie He, Joachim Tobias Tapparel, Jonathan Narinx, Jooyeon Jeong, Joshua Alexander Harrison Klein, Jovan Blanusa, Jun Ma, Junning Jiang, Karim Kanoun, Kun Wang, Kyu-Myung Choi, Kyungjoon Chang, Lana Josipovic, Lara Orlandic, Lihong Dong, Loris Gérard Duch, Louis Coulon, Luca Nela, Marvin Onabajo, Mohammad Samizadeh Nikoo, Mustafa Sayginer, Pengchuan Yang, Ping-Hsuan Hsieh, Qian Ma, Shangfeng Qiu, Sojung Park, Taehwan Kim, Taewhan Kim, Taifang Wang, Tanwei Yan, Thomas Watteyne, Tony Chan Carusone, Wenlong Hu, Xiangyu Xie, Zebin Chen, Zhuozhu Chen、原批多 Luca Trevisan, Lucas Calderin, Lucas Jaffe, Lucas Spangher, Luciano Lavagno, Luckshita Liyanage, Luigi Semenzato, Luis M. Ledezma, Luis Miguel, Luis Valenzuela, Lukas Chrostowski, Luke Wang, Lun Wang, Lunal Khuon, Lung Albert Chen, Luqman Hodgkinson, Lydia Lee, Lydia Liu, Lynn Chua, Lynn Tao-Ning Wang, Lysandre-Edouard Bonjour, Lyu Guansheng, M. Amin Khajehnejad, M. Cenk Cavusoglu, MIN CHO, Maarten Strackx, Maarten Tytgat, Madan M. Sanga, Madhu Sudan, Madhur Tulsiani, Mads R. Almassalkhi, Maggie Blackwell, Mahdi Aminian, Maher Kayal, Mahmoud M Rashad Ibrahim Elhebeary, Mahmoud Mahdipour Pirbazari, Mahmoud Sadaat, Mahmoud Sawaby, Mahmoud Tabandeh, Makoto Kobayashi, Malcolm McColl, Malcolm R. Currie, Malik Magdon-Ismail, Man-Chia Chen, Manar El-Chammas, Mandheerej Singh Nandra, Mandresy Ivan Ny Hanitra, Manfred Punzenberger, Mani B. Srivastava, Manikandan Narayanan, Manish Shetty, Manisha Gambhir, Mankei Tsang, Manman Ren, Mantian Xue, Manu Agarwal, Manuel Alejandro Monge Osorio, Manuel Blum, Manuel Sabin, Marat Boshernitsan, Marc A. Luria, Marc Bodson, Marc Borremans, Marc Khoury, Marc Pastre, Marc-Aurele Nicolet, Marcel Kornacker, Marcell Vazquez-Chanlatte, Marci Lenore Meingast, Marcin M. Morys, Marco A. Zuniga, Marco Andreetto, Marco Antonio Barreno, Marco Bellini, Marco Sgroi, Marcus D. Riedel, Marcus Henricus van Ierssel, Marcus Weber, Marcus Yip, Marcy J. Ammer, Marek Gersbach, Margaret Chapman, Margaret Helen Butler, Margaret Payne, Marghoob Mohiyuddin, Margo Ilene Seltzer, Marguerite C. Murphy, Maria Kurchuk, Maria-Alexandra Paun, Maria-Anna Chalkiadaki, Mariam Motamed, Mariana Markova, Marie Ellen desJardins, Marie-Ange Naida Eyoum，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 756 个单元格逐字一致 750 个，差异 2 行（按列：bio_en 2、bio_zh 2、evidence_note 2）（Halil Andac Yigit、Luca Gaetano Amarù，均系合并后 graph 数据变化（论文池/师承边/领域标签增补改变图内论文数、年份、师承记录或领域）所致，非生成逻辑变化）。

## 领域分布（field_suggest 计数，一人可多标）

analog 16、rf 13、digital 16、rfic 12、eda 15、device 6、power 5、adc 3、serdes 3、pll 11、trx 4、rfid 1；另 164 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 20 人直接采用（stub 19 人按图内序，论文作者 1 人按 topics 顺序重排）；`fields` 为空的论文作者 36 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 0 人），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand43.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 56 人全部在十二领域内、每人 1–4 个；留空 164 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 50–239 字。
