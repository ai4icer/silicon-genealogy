# 论文逐 DOI 复核第四十六轮（2027-01-01）

## 范围与方法

- 续第四十五轮续核点 pool35 第 22 篇
  `10.1109/rfic54546.2022.9863198`，本轮计划核 **110 篇**：
  pool35 第 22–37 篇共 16 篇（该队列至此核完）+
  pool36 第 1–45 篇共 45 篇 + pool37 第 1–23 篇共 23 篇 +
  pool38 第 1–26 篇共 26 篇。实际核 **110/110 篇**，全部
  HTTP 200，未触发 429。
- 队列构成动手前已复核：`data/papers_pool35.csv` 37 篇、
  `papers_pool36.csv` 45 篇、`papers_pool37.csv` 23 篇、
  `papers_pool38.csv` 29 篇，文件顺序，全部在
  `data/papers_extra.csv` 主表内、批内无重复、段间无重叠；
  pool35 第 22 篇与续核点一致、第 37 篇
  `10.1109/tuffc.2022.3147973`，pool38 第 26 篇
  `10.1109/tvlsi.2024.3508079`、第 27 篇
  `10.1109/tvlsi.2024.3497213` 位置无误。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔 ≥8.6 秒；429 硬停、不重试、不换端点（本轮未触发）。
  中途运行环境重启致脚本在第 13 篇后中断，已按已落盘 JSON
  断点续跑补齐余 97 篇，未重复请求已核篇目。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC
  场次号前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档；本轮已核 3 篇 ESSCIRC 中 2021/2022 年
  container 为 ESSCIRC 全称、2026 年 1 篇为 ESSERC 全称，
  标签均无误。MWTL 标签覆盖旧刊名 IEEE Microwave and
  Wireless Components Letters 与新刊名 IEEE Microwave and
  Wireless Technology Letters，逐篇 container 与年份对应，
  标签无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在 goal hidden_files 的
  `expand46_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表，未 build/commit。仓库并行批次
  未跟踪文件未触碰。

## 结果（110/110 完成，无 429）

- 已核 **110 篇**（pool35 第 22–37 篇 16 篇 + pool36
  第 1–45 篇 45 篇 + pool37 第 1–23 篇 23 篇 + pool38
  第 1–26 篇 26 篇，止于 `10.1109/tvlsi.2024.3508079`），
  全部 HTTP 200，无 429、无其他错误。
  - 标题归一化一致 105/110；年份一致 110/110；作者人数一致
    110/110；姓名逐字一致 107/110。
  - 标题不一致 5 篇，均为 Crossref 带 `<sup>2</sup>` /
    `<sub>rms</sub>` / `<i>V<sub>DD</sub></i>` 上下标标记、
    主表作纯文本的表面差，实为同一标题，不建议改主表：
    `10.1109/tcsii.2022.3185455`（pool35 第 26 篇）、
    `10.1109/tmtt.2024.3363465`（pool35 第 30 篇）、
    `10.1109/isscc42614.2022.9731105`（pool38 第 7 篇）、
    `10.1109/isscc42614.2022.9731763`（pool38 第 8 篇）、
    `10.1109/lmwc.2021.3062027`（pool38 第 14 篇）。
  - 姓名逐字不一致 3 篇，均为连字符/大小写表面差、人数与
    顺序一致，不建议改主表（主表拼写与图内人物节点对应，
    改名有串人风险，确证同一人拼写以人物页为准）：
    `10.1145/3489517.3530542`（pool36 第 6 篇，
    Mohamed Abdel-moneum / Abdel-Moneum）、
    `10.23919/vlsitechnologyandcir65189.2025.11074855`
    （pool36 第 43 篇，Hyung Seok Kim / Hyung-Seok Kim、
    Dongseok Shin / Dong Seok Shin）、
    `10.1109/lmwt.2025.3558187`（pool38 第 13 篇，
    Ja-Yol Lee / Jayol Lee）。
  - venue 逐篇核 container-title：110/110 标签无误（TCAS-I
    14、TMTT 14、TCAS-II 11、JSSC 11、A-SSCC 8、ISSCC 8、
    MWTL 8、VLSI 7、TVLSI 6、RFIC 5、ESSCIRC 3、IMS 3、
    SSCL 2、ISCAS 2、TUFFC 1、ASP-DAC 1、DAC 1、IEDM 1、
    CICC 1、OJ-SSCS 1、DATE 1、TED 1）。

## 修正建议（0 行）

本批已核 110 篇无修正建议：venue、年份、作者人数全部一致，
5 处标题差异仅上下标标记、3 处姓名差异仅连字符/大小写。

## 剩余量与续核点

- pool35、pool36、pool37 队列已核完；pool38 余 **3 篇**
  未核（29 − 已核至第 26 篇），下一续核点为 pool38
  第 27 篇 `10.1109/tvlsi.2024.3497213`（下一轮从此篇起核，
  其后 pool39 起按编号顺序续；并行批次同用 Crossref 时
  仍守间隔、429 硬停）。
- 待核基数 547 篇（STATE 口径：上轮已核 110 后余 510 +
  pool48 新增 37）− 本轮已核 110 = **余 437 篇**
  （pool38 余 3 + pool39 32 + pool40 18 + pool41 19 +
  pool42 40 + pool43 16 + pool44 144 + pool45 76 +
  pool46 39 + pool47 13 + pool48 37 = 437，逐段实算一致；
  若并行批次新增论文圈，余量另加其净增）。
  DOI 待核清零判据尚差 437 篇（+ 并行批次净增）。
