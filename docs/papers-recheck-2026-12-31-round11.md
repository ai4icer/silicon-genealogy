# 论文逐 DOI 复核（2026-12-31，第十一轮 / expand11）

## 清单口径

- 接第十轮（`docs/papers-recheck-2026-12-31-round10.md`）：续核第七圈 `data/papers_pool7.csv` 数据行第 815 行起（行号为数据行序号，不含表头；pool7 共 842 数据行，余 28 篇），其后第八圈 `data/papers_pool8.csv`（499 数据行），计划续核 250 篇（pool7 余 28 + pool8 前 222）。
- 起点待核沿用 STATE.md 口径约 2,427 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库，顺序请求、未并行，请求起始间隔 3.2 秒（上轮 1.5 秒触发 429，本轮放宽至 ≥3 秒）；429 立即硬停、不重试、不换端点、不绕行。
- 对照 CSV 同 DOI 行，核对标题归一化（实体先解码、只剥字母开头的 HTML 标签、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 缩写映射比对）、年份（Crossref published-print，无则 published/published-online/issued）、作者人数与姓名（逐字 + 忽略中间名首字母的宽松比对两档）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 本轮只写本报告，不改数据表；发现的实质不一致只在下文列明，待主线合并时处理。

## 结果

- 已核 **177 篇**（pool7 数据行第 815–842 行共 28 篇，pool7 至此全部核完；pool8 数据行第 1–149 行共 149 篇）：
  - 标题归一化一致 174/177；3 篇差异均为 Crossref 标题含 `<sup>2</sup>` 上标标签、CSV 写 `mm2` 的排版写法（pool8 第 131、139、140 行），内容一致，不作不一致计。
  - 年份一致 177/177（176 篇取 published-print、1 篇取 published）。
  - 作者人数一致 177/177；姓名逐字一致 170/177，6 篇为中间名首字母有无的写法差异，1 篇 CSV 写全名 `Qun Jane Gu`、Crossref 写 `Jane Gu`（pool8 第 114 行，DOI `10.1109/cicc63670.2025.10983043`），人数与顺序一致，不作不一致计。
  - venue 映射一致 159/177；6 篇为本轮映射表未收录缩写、人工核 container-title 实际相符（TPEL、OJ-SSCS×2、TAP、TNANO 及下文 TSE）；余 12 篇见下。
- pool8 第 150 行（DOI `10.1109/jssc.2025.3561578`）请求返回 **429**（2026-12-31 07:47 UTC，无 Retry-After 头），按护栏立即硬停（本轮 429 共 1 次），未重试、未绕行。注：间隔放宽至 3.2 秒仍在第 178 个请求触发 429，疑与并行子任务同 IP 共用 Crossref 额度有关；下一轮建议错峰或进一步放宽间隔。
- pool8 剩余待核 **350 篇**（数据行第 150–499 行）；本轮计划 250 篇中未及 73 篇。
- 全队列剩余待核约 **2,250 篇**（STATE 口径 2,427 − 177）。DOI 待核清零判据尚差约 2,250 篇；并行新增论文圈（pool9–pool13 等）的待核量由主线合并时更新 STATE 口径。

## 实质不一致（只列明，未改主表）

venue 标签与 Crossref container-title 不符、建议主线修正的 4 篇：

| 位置 | DOI | CSV venue | Crossref container-title | 说明 |
|---|---|---|---|---|
| pool8 第 57 行 | `10.1109/biocas72595.2026.11835563` | TBioCAS | 2026 IEEE Biomedical Circuits and Systems Conference (BioCAS) | 会议论文，venue 应为 BioCAS 而非期刊 TBioCAS |
| pool8 第 58 行 | `10.1109/biocas72595.2026.11835658` | TBioCAS | 2026 IEEE Biomedical Circuits and Systems Conference (BioCAS) | 同上 |
| pool8 第 105 行 | `10.1109/isvlsi69504.2026.00120` | VLSI | 2026 IEEE Computer Society Annual Symposium on VLSI (ISVLSI) | 应为 ISVLSI，与 VLSI Circuits Symposium 区分 |
| pool8 第 99 行 | `10.1145/3875023` | TSE | ACM Transactions on Software Engineering and Methodology | 应为 TOSEM（ACM），TSE 通常指 IEEE 期刊 |

venue 命名年代差异（论文无误，是否统一标签由主线定）9 篇：

- ESSCIRC → ESSERC（7 篇：pool8 第 19、20、21、122、123、124、125 行）：会议 2025 年起更名为 European Solid-State Electronics Research Conference (ESSERC)，CSV 沿用旧名 ESSCIRC。
- MWTL（2 篇：pool8 第 46、47 行）：期刊现名 IEEE Microwave and Wireless Technology Letters（原 Microwave and Wireless Components Letters），缩写 MWTL 仍贴合现名。

标题、年份、作者无实质不一致。

## 下一轮起点

- pool8 数据行第 150 行起（余 350 篇），其后 pool9/pool10/pool11/pool12/pool13 与旧池余量。
