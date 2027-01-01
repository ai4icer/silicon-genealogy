# h-index expand46 (2027-01-01)

- 基线：HEAD 828eff8，graph persons 20,491，图内已有 `h_index` 2,926 人，`data/hindex.csv` 主表 2,925 行。候选 **110 人**（沿用 Expand45 口径：尚无 h 者按 `weighted.score` 降序、同分按姓名升序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,622 人，其中有战力分 60 人、score 为空 1,562 人，取前 110 人，即全部 60 名有战力分者（score 33.6→0.9，战力第 958–13,962 名）加无分者按姓名升序前 50 人（Abdelaziz Amraoui → Alvin William Trivelpiece，多为师承端点、图内无论文，锚点靠 bio 的导师/学位机构）；有分段以 KAIST 温度传感器/DC-DC/神经刺激、PowerSynth、UCSD 神经接口等近年论文作者为主）。结果：填上 **18 人**，已检索留空 **87 人**，无锚点未检索留空 **5 人**（Abdelaziz Amraoui、Aleksandar Jovanovic、Alessandro Mapelli、Alexandre Zenon Ivan Bojko、Ali Ajdari Rad，图内无论文且 bio 为空、身份无法消歧，按存疑留空），限流未检索 **0 人**（填上+留空=110），填充率 18/110≈16.4%（上轮 Expand45 为 15/110≈13.6%；本轮 H. Alan Mantooth h=52、Ali Ghodsi h=47、Alireza Marandi h=46 为前三）。Top1000 候选 2 人（Changjoo Park 战力第 958 名、Jeongmyeong Kim 第 974 名，均未填上），Top1000 覆盖按当前 graph 重算为 **442/1000（44.2%）**（新论文入图使两名无 h 者进入 Top1000，覆盖较上轮 443/1000 微降）。输出 `data/hindex_expand46.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,925+18=2,943 行。本轮未改主表/graph/site，未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：AD Scientific Index 5、alphaXiv 5、exaly 3、Bohrium 2、Synapse 1、Brel（引 OpenAlex）1、Top 2% Scientists 查询（Scopus 口径）1（18 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（查询 `"<Name>" h-index`，常见名加锚点关键词如 temperature sensor/PowerSynth/neural stimulator/CDR）：仅当机构、方向、代表作与图内锚点（论文标题/venue/年份，或无论文者的导师/学位机构）一致、且 h 数值在检索结果中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。未用 Magpie（h 数值须逐页人工核实，模型线索不作证据，token 用量 0）。
- **限流**：本轮 105 人主检索（6 并行分批）未触发限流，无需串行冷却，无限流未检索者。**复核**：初报填上 20 条全部经独立二次检索核实数值与锚点，复核剔除 2 条改留空：Alcherio Martinoli 的 exaly 记录全文档 h=31 与同行评审子集 h=13 冲突、且复核检索中数值不可见；Alessandro Floriduz 的 exaly 记录把 2019 年微电网控制论文与 2018–2024 年 GaN 论文交错混排，疑为同名合并记录。个别取舍：Alexandros Daglis AD Scientific Index 18 与旧清单 13 为随时间增长、label 已披露；Ali Pahlevan AD 总 h=11 与 exaly Pahlavan 拼写碎片 h=8 并存、label 已披露；Alireza Marandi Bohrium 的 papers 字段显示 3 与 h=46 矛盾（疑展示异常）、label 已披露不裸比；Ali Ghodsi 为二手页面引 OpenAlex 记录、label 已披露非一手。自检：18 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（2–52）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 18+留空 92 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：exaly/alphaXiv/AD Scientific Index/Bohrium/Synapse 均为自动生成聚合记录，Brel 为二手转引、Top 2% 为 Scopus 口径，覆盖与口径与 Google Scholar 各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（92 人）

下表为候选 110 人中未填者全表（供下轮排除已尝试者；含 5 名无锚点未检索者）。

| name | reason |
|---|---|
| Changjoo Park | No h-index value was visible for the KAIST pipelined-SAR ADC author |
| Jeongmyeong Kim | No h-index value was visible for the KAIST temperature-sensor author |
| Kyounghun Kang | No h-index value was visible for the KAIST temperature-sensor author |
| Minkyu Yang | No h-index value was visible for the KAIST temperature-sensor author; same-name results in other fields excluded |
| Doojin Jang | No h-index value was visible for the KAIST/Samsung switched-capacitor DC-DC author |
| Jihwan Cho | No h-index value was visible for the KAIST DRAMP author; similar-name Jihwan Choi profile excluded |
| Byeongmin Moon | No h-index value was visible for the KAIST switched-capacitor DC-DC author |
| Donghee Ko | No h-index value was visible for the KAIST switched-capacitor DC-DC author; same-name results excluded |
| Hyungjoon Bae | No h-index value was visible for the KAIST VVIP author; same-name results at other institutions excluded |
| Hyunsung Jeong | Only the single B-Flex paper and an ORCID record were found, no h-index value visible |
| Jeong-Hoon Kim | No h-index value was visible for the UCSD 64-channel neural stimulator author; same-name medical results excluded |
| Unbong Lee | No h-index value was visible for the KAIST dual-output switched-capacitor DC-DC author |
| Da Won Kim | No h-index value was visible for the KAIST switched-capacitor DC-DC author; numerous same-name results excluded |
| Donggeon Chae | Only the thyristor demodulator paper citation was found, no h-index value visible |
| Eojin Kim | No h-index value was visible for the KAIST 16-channel adiabatic stimulator author; same-name astronomy/medical results excluded |
| Samuele Ruffino | Anchor paper confirmed at IBM Research Zurich/ETH Zurich, but no h-index value was visible |
| Yoga Esa Wibowo | Anchor paper confirmed at ETH Zurich, but no h-index value was visible |
| Zelin Song | No profile matching the 94GHz FMCW radar anchor was found; visible namesakes are in unrelated fields |
| Min Suk Lee | UC San Diego bioengineering identity on the 64-channel stimulator confirmed, but no h-index value was visible |
| Ehab A. Hamed | University of Pittsburgh/UMBC miniature biomedical power identity confirmed, but no h-index value was visible; a UNSW civil-engineering namesake also appears |
| MinKi Jeong | KAIST MAC-DO identity confirmed, but no h-index value was visible; physics/soccer namesakes appear |
| Preston Fowler | UC San Diego 64-channel stimulator identity confirmed, but no h-index value was visible |
| Tristan M. Evans | University of Arkansas PowerSynth 2 identity confirmed, but no personal h-index value was visible |
| Wonil Seok | Millimeter-size PMU identity confirmed, but no h-index value was visible |
| Geunchang Seong | KAIST neural-interface identity confirmed, but no personal h-index value was visible; the visible h-index 4 belongs to a coauthor |
| Jangwon Suh | KAIST dual-output switched-capacitor DC-DC identity confirmed, but the only visible h-index 5 belongs to an economics namesake |
| Sohmyung Ha | NYU Abu Dhabi switched-capacitor DC-DC identity confirmed, but no h-index value was visible despite an ORCID record |
| Yuyang Li | University of Pittsburgh miniature biomedical power identity confirmed, but this common name yielded no anchor-matched h-index |
| Athena Leisching | UC San Diego 64-channel stimulator identity confirmed, but no h-index value was visible |
| Cassia Rizq | UC San Diego 64-channel stimulator identity confirmed, but no h-index value was visible |
| Lara M. Rangel | UC San Diego Cognitive Science 64-channel stimulator identity confirmed, but no h-index value was visible |
| Omowuyi Olajide | UC San Diego anchor confirmed, but no h-index value was visible |
| Aein Babadi | Stanford materials-science identity confirmed, but no matching profile showing an h-index was found |
| Andrea Bandiziol | Infineon bang-bang CDR anchor confirmed, but no h-index value was visible |
| Davide Menin | Udine/Infineon bang-bang CDR anchor confirmed, but no h-index value was visible |
| Francesco Brandonisio | Infineon/MaxLinear PLL and CDR anchor confirmed, but no h-index value was visible |
| Hyungwoo Kim | Adiabatic-stimulator paper found, but same-name profiles belong to other fields and no anchor-matched h-index was visible |
| Jonathan Somayajulu | UC San Diego neural-recording SoC anchor confirmed, but no h-index value was visible |
| Kihyun Kim | Thyristor-demodulator anchor could not be matched to visible same-name profiles, including an unverified h-index 22 profile |
| Klaid Shyti | Only the anchor paper and a one-work ORCID record were found, with no h-index value visible |
| Michał A. Gorywoda | 16-channel adiabatic-stimulator anchor confirmed, but no matching profile showing an h-index was found |
| Min S. Lee | UC San Diego neural-recording identity confirmed, but the visible profile showed publications/citations without an h-index |
| S. Simon Wong | Stanford EE and ferroelectric-measurement anchors confirmed, but the Research.com snippet did not expose the numeric h-index |
| Seonae Jang | 16-channel adiabatic-stimulator anchor confirmed, but no h-index value was visible |
| Shilpi Mukherjee | University of Arkansas PowerSynth anchor confirmed, but no matching h-index was visible |
| Su Yeon Jeon | 16-channel adiabatic-stimulator anchor confirmed, but no h-index value was visible |
| Young Sang Cho | Stimulator anchor confirmed, but same-name results in other fields prevented attribution |
| Jong-Hun Kim | POSTECH power-management anchor confirmed, but no h-index value was visible for this common name |
| Min Lee | Anchor paper lists Min S. Lee at UC San Diego, but no h-index value was visible and the short name remains ambiguous |
| Mingyu Kim | Visible h-index profiles are namesakes in robotics and ML, with no h value for the Sungkyunkwan power-management researcher |
| Se-Un Shin | Power-management anchor identity confirmed, but no h-index value is visible |
| Yun-Jae Won | KETI anchor identity confirmed, but no h-index value is visible; other results are namesakes |
| Abdelaziz Amraoui | No anchor information in graph (no papers, empty bio), identity cannot be disambiguated, left blank without searching |
| Alan Akihiro Yamamura | No matching author profile or visible h-index value was found for the Caltech 1992 PhD |
| Alan J. Smith | The exaly profile is a fragment of only 5 articles with h=5 and the Research.com profile merges unrelated papers, so no reliable h value is available |
| Alan Rolf Mickelson | Caltech 1978 PhD under Charles Papas confirmed by CV, but no h-index value is visible |
| Albert William Atwood Jr. | Only Caltech alumni and industry-engineering records were found, with no h-index value visible |
| Alberto Pesavento | Caltech and Christof Koch lab affiliation confirmed, but no h-index value is visible |
| Alcherio Martinoli | Conflicting exaly values (all-documents h=31 versus peer-reviewed subset h=13) and the value was not visible on independent recheck, left blank per conflict rule |
| Aldo Gene DiLoreto | The 1962 Caltech thesis under Middlebrook is confirmed, but no h-index value is visible |
| Aleksandar Jovanovic | No anchor information in graph (no papers, empty bio), identity cannot be disambiguated, left blank without searching |
| Alessandro Cevrero | EPFL papers with Paolo Ienne confirmed, but no h-index value is visible |
| Alessandro Chiesa | UC Berkeley/EPFL cryptography identity confirmed, but the visible exaly h=1 profile is a dental namesake and no numeric h is shown for the cryptographer |
| Alessandro Floriduz | The exaly record interleaves a 2019 microgrid-control paper with 2018-2024 GaN papers, suggesting a same-name merged record, left blank per merge rule |
| Alessandro Mapelli | No anchor information in graph (no papers, empty bio), identity cannot be disambiguated, left blank without searching |
| Alessandro Tempia Calvino | EPFL PhD under De Micheli and 32 publications confirmed, but no h-index value is visible |
| Alex Shumka | No matching author profile or h-index value was found; the visible Shumovsky profile is a different person |
| Alexander Donald Jacobson | No h-index value for this Caltech 1964 graduate was visible |
| Alexander Pan | Two Bohrium fragments for the UC Berkeley/Steinhardt author conflict (h=8 versus h=3), left blank per conflict rule |
| Alexander Reinking | No h-index value was visible despite the UC Berkeley/Ragan-Kelley anchor matching |
| Alexandr Ikriannikov | No h-index value was visible despite the Caltech 2000/Cuk anchor matching |
| Alexandre Zenon Ivan Bojko | No anchor information in graph (no papers, empty bio), identity cannot be disambiguated, left blank without searching |
| Alexei M. Marakhtanov | No h-index value was visible despite the UC Berkeley 2002/Lieberman anchor matching |
| Alexios Balatsoukas Stimming | No h-index value was visible despite the EPFL 2016/Burg anchor matching |
| Alfred George Lieberman | No h-index for this person was visible; the only h-index shown belongs to a different Lieberman |
| Alfred V. Otieno | No h-index value was visible despite the UC Berkeley 1973/Schwarz anchor matching |
| Ali Adibi | A Research.com profile for the Georgia Tech photonics professor appeared, but no numeric h-index was visible |
| Ali Ajdari Rad | No anchor information in graph (no papers, empty bio), identity cannot be disambiguated, left blank without searching |
| Ali Galip Bayrak | No h-index value was visible despite the EPFL/Ienne anchor matching |
| Ali Hariri | No h-index value was visible despite the EPFL/Vandergheynst anchor matching |
| Ali Husain | The h-index values shown belong to same-name others, not the Caltech/Scherer person |
| Ali Meimandi | No h-index for Meimandi was visible; visible h-values belong to an unrelated researcher on the same EPFL graph-search page |
| Ali Sahin Lale | Only a fragmented exaly profile (5 articles, h=4) was visible, conflicting with a 43-publication Caltech/Anandkumar record |
| Ali Shakouri | Only fragmented/conflicting exaly values (53 articles h=22; 66 documents h=25) were visible for the Purdue thermoelectric professor |
| Ali Shirali | Anchor-matched UC Berkeley/Hardt results showed no visible h-index value |
| Ali Vakili | Anchor-matched Caltech/Hassibi results showed no visible h-index value |
| Alina Moussessian | Anchor-matched Caltech 1997/JPL radar results showed no visible h-index value |
| Alkım Berke Bozkurt | No h-index for the Caltech/Mirhosseini anchor was visible; the only h-value belonged to a different Berk Bozkurt |
| Alla Merzakreeva | Anchor-matched EPFL/Lévêque results showed no visible h-index value |
| Allon Wagner | Anchor-matched UC Berkeley/Nir Yosef results showed no visible h-index value |
| Almudena P. Konrad | Anchor-matched UC Berkeley 2003/Anthony Joseph results showed no visible h-index value |
| Alvin William Trivelpiece | Caltech 1958 plasma-physics results showed no visible h-index value |

## 限流未检索名单（0 人，下轮可重试，不算已尝试）

无。本轮 105 人完成检索、5 人无锚点未检索，未触发限流。
