# 论文逐 DOI 复核第四十一轮（2027-01-01）

## 范围与方法

- 续第四十轮续核点 pool5-B 第 259 篇
  `10.1109/tcad.2022.3163895`，本轮核 **110 篇**：pool5-B
  第 259–334 篇共 76 篇（该队列核完）+ pool5-C 第 1–34 篇
  共 34 篇（止于 `10.1109/esserc66193.2025.11213966`）。
- 队列构成动手前已复核：`docs/papers-pool5-batchB.md` 入选清单
  复核列「待」顺序过滤至 `data/papers_extra.csv` 主表内共
  334 篇（原始 335 篇，1 篇不在主表）；pool5-C 同法：
  `docs/papers-pool5-batchC.md` 入选清单「待」原始 124 篇，
  过滤至主表内共 120 篇（4 篇不在主表），与 pool5-B 队列
  无重叠。第 259/334 篇与 pool5-C 第 1/34/35 篇位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto，请求起始间隔
  ≥8.5 秒；429 硬停、不重试、不换端点（本轮未触发）。
  中途运行环境重启中断一次（已核 85 篇时），续跑时跳过已核
  DOI、只补余 25 篇，未重复查询。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC 场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归 ESSCIRC
  计档（round35 合并注口径）；本轮 8 篇 ESSCIRC 中 2021 年 3 篇
  container 为 ESSCIRC 全称、2025 年 1 篇与 2026 年 4 篇为
  ESSERC 全称，
  标签均无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand41_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool5-B 第 259–334 篇 + pool5-C 第 1–34 篇），
  全部 HTTP 200，无 429、无其他错误。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 103/110。
  - 姓名逐字不一致 7 篇，均为同一作者的中间名缩写或变音符号
    差异，非不同人、不建议改主表：
    `10.1109/ims19712.2021.9574876`、
    `10.1109/lmwc.2021.3064734` 主表 `Manos M. Tentzeris`
    vs Crossref `Manos Tentzeris`；
    `10.23919/date69613.2026.11539561`、
    `10.23919/date69613.2026.11539309`、
    `10.1109/esserc71398.2026.11782159`、
    `10.1109/jssc.2026.3650786`、
    `10.1109/vlsitechnologyandcir65830.2026.11577229`
    主表 `Borivoje Nikolic` vs Crossref `Borivoje Nikolić`
    （主表为 ASCII canonical 名，保留）。
  - venue 逐篇核 container-title：110/110 标签无误（JSSC 16、
    ISCAS 11、TPEL 8、ESSCIRC 8、TCAS-II 7、CICC 6、
    TCAS-I 5、TVLSI 5、TCAD 4、TED 4、VLSI 4、IMS 4、
    TPDS 3、TBioCAS 3、ISSCC 3、DAC 2、EDL 2、
    IEEE Sensors Journal 2、MWTL 2、DATE 2、A-SSCC 2、
    其余 7 类各 1）。其中 2 篇 MWTL（2021 年）container 为
    旧刊名 IEEE Microwave and Wireless Components Letters，
    主表标签 MWTL 为现行 canonical，不建议改。

## 修正建议（0 行）

本批 110 篇无修正建议：标题、venue、年份、作者人数全部一致，
7 处姓名差异仅中间名缩写/变音符号。

## 剩余量与续核点

- pool5-B 已核完（334/334）；pool5-C 余 **86 篇**未核
  （120 − 已核 34），下一续核点为 pool5-C 第 35 篇
  `10.1109/esserc66193.2025.11213989`。
- 旧队列分段余量：pool5-C 86 + pool6-B 151 + pool6-C 45
  = 282 篇。
- 全队列剩余待核约 **557 篇 + 本轮 pool44 净增**（上轮口径约
  667 篇 + pool43 净增 − 本轮已核 110 篇；pool43/pool44 并行
  批次净增待合并轮按实际代入）。DOI 待核清零判据尚差约
  557 + pool43/pool44 净增篇。
