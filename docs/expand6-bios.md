# 简介扩围 expand6（bios_expand6.csv）

日期：2026-12-31。产物：`data/bios_expand6.csv`（220 条），本说明 `docs/expand6-bios.md`。
未改主表 `data/bios.csv`、graph、site；合并留待维护者统一执行。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。
- 排除后合格候选 5,009 人。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Mingqiang Guo（30 篇）；第 220 名 Jun Liu（5 篇）。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only：`evidence_url` 留空，`evidence_note` 标注 graph-only、图内论文数与年份，并声明现职机构与头衔未核、不作推断。bio 写法沿用 expand5：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。图内论文署名机构包括 …（现职与头衔未核）；研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者；方向由图内 topics 映射取前 3，同名存疑者不强行匹配公开页。后续有公开页证据时逐条升级并补 `evidence_url`。

未用 Magpie：本批为确定性脚本生成（图内聚类归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。

## 领域分布（field_suggest 计数，一人可多标）

rf 136、rfic 125、analog 106、digital 71、eda 60、adc 37、device 35、power 26、pll 15、serdes 13、trx 5。`field_suggest` 每人 1–4 个，取值限于十二领域。
