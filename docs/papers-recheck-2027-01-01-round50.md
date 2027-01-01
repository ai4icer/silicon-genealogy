# 论文逐 DOI 复核第五十轮（2027-01-01）

## 范围与方法

- 续第四十九轮续核点 pool44 第 102 篇
  `10.1109/tcsii.2025.3638907`（上轮该篇触发 Crossref 429
  硬停未核成），本轮核 **110 篇**：pool44 第 102–144 篇共
  43 篇 + pool45 第 1–67 篇共 67 篇，**110/110 全部核完，
  未触发 429**。
- 队列构成动手前已复核：`data/papers_pool44.csv` 144 篇、
  `papers_pool45.csv` 76 篇，文件顺序，全部在
  `data/papers_extra.csv` 主表内、批内无重复、段间无重叠
  （110 篇 DOI 唯一）；pool44 第 102 篇与续核点一致。
- Crossref `api.crossref.org/works/{doi}` 顺序查询、未并行，带
  polite-pool `mailto` 参数且 User-Agent 含 mailto；请求起始
  间隔 ≥8.6 秒；429 硬停、不重试、不换端点（本轮未触发）。
  同日有并行批次亦用 Crossref，故维持低频。
- 逐篇对照主表与 Crossref 注册记录：标题（归一化、剥 ISSCC
  场次号前缀）、venue（container-title 全称逐篇核对）、年份
  （published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。脚本、对照 JSON 与日志在私有工作目录的
  `expand50_doi_recheck.*`（私有目录，未入仓）。
- 本轮只写本文件，未改主表。

## 结果（110/110）

- 已核 **110 篇**（TMTT 20、TCAS-II 14、JSSC 14、ISSCC 10、
  A-SSCC 9、TPEL 8、TVLSI 4、IEEE Sensors Journal 4、ISCAS 3、
  SSCL 3、TED/TCAS-I/TCAD/OJ-SSCS/RFIC/VLSI 各 2、其余 7 个
  venue 各 1），全部 HTTP 200；年份一致 110/110、作者人数
  一致 110/110、作者姓名逐字一致 110/110、venue
  container-title 与主表标签逐篇相符 110/110。
- 标题归一一致 105/110；不一致 5 篇逐篇人工核对均为
  Crossref 标题内嵌 HTML 标记（`<sub>`/`<sup>`/`<i>`）造成的
  归一假阳性，剥标记后与主表逐字相同，非数据错误：
  `10.1109/tmtt.2023.3322742`（P<sub>sat</sub>）、
  `10.1109/isscc42614.2022.9731596`（mm<sup>2</sup>）、
  `10.1109/jssc.2022.3161340` 与 `10.1109/lmwc.2021.3062901`
  （<i>μ</i>W）、`10.1109/rfic61187.2024.10600047`
  （1/f<sup>3</sup>）。修正建议 0。
- **续核点：pool45 第 68 篇 `10.1109/tpel.2023.3311231`**
  （下一轮从此篇续核，队列为 pool45 第 68–76 篇 + 后续 pool）。
- 待逐 DOI 复核存量：上轮 387 − 本轮已核 110 = **277 篇**
  （387 口径已含 pool52 新增 13 篇）。
