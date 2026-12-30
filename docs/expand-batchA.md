# 扩批 A 核查日志 — Michiel Steyaert 毕业生整表

日期：2026-12-30。本批次只写批次文件，未合并、未改主表/README/STATE、未提交。

## 结论：整表找到，完成度 65/64（超额 1）

此前 TRX 批次 B 记「Steyaert 指导 64 名毕业博士但无公开整表」。本次找到两处互相印证的公开整表：

1. **Lirias CV**（https://lirias.kuleuven.be/cv?Username=u0014436 ）末尾
   「PhD Theses」节逐条列 65 篇博士论文，每条带导师角色标注：
   `(sup.)`=supervisor、`(cosup.)`=co-supervisor。例：
   `Reynaert, P., Steyaert, M. (sup.) (2006). CMOS Power Amplifiers for Wireless Communication.`
2. **MICAS 个人页**（https://micas.esat.kuleuven.be/team/michiel-steyaert ）
   「Graduated PhD's」链接指向按成员过滤的 dissertation 列表
   （member=00014436&type=dissertation），同为 65 条（姓名+论文题+年份），
   页内明文 "He was supervisor of 64 graduated Ph.D. students"、2024-10 退休。

口径对账：65 条中含 2025 年 Ruben Windey（Wevers 主导、Steyaert/Tavernier
共同指导，Steyaert 退休后毕业）；剔除该条恰为 64，与「64 名毕业博士」一致。
故整表完成度 **65/64**（含退休后共同指导 1 人），1992–2025 全覆盖。

## 产出

| 文件 | 行数（不含表头） |
|---|---|
| `data/advisor_edges_expand_batchA.csv` | 59（phd 单导 35 + co-advised 24） |
| `data/bios_expand_batchA.csv` | 7 |
| `data/name_zh_expand_batchA.csv` | 0（仅表头） |
| `data/field_tags_expand_batchA.csv` | 140 |

校验：与 `data/advisor_edges.csv` 按 (student, advisor) 查重 0 重复；
批次内 0 重复；evidence_url 全非空；confidence 全 L1、status 全 verified；
年份全部来自 Lirias/MICAS 整表，未编造。

## 入边名单（59 条，均为 → Michiel Steyaert，KU Leuven）

判定规则：Lirias 标注 Steyaert 为唯一 (sup.) 且无其他 (sup.)/(cosup.) 者记
`phd`；有其他共同导师、或 Steyaert 为 (cosup.) 者记 `co-advised`，
evidence_note 逐条抄录 Lirias 原文标注与论文题。

- phd 单导 35：Elly De Pelecijn 2021、Saurabh Agarwal 2018、Nicolas Butzen 2018、
  Athanasios Sarafianos 2017、Hans Meyvaert 2016、Piet Callemeyn 2015、
  Kameswaran Vengattaramane 2014、Fridolin Michel 2013、Tom Van Breussegem 2012、
  Xu Wu 2012、Christophe De Roover 2011、Pieter Palmers 2011、Filip Tavernier 2011、
  Mike Wens 2010、Koen Cornelissens 2010、Jean-Michel Redouté 2009、
  Wim Vereecken 2008、Wouter De Cock 2008、Willem Laflere 2007、Carolien Hermans 2007、
  Philippe Coppejans 2006、**Patrick Reynaert 2006**、Koen Mertens 2005、
  Jürgen Deveugele 2005、João Ramos 2005、Vesselin Vassilev 2004、Paul Leroux 2004、
  Tim Piessens 2003、Peter Vancorenland 2003、Koen Uyttenhove 2003、
  Carl De Ranter 2002、Bram De Muer 2002、Yves Geerts 2001、Mark Ingels 2000、
  Raf Roovers 1996。
- co-advised 24（括号内为共同导师）：Ruben Windey 2025（Wevers 主导+Tavernier）、
  Athanasios Ramkaj 2021（Tavernier 主导+Pelgrom）、Wouter Diels 2020（Tavernier 主导）、
  Filipe Baumgratz 2018（Tavernier+Bampi 主导）、Jeffrey Prinzie 2017（Leroux 主导）、
  Wouter Volkaerts 2015（Reynaert）、Henk Motte 2015（De Strycker+Chasles 共同指导）、
  Michal Rakowski 2014（De Meyer）、Maarten Tytgat 2014（Reynaert 主导）、
  Ying Cao 2013（Leroux）、Brecht Machiels 2012（Reynaert）、Hagen Marien 2012（Heremans 共同指导）、
  Jorg Daniels 2011（Dehaene）、Pieter Crombez 2009（Lauwereins）、Raf Schoofs 2007（Sansen）、
  Bert Serneels 2007（Dehaene）、Libin Yao 2005（Sansen 主导）、Anne Van Den Bosch 2003（Sansen）、
  Jan Vandenbussche 2002（Gielen）、Augusto Marques 1999（Sansen）、Vincenzo Peluso 1998（Sansen）、
  Jose Bastos 1998（Sansen）、Wim Dehaene 1996（Sansen）、Jose Silva-Martinez 1992（Sansen）。

**Reynaert 本人导师已核明文**：Lirias 标注 `Reynaert, P., Steyaert, M. (sup.) (2006)`，
单导，入边（此前「无明文不入」的结论由此更新）。

## 已有边查重（整表 65 − 已有 6 = 新增 59）

主表已有 Steyaert 入边 6 条未重复报：Peter R. Kinget 1996、Lianming Li 2011（co，
Lirias 标注 Steyaert+Reynaert 双 sup，与主表一致）、Jan Craninckx 1997、Jan Crols、
Marc Borremans、Johan Janssens。附带年份补全线索（供合并时回填主表，本批次未改主表）：
Crols 1997、Borremans 2002、Janssens 2001（Lirias/MICAS 整表年份，主表现为空）。

合并提示：主表中 Volkaerts/Tytgat/Machiels → Reynaert 现记 `phd`，
按 Lirias 标注三人均为 Reynaert+Steyaert 共同指导，合并时可考虑改 `co-advised`
（Lianming Li 的 Reynaert 边同理）。

## 同名消歧

- Saurabh Agarwal（KU Leuven 硅光子博士 2018）≠ 主表 Samarth Agarwal（Klimeck 学生）。
- Ying Cao（KU Leuven/SCK-CEN 抗辐射 TDC，2013）与主表其他 Cao 不同人；
  Xu Wu（KU Leuven DAC，2012）≠ 主表 Xue/Xuan/Xinhua Wu。
- Filipe Baumgratz 全名据 MICAS Alumni 表，Lirias 作 Dias Baumgratz, F.。
- Wouter Steyaert（Reynaert 学生）不在 Steyaert 整表内，未入边（同姓不同人）。

## 查无 / 排除

- **硕士毕业生**：未找到 Steyaert 硕士指导整表或逐人 promotor 明文，
  本批次 ms 边 0 条（不以合著/同组推断）。
- Limo 学位论文记录页（kuleuven.limo.libis.be）返回 403，未绕过；
  改用 Lirias CV + MICAS 整表双源，逐条措辞已核。
- Zhao Zhang→Yue 争议边与本批次无关，未触及；合著/同组者（如 Bart Philippe）
  无 supervisor 明文，未入边。
- 中文名：Ying Cao / Libin Yao / Xu Wu 未找到可确证的本人中文名公开证据
  （同名异人结果已排除），不猜拼音，name_zh 仅写表头。

## 简介与领域标签

- 简介 7 条（主表缺简介的新端点/组长）：Filip Tavernier、Paul Leroux、
  Jose Silva-Martinez、Mike Wens、Bram De Muer、Athanasios Ramkaj、Elly De Pelecijn；
  事实均来自打开的公开页（Springer 作者简介、KU Leuven 故事页、Texas A&M 讲座页、
  KU Leuven who's who），Reynaert/Prinzie/Volkaerts/Dehaene 主表已有简介未重复。
- field_tags 140 条：按各人论文题方向标注（analog 为主，含 adc/power/rf/rfic/trx/
  pll/rfid/eda/device），已剔除主表已有同名同标签（如 Volkaerts/Tytgat/Machiels 的 trx）。
