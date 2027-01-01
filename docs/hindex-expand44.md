# h-index expand44 (2027-01-01)

- 基线：HEAD 3952cd2，graph persons 20,190，图内已有 `h_index` 2,899 人，`data/hindex.csv` 主表 2,898 行。候选 **110 人**（沿用 Expand43 口径：尚无 h 者按 `weighted.score` 降序、同分按姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,541 人，其中有战力分 157 人、score 为空 1,384 人，取前 110 人，全部有战力分（score 15.5→1.5，战力第 2,359–13,081 名），以韩国 EDA/CNFET 组（SNU/UNIST）、imec 量子点 SWIR 组、TU Dresden Smart MPSoC 组、CERN switched-tank 组等近年论文作者为主；机构/bio 字段在图内多为空，锚点靠论文标题/venue/年份）。结果：填上 **12 人**，已检索留空 **98 人**，限流未检索 **0 人**（填上+留空=110），填充率 12/110≈10.9%（上轮 Expand43 为 5/110≈4.5%；本轮资深学者较多，Paul Heremans h=96、Steven Thijs h=25、Taewhan Kim h=23 为前三）。Top1000 候选 0 人（最高战力第 2,359 名），Top1000 覆盖维持 **443/1000（44.3%）**（按当前 graph 重算）。输出 `data/hindex_expand44.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,898+12=2,910 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 6、alphaXiv 3、Bohrium 1、AD Scientific Index 1、Scopus 指标经奖项聚合页转载 1（12 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 LiDAR/SWIR image sensor/Smart MPSoC radar/switched tank converter）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 110 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**复核**：12 条填上值全部经独立二次检索/开页核实，最高 Paul Heremans（h=96）alphaXiv 页明示 imec 薄膜电子/OLED/显示方向与 34,609 引用，与 TED 2023 SWIR 锚点机构/方向一致；复核纠正两条 exaly 旧版口径误读（Pablo Daniel Antoszczuk 现行 exaly 为 25 篇/207 引用/h=8，Stefano Michelis 为 37 篇/691 引用/h=15，均非分批初报的 documents/PR 口径）；Taewhan Kim Scopus 口径 h=23 与 CORE 提交表所列 Google Scholar h=31 为不同数据库口径，label 已披露不裸比。个别取舍：Yun-Tzu Chang Bohrium 记录混入 SOAS 政治学同名者论文、Sanghyeon Kim 三档 h 冲突（36/38/40）、Tara Esmaeilbeig 与 Thomas Watteyne exaly 碎片、Osvaldo Zambetti exaly 仅 1 篇碎片，均留空。自检：12 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（4–96）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 12+留空 98 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/alphaXiv/Bohrium/AD Scientific Index 均为自动生成聚合记录，Scopus 转载为二手口径，覆盖与口径与 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（98 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Amr W. Hassan | Visible h-index profiles use mismatched names or fields, with no anchor-matched ADC profile |
| Ikkyum Kim | Anchor-matched UNIST/Heechun Park works appear, but no h-index value is visible |
| Eunsol Jeong | Anchor-matched SNU works appear, but no h-index value is visible and a cultural-heritage namesake also appears |
| Shangfeng Qiu | Anchor-matched ADC works appear, but no h-index value is visible and other-field namesakes appear |
| Sojung Park | The visible h-index profile is for a chemistry researcher, not the standard-cell/Flip-FET author |
| Pooya Poolad | Anchor-matched JSSC LiDAR work appears, but no h-index value is visible |
| Yehyun Shin | Anchor-matched CNFET work appears, but no h-index value is visible for this author |
| Jaehoon Ahn | The visible indexed profile is a Sogang media-engineering namesake, not the SNU DTOC author |
| Kyungjoon Chang | Anchor-matched SNU DTOC works appear, but no h-index value is visible |
| Jian Shao | Anchor-matched DSSS work appears, but no h-index value is visible for this common name |
| Marcus van Ierssel | Anchor-matched die-to-die and high-speed-signaling works appear, but no h-index value is visible |
| Sungjun Yoon | The visible h-index profile is for an LG computer-vision namesake, not the ADC/transconductance-amplifier author |
| Yuanming Luo | Anchor-matched Inter-Cal work appears, but visible h-index-related records concern medical or other namesakes |
| Dhoui Lim | Anchor-matched UNIST placement work appears, but no h-index value is visible |
| Jooyeon Jeong | Visible profiles concern life-science, economics, or other namesakes, with no h-index for the EDA author |
| Kyu-Myung Choi | Anchor-matched Samsung/SNU DTOC identity is clear, but no h-index value is visible |
| Minhong Kim | The visible indexed profile is a sport-management namesake, not the memristive logic-in-memory author |
| Zhiyong Zhang | The anchor work sits on a merged dblp disambiguation record and no anchor-matched h-index value is visible |
| Haksoon Jung | No h-index value was visible for the KAIST/UNIST CNFET researcher in the search results |
| Heesoo Yang | No h-index value was visible for the KAIST/UNIST CNFET co-author, and other same-name profiles do not match the anchor |
| Huijuan Gu | No h-index profile matching the RFID displacement-sensor anchor was found |
| Jaeyong Jeong | No h-index value was visible for the KAIST compound-semiconductor researcher matching the CNFET anchor |
| Jianbo Wu | The visible h-index profile belongs to a different Jianbo Wu and does not match the Sichuan University RFID pipeline-corrosion anchor |
| Minho Park | No h-index value matching the UNIST CNFET co-author was visible; same-name profiles are in unrelated fields |
| Sanghyeon Kim | Matching KAIST profiles conflict on h-index (36, 38, and 40), so no single value can be filled, left blank per conflict rule |
| Seongju Kim | No h-index value was visible for the Hanbat/UNIST packaging and CNFET co-author |
| Seongmin Eum | No h-index value was visible for the CNFET co-author in the search results |
| Seunghun Baek | The visible h-index profile is a POSTECH AI researcher and does not match the CNFET anchor |
| Tara Esmaeilbeig | The visible exaly profile is a fragment covering only 2 papers, well below her actual publication record, so its h-index is not reliable |
| Yurim Choi | No h-index value matching the UNIST CNFET co-author was visible; same-name profiles are in unrelated fields |
| David C. Burnett | A same-name exaly h-index was visible but without anchor papers or affiliation confirming it is the Portland State mote/SRAM-PUF researcher |
| Thomas Watteyne | The visible exaly profile covers only 72 papers versus his much larger IoT/6TiSCH record, so it is a fragment and its h-index cannot be filled |
| Christopher T. Rodenbeck | No h-index value was visible for the NRL/Sandia radar and DSSS researcher |
| Eric G. Soenen | No h-index value was visible for the pipeline-ADC researcher matching the anchor |
| Jianming Lei | No h-index profile matching the Vis-NIR EVS anchor was found among same-name results |
| Jiawei Chen | No h-index profile matching the slotline-balun broadband PA anchor was found among same-name results |
| Jiwon Lee | No anchor-matching h-index profile found; same-name profiles in other fields |
| Juergen Hartmann | No anchor-matching h-index profile found; same-name profiles in radiometry/other fields |
| Junkyu Lee | No anchor-matching h-index profile found; same-name profiles in computing/finance/other fields |
| Kun-Woo Park | No visible h-index for KAIST ADC author; same-name profiles in medicine/other fields |
| Ling Xu | Common name; visible h-index profiles in materials/chemistry/medicine, none matching wake-up receiver anchor |
| Linhao Ma | No visible h-index for Tianjin University FBAR modulator author; same-name astrophysics profile |
| Martin Kinyua | No visible h-index profile for TSMC pipeline-ADC author found |
| Minhyun Jin | No visible h-index profile for imec SWIR author found; coauthor profiles only |
| Myeongju Park | No visible h-index profile for Incheon National University PAM-3 author found |
| Ningning Yan | No visible h-index profile matching Tianjin University SISL author found |
| Paul A. Warr | No visible h-index profile for University of Bristol bio-signal amplifier author found |
| Paweł Malinowski | No visible h-index profile for imec SWIR author found |
| Piash Das | No visible h-index profile for TU Dresden Smart MPSoC radar author found |
| Sanghune Park | No visible h-index profile for Samsung PLL author found; similar-name profiles only |
| Scott L. Miller | No h-index visible for the Texas A&M / Class-G PA anchor; common-name results dominate |
| Seung-Tak Ryu | KAIST professor identity confirmed but no visible h-index in search results |
| Tengfei Chang | No h-index visible for the Inria/Berkeley mote-on-chip author |
| Tetiana Baluta | No h-index visible for the TU Braunschweig/Infineon radar author |
| Tilo Schubert | No h-index visible for the TU Dresden MPSoC author |
| Vladimir Pejović | imec QD SWIR identity confirmed but no visible h-index |
| Wenlong Hu | Common name with distinct Guangdong mmWave and Tongji composite authors; no anchor-matched h-index visible |
| Wonsik Yu | No h-index visible for the Samsung Electronics PLL author |
| Xiaobin Zhao | No h-index visible for the Fudan analog front-end author; common-name risk |
| Xiuyin Zhang | SCUT identity confirmed but no visible h-index in search results |
| Xuan Cheng | No h-index visible for the HUST sparse CNN/ECG author; common-name risk |
| Ye-Dam Kim | KAIST ADC identity confirmed but no visible h-index |
| Yingxiang Liang | No anchor-matched profile or h-index visible |
| You-Chian-Chi Mai | No h-index visible for the vital-sign radar author |
| Yuanbo Zhang | Common name; prominent Fudan physics profile does not match QD SWIR anchor and no anchor h-index visible |
| Yun-Tzu Chang | Bohrium profile (12 papers, h=5) lists the TED 2023 QD SWIR anchor but also merges an unrelated SOAS politics namesake (Cities paper), merged record rejected |
| Yunlong Li | Common name; imec QD SWIR identity seen but no anchor-matched h-index visible |
| Zhixiang Luo | No h-index visible for the RISC-V crypto-SoC author |
| Zihan Li | Common name; no anchor-matched h-index profile visible |
| Ziyun Wu | Namesakes in unrelated fields; no D-Band anchor-matched h-index visible |
| Cheng Yang | Common name; Tianjin ionospheric identity confirmed but no matching h-index visible |
| Guillermo Castro | Common name; USC/PUCV channel-sounder identity confirmed but no matching h-index visible |
| Sara Faour | SRAM PUF identity confirmed but no h-index visible; same-name profiles in unrelated fields |
| Wen Du | Common name; leaky-wave paper found but no anchor-matched h-index visible |
| Zebin Chen | Multiple namesakes; crack-monitoring identity found but no matching h-index visible |
| Haidou Wang | RFID/crack identity confirmed but no h-index profile visible |
| Xiangyu Xie | Common name; RFID/crack identity confirmed but no matching h-index visible |
| Andreas Dixius | TU Dresden neural SoC identity confirmed but no h-index visible |
| Bongsu Kim | Multiple namesakes; no CDR anchor-matched h-index visible |
| Don Disney | GaN/power identity confirmed but no h-index visible |
| Dujie He | Frequency-multiplier anchor not matched to any visible h-index profile |
| Federico Iob | Switched-tank identity confirmed but no h-index visible |
| Jaemin Choi | Common name; sliding-block DFE paper found but no matching h-index visible |
| Jianli Liu | Common name; no SiGe VGA anchor-matched h-index visible |
| Jihong Li | Common name; noise-shaping SAR ADC identity found but no matching h-index visible |
| Jiuchun Jiang | Anchor-matching Research.com profile found but h-index value not visible; split Scopus profiles |
| Kartik Patel | Anchor identity confirmed (Nokia Bell Labs/IIT Gandhinagar) but no visible h-index profile |
| Ke Sun | Common name; no h-index profile matching fractional-divider anchor |
| Mina Ma | Anchor identity confirmed (USTC battery safety) but no visible h-index profile |
| Ming Lu | Common name; no h-index profile matching SiGe VGA anchor |
| Muchao Zhang | Anchor identity confirmed (Sichuan University RFID) but no visible h-index profile |
| Osvaldo Zambetti | Only exaly fragment with 1 article (h=1), omits earlier STMicroelectronics record, fragment rejected |
| Pengchuan Yang | No h-index profile matching crack monitoring/depth anchors |
| Qin Hu | Common name; no h-index profile matching inductorless optical receiver anchor |
| Richard George | Anchor identity confirmed (TU Dresden neural SoC) but no visible h-index; exaly profile appears merged/unrelated |
| Sheng Zhang | Common name; no h-index profile matching State Grid IPT harmonic anchor |
| Shengxiang Liu | No h-index profile matching fractional-divider anchor; visible profile is law/politics namesake |
| Shilin Shi | No h-index profile matching TJU SPDT anchor; visible exaly profile is oil-paper insulation namesake |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 110 人全部完成检索，未触发限流。
