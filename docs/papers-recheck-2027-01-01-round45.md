# 论文逐 DOI 复核第四十五轮（2027-01-01）

## 范围与方法

- 续第四十四轮续核点 pool6-C 第 21 篇
  `10.1109/ted.2023.3270397`，本轮计划核 **110 篇**：
  pool6-C 第 21–45 篇共 25 篇（旧队列余量，该队列至此核完）+
  pool34 第 1–64 篇共 64 篇 + pool35 第 1–21 篇共 21 篇。
  实际核 **110/110 篇**，全部 HTTP 200，未触发 429。
- 队列构成动手前已复核：`docs/papers-pool6-batchC.md` 入选清单
  复核列「待」顺序过滤至 `data/papers_extra.csv` 主表内共
  45 篇，第 21 篇与续核点一致、第 45 篇为
  `10.1109/tpel.2021.3076774`；旧队列止于 pool6-C，其后按
  pool 编号顺序接 pool34、pool35（`data/papers_pool34.csv`
  64 篇、`data/papers_pool35.csv` 37 篇，文件顺序，全部在
  主表内、批内无重复、与 pool6-C 队列无重叠），pool34
  第 1 篇 `10.1109/a-sscc58667.2023.10347978`、第 64 篇
  `10.1109/vlsitechnologyandcir46769.2022.9830454`，pool35
  第 21 篇 `10.1109/rfic54547.2023.10186176`、第 22 篇
  `10.1109/rfic54546.2022.9863198` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔照上轮 ≥10.5 秒（并行批次可能同用 Crossref）；
  429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归 ESSCIRC
  计档（round35 合并注口径）；本轮已核 10 篇 ESSCIRC 中
  2021 年 1 篇、2023 年 4 篇 container 为 ESSCIRC 全称，
  2024 年 2 篇、2026 年 3 篇 container 为 ESSERC 全称，
  标签均无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand45_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。仓库并行批次
  未跟踪文件未触碰。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool6-C 第 21–45 篇 25 篇 + pool34
  第 1–64 篇 64 篇 + pool35 第 1–21 篇 21 篇，止于
  `10.1109/rfic54547.2023.10186176`），全部 HTTP 200，
  无 429、无其他错误。
  - 标题归一化一致 108/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 110/110。
  - 标题不一致 2 篇，均为 Crossref 带 `<sup>2</sup>` 上标标记、
    主表作 `mm2` 的表面差，实为同一标题，不建议改主表：
    `10.1109/a-sscc56115.2022.9980658`（pool34 第 3 篇）、
    `10.1109/esscirc59616.2023.10268725`（pool34 第 13 篇）。
  - venue 逐篇核 container-title：110/110 标签无误（JSSC 13、
    ESSCIRC 10、TCAS-II 10、TPEL 8、A-SSCC 7、ISSCC 7、
    TVLSI 6、DATE 6、ISCAS 6、TCAS-I 6、CICC 5、DAC 4、
    SSCL 4、RFIC 3、TMTT 3、TED 2、ICCAD 2、TCAD 2、
    VLSI 2、MWTL 2、IMS 1、Nature Electronics 1）。

## 修正建议（0 行）

本批已核 110 篇无修正建议：venue、年份、作者人数与姓名全部一致，
2 处标题差异仅上标标记。

## 剩余量与续核点

- pool6-C 队列已核完（45/45，旧队列至此清零）；pool34
  已核完（64/64）；pool35 余 **16 篇**未核（37 − 已核至
  第 21 篇），下一续核点为 pool35 第 22 篇
  `10.1109/rfic54546.2022.9863198`（下一轮从此篇起核，其后
  pool36 起按编号顺序续；并行批次同用 Crossref 时仍守
  间隔 ≥10 秒、429 硬停）。
- 按队列逐段实算剩余待核 **510 篇 + 并行批次净增**
  （pool35 余 16 + pool36–47 共 494 篇
  = 45+23+29+32+18+19+40+16+144+76+39+13）。
  注：STATE.md 上轮口径约 588 篇 − 本轮已核 110 篇
  = 约 478 篇，与逐段实算 510 篇差 32 篇，系历轮「约」
  口径累积漂移，建议合并轮按逐段实算校准 STATE。
  DOI 待核清零判据尚差约 510 + 并行批次净增篇（实算口径）。
