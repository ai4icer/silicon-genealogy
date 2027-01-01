# 简介扩围 expand57（bios_expand57.csv）

日期：2027-01-02。产物：`data/bios_expand57.csv`（220 条），本说明 `docs/expand57-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD b2dc7f6、当前 `data/graph.json`；本轮 expand57 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 1,460 人（其中论文 ≥1 篇者 25 人、0 篇者 1,435 人）。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Huichu Liu（4 篇，weighted 17.5）；第 220 名 Siqi Liu（0 篇，weighted 0）；第 221 名 Sirma Orguc（0 篇，weighted 0）未入选。
- 前 220 论文数分布：4 篇 2 人、3 篇 7 人、2 篇 14 人、1 篇 2 人、0 篇 195 人。本批构成：论文作者 25 人，0 篇师承端点（stub）195 人——后者图内无论文/主题/合著记录，只有师承边与诨号，写法见下。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand56 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 25 人沿 expand52 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。`field_suggest` 仅图内 `fields` 标签者填，其余留空不推断。

0 篇师承端点 195 人无合著聚类可写，沿 expand56 口径据图内 `advisor_edges` 写师承记录：仅学生端 192 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 3 人（「指导过 N 名学生（学位机构包括 …）」；其中图内学位机构缺失者 0 人）、两端皆有 0 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 14 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 181 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（图内无任何领域证据，同 expand56 口径；合并时空值不覆盖既有标签）。

未用 Magpie：本批为确定性脚本生成（图内师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先复现 expand56 验证：在当前 graph 上按同口径重选（排除 `bios_expand56.csv`、其 220 人不计合并后回填的 `bio_zh` 与主表已有姓名），候选 1,680 人（复现池中论文 ≥1 篇者 50 人、0 篇者 1,630 人），前 220 与原批共同 107 人（仅复现多 113 人、原批多 113 人，系 expand56 合并后 graph 变化带入的新入池者排序靠前、挤出原批尾部）；共同者 642 个单元格逐字一致 639 个，差异 1 行（Julia Catharina Cajan；按列 {'bio_zh': 1, 'bio_en': 1, 'evidence_note': 1}），生成逻辑与 expand56 复现一致。差异行如有，系合并后 graph 变化所致，非生成逻辑变化。

## 领域分布（field_suggest 计数，一人可多标）

analog 2、rf 1、digital 2、rfic 0、eda 1、device 3、power 1、adc 0、serdes 2、pll 0、trx 2、rfid 0；另 206 人留空（图内无领域标签，见上）。非空者每人 1–1 个，取值限于十二领域。图内 `fields` 已有者 14 人直接采用（按图内序）；`field_suggest` 仅图内 `fields` 标签者填，其余留空不推断。

## 校验结果（2027-01-02 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand56.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（stub 含 0 篇与师承边条数）；bio 全含「现职…未核」声明，stub 全含「图内无论文记录」。
- `field_suggest` 非空 14 人全部在十二领域内；留空 206 人均为图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 55–229 字。
