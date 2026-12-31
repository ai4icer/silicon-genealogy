# 简介扩围 expand5（bios_expand5.csv）

日期：2026-12-31。产物：`data/bios_expand5.csv`（220 条），本说明 `docs/expand5-bios.md`。
未改主表 `data/bios.csv`、graph、site；未 build，未 commit。

## 对象与排序口径

- 来源：`graph.json` 中有诨号或论文 ≥3、且无 bio 者。
- 口径差说明：图内带 `bio_zh` 者 2,021 人；`data/bios.csv` 实有 2,095 行，全部 `data/bios*.csv` 唯一姓名 2,096。为避免与在途批次重复，候选同时排除主表与全部 `bios*.csv` 已有姓名。
- 排除后合格候选 4,770 人。排序：`paper_count` 降序，`weighted.score` 降序作次序，姓名升序兜底；取前 220。
- 第 1 名 Yi Shen（46 篇，weighted 156.7）；第 220 名 Weitian Liu（6 篇，weighted 11.4）；第 221 名 Yunfei En（6 篇，weighted 10.4）未入选。论文数优先于 weighted，故 5 篇但 weighted 44.0 的 Amir Bozorg 未入选。
- 前 220 论文数分布：46/37/36/35/31/30/29/28 篇各 1 人，26/25 篇各 2 人，23/21/19/18/15 篇各 1 人，20/17/16/14 篇各 3 人，13 篇 5 人、12/11 篇各 8 人，10/9 篇各 11 人，8 篇 21 人，7 篇 28 人，6 篇 101 人。

## CSV 格式

列同 `bios.csv`：`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`，按候选 rank 1–220 顺序输出。
`field_suggest` 每人 1–4 个、分号分隔，取值严格限于 `pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device`。
口径：数据转换归 `adc`，设计芯片归 `digital`，设计工具归 `eda`，器件物理归 `device`，完整收发系统（题名含 transceiver）才标 `trx`，时钟/抖动归 `pll`，完整有线链路归 `serdes`。

## 证据覆盖：带公开页证据 31 / graph-only 189

带公开页证据 31 人（大学/实验室/会议/期刊作者简介等公开页，URL 见 CSV `evidence_url`，逐字取自检索结果，未拼接猜测）：
Masoud Pashaeifar、Mehdi Saligane、Corentin Pochet、Nick Nianxiong Tan、Justin Romberg、Valentina Palazzi、Hung-Chi Han、Yintang Yang、Andrea Ruffino、Tushar Sharma、Federico Alimenti、Shimeng Yu、Shouyi Yin、Paolo Mezzanotte、Gaël Pillonnet、Yongpan Liu、Barend Van Liempd、E. J. Chichilnisky、Giovanni Traverso、Gabor C. Temes、Samet Zihir、Andrew Kummel、Cynthia A. Chestek、Alfio Di Mauro、Lukas Cavigelli、Dinesh Bharadia、Dwaipayan Biswas、Frank K. Gürkaynak、Yoonmyung Lee、Jimmy G. D. Hester、Anand Raghunathan。

- 时效限定：部分证据页为讲座页、会议页、作者简介或自维护记录（如 ORCID），bio 中已写「公开页口径/作者简介口径」等限定，`evidence_note` 注明来源与时效，不升级为现职断言；不编造头衔、奖项、年份。
- 同名风险：已按合著聚类与研究方向核对身份；常见中文名（如 Yang Liu、Dong Li、Tao Zhang、Wei Guo）未强行匹配公开页，默认 graph-only。
- 另核到 1 人（Jun Yin，KU Leuven MICAS 公开页）不在前 220 内，未纳入本批。

graph-only 189 人：`evidence_url` 留空，`evidence_note` 明确标注 graph-only、图内论文数与年份，并声明现职机构与头衔未核、不作推断。
bio 写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与头衔未核）。图内论文署名机构包括 …（现职与头衔未核）；研究方向包括 A、B、C。」英文同义。
其中 X 为图内最高权重合著者；方向 A/B/C 由图内论文题名关键词映射打分取前 3 个不同方向，无命中时以图内 topics 兜底，不凭模型印象添加。

## 领域分布（field_suggest 计数，一人可多标）

rf 145、rfic 131、analog 103、device 73、digital 67、pll 50、power 38、adc 37、eda 16、trx 13、serdes 10、rfid 9。

## 校验结果（2026-12-31 实测）

- CSV 恰 220 行（另表头 1 行），表头正确，姓名唯一 220，与候选 rank 1–220 同序（首 Yi Shen，末 Weitian Liu）。
- 与 `bios.csv` 及全部 `bios*.csv`（唯一姓名 2,096）重名 0。
- `evidence_url` 非空 31 条且均为 http 链接；graph-only 189 条 `evidence_url` 全为空、`evidence_note` 全含 graph-only 标注。
- `field_suggest` 全部在十二领域内、每人 1–4 个，违规 0。
- `bio_zh`/`bio_en`/`evidence_note` 空值 0；`bio_zh` 长度 49–159 字，`bio_en` 152–412 字符；HTML 实体残留 0。

## 合并建议

- 合并入主表前，建议优先复核 31 条带证据者的现职时效（尤其讲座页/作者简介口径者），再决定是否去掉「公开页口径」限定。
- graph-only 189 条可直接入库作占位简介，后续有公开页证据时逐条升级并补 `evidence_url`；升级时保留 graph-only 标注直至证据确认。
- 本批未触碰主表、graph 与 site，合并动作留待维护者执行。
