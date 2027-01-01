# 简介扩围 expand32（bios_expand32.csv）

日期：2027-01-01。产物：`data/bios_expand32.csv`（220 条），本说明 `docs/expand32-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD 4b13fb1、当前 `data/graph.json`；本轮 expand32 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 3,752 人（其中论文 ≥1 篇者 66 人、0 篇者 3,686 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Kahyun Kim（11 篇，weighted 47.2）；第 220 名 Edward J. Nicolson（0 篇，weighted 0）；第 221 名 Edward J. Wiest（0 篇，weighted 0）未入选。
- 前 220 论文数分布：11 篇 1 人、10 篇 1 人、8 篇 1 人、7 篇 3 人、6 篇 3 人、5 篇 5 人、4 篇 9 人、3 篇 12 人、2 篇 31 人、0 篇 154 人。本批构成：论文作者 66 人，0 篇师承端点（stub）154 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand31 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 66 人沿 expand31 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 10 人（Yangtao Dong、Yoonho Song、Mattias Palm、Sheng-Yun Hsu、Erik Säll、Martin Anderson、My-Chien Yee、Peter Nygren、Robert Hägglund、Roland Strandberg），bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 154 人无合著聚类可写，沿 expand31 口径据图内 `advisor_edges` 写师承记录：仅学生端 143 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导记录）（现职机构与头衔未核）。图内无论文记录；…」）、仅导师端 9 人（「指导过 N 名学生（学位机构包括 …）」）、两端皆有 2 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 44 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 110 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand31 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand31 验证：在当前 graph 上按同口径重选（排除 `bios_expand31.csv`、其 220 人不计合并后回填的 `bio_zh`），候选 3,972 人（原批 3,819 人，差为合并后 graph 变化：新诨号 stub 入池与论文池增补等），前 220 与原批共同 163 人（仅复现多 Ao Zhou, Chenyang Li, Chuan-Tung Lin, Chun Lee, Daeho Yun, Daehoon Na, Dewei Wang, Dongsoo Lee, Eonhui Lee, Erik Säll, Giyeong Heo, Gokul Krishnan, Ha-Jung Park, Haengbeom Shin, Hanseok Kim, Hyeri Roh, Hyun-Seok Choi, Hyunjun Park, Jaekwang Yun, Jaeyoon Kim, Jeongeun Song, Jia Park, Jihee Kim, Jin-Seok Heo, Jiwon Shin, Jooyeol Rhee, Jun-Eun Park, Jung-Hun Park, Jung-Woo Sull, Jusung Lee, Kahyun Kim, Kwang-Hoon Lee, Kyungmin Baek, Martin Anderson, Mattias Palm, Minkyo Shim, Minsu Park, My-Chien Yee, Nasser Kurd, Paul Xuanyuanliang Huang, Peter Nygren, Phil Knag, Robert Hägglund, Sanghyuk Seo, Sheng-Yun Hsu, Shin-Hyun Jeong, Soyeong Shin, Srinath Ramaswamy, Taehoon Kim, Woonghee Lee, Xiaoying Wang, Yangtao Dong, Yong-Un Jeong, Yoona Lee, Yoonho Song, Young-Ha Hwang, Yunhee Lee、原批多 Alexei M. Marakhtanov, Alfred V. Otieno, Alp Sipahigil, Amy E. Wendt, Andre J. Rault, Andreas F. Neyer, Andrii Sokolov, Angela S.-W. Chuang, Arthur R. Bergen, Arto V. Nurmikko, Barbara J. Grosz, Behram H. Bharucha, Bernard L. Peuto, Bor-Long M. Twu, Carlos J. Tavora, Caroline Lemieux, Chakravarthi V. Ravi, Chang Seo Park, Charles Hong, Charles V. Shank, Chen-Ching Liu, Chenjie Gu, Chingchi Yao, Chunxu Su, David J. Redmond, Faxin Jin, Heng-Shuang Zhang, Hengrui Zhang, Hongying Wang, Huantao Duan, Jian Zhu, Meng Wu, Mengjiao Xiang, Ming Du, Panagiotis Giounanlis, Peng Zhan, Qianyu Chen, Qiushuang Li, Shichuang Zhang, Tao Wu, TianTian Bai, Wei Wei, Wenbao Han, Xianhe Liu, Xiaowu Gong, Xihui Yuan, Xinxin Yu, Xinyuan Feng, Yanni Zhang, Yian Ding, Yingyi Lei, Yiru Yan, Yu-Chen Liu, Yuanbo Du, Yuanhang Zhang, Yufei Xing, Zhengxing Zhang，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 978 个单元格逐字一致 978 个，差异 0 行（按列：无），生成逻辑与 expand31 逐字复现一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 35、rf 22、digital 13、rfic 21、eda 21、device 15、power 21、adc 1、serdes 33、pll 16、trx 2、rfid 0；另 110 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 44 人直接采用（stub 44 人按图内序，论文作者 0 人按 topics 顺序重排）；`fields` 为空的论文作者 66 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 4 人（Jihee Kim、Yoonho Song、Jiwon Shin、Sheng-Yun Hsu）），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand31.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 110 人全部在十二领域内、每人 1–4 个；留空 110 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 53–233 字。
