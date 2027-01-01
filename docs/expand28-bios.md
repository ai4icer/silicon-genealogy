# 简介扩围 expand28（bios_expand28.csv）

日期：2027-01-01。产物：`data/bios_expand28.csv`（220 条），本说明 `docs/expand28-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD 4285360、当前 `data/graph.json`；本轮 expand28 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 3,963 人（其中论文 ≥1 篇者 35 人、0 篇者 3,928 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Magali De Matos（7 篇，weighted 17.2）；第 220 名 Brian Towles（0 篇，weighted 0）；第 221 名 Brian V. Mirtich（0 篇，weighted 0）未入选。
- 前 220 论文数分布：7 篇 1 人、6 篇 1 人、5 篇 2 人、4 篇 4 人、3 篇 10 人、2 篇 17 人、0 篇 185 人。本批以 0 篇层为主：论文作者 35 人，0 篇师承端点（stub）185 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand27 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 35 人沿 expand27 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。图内有单一论文署名机构且长度适中（≤70 字符）者 0 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。图内 topics 为空者 0 人，无标题关键词回退。

0 篇师承端点 185 人无合著聚类可写，沿 expand27 口径据图内 `advisor_edges` 写师承记录：仅学生端 178 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导记录）（现职机构与头衔未核）。图内无论文记录；…」）、仅导师端 6 人（「指导过 N 名学生（学位机构包括 …）」）、两端皆有 1 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 51 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 134 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand27 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand27 验证：在当前 graph 上按同口径重选（排除 `bios_expand27.csv`、其 220 人不计合并后回填的 `bio_zh`），候选 4,183 人（原批 4,048 人，差为合并后 graph 变化：新诨号 stub 入池与论文池增补等），前 220 与原批共同 178 人（仅复现多 Alan S. Pine, Alfredo De Goyeneche Macaya, Ali Bahraman, Amiram Yehudai, Amnon Yariv, An H. Nguyen, Andreas Kaiser, Angjoo Kanazawa, Anirban Sarkar, Antoine Frappé, Benoit Larras, Changting Pi, Chechun Kuo, Dae-Young Yoon, David Gaidioz, Dominique Bousquet, Eric Kerhervé, Gregory Cooke, Guillaume Tochou, Gwennaël Diverrez, Hongkun Li, Jan Rabaey, Jiacheng Xie, Lei Zhao, Magali De Matos, Manuel J. Barragan, Mohamed Khalil Bouchoucha, Naftali Weiss, Pascal Urard, Peter Schvan, Qiao Leng, Qingxian Li, Raphael Gras, Robin Benarrouch, Samrat Dey, Sebastien Marchal, Soufiane Mourrane, Sylvain Biard, Sylvain Bourdel, Sylvain Clerc, Venumadhav Bhagavatula, Yann Deval、原批多 Arash Hazeghi, Arash Jamshidi, Arathi Ramani, Aravind Appasamy, Aravind Prasad Heragu Singaiyengar, Aravind Srinivas Lakshminarayanan, Archana Sulochana Ganapathi, Archana Tankasala, Archibald L. Cobbs, Archie F. Lachner, Arel Lee Cordero, Ari Juels, Ari Klein, Ari Y. Valero-Lopez, Aria Delier Haghighi, Arianna Coccia, Ariel Jacob Kleiner, Ariel Rabkin, Aristotle Arapostathis, Arjun Singh, Arka Bhattacharya, Arkadeb Ghosal, Arlene A. Cole, Arlindo M. Limede de Oliveira, Arlo Faria, Armin Askari, Arnab Nilim, Arnold Paige, Arnold R. Feldman, Arnout Beckers, Aroutin Khachaturian, Arpit Gupta, Arsalan Tavakoli, Arthur Abnous, Arthur I. Cohen, Artin Der Minassians, Artur Lewinski, Arun Ganesh, Arun Sridhar Natarajan, Arvind Krishnamurthy, Arvind Srinivasan, Arvind Srivastav，系合并后新入池者——新增论文作者与新诨号 stub——排序靠前、挤出原批尾部）；共同者 1068 个单元格逐字一致 1068 个，差异 0 行（按列：无），生成逻辑与 expand27 逐字复现一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 35、rf 23、digital 16、rfic 23、eda 13、device 7、power 9、adc 4、serdes 1、pll 12、trx 6、rfid 1；另 134 人留空（0 篇且图内无领域标签，见上）。非空者每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 51 人直接采用（本批均为 stub，按图内序；论文作者若有则按 topics 顺序重排）；`fields` 为空的论文作者 35 人由 topics 派生：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批论文作者命中 0 人），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand27.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（论文作者含论文数与年份，stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 86 人全部在十二领域内、每人 1–4 个；留空 134 人均为 0 篇且图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 47–179 字。
