# 论文逐 DOI 复核第五十一轮（2027-01-01）

## 范围与方法

- 续第五十轮续核点 pool45 第 68 篇
  `10.1109/tpel.2023.3311231`，计划核 110 篇：pool45
  第 68–76 篇（9）+ pool46 全部 39 篇 + pool47 全部 13 篇 +
  pool48 全部 37 篇 + pool49 第 1–12 篇（12）。队列动手前已
  复核：各 pool 篇数与上列一致、全部在 `data/papers_extra.csv`
  主表内、批内 DOI 唯一，续核点 DOI 一致。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔 ≥8.6 秒；429 硬停、不重试、不换端点。同日有并行批次
  亦用 Crossref，故维持低频。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥场次号
  前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在私有工作目录的
  `expand51_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件与 `docs/corresponding-expand51.md`，未改主表。

## 结果（48/110，429 硬停）

- 已核 **48 篇**（DATE/TCAS-I 各 6、VLSI 5、TVLSI/ASP-DAC
  各 4、TPEL/TAP/TCAD 各 3、CICC/DAC/IEEE Sensors Journal
  各 2、其余 7 个 venue 各 1；2021–2026 年），全部 HTTP 200；
  年份一致 48/48、作者人数一致 48/48、作者姓名逐字一致
  48/48、venue container-title 与主表标签逐篇相符 48/48。
- 第 49 个请求 pool47 第 1 篇 `10.1145/3394885.3431600`
  触发 Crossref **429，按规则硬停**，该篇未核成，其后 61 篇
  未请求、不重试不换端点。
- 标题归一一致 47/48；不一致 1 篇为 Crossref 标题内嵌
  `<sup>` 标记造成的归一假阳性，剥标记后与主表逐字相同，
  非数据错误：`10.1109/vlsitechnologyandcir46769.2022.9830305`
  （mm<sup>2</sup>）。修正建议 0。
- **续核点：pool47 第 1 篇 `10.1145/3394885.3431600`**
  （下一轮从此篇续核，队列为 pool47 第 1–13 篇 + pool48 +
  pool49 第 1–12 篇 + 后续 pool）。
- 待逐 DOI 复核存量：基线 330 − 本轮已核 48 = **282 篇**
  （未计本轮并行新增论文，合并时以主表口径为准）。
