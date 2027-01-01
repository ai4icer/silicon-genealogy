# 论文逐 DOI 复核（2027-01-01，第三十七轮 / expand37 第 6 项）

## 清单口径

- 接第三十六轮（`docs/papers-recheck-2027-01-01-round36.md`）
  续核点：pool5-B 第 11 篇 `10.1109/esserc71398.2026.11782108`
  起（按 `docs/papers-pool5-batchB.md` 入选清单复核列「待」
  顺序、过滤至 `data/papers_extra.csv` 主表内共 334 篇），
  本轮计划核 pool5-B 第 11–120 篇共 **110 篇**（止于
  `10.1109/tvlsi.2024.3467148`）。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带
  mailto（polite pool），顺序请求、未并行，请求起始间隔
  ≥8.5 秒（与并行 pool40 批次错开、宁慢勿撞）；429 立即
  硬停、不重试、不换端点。脚本、原始 JSON 与日志在 goal
  hidden_files 的 `expand37_doi_recheck.*`（由 expand36
  脚本适配，间隔改 8.5 秒）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、
  µ→u、去 ISSCC session 编号前缀）、venue（container-title
  全称逐篇核对）、年份（published-print 优先）、作者人数与
  姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档（round35 合并注口径），不再建议改 ESSERC。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果（429 硬停，未完成 110 篇）

- 已核 **11 篇**（pool5-B 第 11–21 篇），全部 HTTP 200；
  第 12 篇请求（pool5-B 第 22 篇
  `10.1109/iscas66217.2026.11562921`）返回 **HTTP 429**，
  按护栏立即硬停、不重试、不换端点，本轮余下 99 篇未核。
  推测与并行 pool40 批次同 IP 共享 Crossref 限流有关
  （本批间隔已放宽至 ≥8.5 秒仍命中）。
  - 标题归一化一致 11/11；年份一致 11/11；作者人数一致
    11/11；姓名逐字一致 11/11。
  - venue 逐篇核 container-title：11/11 标签无误
    （ESSCIRC 3、IEEE Sensors Journal 3、ISCAS 5）。
    其中 ESSCIRC 3 篇均为 2026 年 ESSERC 更名后
    （DOI 前缀 `10.1109/esserc71398.2026.*`），按仓内
    canonical ESSCIRC 计档正确、不修正。

## 修正建议（0 行）

本批已核 11 篇无修正建议：标题、venue、年份、作者人数与
姓名全部一致。未核部分不作任何结论。

## 剩余量与续核点

- pool5-B 余 **313 篇**未核（324 − 本轮已核 11），下一续核点
  为 pool5-B 第 22 篇 `10.1109/iscas66217.2026.11562921`
  （即 429 命中篇，下轮从此篇重核）。
- 旧队列分段余量：pool5-B 313 + pool5-C 120 + pool6-B 151
  + pool6-C 45 = 629 篇。
- 全队列剩余待核约 **827 篇**（round36 口径约 838 篇 −
  本轮已核 11 篇；另加本轮并行 pool40 净增，合并时由主线
  更新口径）。DOI 待核清零判据尚差约 827 篇（同口径，另加
  并行新圈净增）。下轮建议与并行批次错峰或进一步拉长
  间隔，避免同 IP 限流叠加。
