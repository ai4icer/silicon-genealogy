# 论文逐 DOI 复核（2027-01-01，第三十二轮 / expand32 第 6 项）

## 清单口径

- 接第三十一轮（`docs/papers-recheck-2027-01-01-round31.md`）与
  STATE.md：先核 pool33 余 84 篇（`data/papers_pool33.csv`
  第 81–164 行，文件顺序，起于 round31 遇 429 未核的
  `10.1109/tcsii.2024.3357066`），其后旧池 pool4-A 余 30 篇起
  核 26 篇（按 `docs/papers-pool4-batchA.md` 入选清单「待补」
  顺序、过滤至 `data/papers_extra.csv` 主表内，起于
  `10.1109/iccad51958.2021.9643435`、止于
  `10.1109/tvlsi.2020.3041665`），合计 **110 篇**。pool33 待核
  至此清零。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带
  mailto（polite pool），顺序请求、未并行，请求起始间隔
  ≥8 秒（与并行 pool35 分片错开）；429 立即硬停、不重试、
  不换端点。脚本、原始 JSON 与日志在 goal hidden_files 的
  `expand32_doi_recheck.*`（由 expand31 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、
  µ→u、去 ISSCC session 编号前缀）、venue（container-title
  全称逐篇核对）、年份（published-print 优先）、作者人数与
  姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果

- 已核 **110 篇**（pool33 84 + 旧池 pool4-A 26），全部
  HTTP 200，**无 429**、无错误。
  - 年份一致 110/110；作者人数一致 110/110。
  - 标题归一化一致 100/110；余 10 篇均为 Crossref 标题带
    `<sub>`/`<i>` 上下标/斜体标签、剥标签后仅空格差异的
    表面差，实为同一标题，不修正（均 pool33）：
    第 119 行（`10.1109/ted.2025.3584327`，ION/IOFF 下标）、
    第 123 行（`10.1109/ted.2025.3545391`，Al0.8Sc0.2N
    下标）、第 126 行（`10.1109/ted.2025.3545002`，Ga2O3
    下标）、第 128 行（`10.1109/ted.2025.3526118`，β-Ga2O3
    下标）、第 134 行（`10.1109/ted.2023.3337756`，β 斜体+
    Ga2O3 下标）、第 140 行（`10.1109/ted.2023.3293456`，
    O2/β-Ga2O3 下标）、第 145 行
    （`10.1109/ted.2023.3279064`，HfO2 下标）、第 149 行
    （`10.1109/ted.2021.3139570`，ZrO2 下标）、第 150 行
    （`10.1109/ted.2022.3143472`，β-Ga2O3 下标）、第 151 行
    （`10.1109/ted.2021.3138954`，fT×LG 下标）。
  - 姓名逐字一致 107/110；其余 3 篇差异均非误录，不修正
    （均旧池 pool4-A）：`10.1109/iccad51958.2021.9643543`
    CSV「Sung Kyu Lim」对 Crossref「Sung-Kyu Lim」、
    `10.1109/iedm19574.2021.9720690` CSV「Sung Kyu Lim」对
    Crossref「Sung-kyu Lim」（连字符有无/大小写，保留仓内
    canonical 拼法）；`10.1109/iedm19574.2021.9720512` CSV
    「Chenming Hu」对 Crossref「Chenming HU」（大小写差）。
  - venue 逐篇核 container-title：110/110 标签无误
    （TED 78、TCAS-II 6、ICCAD 6、IEDM 4、TIE 3、TVLSI 3、
    Nature Electronics 3、TPEL 2、TCAD/TCAS-I/TCOM/TEMC/
    TMTT 各 1），**无 venue 修正**。

## 修正建议

- 无。本轮 110 篇 venue 全部与 Crossref container-title
  对应，无需改 pool 文件或 papers_extra.csv。

## 剩余量与续核点

- pool33 待核清零。旧池 pool4-A 余 **4 篇**未核，下一续核点
  为 pool4-A `10.1109/tvlsi.2020.3042411`；其后 pool4-B、
  pool5-A/B/C、pool6-B/C 旧队列（见 round30），另 pool34
  新增 64 篇待核（STATE 口径）。
- 全队列剩余待核约 **538 篇**（STATE 口径约 648 篇 − 本轮
  已核 110 篇 = pool4-A 余 4 + pool34 64 + 旧池约 470；
  未含本轮并行 pool35 净增，合并后由主线更新口径）。
  DOI 待核清零判据尚差约 538 篇（另加 pool35 净增）。
