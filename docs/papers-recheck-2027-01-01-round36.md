# 论文逐 DOI 复核（2027-01-01，第三十六轮 / expand36 第 6 项）

## 清单口径

- 接第三十五轮（`docs/papers-recheck-2027-01-01-round35.md`）
  续核点：pool5-A 余 100 篇（第 83–182 篇，按
  `docs/papers-pool5-batchA.md` 入选清单复核列「待」顺序、过滤
  至 `data/papers_extra.csv` 主表内共 182 篇，起于
  `10.1109/jssc.2022.3226489`、止于
  `10.23919/vlsicircuits52068.2021.9492336`，pool5-A 待核至此
  清零）；顺延 pool5-B 前 10 篇（按
  `docs/papers-pool5-batchB.md` 入选清单复核列「待」顺序、过滤
  至主表内共 334 篇，起于 `10.1109/cicc65509.2026.11509538`、
  止于 `10.1109/esserc71398.2026.11781926`），合计 **110 篇**
  （pool5-A 100 + pool5-B 10）。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带
  mailto（polite pool），顺序请求、未并行，请求起始间隔
  ≥3 秒；429 立即硬停、不重试、不换端点。脚本、原始 JSON 与
  日志在 goal hidden_files 的 `expand36_doi_recheck.*`（由
  expand35 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、
  µ→u、去 ISSCC session 编号前缀）、venue（container-title
  全称逐篇核对）、年份（published-print 优先）、作者人数与
  姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档（round35 合并注口径），不再建议改 ESSERC。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果

- 已核 **110 篇**（pool5-A 100 + pool5-B 10），全部
  HTTP 200，**无 429**、无错误。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数
    一致 110/110。
  - 姓名逐字一致 96/110；其余 14 篇差异均非误录，不修正：
    CSV「Jason Thaine Stauth」对 Crossref「Jason T. Stauth」
    7 篇（pool5-A 第 84/101/118/128/158/162/179 篇）与
    「Jason Stauth」1 篇（pool5-A 第 155 篇，中间名展开/
    缩写，保留仓内 canonical）；CSV「Rezwan A. Rasul」对
    Crossref「Rezwan A Rasul」3 篇（pool5-A 第 104/145/147
    篇，句点有无）；CSV「Il-Min Yi」对 Crossref
    「II-Min Yi」2 篇（pool5-A 第 106/107 篇，仓内 bios 以
    Il-Min Yi 为 canonical 且有公开页证据，疑 Crossref
    拼写差，保留不改）；pool5-A 第 180 篇
    （`10.23919/vlsicircuits52068.2021.9492354`）Crossref
    作者全为首字母形式（J. Lagos / N. Markulic /
    B. Hershberg / D. Dermit / M. Shrivas / E. Martens /
    J. Craninckx），CSV 全名系同圈记录展开（pool5-A 文档
    方法段已注明 J. Craninckx 变体展开口径），保留不改。
  - venue 逐篇核 container-title：110/110 标签无误
    （JSSC 23、TCAS-I 11、TCAS-II/CICC/ESSCIRC 各 9、
    ISSCC 8、RFIC 7、VLSI/ISCAS 各 6、SSCL/DAC 各 5、
    TMTT 4、TPEL/ASP-DAC/MWTL 各 2、A-SSCC/IEEE Sensors
    Journal 各 1）。其中 ESSCIRC 9 篇含 2026 年 ESSERC
    更名后 3 篇（pool5-B 第 8/9/10 篇，DOI 前缀
    `10.1109/esserc71398.2026.*`），按仓内 canonical
    ESSCIRC 计档正确、不修正；另 6 篇为 2021/2022 年
    ESSCIRC，标签正确。

## 修正建议（0 行）

本批无修正建议：标题、venue、年份、作者人数全部一致，
14 篇姓名差异均为中间名展开/缩写、句点、重音类拼写差或
首字母展开（见上），保留仓内 canonical 拼法。

## 剩余量与续核点

- pool5-A 待核清零。pool5-B 余 **324 篇**未核，下一续核点
  为 pool5-B 第 11 篇 `10.1109/esserc71398.2026.11782108`。
- 旧队列分段余量：pool5-B 324 + pool5-C 120 + pool6-B 151
  + pool6-C 45 = 640 篇。
- 全队列剩余待核约 **838 篇**（STATE 口径约 948 篇 − 本轮
  已核 110 篇；另加本轮并行 pool39 净增，合并时由主线更新
  口径）。DOI 待核清零判据尚差约 838 篇（STATE 口径，另加
  并行新圈净增）。
