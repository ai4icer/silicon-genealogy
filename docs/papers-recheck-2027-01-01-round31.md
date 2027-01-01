# 论文逐 DOI 复核（2027-01-01，第三十一轮 / expand31 第 6 项）

## 清单口径

- 接第三十轮（`docs/papers-recheck-2027-01-01-round30.md`）与 STATE.md：
  本轮先核 pool33 全部 164 篇中前约 110 篇（`data/papers_pool33.csv`
  第 1–110 行，文件顺序），其后旧池续核点为 pool4-A 余 30 篇起。
- 实际核完 **80 篇**（pool33 第 1–80 行）后，第 81 行请求返回
  **HTTP 429**，按护栏立即硬停：不重试、不换端点、不绕行（并行
  pool34 分片同期也在用 Crossref）。第 81 行未核，不计入已核数。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥7.5 秒；
  429 立即硬停、不重试、不换端点。脚本、原始 JSON 与日志在 goal
  hidden_files 的 `expand31_doi_recheck.*`（由 expand30 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、µ→u、
  去 ISSCC session 编号前缀）、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **80 篇**，全部 HTTP 200；第 81 行
  （DOI `10.1109/tcsii.2024.3357066`，papers_extra 数据行 6247）
  返回 429 后硬停，本轮无其他错误。
  - 年份一致 80/80；作者人数一致 80/80；姓名逐字一致 80/80。
  - 标题归一化一致 73/80；余 7 篇均为 Crossref 标题带
    `<sub>`/`<sup>` 上下标标签、剥标签后仅空格差异的表面差，
    实为同一标题，不修正：pool33 第 14 行
    （`10.1109/led.2025.3598936`，Cr2O3/Ga2O3 下标）、第 37 行
    （`10.1109/led.2024.3400990`，HfO2 下标）、第 49 行
    （`10.1109/led.2022.3218862`，HfZrOx 下标 x）、第 52 行
    （`10.1109/iedm45741.2023.10413782`，Ga2O3/Pout/fT/fmax
    下标）、第 59 行（`10.1109/isscc42615.2023.10067383`，
    aFrms 下标 rms）、第 60 行
    （`10.1109/isscc42613.2021.9365931`，%RH2 上标 2）、
    第 67 行（`10.1109/jssc.2023.3307427`，mm2 上标 2）。
  - venue 逐篇核 container-title：80/80 标签无误（EDL 50、
    JEDS 6、MWTL 6、ISCAS 3、ISSCC 3、TCAS-I 3、JSSC 2、
    TCAS-II 2、CICC/IEDM/IMS/OJ-SSCS/IEEE Sensors Journal
    各 1），**无 venue 修正**。

## 修正建议

- 无。本轮 80 篇 venue 全部与 Crossref container-title 对应，
  无需改 pool 文件或 papers_extra.csv。

## 剩余量与续核点

- pool33 余 **84 篇**未核（第 81–164 行），下一续核点为 pool33
  第 81 行 DOI `10.1109/tcsii.2024.3357066`（429 未核，下一轮
  从该行起重试）；其后旧池续核点 pool4-A 余 30 篇起
  （`10.1109/iccad51958.2021.9643435`，见 round30）。
- 全队列剩余待核约 **584 篇**（STATE 口径约 664 篇 − 本轮已核
  80 篇 = pool33 余 84 + 旧池约 500；未含本轮并行 pool34 净增，
  合并后由主线更新口径）。DOI 待核清零判据尚差约 584 篇
  （另加 pool34 净增）。
