# 论文逐 DOI 复核第四十轮（2027-01-01）

## 范围与方法

- 续第三十九轮续核点 pool5-B 第 149 篇
  `10.1109/jssc.2023.3318301`，本轮核 pool5-B 第 149–258 篇共
  **110 篇**（止于 `10.1109/tcad.2022.3199903`）。队列口径同前轮：
  `docs/papers-pool5-batchB.md` 入选清单复核列「待」顺序过滤至
  `data/papers_extra.csv` 主表内共 334 篇，动手前已复核队列构成与
  第 149/258/259 篇位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto，请求起始间隔
  ≥8.5 秒；429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归 ESSCIRC
  计档（round35 合并注口径）；本轮 4 篇 ESSCIRC（2022 年 3 篇、
  2023 年 1 篇）container 均为 ESSCIRC 全称，标签无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand40_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool5-B 第 149–258 篇），全部 HTTP 200，
  无 429、无其他错误。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 108/110。
  - 姓名逐字不一致 2 篇，均为同一作者中间名缩写标点差异，非
    不同人、不建议改主表：`10.1109/ims37964.2023.10187999`
    主表 `Manos M. Tentzeris` vs Crossref `Manos M Tentzeris`；
    `10.1109/ims37962.2022.9865432` 主表 `Manos M. Tentzeris`
    vs Crossref `Manos Tentzeris`。
  - venue 逐篇核 container-title：110/110 标签无误（ISCAS 11、
    JSSC 9、TBioCAS 8、TCAS-II 8、IMS 7、TCAD 6、TCAS-I 6、
    TPEL 6、TVLSI 5、MWTL 4、TED 4、TMTT 4、ESSCIRC 4、
    TAP 3、VLSI 3、A-SSCC 3、DAC 3、SSCL 3、
    Nature Electronics 2、CICC 2、IEDM 2、其余 8 类各 1）。
    其中 `10.1109/lmwc.2021.3136718`（2022）container 为旧刊名
    IEEE Microwave and Wireless Components Letters，主表标签
    MWTL 为现行 canonical，不建议改。

## 修正建议（0 行）

本批 110 篇无修正建议：标题、venue、年份、作者人数全部一致，
2 处姓名差异仅中间名缩写标点。

## 剩余量与续核点

- pool5-B 余 **76 篇**未核（334 − 累计已核 258），下一续核点为
  pool5-B 第 259 篇 `10.1109/tcad.2022.3163895`。
- 旧队列分段余量：pool5-B 76 + pool5-C 120 + pool6-B 151
  + pool6-C 45 = 392 篇。
- 全队列剩余待核约 **667 篇 + 本轮 pool43 净增**（上轮口径约
  737 篇 + pool42 净增 40 篇 − 本轮已核 110 篇；pool43 并行批次
  尚未合并，净增待合并轮按实际代入）。DOI 待核清零判据尚差约
  667 + pool43 净增篇。
