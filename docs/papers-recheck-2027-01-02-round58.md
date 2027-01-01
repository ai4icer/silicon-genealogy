# 逐 DOI 复核第五十八轮（149 篇，完整，待核清零）

日期：2027-01-02。续第五十七轮续核点 pool56 第 1 篇
`10.1109/isscc42614.2022.9731776`，本轮核 pool56 全部 4 篇 +
pool57 全部 11 篇 + pool58 全部 32 篇 + pool59 全部 16 篇 +
pool60 全部 86 篇，合计 149 篇。Crossref `works/{doi}` 顺序低频
请求（间隔 ≥8.6 秒、polite-pool mailto），149 次请求全 200、
0 次 429，未触发硬停。原始响应存私有工作目录（不进公开仓）。
本轮未直接改 CSV，修正候选见下供集成。

## 结果：实质修正候选 1 行（作者名变音符号）

- 年份 149/149 一致；标题归一比对 147/149 一致，2 篇差异均为
  Crossref 标题中 `<sup>2</sup>` 上标标记带来的空格层差异
  （pool56 第 1 篇 `10.1109/isscc42614.2022.9731776` 主表
  `0.004mm2`、Crossref `0.004mm <sup>2</sup>`；pool56 第 4 篇
  `10.1109/esserc71398.2026.11782053` 主表 `1.52 Mparam/mm2`、
  Crossref `1.52 Mparam/mm <sup>2</sup>`），实质一致、保留主表。
- venue canonical 149/149 一致（container 与主表 venue 对应，
  含 ESSCIRC canonical、MWTL 新旧刊名
  Microwave and Wireless Components/Technology Letters 同刊）。
- venue 分布：TMTT 15、JSSC 12、TAP 12、ISSCC 10、IEDM 9、
  IEEE Sensors Journal 9、EDL 8、TED 8、MWTL 8、TCAS-I 6、
  VLSI 6、TCAS-II 6、TPEL 5、TCSI 4、DATE 3、TAES 3、
  ESSCIRC/IMS/TCAD/TGRS/ISCAS/A-SSCC/TII/TITS 各 2、
  TNANO/TCOM/TIE/DAC/ICCAD/CICC/JEDS/SSCL/TVT 各 1。
- 作者数 149/149 一致。作者逐字比对标记差异 10 篇，逐篇核后：
  - **修正候选 1 行**：pool58 第 2 篇
    `10.1109/esserc66193.2025.11214076` 主表作
    `Diego Pena-Colaiocco`、Crossref 作 `Diego Peña-Colaiocco`
    （Crossref 证据：该 DOI 作者列表含 ñ；主表其他作者名保留
    变音符号，如 `Horacio Londoño-Ramírez`，建议集成时统一为
    `Diego Peña-Colaiocco`，并注意图内同名节点合并）。
  - 其余 9 篇为格式层差异、保留主表：pool59 第 6、7、8 篇主表
    `Atharav`、Crossref `Atharav Atharav`（given/family 重复
    填充，同一人）；pool60 第 1、23、28、31 篇主表
    `Jae-Woo Park`、Crossref `Jaewoo Park`（连字符写法差异）；
    pool60 第 42 篇主表 `Horacio Londoño-Ramírez`、Crossref
    `Horacio Londoño Ramírez`（连字符差异）；pool60 第 86 篇
    主表 `Hieu Minh Pham`、Crossref `Hieu Pham`（主表更全）。

## 续核点与存量

- **本轮队列已清零**：上轮口径待核 149 篇 − 本轮已核 149 篇
  = **0 篇**。下一续核点为 pool61 第 1 篇
  `10.1109/cicc65509.2026.11509602`（本轮论文线新增，不在
  本轮复核范围；撰写时 pool61 已入队 8 篇，待核存量以集成时
  pool61 最终篇数为准）。
