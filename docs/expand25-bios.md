# 简介扩围 expand25（bios_expand25.csv）

日期：2027-01-01。产物：`data/bios_expand25.csv`（220 条），本说明 `docs/expand25-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit；合并留待维护者统一执行。
基线：仓库 HEAD cf84b1b、当前 `data/graph.json`；本轮 expand25 其他并行批次尚未合并，本批基于当前 graph 生成，合并后候选口径以合并时复核为准。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；同时排除全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者，避免重复。同名多节点按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 4,291 人。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Fei He（7 篇，weighted 38.1）；第 220 名 Bin Li（1 篇，weighted 2.1）；第 221 名 Cameron Hill（1 篇，weighted 2.1）未入选。
- 前 220 论文数分布：7 篇 1 人、3 篇 1 人、2 篇 97 人、1 篇 121 人。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（占比 100%，同 expand24 口径）：`evidence_url` 留空，`evidence_note` 标注 graph-only、图内论文数与年份，并声明本批未以公开页确认身份、现职机构与头衔未核、不作推断。bio 写法沿用 expand24：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」英文同义。X 为图内最高权重合著者（权重并列取姓名序）；方向由图内 topics 映射取前 3，映射外主题原文保留（本批含 CPPLL、DPLL、ADPLL、TYPE-II 等 PLL 家族自由主题）；同名存疑者不强行匹配公开页。图内有单一论文署名机构且长度适中（≤70 字符）者 2 人（Anuranjan Jha、Ashish Kumar），bio 中以「图内论文署名机构包括 …（现职与头衔未核）」写入，不升级为现职断言。其中图内 topics 为空者 14 人，方向据其图内论文标题关键词归纳（VCO/oscillator→振荡器，PLL/synthesizer/delay-locked loop→锁相环与时钟生成，同 expand23 口径），`evidence_note` 已逐条标注，仍为 graph-only；Kevin J. Wang 图内主题 TYPE-II 原文保留、领域据标题关键词（PLL）归纳并已标注。后续有公开页证据时逐条升级并补 `evidence_url`。

未用 Magpie：本批为确定性脚本生成（图内聚类归纳），模型起草无增益且有编造现职风险；事实口径以 graph.json 为准。生成逻辑已先对 expand24 的 220 条复现验证：除其 2 条图内已有 fields 者外，1,320 个单元格逐字一致。

## 领域分布（field_suggest 计数，一人可多标）

analog 54、rf 44、digital 33、rfic 34、eda 39、device 13、power 19、adc 19、serdes 19、pll 34、trx 12、rfid 1。`field_suggest` 每人 1–4 个，取值限于十二领域。图内 `fields` 已有者 79 人直接采用（按 topics 顺序重排）；`fields` 为空者 141 人由 topics 派生（其中 topics 为空者 9 人与 TYPE-II 主题者 1 人据图内论文标题关键词派生 pll）：ADC/DAC→adc、analog/mixed-signal 与 sensor/reference→analog、transceiver/RF→rf+rfic、digital/EDA→digital+eda、power→power、device→device、wireline/optical→serdes、VCO/oscillator 与 PLL 家族主题→pll；自由主题按关键词派生（analog→analog、RF→rf+rfic、generator/synthesis→eda，本批命中 0 人），截取前 4 个。

## 校验结果（2027-01-01 实测）

- CSV 恰 220 行（另表头 1 行），列同 `bios_expand24.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`；姓名唯一 220。
- 与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 220 条 `evidence_note` 全含 graph-only 标注、图内论文数与年份。
- `field_suggest` 全部在十二领域内、每人 1–4 个，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 48–124 字。
