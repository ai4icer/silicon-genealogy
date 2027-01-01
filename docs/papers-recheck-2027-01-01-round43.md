# 论文逐 DOI 复核第四十三轮（2027-01-01）

## 范围与方法

- 续第四十二轮续核点 pool5-C 第 72 篇
  `10.1109/jssc.2023.3282018`（该轮 429 触发篇，未核），
  本轮计划核 **110 篇**：pool5-C 第 72–120 篇共 49 篇
  （该队列余量）+ pool6-B 第 1–61 篇共 61 篇。实际核
  **110/110 篇**，全部 HTTP 200，未触发 429。
- 队列构成动手前已复核：`docs/papers-pool5-batchC.md` 入选清单
  复核列「待」顺序过滤至 `data/papers_extra.csv` 主表内共
  120 篇（原始 124 篇，4 篇不在主表），第 72 篇与续核点
  一致、第 120 篇为 `10.1109/ted.2021.3114668`；pool6-B
  同法：`docs/papers-pool6-batchB.md` 入选清单「待」原始
  151 篇，过滤至主表内共 151 篇，与 pool5-C 队列无重叠，
  第 1 篇 `10.1109/asp-dac66049.2026.11420284`、第 61 篇
  `10.1145/3649329.3657381`、第 62 篇
  `10.1145/3649329.3655670` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；因并行批次
  pool46 同用 Crossref，请求起始间隔拉长至 ≥10.5 秒；
  429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归 ESSCIRC
  计档（round35 合并注口径）；本轮已核 11 篇 ESSCIRC 中
  2022 年 4 篇、2023 年 5 篇 container 为 ESSCIRC 全称，
  2025 年 1 篇、2026 年 1 篇 container 为 ESSERC 全称，
  标签均无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand43_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。仓库并行批次
  未跟踪文件未触碰。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool5-C 第 72–120 篇 49 篇 + pool6-B
  第 1–61 篇 61 篇，止于 `10.1145/3649329.3657381`），
  全部 HTTP 200，无 429、无其他错误。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 108/110。
  - 姓名逐字不一致 2 篇，均为同一作者的变音符号差异，
    非不同人、不建议改主表：
    `10.1109/cicc57935.2023.10121246`、
    `10.1145/3489517.3530672`
    主表 `Borivoje Nikolic` vs Crossref `Borivoje Nikolić`
    （主表为 ASCII canonical 名，保留）。
  - venue 逐篇核 container-title：110/110 标签无误（JSSC 17、
    DAC 12、ESSCIRC 11、TCAS-II 9、ISCAS 7、TCAD 7、
    A-SSCC 5、TCAS-I 5、VLSI 5、CICC 4、TED 4、ISSCC 4、
    SSCL 3、TBioCAS 3、TPEL 3、ASP-DAC 3、EDL 2、TVLSI 2、
    TPDS 2、RFIC 1、IEDM 1）。

## 修正建议（0 行）

本批已核 110 篇无修正建议：标题、venue、年份、作者人数全部一致，
2 处姓名差异仅变音符号。

## 剩余量与续核点

- pool5-C 队列已核完（120/120）；pool6-B 余 **90 篇**未核
  （151 − 已核至第 61 篇），下一续核点为 pool6-B 第 62 篇
  `10.1145/3649329.3655670`（下一轮从此篇起核；并行批次同用
  Crossref 时仍守间隔 ≥10 秒、429 硬停）。
- 旧队列分段余量：pool6-B 90 + pool6-C 45 = 135 篇。
- 全队列剩余待核约 **646 篇 + 并行批次净增**（STATE.md 上轮口径
  约 756 篇 − 本轮已核 110 篇；并行批次 pool46 等净增待合并轮
  按实际代入）。DOI 待核清零判据尚差约 646 + 并行批次净增篇。
