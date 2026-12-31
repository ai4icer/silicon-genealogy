# 简介扩围 expand15（bios_expand15.csv）

日期：2026-12-31。产物：`data/bios_expand15.csv`（220 条），本说明 `docs/expand15-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD c4bc301、当前 `data/graph.json`；本轮并行 pool18/advisor 等批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 5,008 人。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Ruitao Wang（21 篇，weighted 66.3）；第 220 名 Heyi Sun（2 篇，weighted 10.5）；第 221 名 Jesse Pasterkamp（2 篇，weighted 10.5）未入选。
- 前 220 论文数分布：21 篇 1 人、19 篇 1 人、17 篇 1 人、14 篇 1 人、12 篇 1 人、11 篇 2 人、10 篇 1 人、9 篇 2 人、8 篇 3 人、7 篇 2 人、6 篇 4 人、5 篇 4 人、4 篇 6 人、3 篇 22 人、2 篇 169 人。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand14 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only、图内论文数与年份，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断。bio 写法沿用 expand14：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留；同名存疑者不强行匹配公开页。图内有单一论文署名机构且长度适中（≤70 字符）者 6 人，bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。其中图内 topics 为空者 1 人（Ren-Chieh Liu），方向与领域据其图内论文标题关键词归纳（如 VCO→振荡器/pll），`evidence_note` 已逐条标注，仍为 graph-only。后续有公开页证据时逐条升级并补 `evidence_url`。

未用 Magpie：本批为确定性脚本生成（图内聚类归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。

## 领域分布（field_suggest 计数，一人可多标）

analog 80、rf 72、digital 43、rfic 66、eda 40、device 19、power 41、adc 18、serdes 13、pll 26、trx 2、rfid 0。`field_suggest` 每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 17 人直接采用（按 topics 顺序重排）；`fields` 为空者 203 人由 topics 派生（其中 topics 为空者 1 人据图内论文标题关键词，见上）：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll，截取前 4 个。

## 校验结果（2026-12-31 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand14.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注、图内论文数与年份。
- `field_suggest` 全部在十二领域内、每人 1–4 个，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 47–151 字。
