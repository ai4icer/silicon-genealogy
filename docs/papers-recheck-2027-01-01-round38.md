# 论文逐 DOI 复核第三十八轮（2027-01-01）

## 范围与方法

- 续第三十七轮续核点 pool5-B 第 22 篇
  `10.1109/iscas66217.2026.11562921`（即上轮 Crossref 429 命中篇），
  本轮核 pool5-B 第 22–131 篇共 **110 篇**。队列口径同前轮：
  `docs/papers-pool5-batchB.md` 待补队列过滤至 `data/papers_extra.csv`
  共 334 篇。
- 本轮与并行 pool41 批次错峰：pool41 的 Crossref 查询（36 请求）
  全部完成后再跑本批，避免同 IP 限流叠加（上轮 429 疑因并行叠加）。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto，请求起始间隔
  ≥8.5 秒；429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档（round35 合并注口径），不再建议改 ESSERC。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果（110 篇全部完成，无 429）

- 已核 **110 篇**（pool5-B 第 22–131 篇），全部 HTTP 200，
  无错误、无 429。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 110/110。
  - venue 逐篇核 container-title：110/110 标签无误
    （JSSC 14、TCAS-I 8、TMTT 8、TBioCAS 7、TVLSI 6、
    ESSCIRC 6、ISSCC 5、SSCL 5、TCAD 5、TPEL 5、TED 4、
    IEEE Sensors Journal 4、TAP 3、A-SSCC 3、DAC 3、IMS 3、
    MWTL 3、ISCAS 2、OJ-SSCS 2、TPDS 2、VLSI 2、CICC 2、
    EDL 2、JEDS 1、RFIC 1、TCAS-II 1、ICCAD 1、TUFFC 1、
    IEDM 1）。其中 ESSCIRC 6 篇 container 均为 ESSERC
    （2024 年 3 篇、2025 年 3 篇），按仓内 canonical ESSCIRC
    计档正确、不修正。

## 修正建议（0 行）

本批 110 篇无修正建议：标题、venue、年份、作者人数与姓名
全部一致。

## 剩余量与续核点

- pool5-B 余 **203 篇**未核（334 − 累计已核 131），下一续核点
  为 pool5-B 第 132 篇 `10.1109/iedm50854.2024.10873488`。
- 旧队列分段余量：pool5-B 203 + pool5-C 120 + pool6-B 151
  + pool6-C 45 = 519 篇。
- 全队列剩余待核约 **754 篇**（上轮 STATE 口径约 845 篇
  − 本轮已核 110 篇 + 本轮 pool41 净增 19 篇；pool34–41 新增
  合计 235 篇）。DOI 待核清零判据尚差约 754 篇。
