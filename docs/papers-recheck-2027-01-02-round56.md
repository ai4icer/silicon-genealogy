# 论文逐 DOI 复核第五十六轮（2027-01-02）

## 范围与方法

- 续第五十五轮续核点 pool50 第 27 篇
  `10.1145/3676536.3676818`，原计划核约 110 篇：pool50
  第 27–63 篇（37）+ pool51 全部 53 篇 + pool52 全部
  13 篇 + pool53 第 1–7 篇（7）。队列动手前已复核：
  pool50/51/52/53 篇数分别为 63/53/13/53，续核点 DOI
  一致，计划队列 110 篇 DOI 唯一、全部在
  `data/papers_extra.csv` 主表内。
- 逐 DOI 核查 Crossref `works/{doi}`（polite-pool
  mailto UA、间隔 2 秒、顺序不并行），对照主表行
  title/venue/year/authors：标题与作者做去变音符号、
  去标点归一后逐字/逐序比对；年份认主表年份落在
  Crossref published/published-print/published-online/
  issued 年份集合内；venue 按 container-title/event
  关键词映射 canonical 缩写比对。在第 80 个请求
  （pool51 第 43 篇 `10.1109/tcad.2024.3479969`）返回
  **429**，按口径硬停不绕、未重试。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索
  不作证据）。本轮只写本文件，未改任何 CSV（已核 79 篇
  无实质修正行，见下）。

## 结果（79/110，Crossref 429 硬停）

- 已核 **79 篇**（pool50 第 27–63 篇 37 篇 + pool51
  第 1–42 篇 42 篇；venue 分布 DATE 13、ASP-DAC 8、
  JSSC 6、DAC 6、ICCAD 5、TCAS-I 5、TCAS-II 5、TAP 4、
  ISCAS 3、TCAD 3、IEEE Sensors Journal 2、ISSCC 2、
  TMTT 2、TVLSI 2、TVT 2、Nature Electronics 2、RFIC 2、
  IMS/MWTL/SSCL/TBioCAS/TPEL/VLSI/CICC 各 1），请求账目：
  发出 80 个请求，79 次 200、1 次 429 硬停。
- 年份 79/79 一致；venue canonical 79/79 一致（1 篇
  container 为 `International Solid- State Circuits
  Conference` 连字符后带空格，属 Crossref 排版噪声，
  与主表 ISSCC 一致）。标题/作者归一比对共标记 6 篇
  差异，逐篇核后**全部为格式层差异，实质修正 0 行**：
  1. pool50 第 34 篇 `10.1109/isscc42614.2022.9731558`
     （ISSCC 2022）：Crossref 标题含
     `0.84mm<sup>2</sup>` 上标标记，主表作 `0.84mm2`，
     同一标题。
  2. pool50 第 51 篇 `10.1109/tcsii.2026.3729764`
     （TCAS-II 2026）：Crossref 标题含斜体/下标标记
     （`V<sub>TH</sub>`、`I<sub>D</sub>`），主表作
     `V TH`、`I D`，同一标题。
  3. pool51 第 33 篇 `10.1109/isscc49657.2024.10454394`
     （ISSCC 2024）与第 38 篇
     `10.1038/s41928-023-01021-y`（Nature Electronics
     2023）：主表作者作 `Sachin S. Sapatnekar`，Crossref
     given name 只到 `Sachin Sapatnekar`（缺中间名首字母），
     主表信息更全，保留主表、不作修正。
  4. pool51 第 37 篇 `10.1109/jssc.2020.3041874`
     （JSSC 2021）：Crossref 标题含 `<i>Sub-μWRComm</i>`
     斜体标记，主表无标记，同一标题。
  5. pool51 第 40 篇 `10.1109/rfic70222.2026.11602313`
     （RFIC 2026）：Crossref 标题含 HTML 实体
     `&lt;-71 dBm`，主表作 `<-71 dBm`，同一标题。
- **续核点：pool51 第 43 篇 `10.1109/tcad.2024.3479969`**
  （下一轮从此篇续核，队列为 pool51 第 43–53 篇 +
  pool52 + pool53 + pool54 + pool56 + pool57 + pool58，
  及后续新入队 pool）。
- 待逐 DOI 复核存量：**157 篇**（上轮口径 236 篇 −
  本轮已核 79 篇 = 157。构成为 pool51 余 11 + pool52 13 +
  pool53 53 + pool54 33 + pool56 4 + pool57 11 +
  pool58 32；本轮并行新入队论文合并时另加，以主表口径
  为准）。
