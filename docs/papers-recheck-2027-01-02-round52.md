# 论文逐 DOI 复核第五十二轮（2027-01-02）

## 范围与方法

- 续第五十一轮续核点 pool47 第 1 篇
  `10.1145/3394885.3431600`，计划核 110 篇：pool47
  全部 13 篇 + pool48 全部 37 篇 + pool49 全部 50 篇 +
  pool50 第 1–10 篇（10）。队列动手前已复核：各 pool
  篇数与上列一致（pool50 共 63 篇）、全部在
  `data/papers_extra.csv` 主表内、批内 DOI 唯一，续核点
  DOI 一致。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔 ≥8.6 秒；429 硬停、不重试、不换端点。同日有并行批次
  亦用 Crossref，故维持低频。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥场次号
  前缀与内嵌标记）、venue（container-title 全称逐篇核对）、
  年份（published-print 优先）、作者人数与姓名逐字比对。
  venue canonical 为 ESSCIRC：2024 年起更名的 ESSERC 归
  ESSCIRC 计档，本轮已核 1 篇 ESSCIRC 为 2025 年 ESSERC
  全称，标签无误。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在私有工作目录的
  `expand52_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表。

## 结果（85/110，429 硬停）

- 已核 **85 篇**（pool47 全部 13 篇 + pool48 全部 37 篇 +
  pool49 第 1–35 篇；ISCAS 11、DAC 8、DATE/IMS/TPEL
  各 6、JSSC 5、A-SSCC/EDL/TBioCAS 各 4、ICCAD/JEDS
  各 3、其余 17 个 venue 合计 25；2021–2026 年），全部
  HTTP 200；标题归一一致 85/85、年份一致 85/85、作者
  人数一致 85/85。
- 作者姓名逐字一致 77/85；不一致 8 篇均为表面差、非数据
  错误：4 篇主表作 `Rasit O. Topaloglu`、Crossref 展开为
  `Rasit Onur Topaloglu`（pool47 第 1、7、9、11 篇）；
  4 篇主表作 `André Bourdoux`、Crossref 作
  `Andre Bourdoux`（pool49 第 25、30、32、33 篇，重音
  符号有无之差）。
- venue container-title 与主表标签逐篇相符 84/85；
  不一致 1 篇为实质误标，修正建议 1 行：pool49 第 27 篇
  `10.1109/biocas61083.2024.10798279`，Crossref
  container-title 为「2024 IEEE Biomedical Circuits and
  Systems Conference (BioCAS)」，属 BioCAS 会议论文，
  主表原标 `TBioCAS`（期刊）有误，建议改为 `BioCAS`
  （与往轮同类修正一致；本轮未改主表，待合并时处理）。
- 第 86 个请求 pool49 第 36 篇 `10.1109/tmtt.2024.3439522`
  触发 Crossref **429，按规则硬停**，该篇未核成，其后
  24 篇未请求、不重试不换端点。
- **续核点：pool49 第 36 篇 `10.1109/tmtt.2024.3439522`**
  （下一轮从此篇续核，队列为 pool49 第 36–50 篇 +
  pool50 第 1–10 篇 + 后续 pool）。
- 待逐 DOI 复核存量：基线 315 − 本轮已核 85 + pool55
  新增 0 = **230 篇**（未计本轮并行新增论文，合并时以
  主表口径为准）。
