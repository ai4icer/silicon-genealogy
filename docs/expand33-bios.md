# 简介扩围 expand33（bios_expand33.csv）

日期：2027-01-01。产物：`data/bios_expand33.csv`（220 条），本说明 `docs/expand33-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD e443ca1、当前 `data/graph.json`；本轮 expand33 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 3,650 人（其中论文 ≥1 篇者 28 人、0 篇者 3,622 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Haram Ju（6 篇，weighted 27.1）；第 220 名 Fei Lu（0 篇，weighted 0）；第 221 名 Feifei Lian（0 篇，weighted 0）未入选。
- 前 220 论文数分布：6 篇 1 人、3 篇 3 人、2 篇 24 人、0 篇 192 人。本批构成：论文作者 28 人，0 篇师承端点（stub）192 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand32 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 28 人沿 expand32 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 192 人无合著聚类可写，沿 expand32 口径据图内 `advisor_edges` 写师承记录：仅学生端 182 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导记录）（现职机构与头衔未核）。图内无论文记录；…」）、仅导师端 9 人（「指导过 N 名学生（学位机构包括 …）」）、两端皆有 1 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 43 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 149 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand32 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand32 验证：在当前 graph 上按同口径重选（排除 `bios_expand32.csv`、其 220 人不计合并后回填的 `bio_zh`），候选 3,870 人（原批 3,752 人，差为合并后 graph 变化：新诨号 stub 入池与论文池增补等），前 220 与原批共同 160 人（仅复现多 Adam Garnet Kirk, Adam Wade Bargteil, Alan J. Smith, Alex Khodaverdian, Alexander Pan, Ali Kiaei, Ali Shirali, Ali Sinan Koksal, Allan J. Lichtenberg, Allon Wagner, Almudena P. Konrad, Alyssa Morrow, Amar S. Chaudhary, Anand Bhaskar, Andrew Chan, Ansh Nagda, Anthony D. Joseph, Batuhan Sutbas, Bear Xiong, Ben Y. Zhao, Benjamin Weitz, Bernd Meinerzhagen, Blaine Nelson, Blake P. Wood, Bongkoo Kang, Brian Christopher Smith, Bryan Eric Feldman, Charles W. Hartman, Chen Shen, Chloe Hsu, Christopher J. Hegarty, Dana Weinstein, David Bruns-Smith, David Buhl, David T. Tuma, Devin Petersohn, Erwin Hardeveld, Falk Korndorfer, Gerhard Kahmen, Haram Ju, Heekang Son, Jan Wessel, Jiaming Piao, Junghwan Yoo, Jungsoo Kim, Maciej Kucharski, Mohamed Hussein Eissa, Mohammed Abdulaziz, Pallavi Paliwal, Qing Liu, Ran Bu, Robin Lohuis, Ryan Smith, Tony Påhlsson, Udit Rawat, Wael Abdullah Ahmad, Yanbo He, Yannick Wenger, Yufeng Liu, Zhijie Yang、原批多 Dingcheng Yang, Dipjyoti Das, Divya Lalitha Ramachandran, Dmitry Berenson, Do Yeon Yoon, Domenico Ferrari, Dominic Labanowski, Dominique G. Decavèle, Dominique Python, Don C. Deno, Donald Chai, Donald P. Clements, Donald R. Deuel, Dong Seup Lee, Dong Yin, Donggun Park, Donggyu Kim, Donghyun Jin, Donghyun Kim, Donghyun Seo, Dongjin Lee, Dongkyung Park, Dongqi Zheng, Donovan L. Moorehead, Dorothy Setliff, Dorsa Sadigh, Doug Adams, Doug Noll, Doug Tygar, Douglas Holberg, Douglas Michael Densmore, Douglas N. Green, Douglas R. Grundman, Douglas S. Greer, Dov Frohman-Bentchkowsky, Dragan R. Petrovic, Drew S. Roselli, Dror Weitz, Druv Pai, Du Jiale, Duane Howard, Duke Lee, Duo Ding, Duona Luo, Dusan Stepanovic, Dustin Dunwell, Duygu Kuzum, Dylan F. Williams, Dylan Hadfield-Menell, Earl T. Cohen, Echere Iroaga, Edgar J. Lobaton, Edgar Solomonik, Edita Tejnil, Edouard L. Servan-Schreiber, Eduardo Pelegri-Llopart, Edward A. Keehr, Edward A. Lee, Edward C. Lin, Edward J. Nicolson，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 960 个单元格逐字一致 944 个，差异 8 行（按列：bio_en 4、bio_zh 4、evidence_note 8）（Yangtao Dong、Chenyang Li、Minkyo Shim、Kwang-Hoon Lee、Peter Nygren、Byungjun Kang、Seungha Roh、David Wu，均系合并后 graph 数据变化（论文池/师承边增补改变图内论文数、年份或师承记录）所致，非生成逻辑变化）。

## 领域分布（field_suggest 计数，一人可多标）

analog 4、rf 23、digital 6、rfic 19、eda 10、device 10、power 9、adc 2、serdes 2、pll 11、trx 8、rfid 0；另 149 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 43 人直接采用（stub 43 人按图内序，论文作者 0 人按 topics 顺序重排）；`fields` 为空的论文作者 28 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 1 人（Ali Kiaei）），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand32.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 71 人全部在十二领域内、每人 1–4 个；留空 149 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 57–241 字。
