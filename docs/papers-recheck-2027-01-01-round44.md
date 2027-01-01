# 论文逐 DOI 复核第四十四轮（2027-01-01）

## 范围与方法

- 续第四十三轮续核点 pool6-B 第 62 篇
  `10.1145/3649329.3655670`，本轮计划核 **110 篇**：
  pool6-B 第 62–151 篇共 90 篇（该队列余量）+ pool6-C
  第 1–20 篇共 20 篇。实际核 **110/110 篇**，全部
  HTTP 200，未触发 429。
- 队列构成动手前已复核：`docs/papers-pool6-batchB.md` 入选清单
  复核列「待」顺序过滤至 `data/papers_extra.csv` 主表内共
  151 篇（原始 151 篇，全部在主表），第 62 篇与续核点
  一致、第 151 篇为
  `10.23919/vlsicircuits52068.2021.9492355`；pool6-C
  同法：`docs/papers-pool6-batchC.md` 入选清单「待」原始
  45 篇，过滤至主表内共 45 篇，与 pool6-B 队列无重叠，
  第 1 篇 `10.23919/date69613.2026.11539272`、第 20 篇
  `10.1109/tcsi.2022.3219402`、第 21 篇
  `10.1109/ted.2023.3270397` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔照上轮 ≥10.5 秒（并行批次可能同用 Crossref）；
  429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归 ESSCIRC
  计档（round35 合并注口径）；本轮已核 6 篇 ESSCIRC 中
  2022 年 1 篇、2023 年 1 篇 container 为 ESSCIRC 全称，
  2024 年 3 篇、2025 年 1 篇 container 为 ESSERC 全称，
  标签均无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand44_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。仓库并行批次
  未跟踪文件未触碰。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool6-B 第 62–151 篇 90 篇 + pool6-C
  第 1–20 篇 20 篇，止于 `10.1109/tcsi.2022.3219402`），
  全部 HTTP 200，无 429、无其他错误。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 100/110。
  - 姓名逐字不一致 10 篇，均为同一作者的大小写/连字符差异，
    非不同人、不建议改主表：主表 `SeongHwan Cho` vs Crossref
    `Seonghwan Cho` 9 篇（`10.1109/jssc.2023.3321643`、
    `10.1109/lssc.2024.3452280`、`10.1109/jssc.2022.3222229`、
    `10.1109/jssc.2022.3185988`、`10.1109/jssc.2022.3203221`、
    `10.1109/tcsi.2022.3223236`、`10.1109/jssc.2021.3139649`、
    `10.1109/iscas51556.2021.9401722`、
    `10.1109/jssc.2020.3005768`）、`Seong-Hwan Cho` 1 篇
    （`10.23919/vlsitechnologyandcir57934.2023.10185425`）；
    主表为 canonical 名，保留。
  - venue 逐篇核 container-title：110/110 标签无误（TCAD 13、
    JSSC 12、DAC 11、ISSCC 11、VLSI 11、TCAS-II 7、
    ESSCIRC 6、TCAS-I 6、ICCAD 4、SSCL 4、A-SSCC 4、
    DATE 4、TVLSI 3、ISCAS 3、TPEL 3、TBioCAS 2、
    MWTL 1、TPDS 1、EDL 1、TMECH 1、ASP-DAC 1、CICC 1）。

## 修正建议（0 行）

本批已核 110 篇无修正建议：标题、venue、年份、作者人数全部一致，
10 处姓名差异仅大小写/连字符。

## 剩余量与续核点

- pool6-B 队列已核完（151/151）；pool6-C 余 **25 篇**未核
  （45 − 已核至第 20 篇），下一续核点为 pool6-C 第 21 篇
  `10.1109/ted.2023.3270397`（下一轮从此篇起核；并行批次同用
  Crossref 时仍守间隔 ≥10 秒、429 硬停）。
- 全队列剩余待核约 **536 篇 + 并行批次净增**（上轮口径
  约 646 篇 − 本轮已核 110 篇；并行批次净增待合并轮
  按实际代入）。DOI 待核清零判据尚差约 536 + 并行批次净增篇。
