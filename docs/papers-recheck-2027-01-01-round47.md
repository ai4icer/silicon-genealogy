# 论文逐 DOI 复核第四十七轮（2027-01-01）

## 范围与方法

- 续第四十六轮续核点 pool38 第 27 篇
  `10.1109/tvlsi.2024.3497213`，本轮计划核 **110 篇**：
  pool38 第 27–29 篇共 3 篇（该队列至此核完）+
  pool39 第 1–32 篇共 32 篇 + pool40 第 1–18 篇共 18 篇 +
  pool41 第 1–19 篇共 19 篇 + pool42 第 1–38 篇共 38 篇。
  实际核 **110/110 篇**，全部 HTTP 200，未触发 429。
- 队列构成动手前已复核：`data/papers_pool38.csv` 29 篇、
  `papers_pool39.csv` 32 篇、`papers_pool40.csv` 18 篇、
  `papers_pool41.csv` 19 篇、`papers_pool42.csv` 40 篇，
  文件顺序，全部在 `data/papers_extra.csv` 主表内、批内无
  重复、段间无重叠（110 篇 DOI 唯一）；pool38 第 27 篇与
  续核点一致、第 29 篇
  `10.1109/vlsitechnologyandcir46769.2022.9830159`，pool42
  第 38 篇 `10.1109/tcsii.2020.3012386`、第 39 篇
  `10.1109/tmtt.2026.3672570` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔 ≥8.6 秒；429 硬停、不重试、不换端点（本轮未触发）。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC
  场次号前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档；本轮已核 8 篇 ESSCIRC 中 2021/2022/2023 年
  container 为 ESSCIRC 全称、2024/2025 年为 ESSERC 全称，
  标签均无误。MWTL 标签覆盖旧刊名 IEEE Microwave and
  Wireless Components Letters 与新刊名 IEEE Microwave and
  Wireless Technology Letters，逐篇 container 与年份对应，
  标签无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 私有工作目录 的
  `expand47_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。仓库并行批次
  未跟踪文件未触碰。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool38 第 27–29 篇 3 篇 + pool39
  第 1–32 篇 32 篇 + pool40 第 1–18 篇 18 篇 + pool41
  第 1–19 篇 19 篇 + pool42 第 1–38 篇 38 篇，止于
  `10.1109/tcsii.2020.3012386`），全部 HTTP 200，无 429、
  无其他错误。
  - 标题归一化一致 107/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 101/110。
  - 标题不一致 3 篇，均为 Crossref 带 `<sup>2</sup>` /
    `<sub>rms</sub>` 上下标标记、主表作纯文本的表面差，
    实为同一标题，不建议改主表：
    `10.1109/vlsitechnologyandcir46769.2022.9830159`
    （pool38 第 29 篇）、`10.1109/isscc42613.2021.9365821`
    （pool39 第 10 篇）、`10.1109/rfic61188.2025.11082954`
    （pool42 第 25 篇）。
  - 姓名逐字不一致 9 篇，均为连字符/空格/大小写/中间名表面
    差、人数与顺序一致，不建议改主表（主表拼写与图内人物
    节点对应，改名有串人风险，确证同一人拼写以人物页为准）：
    YoungGun Pu / Young-Gun Pu 或 Young Gun Pu 共 5 篇
    （`10.1109/iscas66217.2026.11562314` pool40 第 6 篇、
    `10.1109/tcsi.2025.3528747` pool40 第 8 篇、
    `10.1109/tpel.2022.3204548` pool40 第 12 篇、
    `10.1109/tpel.2021.3052198` pool40 第 14 篇、
    `10.1109/tvlsi.2026.3730411` pool40 第 15 篇）；
    SeongJin Oh / Seongjin Oh 或 Seong-Jin Oh 共 2 篇
    （`10.1109/isscc49661.2025.10904764` pool40 第 7 篇、
    `10.1109/tpel.2020.3024915` pool40 第 13 篇）；
    Ryuichi FUJIMOTO / Ryuichi Fujimoto
    （`10.1109/iscas51556.2021.9401657` pool42 第 9 篇）；
    Ruitao Ma / Ruitao Matthew Ma（Crossref 带中间名，
    `10.1109/isscc49663.2026.11409357` pool42 第 14 篇）。
  - venue 逐篇核 container-title：110/110 标签无误（JSSC
    16、ISCAS 10、TCAS-I 10、TVLSI 9、VLSI 8、ESSCIRC 8、
    TCAS-II 7、RFIC 7、ISSCC 5、TCAD 5、A-SSCC 4、CICC 4、
    TPEL 4、IEEE Sensors Journal 3、MWTL 2、TMTT 2、
    ASP-DAC 2、IMS 1、TIE 1、TBioCAS 1、JEDS 1）。

## 修正建议（0 行）

本批已核 110 篇无修正建议：venue、年份、作者人数全部一致，
3 处标题差异仅上下标标记、9 处姓名差异仅连字符/空格/大小写/
中间名。

## 剩余量与续核点

- pool38、pool39、pool40、pool41 队列已核完；pool42 余
  **2 篇**未核（40 − 已核至第 38 篇），下一续核点为 pool42
  第 39 篇 `10.1109/tmtt.2026.3672570`（下一轮从此篇起核，
  其后 pool43 起按编号顺序续；并行批次同用 Crossref 时
  仍守间隔、429 硬停）。
- 待核基数 487 篇（STATE 口径：上轮余 437 + pool49 新增
  50）− 本轮已核 110 = **余 377 篇**（pool42 余 2 +
  pool43 16 + pool44 144 + pool45 76 + pool46 39 +
  pool47 13 + pool48 37 + pool49 50 = 377，逐段实算一致；
  若并行批次新增论文圈，余量另加其净增）。
  DOI 待核清零判据尚差 377 篇（+ 并行批次净增）。
