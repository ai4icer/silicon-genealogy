# 简介扩围 expand52（bios_expand52.csv）

日期：2027-01-02。产物：`data/bios_expand52.csv`（220 条），本说明 `docs/expand52-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD b84807e、当前 `data/graph.json`；本轮 expand52 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 2,004 人（其中论文 ≥1 篇者 33 人、0 篇者 1,971 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Qianlan Hu（8 篇，weighted 37.5）；第 220 名 Richard C. Davis（0 篇，weighted 0）；第 221 名 Richard Coulston Neville（0 篇，weighted 0）未入选。
- 前 220 论文数分布：8 篇 1 人、6 篇 2 人、5 篇 3 人、4 篇 4 人、3 篇 6 人、2 篇 15 人、1 篇 2 人、0 篇 187 人。本批构成：论文作者 33 人，0 篇师承端点（stub）187 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand51 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 33 人沿 expand51 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 187 人无合著聚类可写，沿 expand51 口径据图内 `advisor_edges` 写师承记录：仅学生端 177 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 9 人（「指导过 N 名学生（学位机构包括 …）」；其中图内学位机构缺失者 0 人）、两端皆有 1 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 14 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 173 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand51 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand51 验证：在当前 graph 上按同口径重选（排除 `bios_expand51.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 2,224 人（原批 2,093 人，其中论文 ≥1 篇者 70 人、原批 37 人，差为 expand51 合并提交 b84807e 的 graph 变化（pool54 论文 +33 篇、师承边 +100 条、简介 +220 条等，新论文作者与新诨号 stub 入池）），前 220 与原批共同 116 人（仅复现多 Aatmesh Shrivastava, Adam Julian Richardson, Adam Klaptocz, Adrian Petcu, Adrien Briod, Aleksei Triastcyn, Alexandru Eugen Ichim, Anastasia Tkach, Andrea Maesani, Andreas Margelisch, Antoine Beyeler, Beat Liver, Boi Faltings, Brammert Ottens, Carine Rognon, Carlos Eisenberg, Charalampos Vourtsis, Chengru Gu, Christian Frei, Claudio Lottaz, Claudio Mattiussi, Cristian Cassella, Daniel Marbach, Daniel Roggen, Dario Floreano, Davide Zappetti, Diego Matteo Antognini, Diptashree Das, Duygu Ceylan, Enrica Soria, Enrico Ajanic, Eric Sauthier, Esther Gelle, Fabian Schilling, Fei Mi, Florent Frédéric Garcin, Francesco Restuccia, Goran Radanovic, Honggang Liu, Hussein M. E. Hussein, Ion Constantinescu, James Roberts, Jamila Sam, Jean-Christophe Zufferey, Joseba Urzelai, Julien Lecoeur, Jun Shintake, Jürg Markus Germann, Keng Chen, Li Pu, Ljubomir Rokvic, Luca Petruzzi, Ludek Cigler, Ludovic Daler, Mahmoud A. A. Ibrahim, Maja Varga, Marc Torrens Arnal, Mario Moacir Deuss, Marius-Calin Silaghi, Mark Pauly, Markus Waibel, Matteo Macchini, Matteo Rinaldi, Mengting Yan, Meysam Basiri, Michal Karol Dobrzynski, Michele Vidulis, Min Zeng, Mina Konakovic, Minghan Liu, Mirko Kovac, Mohammad Askari, Monika Lundell, Monique Calisti, Mototaka Suzuki, Naman Goel, Ngoc Minh Dang, Nicolas Dousse, Nicoleta Neagu, Nikita Mirchandani, Panayiotis Danassis, Paolo Viappiani, Paul David Dütting, Paul-Arthur Dreyfus, Pawel Lichocki, Peter Dürr, Qianlan Hu, Qijun Li, Robert Carl Nikolai Pilawa-Podgurski, Ronald Hulfachor, Safaa Abdelfattah, Shenwu Zhu, Shiwei Yan, Shiyuan Liu, Tianyue Fu, Xiong Xiong, Xuefei Li, Yicheng Zhu, Yifan Xing, Yu-Rui Chen, Yun-Wen Chen, Yuqing Zhang, Zefu Zhao, Zitao Liao、原批多 Polly Preventza, Prabal Dutta, Prabhakar L. Ragde, Prabir Saha, Pradeep R. Nair, Pradyumna Ayyalasomayajula, Prakash Krishnan, Prakash Thoppay Egambaram, Pramod Murali, Pramod Viswanath, Pranav Dhananjay Kulkarni, Pranav N. Ashar, Pranith Reddy Byreddy, Prasad Raghavendra, Prasenjit Dey, Prashanth Mohan, Pratap S. Khedkar, Prateek Saxena, Pratik Ashvin Patel, Pratik Brahma, Pratul Srinivasan, Pratyush Mishra, Praveen K. Murthy, Pravin P. Varaiya, Pravin Varaiya, Premal Buch, Preslav Ivanov Nakov, Pulkit Agrawal, Pulkit Grover, Puneet Sharma, Pushkar Prakash Joshi, Puyang Cai, Qaiser Nehal, Qian Ying Tang, Qian Zhao, Qiang Lu, Qiang Ma, Qianyi Zhang, Qianyun Lu, Qie Hu, Qifan Pu, Qijing Huang, Qilin Li, Qiming Tang, Qing He, Qing Ji, QingQing Liang, Qingguo Liu, Qingnan Yu, Qinke Wang, Qintao Zhang, Qiuling Zhu, Qiutong Jin, Qiyang Li, Quat Thuong Vu, Quentin Jean-Marie Armand Guesnay, Quincy Huynh, Quinn Burlingame, Qunyou Liu, R. David Middlebrook, Raanan Ariel Miller, Raaz Dwivedi, Rabab A. K. Kreidieh, Rabeeh Karimi Mahabadi, Rabin Krushnachandra Patra, Rachel Lawrence, Radhakrishna Achanta, Radhika Gowaikar, Radhika Mittal, Radu Ioan Stoica, Radu Zlatanovici, Raf Roovers, Raf Schoofs, Rafael Alonso, Rafael Dutra, Rafael Fried, Rafael Frongillo, Rafael H. Saavedra-Barrera, Rafael Medina Morillas, Rafael Pous, Rafah El-Khatib, Raffaele Capoccia, Raffaello D'Andrea, Raghavendra Kulkarni, Rahul C. Shah, Rahul Iyer, Rahul Jain, Rahul Shukla, Rahul Tandra, Raisul Islam, Raja R. Kadiyala, Rajai Nasser, Rajan Arora, Rajaram Ramesh, Rajarshi Gupta, Rajeev Jayaraman, Rajeev K. Ranjan, Rajeev Motwani, Rajeev Murgai, Rajeevan Amirtharajah, Rajesh Nishtala, Rajib Bhattacharjea, Rajib Rahman, Rajiv Movva，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 696 个单元格逐字一致 696 个，差异 0 行（按列：无），生成逻辑与 expand51 逐字复现一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 19、rf 10、digital 16、rfic 10、eda 11、device 16、power 16、adc 1、serdes 0、pll 0、trx 0、rfid 0；另 173 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 16 人直接采用（stub 14 人按图内序，论文作者 2 人按 topics 顺序重排）；`fields` 为空的论文作者 31 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 0 人），截取前 4 个。

## 校验结果（2027-01-02 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand51.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 47 人全部在十二领域内、每人 1–4 个；留空 173 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 51–177 字。
