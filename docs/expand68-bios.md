# 简介扩围 expand68（bios_expand68.csv）

日期：2027-01-02。产物：`bios_expand68.csv`（220 条），本说明 `expand68-bios.md`。
本批仅产出待合并文件：未改 repo 既有文件（未追加 `data/bios.csv`、未改 graph/site、未 build、未 commit），合并由主线执行。
基线：仓库 HEAD 6704f4a（expand67 已合并）、当前 `data/graph.json`（导师端点实测 727 人、缺简介 3 人）；并行批次合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 517 人（论文 ≥2 篇 41 人、1 篇 1 人、0 篇 475 人；其中导师端点 3 人）。
- 本批按任务口径分层取 220（导师端点最优先）：
  1. 导师端点无简介 3 人：图内学生数降序、姓名升序兜底（候选池导师端点全数入选；本批后导师端点简介 727/727）；
  2. 论文 ≥2 篇（非导师端点）41 人：`paper_count` 降序、`weighted.score` 降序次序、姓名升序兜底；
  3. 学生端点（论文 <2 篇、无导师边）176 人：姓名升序补足（池内 473 人，取 Ahmad Ajdar Zadeh Oskouei 至 Yashesh A. Shroff；下一名 Yasir Mahmood Qureshi 未入选）。
- 前 220 论文数分布：15 篇 1 人、5 篇 5 人、4 篇 1 人、3 篇 7 人、2 篇 27 人、1 篇 1 人、0 篇 178 人。构成：论文作者 41 人，0 篇师承端点 178 人（仅导师端 3 人、两端皆有 0 人、仅学生端 175 人），另 1 篇学生端点 1 人（见下）。本批后候选池余 297 人。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（同 expand60–67 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

论文作者 41 人沿 expand52 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；`evidence_note` 标注图内论文数与年份。

0 篇师承端点 178 人据图内 `advisor_edges` 写师承记录：仅学生端 175 人（「图内师承记录显示师从 X（学位机构，年份，博士/硕士/共同指导/博士后记录）（现职机构与头衔未核）。图内无论文记录；…」，多导师按导师姓名升序）、仅导师端 3 人（「指导过 N 名学生（学位机构包括 …）」，学位机构缺失者 0 人）、两端皆有 0 人（两句合并）；英文同义。`evidence_note` 标注 0 篇论文、无合著记录与师承边条数。学位机构/年份只作师承记录陈述，不升级为现职断言。其中图内有 `fields` 标签者 25 人，方向据标签写「研究方向据图内领域标签包括 …」；无标签者 153 人写「研究方向图内未标注」，且 `field_suggest` 留空不推断（合并时空值不覆盖既有标签）。

1 篇学生端点 1 人（Xin Lu）为本批与 expand67 的口径差异点：其图内师承记录（EPFL，2016 年博士）与另有 1 篇 2024 年论文记录是否同一人未确认（同名合并存疑），故简介只写师承记录、不写「图内无论文记录」、不把论文方向并入简介，`evidence_note` 明示存疑，`field_suggest` 留空。

未用 Magpie：本批为确定性脚本生成（图内合著聚类/师承边归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成脚本存私有目录（不进公开仓），只读 repo 既有文件、仅写本批 CSV。

## 领域分布（field_suggest 计数，一人可多标）

analog 2、rf 0、digital 1、rfic 1、eda 7、device 6、power 7、adc 0、serdes 0、pll 0、trx 1、rfid 0；另 195 人留空（图内无领域标签）。非空者每人 4 个以内，取值限于十二领域。`field_suggest` 仅图内 `fields` 标签者填，其余留空不推断。

## 校验结果（2027-01-02 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand67.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220，全部在 `nicknames.csv` 内。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注（stub 含 0 篇与师承边条数）；bio 全含「现职机构与头衔未核」/「not verified」声明，0 篇 stub 178 条全含「图内无论文记录」，1 篇学生端点 1 条按存疑口径处理（见上）。
- `field_suggest` 非空 25 人全部在十二领域内；留空 195 人均为图内无 `fields` 者，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 53–195 字。
- repo 既有文件未改动（仅新增本批两产物，未 build/commit/push；并行批次的未跟踪文件未触碰）。
