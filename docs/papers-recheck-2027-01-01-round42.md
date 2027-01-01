# 论文逐 DOI 复核第四十二轮（2027-01-01）

## 范围与方法

- 续第四十一轮续核点 pool5-C 第 35 篇
  `10.1109/esserc66193.2025.11213989`，本轮计划核 **110 篇**：
  pool5-C 第 35–120 篇共 86 篇（该队列余量）+ pool6-B
  第 1–24 篇共 24 篇。实际核 **37 篇**后触发 429 硬停
  （见下），未核满。
- 队列构成动手前已复核：`docs/papers-pool5-batchC.md` 入选清单
  复核列「待」顺序过滤至 `data/papers_extra.csv` 主表内共
  120 篇（原始 124 篇，4 篇不在主表），第 35 篇与续核点
  一致、第 120 篇为 `10.1109/ted.2021.3114668`；pool6-C
  前一队列 pool6-B 同法：`docs/papers-pool6-batchB.md`
  入选清单「待」原始 151 篇，过滤至主表内共 151 篇，
  与 pool5-C 队列无重叠，第 1 篇
  `10.1109/asp-dac66049.2026.11420284`、第 24 篇
  `10.1109/tcad.2026.3755984`、第 25 篇
  `10.1109/tcad.2026.3713443` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto，请求起始间隔
  ≥8.5 秒；429 硬停、不重试、不换端点（本轮触发，见下）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归 ESSCIRC
  计档（round35 合并注口径）；本轮已核 5 篇 ESSCIRC 的
  container 均为 ESSERC 全称（2024 年 4 篇、2025 年 1 篇），
  标签均无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand42_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。

## 结果（37/110 完成，429 硬停）

- 已核 **37 篇**（pool5-C 第 35–71 篇，止于
  `10.1109/jssc.2023.3284524`），全部 HTTP 200。第 38 个请求
  pool5-C 第 72 篇 `10.1109/jssc.2023.3282018` 返回
  **HTTP 429**，按护栏立即硬停：未重试、未换端点、未降频续跑。
  本轮计划余 73 篇未核（pool5-C 第 72–120 篇 49 篇 +
  pool6-B 第 1–24 篇 24 篇），留待下一轮从续核点续跑。
  - 标题归一化一致 37/37；年份一致 37/37；作者人数一致
    37/37；姓名逐字一致 30/37。
  - 姓名逐字不一致 7 篇，均为同一作者的变音符号差异，
    非不同人、不建议改主表：
    `10.1109/esserc66193.2025.11213989`、
    `10.1109/tcsi.2025.3563517`、
    `10.23919/vlsitechnologyandcir65189.2025.11075067`、
    `10.23919/vlsitechnologyandcir65189.2025.11075041`、
    `10.23919/vlsitechnologyandcir65189.2025.11075163`、
    `10.1109/esserc62670.2024.10719498`、
    `10.1109/esserc62670.2024.10719579`
    主表 `Borivoje Nikolic` vs Crossref `Borivoje Nikolić`
    （主表为 ASCII canonical 名，保留）。
  - venue 逐篇核 container-title：37/37 标签无误（JSSC 8、
    ESSCIRC 5、SSCL 4、VLSI 4、TBioCAS 3、TCAS-I 3、
    CICC 3、ISSCC 2、OJ-SSCS 1、TED 1、TPEL 1、A-SSCC 1、
    IEEE Sensors Journal 1）。

## 修正建议（0 行）

本批已核 37 篇无修正建议：标题、venue、年份、作者人数全部一致，
7 处姓名差异仅变音符号。

## 剩余量与续核点

- pool5-C 余 **49 篇**未核（120 − 已核至第 71 篇），下一续核点为
  pool5-C 第 72 篇 `10.1109/jssc.2023.3282018`（即本轮 429
  触发篇，未核，下一轮从此篇起核；429 后须隔冷却再续，
  仍守间隔 ≥8.5 秒、429 硬停）。
- 旧队列分段余量：pool5-C 49 + pool6-B 151 + pool6-C 45
  = 245 篇。
- 全队列剩余待核约 **520 篇 + 并行批次净增**（上轮口径约
  557 篇 + pool43/pool44 净增 − 本轮已核 37 篇；并行批次净增
  待合并轮按实际代入）。DOI 待核清零判据尚差约
  520 + 并行批次净增篇。
