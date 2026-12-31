# 论文逐 DOI 复核（2026-12-31，第五轮）

本批只写本文件，未改主表/graph/site，未 build、未 commit、未 push。无不一致，故未生成 `data/papers_recheck5_fixes.csv`。

## 清单口径

- 起点待核约 **1,995 篇** = round4 剩余 1,171 篇（旧池 pool4-A 95 + pool4-B 244 + 第五圈 pool5-A 182/B 334/C 120 + 第六圈 pool6-B 151/C 45，见 `docs/papers-recheck-2026-12-31-round4.md`）+ 第七圈 824 篇（`data/papers_pool7.csv` 共 842 篇，18 篇已抽样核标题，见 `docs/papers-pool7.md`）。
- 本轮按任务优先第七圈，目标 `data/papers_pool7.csv` 前 300 篇（第 1–300 行，2026 年 207 篇 + 2025 年 93 篇）。
- 注：pool7 文档未列 18 篇抽样 DOI，本轮前 11 篇与抽样集是否重叠无法从文档判定；下述剩余数按任务口径（824 为待核基数、本轮核数直接扣减）计为约数。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，带 mailto polite-pool 参数（ai4icer@users.noreply.github.com，User-Agent 同步含 mailto），顺序请求、未并行，请求间隔 2.5 秒；429 立即硬停、不重试、不换端点、不降速续跑。
- 对照基准 `data/papers_pool7.csv` 同 DOI 行，核对：标题归一化（去 HTML 标签/实体、LaTeX 命令、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 按 A-SSCC/ASP-DAC/OJ-SSCS/SSCL/TCAS-II 先于 TCAS-I/ESSCIRC（含 ESSERC）/TVLSI 先于 VLSI/TCAD 先于 ICCAD 等长名优先规则映射；TCSI 对应 Transactions on Circuits and Systems for Video Technology）、年份（Crossref published-print，无则 published/published-online/issued）、作者人数与名序（姓氏+名首字母逐位比对，中间名展开/缩写、canonical 名等表面差不算不一致）。

## 结果

- 本轮计划 300 篇，已核 **11 篇**，一致 **11 篇**，不一致 **0 篇**。
- 429 情况：**1 次**。第 12 篇 10.1109/cicc65509.2026.11509554（pool7 第 12 行）返回 HTTP 429，按任务要求立即硬停，未重试、未换端点续跑；该篇及本轮目标其余 288 篇未核。
- 已核 11 篇均为 CICC 2026，标题/作者名序/venue/年份与 CSV 全部一致（年份源均为 published-print）。
- 表面差异 7 篇（不算不一致，明细见文末）：标题 HTML 下标标签/实体转义 5 篇，作者 canonical 名中间名展开 2 篇。
- 剩余待核约 **1,984 篇** = 1,171（round4 剩余）+ 824（第七圈）− 11（本轮已核）。其中第七圈余约 813 篇（本轮目标前 300 中未核 289 篇，含 429 篇，自 pool7 第 12 行 10.1109/cicc65509.2026.11509554 续核，至第 300 行 10.1109/tcsi.2024.3523502；其后第 301–842 行另 542 篇）。

## 不一致明细

无。

## 已核 DOI 清单

| # | pool7 行 | 年 | venue（CSV） | DOI | 作者数 | 判定 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2026 | CICC | [10.1109/cicc65509.2026.11509596](https://doi.org/10.1109/cicc65509.2026.11509596) | 7 | 一致 |
| 2 | 2 | 2026 | CICC | [10.1109/cicc65509.2026.11509537](https://doi.org/10.1109/cicc65509.2026.11509537) | 10 | 一致 |
| 3 | 3 | 2026 | CICC | [10.1109/cicc65509.2026.11509469](https://doi.org/10.1109/cicc65509.2026.11509469) | 6 | 一致 |
| 4 | 4 | 2026 | CICC | [10.1109/cicc65509.2026.11509584](https://doi.org/10.1109/cicc65509.2026.11509584) | 11 | 一致 |
| 5 | 5 | 2026 | CICC | [10.1109/cicc65509.2026.11509477](https://doi.org/10.1109/cicc65509.2026.11509477) | 10 | 一致 |
| 6 | 6 | 2026 | CICC | [10.1109/cicc65509.2026.11509588](https://doi.org/10.1109/cicc65509.2026.11509588) | 4 | 一致 |
| 7 | 7 | 2026 | CICC | [10.1109/cicc65509.2026.11509569](https://doi.org/10.1109/cicc65509.2026.11509569) | 4 | 一致 |
| 8 | 8 | 2026 | CICC | [10.1109/cicc65509.2026.11509501](https://doi.org/10.1109/cicc65509.2026.11509501) | 8 | 一致 |
| 9 | 9 | 2026 | CICC | [10.1109/cicc65509.2026.11509621](https://doi.org/10.1109/cicc65509.2026.11509621) | 5 | 一致 |
| 10 | 10 | 2026 | CICC | [10.1109/cicc65509.2026.11509493](https://doi.org/10.1109/cicc65509.2026.11509493) | 7 | 一致 |
| 11 | 11 | 2026 | CICC | [10.1109/cicc65509.2026.11509614](https://doi.org/10.1109/cicc65509.2026.11509614) | 14 | 一致 |

## 表面差异明细（不算不一致）

- 10.1109/cicc65509.2026.11509537：title surface（Crossref `INL <sub>pp</sub>` vs CSV `INL pp`，仅 HTML 下标标签）
- 10.1109/cicc65509.2026.11509477：title surface（Crossref `&lt;1.8°/&lt;0.38` vs CSV `<1.8°/<0.38`，仅 HTML 实体转义）
- 10.1109/cicc65509.2026.11509569：author surface（CSV `Patrick P. Mercier` vs Crossref `Patrick Mercier`，pool7 文档已披露的 canonical 名归一）
- 10.1109/cicc65509.2026.11509501：title surface（Crossref `T <sub>ON</sub>` vs CSV `T ON`，仅 HTML 下标标签）
- 10.1109/cicc65509.2026.11509621：author surface（CSV `Patrick P. Mercier` vs Crossref `Patrick Mercier`，同上）
- 10.1109/cicc65509.2026.11509493：title surface（Crossref `&gt;34.5/41dB` vs CSV `>34.5/41dB`，仅 HTML 实体转义）
- 10.1109/cicc65509.2026.11509614：title surface（Crossref `&gt;16.1GHz` vs CSV `>16.1GHz`，仅 HTML 实体转义）
