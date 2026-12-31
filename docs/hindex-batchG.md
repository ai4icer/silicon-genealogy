# h-index batch G (2026-12-31)

- 基线：`data/hindex.csv` 主表 270 人（本批未修改主表）。
- 候选：120 人 = 导师端点无 h 者优先 62 人 + `graph.json` persons `weighted.score` 降序无 h 者补足 58 人。
- 结果：填上 **77 人**，留空 **43 人**（77+43=120）。输出 `data/hindex_batchG.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。
- 别名剔除（主表已有 h，不重复填）：Gabriel Rebeiz（主表 Gabriel M. Rebeiz h=110）、Howard C. Luong（Howard Cam Luong h=46）、Mark A. Horowitz（Mark Horowitz h=103）、Ben Seng-Pan U（Seng-Pan U h=37）、James K. Roberge（与 James Kerr Roberge 同一人重复端点，保留后者判定）。

## 方法与口径警告

- 逐人公开源检索：exaly、AD Scientific Index、Bohrium、alphaXiv、大学页、ORCID、Epsilon/Science Explorer/Rankless 等；仅当机构、方向、论文量与图内信息一致时填值，同名存疑留空。
- OpenAlex 与 Semantic Scholar API 本批均触发 429 限流后硬停，未再重试；仅早期已成功返回的 OpenAlex 记录与搜索索引中偶然出现的缓存摘要被引用。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv）通常高于 exaly/OpenAlex 系；拆分/部分记录在 `source_label` 标 `(split/partial record; lower bound)`，疑合并记录标 caution，逐行以来源与日期为准。
- Ray Chen 一行记录名为 Ray T. Chen（UT Austin photonics），导师端点身份为假定；Bin Gao 一行假定为清华忆阻器/神经形态 Bin Gao（OpenAlex h=77/447 works，另一 OpenAlex 衍生源 h=67/358 papers），均已在 label 标注 caution。

## Top 5（本批）

1. Bin Gao — h=77（OpenAlex (identity assumed: Tsinghua memristor/neuromorphic; caution)）
2. Andrea Leonardo Lacaita — h=71（OpenAlex）
3. Jianshi Tang — h=64（exaly）
4. Ray Chen — h=62（exaly (as Ray T. Chen)）
5. Qiang Li — h=58（exaly）

## 留空名单及原因（43 人）

| name | reason |
|---|---|
| Na Yan | Fudan RF professor (47 graph papers); only tiny exaly splits found (3 docs, h=3), too partial; no Bohrium/AD clean record |
| Jin Liu | UT Dallas analog professor; no public h-index value found; common name, namesake records not attributable |
| Wim Dehaene | KU Leuven MICAS professor; Research.com/alphaXiv pages exist but expose no numeric h in fetched text |
| Xun Luo | Shenzhen Univ/UESTC PLL professor; exaly h=24 record appears merged with medical namesake (Surgery top field), no clean alternative found |
| Zheng Wang | exaly UESTC record split (1 pub); OpenAlex-derived record merged with Purple Mountain THz homonym h=10, cannot confirm |
| Thomas H. Lee | Stanford CMOS RF professor; no public h-index value found in AD/alphaXiv/exaly/university sources searched |
| James Kerr Roberge | MIT analog professor (d.2014); no public h-index record found |
| Phillip E. Allen | Georgia Tech CMOS analog emeritus; no public h-index value found in sources searched |
| Daryl Egbert Hooper | La Trobe amplifier design (1930-1985); no public h-index record |
| Lei Xu | Fudan MEMS/sensor exaly record h=13 cannot be confirmed as the doctoral advisor Lei Xu; homonym risk |
| Donald O. Pederson | UC Berkeley SPICE pioneer (1925-2011); no public h-index record found |
| Rong Luo | exaly record h=24 partner profile does not confirm Tsinghua EE Rong Luo; homonym risk |
| Xiaohua Tian | exaly h=20 record is materials-science homonym; SJTU wireless-networking Xiaohua Tian record not found |
| Gerald DeJean | Raytheon RF photonic industry researcher (70+ papers); no public h-index record found in search |
| Terri Fiez | Oregon State/CU Boulder analog, 150+ publications; no public h-index value found after second-source retry |
| Haifeng Zhang | HIT aerospace sensors; available records merge multiple same-name HIT researchers (OpenAlex-derived h=48 mixes surface modification/photocatalysis; exaly h=42/h=14 records are other sensor subfields); no clean record |
| Zeyi Wang | Tsinghua CS EDA professor (degree 1965, parasitic extraction); no public h-index record found |
| Paul R. Gray | UC Berkeley analog emeritus, 150+ articles; Research.com page exists but exposes no numeric h; no other clean value found |
| Gary S. May | UC Davis chancellor / Georgia Tech ECE, 200+ articles; no public h-index value found after retry |
| Yu Zhou | HIT Shenzhen quantum photonics professor (PhD NTU 2019, ORCID 0009-0001-1870-2305); only h record found (OpenAlex-derived h=16) belongs to a battery/ceramics namesake at HIT; no clean record for this person |
| Laurence B. Milstein | UCSD spread-spectrum/CDMA emeritus; no public h-index value found after retry |
| Prasad S. Gudem | Qualcomm VP / UCSD adjunct RFIC, 50+ IEEE publications; no public h-index value found after retry |
| Yongtan Liu | HIT radar academician (CAS/CAE, born 1936); no public h-index record found, exaly only lists him in institution year tables |
| Andreas Andreou | JHU neuromorphic/sensory microsystems; alphaXiv record is XR namesake (h=3), exaly/Research.com records merged with namesakes; no clean record |
| Joel L. Dawson | MIT RF PA / Eta Devices co-founder; no public h-index value found after retry |
| Jim Plummer | Stanford EE former dean; already investigated in batch F: exaly split h=15 and Research.com record mixes medical namesake; left blank again |
| Xiaofang Zhou | Fudan School of Microelectronics associate professor (ORCID 0000-0001-5574-8137); large h records (exaly h=74, OpenAlex-derived h=72) belong to University of Queensland database namesake; no clean record for Fudan person |
| Mitchell D. Trott | MIT EECS 1992-98, later HP Labs/Google information theory; no public h-index value found after retry |
| Dejan Marko Markovic | UCLA neuromodulation/VLSI; Research.com page exists but exposes no numeric h; exaly records are namesakes |
| Zheng Li | Institute of Science Tokyo Okada-lab coauthor (phased-array receiver papers); extremely common name, no record could be confirmed as this person (UCSD alphaXiv and other exaly/Bohrium records are namesakes) |
| Zhao Zhang | Institute of Semiconductors CAS wireline/PLL professor; no clean public h record separable from many namesakes |
| Hiroyuki Sakai | Institute of Science Tokyo Okada-lab coauthor; exaly records are a Kyoto microbiology namesake (h=19) and unconfirmable small splits (h=6/h=2); left blank |
| Basem Abdelaziz Abdelmagid | no public h-index found; only ORCID record (0009-0002-4414-8341), young RFIC researcher |
| Yang Jiang | very common name; exaly records found are neuroscience (h=36) and power electronics, none identifiable as the graph IC person |
| Wanghua Wu | Samsung Semiconductor RFIC/PLL senior principal; no public h-index value found after retry |
| Lorenzo Piotto | no public h-index found; Univ of Pavia D-band postdoc (PhD 2024), young researcher |
| Liqun Feng | no public h-index found; Tsinghua PhD 2025 now Caltech postdoc, Bohrium h=4 record is photonics namesake |
| Kaiwen Zhou | no identifiable h-index; Fudan analog IC young researcher, exaly records are environmental/medical/fluid-mechanics namesakes |
| Sena Kato | no public h-index found; Institute of Science Tokyo phased-array young researcher |
| Hongzhuo Liu | no clean h-index; Tsinghua PLL/VCO young researcher, h=38 record is drug-delivery namesake merged with Tsinghua affiliation |
| Zheng Liu | UW-Madison RF/mm-wave assistant professor (Princeton PhD 2023); public records dominated by merged namesakes (exaly h=85 2D-materials etc.), no clean record for this person |
| Mingyang Gu | Tsinghua ADC PhD student (Nan Sun group); no public h-index record found |
| Yunsong Tao | Tsinghua ADC PhD (2026); only a 1-document exaly split (h=1) found, too partial to record; ORCID has no h |
