# 简介扩围 expand50（bios_expand50.csv）

日期：2027-01-01。产物：`data/bios_expand50.csv`（220 条），本说明 `docs/expand50-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD b40d6a1、当前 `data/graph.json`；本轮 expand50 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 2,182 人（其中论文 ≥1 篇者 11 人、0 篇者 2,171 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Wantong Li（3 篇，weighted 24.0）；第 220 名 Piyush Srivastava（0 篇，weighted 0）；第 221 名 Po-Jui Chen（0 篇，weighted 0）未入选。
- 前 220 论文数分布：3 篇 4 人、2 篇 7 人、0 篇 209 人。本批构成：论文作者 11 人，0 篇师承端点（stub）209 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand49 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 11 人沿 expand49 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 209 人无合著聚类可写，沿 expand49 口径据图内 `advisor_edges` 写师承记录：仅学生端 199 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 9 人（「指导过 N 名学生（学位机构包括 …）」；其中图内学位机构缺失者 0 人）、两端皆有 1 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 22 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 187 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand49 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand49 验证：在当前 graph 上按同口径重选（排除 `bios_expand49.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 2,402 人（原批 2,292 人，其中论文 ≥1 篇者 40 人、原批 29 人，差为 expand49 合并提交 b40d6a1 的 graph 变化（pool52 论文 +13 篇、师承边 +100 条、简介 +220 条等，新论文作者与新诨号 stub 入池）），前 220 与原批共同 135 人（仅复现多 Ahmet Alacaoglu, Alejandro Borja Block, Ali Kavis, Alp Yurtsever, Ana Martins, Anastasios Kyrillidis, Andrea Franco, Andrea Tomasi, Andreas Schmocker, Andrej Janchevski, Arttu Tuomiranta, Babak Rahmani, Baran Gözcü, Buse Unlu, Bénédicte Demaurex, Ce Shen, Chiara Bonati, Christophe Ballif, Chuan Li, Corey Hu, Damien Loterie, Deniz Türkay, Dino Carpentras, Ebrar Özkalay, Edgar Emilio Morales Delgado, Eleonora Annigoni, Elias Abad Rocamora, Enrico Chinello, Ezgi Genç, Fabian Latorre, Fei You, Florent Sahli, Georgia Konstantinou, Geraldo Pradipta, Gizem Nogay, Grégory Bugnon, Hengyu Li, Hongwu Jiang, Hugo James André Quest, Igor Krawczuk, Ilija Bogunovic, Ilker Oguz, Jan Krizek, Janina Löffler, Jean Cattin, Jiayan Wu, Johannes Peter Seif, Jonas Geissbühler, Jordan Holweger, Jorge Madrid Wolff, Josua Andreas Stückelberger, Julie Dreon, Julien Hurni, Jérémie Werner, Karin Söderström, Kerem Artuk, Laura Ding, Laurie-Lou Senaud, Leello Tadesse Dadi, Leo Hsieh Jih-Liang Hsieh, Lionel Bloch, Lorenzo Fanni, Luca Antognini, Luca Gnocchi, Luca Viano, Manon Rostykus, Maria Isabel Alvarez Castaño, Marina Dorokhova, Marine Cauz, Mario Lehmann, Marion Dussouillez, Marwa El Halabi, Mathieu Boccard, Mehmet Fatih Sahin, Michael Stuckelberger, Mustafa Yildirim, Niyazi Ulas Dinç, Noémie Jeannin, Olatz Arriaga, Oriane Poupart, Oscar Esteban Rucavado Leandro, Shanshi Huang, Tian Yang, Wantong Li, Yanqing Zhang、原批多 Ovidiu Sebastian Mara, Owen Jong, Owen Miller, Owen Ryan, Ozalp Babaoglu, Ozan Dogan Gurbuz, Ozgur Inac, P. Venkata Rangan, Pablo Paredes, Padhraic Smyth, Padmanava Sen, Padmini Gopalakrishnan, Pai-Ying Liao, Palak Bhushan, Palghat P. Vaidyanathan, Pallavi Joshi, Panagiotis Konstantopoulos, Pankaj Kalra, Pankaj Sharma, Panna Felsen, Pantas Sutardja, Pantelis G. Tsoucas, Pao-Chuan Shih, Paolo Ienne, Paolo Prandoni, Paolo Ricco, Paramartha Indirayanti, Paras Jain, Parastoo Nikaeen, Parham Noorzad, Paria Rashidinejad, Pariborz Jahanian, Parijat Sengupta, Parker Ryan Wray, Parsa Mahmoudieh, Partha Chakraborty, Parvez Ahammad, Pascal Andreas Meinerzhagen, Pascal Meier, Pasin Manurangsi, Pat L. Gordon, Pat Virtue, Patric Hagmann, Patricia D. Daniels, Patrick Anthony McGovern, Patrick Bourke, Patrick C. McGeer, Patrick Gerard O'Regan, Patrick Goley, Patrick Graf, Patrick J. Harshman, Patrick Joseph Flaherty, Patrick Madden, Patrick Pannuto, Patrick Randolph Eaton, Patrick S. Riehl, Patrick Vandewalle, Patrick Xiao, Pau-Ling Chen, Paul B. Horton II, Paul Birkmeyer, Paul C. de Dood, Paul C.-M. Chang, Paul Chen, Paul Christiano, Paul David Friedberg, Paul E. Debevec, Paul E. Haskell, Paul E. Jacobs, Paul E. Landman, Paul Frank Genachte, Paul Frederick Hawley, Paul George Thiene Jr., Paul Gosselin, Paul H. Griffith, Paul Henry Milenkovic, Paul I. Hagouel, Paul J. Draxler, Paul J. Hurst, Paul J.-S. Hung, Paul Liu, Paul M. Aoki, Paul Mark Hansen, Paul N. Hilfinger, Paul Pearce，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 810 个单元格逐字一致 810 个，差异 0 行（按列：无），生成逻辑与 expand49 逐字复现一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 16、rf 7、digital 8、rfic 7、eda 5、device 3、power 3、adc 6、serdes 1、pll 0、trx 3、rfid 0；另 187 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 22 人直接采用（stub 22 人按图内序，论文作者 0 人按 topics 顺序重排）；`fields` 为空的论文作者 11 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 0 人），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand49.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 33 人全部在十二领域内、每人 1–4 个；留空 187 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 55–238 字。
