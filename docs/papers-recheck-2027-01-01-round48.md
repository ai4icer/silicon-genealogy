# 论文逐 DOI 复核第四十八轮（2027-01-01）

## 范围与方法

- 续第四十七轮续核点 pool42 第 39 篇
  `10.1109/tmtt.2026.3672570`，本轮计划核 **110 篇**：
  pool42 第 39–40 篇共 2 篇（该队列至此核完）+
  pool43 第 1–16 篇共 16 篇（全队列）+
  pool44 第 1–92 篇共 92 篇。
  实际核 **110/110 篇**，全部 HTTP 200，未触发 429。
- 队列构成动手前已复核：`data/papers_pool42.csv` 40 篇、
  `papers_pool43.csv` 16 篇、`papers_pool44.csv` 144 篇，
  文件顺序，全部在 `data/papers_extra.csv` 主表内、批内无
  重复、段间无重叠（110 篇 DOI 唯一）；pool42 第 39 篇与
  续核点一致、第 40 篇 `10.1109/tmtt.2021.3064056`，
  pool44 第 92 篇 `10.1109/tcsi.2025.3552824`、第 93 篇
  `10.1109/tcsi.2024.3376370` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔 ≥8.6 秒；429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC
  场次号前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档；本轮已核 1 篇 ESSCIRC 为 2026 年 ESSERC
  全称，标签无误。MWTL 标签覆盖旧刊名 IEEE Microwave and
  Wireless Components Letters 与新刊名 IEEE Microwave and
  Wireless Technology Letters，本轮 27 篇中旧刊名 4 篇、
  新刊名 23 篇，逐篇 container 与年份对应，标签无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 私有工作目录 的
  `expand48_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。仓库并行批次
  未跟踪文件未触碰。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool42 第 39–40 篇 2 篇 + pool43
  第 1–16 篇 16 篇 + pool44 第 1–92 篇 92 篇，止于
  `10.1109/tcsi.2025.3552824`），全部 HTTP 200，无 429、
  无其他错误。
  - 标题归一化一致 107/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 110/110。
  - 标题不一致 3 篇，均为 Crossref 带 `<sub>SAT</sub>` /
    `<i>L</i>` / `<sub>1 dB</sub>` 上下标与斜体标记、主表作
    纯文本的表面差，实为同一标题，不建议改主表：
    `10.1109/isscc42614.2022.9731564`（pool44 第 35 篇，
    PSAT / P<sub>SAT</sub>）、
    `10.1109/lmwt.2024.3473932`（pool44 第 67 篇，
    PSAT / P<sub>SAT</sub>）、
    `10.1109/lmwt.2023.3313168`（pool44 第 71 篇，
    L-/S-Band 与 OP1 dB 的斜体/下标标记）。
  - venue 逐篇核 container-title：110/110 标签无误（MWTL
    27、JSSC 18、ISSCC 13、TCAS-I 10、ISCAS 10、IMS 8、
    CICC 3、A-SSCC 3、SSCL 3、TMTT 2、RFIC 2、TBioCAS 2、
    TCAS-II 2、TAP 2、TCOM 1、TPEL 1、VLSI 1、DATE 1、
    ESSCIRC 1）。

## 修正建议（0 行）

本批已核 110 篇无修正建议：venue、年份、作者人数与姓名
全部一致，3 处标题差异仅上下标/斜体标记。

## 剩余量与续核点

- pool42、pool43 队列已核完；pool44 余 **52 篇**未核
  （144 − 已核至第 92 篇），下一续核点为 pool44 第 93 篇
  `10.1109/tcsi.2024.3376370`（下一轮从此篇起核，其后
  pool45 起按编号顺序续；并行批次同用 Crossref 时仍守
  间隔、429 硬停）。
- 待核基数 440 篇（STATE 口径：上轮余 377 + pool50 新增
  63）− 本轮已核 110 = **余 330 篇**（pool44 余 52 +
  pool45 76 + pool46 39 + pool47 13 + pool48 37 +
  pool49 50 + pool50 63 = 330，逐段实算一致），另加本轮
  pool51 新增（待合并后定，合并时按其净增另加；若并行
  批次再新增论文圈，余量另加其净增）。
  DOI 待核清零判据尚差 330 篇（+ pool51 及并行批次净增）。
