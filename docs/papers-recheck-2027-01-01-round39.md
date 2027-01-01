# 论文逐 DOI 复核第三十九轮（2027-01-01）

## 范围与方法

- 续第三十八轮续核点 pool5-B 第 132 篇
  `10.1109/iedm50854.2024.10873488`，本轮计划核 pool5-B
  第 132–241 篇共 **110 篇**（止于
  `10.1109/iscas48785.2022.9937623`）。队列口径同前轮：
  `docs/papers-pool5-batchB.md` 入选清单复核列「待」顺序
  （335 篇）过滤至 `data/papers_extra.csv` 主表内共 334 篇，
  动手前已复核队列构成与第 132/241/242 篇位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto，请求起始间隔
  ≥8.5 秒；429 硬停、不重试、不换端点（本轮触发，见下）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档（round35 合并注口径），不再建议改 ESSERC
  （本轮已核 17 篇无 ESSCIRC）。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand39_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。

## 结果（429 硬停，未完成 110 篇）

- 已核 **17 篇**（pool5-B 第 132–148 篇），全部 HTTP 200；
  第 18 个请求（pool5-B 第 149 篇
  `10.1109/jssc.2023.3318301`）返回 **HTTP 429**，按护栏立即
  硬停、不重试、不换端点，本轮计划余下 93 篇未核。疑与并行
  批次同 IP 共享 Crossref 限流有关（本批间隔已 ≥8.5 秒仍命中，
  同 round37 情形）。
  - 标题归一化一致 17/17；年份一致 17/17；作者人数一致
    17/17；姓名逐字一致 17/17。
  - venue 逐篇核 container-title：17/17 标签无误
    （ISCAS 5、JSSC 5、IEEE Sensors Journal 2、ISSCC 2、
    IEDM 1、IMS 1、JEDS 1）。

## 修正建议（0 行）

本批已核 17 篇无修正建议：标题、venue、年份、作者人数与姓名
全部一致。

## 剩余量与续核点

- pool5-B 余 **186 篇**未核（334 − 累计已核 148），下一续核点
  为 pool5-B 第 149 篇 `10.1109/jssc.2023.3318301`
  （即本轮 429 命中篇）。
- 旧队列分段余量：pool5-B 186 + pool5-C 120 + pool6-B 151
  + pool6-C 45 = 502 篇。
- 全队列剩余待核约 **737 篇 + 本轮 pool42 净增**（上轮口径约
  754 篇 − 本轮已核 17 篇 + pool42 净增；pool42 净增在本轮
  落盘时未知，待合并轮按实际净增代入）。DOI 待核清零判据尚差
  约 737 + pool42 净增篇。
