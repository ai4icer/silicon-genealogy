# 简介扩围 expand37（bios_expand37.csv）

日期：2027-01-01。产物：`data/bios_expand37.csv`（220 条），本说明 `docs/expand37-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD d1c6cb9、当前 `data/graph.json`；本轮 expand37 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 3,297 人（其中论文 ≥1 篇者 34 人、0 篇者 3,263 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Shuhei Amakawa（7 篇，weighted 20.3）；第 220 名 Jian Ren（0 篇，weighted 0）；第 221 名 Jian Xu（0 篇，weighted 0）未入选。
- 前 220 论文数分布：7 篇 1 人、6 篇 1 人、5 篇 1 人、3 篇 7 人、2 篇 20 人、1 篇 4 人、0 篇 186 人。本批构成：论文作者 34 人，0 篇师承端点（stub）186 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand36 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 34 人沿 expand36 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 186 人无合著聚类可写，沿 expand36 口径据图内 `advisor_edges` 写师承记录：仅学生端 172 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 13 人（「指导过 N 名学生（学位机构包括 …）」）、两端皆有 1 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 36 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 150 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand36 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand36 验证：在当前 graph 上按同口径重选（排除 `bios_expand36.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 3,517 人（原批 3,380 人，差为合并后 graph 变化：新诨号 stub 入池与论文池增补等），前 220 与原批共同 151 人（仅复现多 Shuhei Amakawa, Takeshi Yoshida, Kyoya Takano, Jihwan Kim, Sandipan Kundu, I-Fang Lo, Yu-Ting Hung, Yutao Liu, Kunio Sakakibara, Satoru Tanoi, Chia-Hsi Fang, Mao-Ling Chiu, Jun-Yu Yang, Yung-Chuan Su, Hye-Jung Kwon, Chuan-chang Liu, Yu-Wei Huang, Dror Lazar, Kuan-Dar Chen, Matthew Beach, Naoya Toshida, Shan-Chih Tsou, Shon-Hang Wen, Shuan Yang, Seung-Jun Bae, Stephen Kim, Satoshi Miura, Shunichi Kubo, Yohtaro Umeda, Chung-Hung Chen, Stephen T. Kim, Hui Jin, Rajeev Dokania, Chao Han, Aamod Dinkar Khandekar, Ahmed Douik, Ali Vakili, Amir Farajidana, Amr Mohamed Mohsen, Babak Hassibi, Barry E. Ambrose, Bruce Hoeneisen-Frost, Carver A. Mead, Chaitanya Kumar Rao, Changhuei Yang, Charles Marion Higgins, Cheng Shen, Chi-chao Chao, Christopher J. Diorio, Christos Thrampoulidis, Cynthia Evors Daniell, Cédric Jean Paul Florens, David S. Babcock, Donald Lloyd Watts, Edward Haojiang Zhou, Edwin Soedarmadji, Ehsan Abbasi, Eric Etienne Majani, Eunice Michelle Chua Cua, Fariborz Salehi, Gamze Erten Salam, Gavin B. Horn, George Wladimir Lewicki, Gerhard Hans Parker, Guoan Zheng, Haowen Zhou, Hayit Greenspan, Hikmet Yildiz, Ivan M. Onyszchuk、原批多 Ivan da Costa Marques, Ivy P.-S. Hsu, J. F. Witte, J. Maah-Sango, J. Mark Noworolski, J.D. Zamfirescu-Pereira, JD Co-Reyes, Jack A. Byers, Jack C.-Y. Lee, Jack Gallant, Jack H. Kurzweil, Jack W. Carlyle, Jack W. Judy, Jack Wing, Jack Yaung, Jacob Abernethy, Jacob Andreas, Jacob Benjamin Sendowski, Jacob Burnim, Jacob K. White, Jacob Minz, Jacob P. Morgenstein, Jacob R. Lorch, Jacob Schodowski, Jacob Sporrer, Jacob Steinhardt, Jad Rizk, Jae Sang Lee, Jae Yeon (Claire) Baek, Jae-Woo Choi, Jae-seok Yang, Jaehyuk Choi, Jaein Jeong, Jaewon Jang, Jaewon Nam, Jagesh V. Sanghavi, Jagmohan Singh, Jai P. Verma, Jaideep Srivastava, Jaiden Fairoze, Jaijeet Roychowdhury, Jaijeet S. Roychowdhury, Jaime Fernandez-Fisac, Jaimie Swartz, Jake Sadie, Jakob Johannes van Zyl, Jakub T. Kedzierski, Jalal Naghsh Nilchi, Jamal Tuqan, James A. Hauge, James A. Steppe, James A. Wilmore, James Adam Cataldo, James Andrews, James Balfour, James Bartusek, James C. Kemp, James C. Mayfield, James C. Pope, James C.-S. Yee, James Chen, James Conragan, James Cook, James Cooper, James D. Burnett, James D. Ma, James Dalton, James Demmel, James E. Chung，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 906 个单元格逐字一致 906 个，差异 0 行（按列：无），生成逻辑与 expand36 逐字复现一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 23、rf 20、digital 4、rfic 18、eda 7、device 11、power 6、adc 0、serdes 7、pll 9、trx 4、rfid 0；另 150 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 38 人直接采用（stub 36 人按图内序，论文作者 2 人按 topics 顺序重排）；`fields` 为空的论文作者 32 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 0 人），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand36.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 70 人全部在十二领域内、每人 1–4 个；留空 150 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 55–176 字。
