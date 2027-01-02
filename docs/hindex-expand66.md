# h-index Expand66（2027-01-02）

基线 HEAD `73d6ee2`（Expand65 已并入）。口径沿用 `docs/hindex-expand65.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand65 并入后 persons 23,914、图内已有 `h_index` 3,117 人；按同一排除口径复算未尝试且无 h 池 2,907 人（有 score 75 人、score 空 2,832 人；历批留空已尝试名 17,783 个）。Expand65 论文/师承入图新增学者，故有 score 池再现 75 人，本轮候选 110 人 = 有 score 75 人（按 `weighted.score` 降序、同分姓名升序，最高 Hyun-Su Lee 71.0、战力第 316 名，含 Top1000 共 3 人）+ score 空 35 人（图内无论文的师承端点，按论文数降序、同数姓名升序，锚点为导师/学生关系与 bio 学位信息）。本批后余池 2,797 人（有 score 0 人、score 空 2,797 人）；下一轮候选将全部来自 score 空层（除非新论文入图再现有 score 者）。

## 结果总览

- 候选 110 人全部主检索完成（四子批检索合计 198 次；`browser.open` 打开核对 17 次；汇总复查检索 5 次），限流未检索 0 人，全程未遇 429。
- **最终填上 5 人，留空 105 人，填充率 5/110=4.5%**（上轮 3/110=2.7%）。汇总复查 5 人全部再现原值、无剔除。
- 基线 graph persons 23,914，图内已有 `h_index` 3,117 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand66.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 453/1000（45.3%）；本批 Top1000 候选 3 人（战力 316/613/770）均留空（见留空表 #1-3），并入后仍 453/1000，Top1000 增量 0，距 80% 判据还差 347 人。
- 来源分布（5 条）：exaly 3、bohrium 1、alphaxiv 1。
- 输出 `data/hindex_expand66.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，5 行）。

## 填上 5 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 33 | Hangue Park | 19 | exaly | caution: Exaly 档案 82 publications/1,540 citations/h-index 19（2027-01-02 抓取）；两篇图内锚点均在档案内（CMOS LIF Neurons 2025、Multi-Channel Neural Recording System 2023），方向为神经刺激/康复生物医学工程且与 SKKU 副教授身份一致；二次换词检索再现 h=19。汇总复查再现h=19。 |
| 40 | Josh Jenkins | 14 | exaly | caution: Exaly 档案 23 publications/1,050 citations/h-index 14（2027-01-02 抓取）；图内锚点 Location-aware ingestible microdevices（Nature Electronics 2023）在档案内，其余高引论文均为 MIT/Traverso 实验室可摄入/胃肠器件方向，档案连贯无合并迹象；二次换词检索再现 h=14。汇总复查再现h=14。 |
| 44 | Leonardo Gasparini | 21 | exaly | caution: Exaly 出版物 PDF（数据库快照 2026-12-18）121 articles/1,618 citations/h-index 21；图内锚点 Histogram-Less LiDAR Through SPAD Response Linearization 在档案内，高引论文均为 SPAD/SiPM/单光子成像/LiDAR，与 Fondazione Bruno Kessler 身份一致（已排除石油/经济学同名者）；二次换词检索再现 h=21。汇总复查再现h=21。 |
| 52 | Chisung Bae | 18 | bohrium | caution: Bohrium 档案 45 papers/1,273 citations/h-index 18，机构 Samsung Advanced Institute of Technology，与图内锚点 SC energy-harvesting interface 的 SAIT 合作组（Sang Joon Kim 等）及生物医学 IC 方向一致；打开页未直接展示锚点论文（仅展示少量论文），故标注 caution；二次换词检索再现 h=18。汇总复查再现h=18。 |
| 106 | Calin Iorgulescu | 8 | alphaxiv | caution: alphaXiv档案23篇/666引/h8/i10=8，打开核对载EPFL CS PhD、Oracle Labs Switzerland、分布式系统/PerfIso/GentleRain，与图内导师Willy Zwaenepoel(EPFL,2019)锚点一致；二次换词检索再现h8（659引，引用数小幅漂移）。汇总复查再现h=8。 |

## 留空

以下 105 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。score 空者战力排名/score 记「—」。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Hyun-Su Lee | 316 | 71.0 | AD Scientific Index 有 Korea University 电气方向档案且已打开核对，但检索摘要与打开页均未显示 h 数值/篇数/引用，无法核实，留空 |
| 2 | Kyeongho Eom | 613 | 46.6 | AD 档案锚点匹配（Korea University、SIMO 谐振整流/视网膜假体等代表作），首检摘要见 works 25/citations 169/h 7，但打开页指标未渲染、多次二次换词检索仅再现同一档案链接未再现 h=7，按复核门槛留空 |
| 3 | Yunho Lee | 770 | 40.6 | 锚点为 Korea University hybrid buck-boost，未检索到可核 h-index 档案；同名众多，留空 |
| 4 | Jun Yeol An | 1269 | 28.5 | 锚点为 Korea University touch sensing/source driver，未检索到可核 h-index 档案，留空 |
| 5 | Seung Hun Choi | 1374 | 27.0 | 检索到的 AD 档案打开后为 Computer 方向（同校同名 CS 研究者，h=3/citations 36），与图内 touch sensing 锚点不符，同名存疑留空 |
| 6 | Minil Kang | 1840 | 21.0 | 锚点为 Korea University IGZO 神经形态，未检索到可核 h-index 档案，留空 |
| 7 | Minju Park | 2079 | 19.1 | 锚点为 Korea University 神经记录/刺激，未检索到带 h 数值的可核档案（仅 ResearchGate 作品列表），留空 |
| 8 | Jisan Ahn | 2273 | 17.5 | 锚点为 Korea University 无线功率 active rectifier，未检索到可核 h-index 档案，留空 |
| 9 | Minjae Kim | 2380 | 17.0 | 图内为 Korea University 无线功率传输（MS 2020）；检索到的 AD 档案均为 Hanyang/Yonsei/Max Planck 等同名他人，留空 |
| 10 | Hongseok Kim | 2485 | 16.2 | 锚点为 Korea University buck-boost，未检索到可核 h-index 档案；同名众多，留空 |
| 11 | Minseong Um | 2706 | 15.0 | 锚点为 Korea University 神经形态/IGZO，未检索到可核 h-index 档案，留空 |
| 12 | Han-Sol Lee | 3319 | 12.1 | 图内为 Korea University 神经接口；检索到的 AD Hansol Lee 为教育技术方向同名他人（h=24），锚点不符，留空 |
| 13 | Si-Woo Kim | 3626 | 11.1 | 锚点为 Samsung/Korea University touch sensing，未检索到可核 h-index 档案，留空 |
| 14 | Yeohoon Yoon | 4422 | 9.1 | 图内为 SKKU 能量采集；检索到的 h=12 档案为 PNNL 理论化学同名他人，锚点不符，留空 |
| 15 | Jaewoong Ahn | 4784 | 8.1 | 锚点为 Korea University source driver/touch，未检索到可核 h-index 档案，留空 |
| 16 | Seung-Beom Ku | 5157 | 7.2 | AD 档案代表作与锚点匹配且已打开，但摘要为 296 天前旧快照且未显示 h 数值，打开页指标未渲染，留空 |
| 17 | Dmitrii Kirov | 5369 | 7.0 | 锚点为 Trento/Collins CPS 架构探索，未检索到可核 h-index 档案（ORCID 亦为碎片/同名），留空 |
| 18 | Hyungmin Gi | 5446 | 7.0 | 锚点为 SKKU 能量采集，仅见 ORCID 2 篇作品，无 h 数值档案，留空 |
| 19 | Sohaib Iftikhar Abbasi | 5699 | 7.0 | 锚点为 FBK/Trento SPAD LiDAR 博士生，未检索到可核 h-index 档案，留空 |
| 20 | Jun-Hyeok Yang | 5895 | 6.6 | 锚点为 Samsung/Korea University buck converter，未检索到可核 h-index 档案，留空 |
| 21 | Alessandro Tontini | 5943 | 6.5 | 锚点为 FBK SPAD LiDAR，未检索到可核 h-index 档案，留空 |
| 22 | Jaehyeon Kang | 6758 | 5.1 | 图内为 SNU 材料/IGZO 突触；检索到的 h=10 档案为 Gachon 机器人感知同名他人，锚点不符，留空 |
| 23 | Jongun Won | 6792 | 5.1 | 锚点为 SNU IGZO 突触器件，未检索到可核 h-index 档案，留空 |
| 24 | Junhyun Bae | 6802 | 5.1 | 锚点为 Korea University buck-boost，未检索到可核 h-index 档案；同名他人众多，留空 |
| 25 | Minwoo Kim | 6855 | 5.1 | 图内为 Korea University buck-boost；检索到的 AD 档案均为 Konkuk/GIST/NYU 等同名他人，留空 |
| 26 | Narae Han | 6862 | 5.1 | 锚点为 SNU IGZO 突触，未检索到可核 h-index 档案，留空 |
| 27 | Sangjun Hong | 6919 | 5.1 | 锚点为 Samsung/SNU IGZO 突触，未检索到可核 h-index 档案，留空 |
| 28 | Sangwook Kim | 6921 | 5.1 | 图内为 SNU/SAIT IGZO 突触；检索到的同名档案为 Kobe/Hiroshima 等他人，未见可核 h 档案，留空 |
| 29 | Mannhee Cho | 7313 | 5.0 | 未找到 h-index 档案；ORCID 仅显示 Korea University 1 项 work，无可见 h 数值 |
| 30 | Maesoon Im | 7731 | 4.5 | ResearchGate 显示 KIST Brain Science Institute 110 publications/2,613 citations，但两次检索均未显示 h 数值，不自行推算 |
| 31 | Minju Kim | 7738 | 4.5 | 姓名极常见，检索混有设计/物理/药学等同名者，未找到与视网膜假体 SoC 锚点匹配的 h 档案 |
| 32 | Sung-Min Yoo | 7769 | 4.5 | 未找到与 buck converter 锚点匹配的 h 档案，且有商学/销售/律师等同名者 |
| 34 | Tae-Hwang Kong | 8372 | 3.6 | 可见 KAIST/Samsung 相关 buck converter 论文，但未找到 h 档案 |
| 35 | Taekyung Kim | 8373 | 3.6 | 可见 Samsung Medical Center 神经记录/深部脑刺激工作，但未找到 h 档案 |
| 36 | Young-Min Shon | 8404 | 3.6 | ResearchGate 显示 Samsung Medical Center Neurology 148 publications/3,347 citations，但未显示 h 数值，不自行推算 |
| 37 | Bas Ahn | 8468 | 3.5 | TU/e/CONVOLVE edge-AI 相关，未找到 h 档案 |
| 38 | Chae-Hyun Kim | 9182 | 3.0 | 姓名常见，未找到与 2.45-GHz RF energy harvester 锚点匹配的 h 档案 |
| 39 | Johannes Kuosmanen | 9661 | 3.0 | MIT 机械工程可摄入微器件贡献者，未找到 h 档案 |
| 41 | Keiko Ishida | 9749 | 3.0 | MIT 机械工程可摄入微器件相关，未找到 h 档案 |
| 42 | Ki-Duk Kim | 9761 | 3.0 | 可见 KAIST/Samsung 触控与热成像工作，但未找到 h 档案，且有著名导演同名干扰 |
| 43 | Kwon-Hong Lee | 9783 | 3.0 | Korea University MEMS microplastics sensor 相关，未找到 h 档案 |
| 45 | Margaret B. Swift | 9855 | 3.0 | Caltech Shapiro Lab research manager，未找到 h 档案 |
| 46 | Nikhil H. Poole | 9984 | 3.0 | Caltech BS '20 可摄入微器件相关，未找到 h 档案 |
| 47 | Seunghoon Baek | 10187 | 3.0 | 姓名常见，检索混有电力电子/机械/医学等同名者，未找到与 source driver IC 锚点匹配的档案 |
| 48 | Shriya S. Srinivasan | 10229 | 3.0 | Exaly 档案 56 publications/1,762 citations/h=23 身份方向明确，但打开的完整列表漏收图内锚点 Location-aware ingestible microdevices（高引论文），属不完整/碎片档案，且二次换词检索未再现 h 值，按严格规则留空 |
| 49 | Mario Ursino | 10832 | 2.5 | 仅找到 Exaly 镜像 PDF（2025-02-01 版）7 papers/78 citations/h=5，明显为期刊子集碎片档案且快照过时（实际另有多篇 APEC/功率电子及 2026 年论文），留空 |
| 50 | Axel Laborieux | 11180 | 2.1 | 个人 CV 显示 Google Scholar 272 citations/h-index 7，但内容停留在约 2024 年，此后已有更多论文，属过时快照，未找到当前可核对的完整档案同值，留空 |
| 51 | Changyoun Im | 11265 | 2.1 | SKKU ICAS 实验室 SC energy-harvesting 相关、2022 年毕业，未找到 h 档案 |
| 53 | Kwonhong Lee | 12085 | 2.1 | Korea University/KETI 多通道神经记录相关，未找到 h 档案 |
| 54 | Rick Luiken | 12539 | 2.1 | TU/e 博士生 PetaOps/W edge-AI 相关，未找到 h 档案 |
| 55 | Sang Joon Kim | 12591 | 2.1 | 本人为 SAIT 资深研究者（in-memory computing），但姓名极常见，两次检索均未找到可确认身份的 h 档案 |
| 56 | Seonho Kim | 12636 | 2.1 | Samsung 28nm FDSOI 相关但姓名常见，未找到锚点匹配的 h 档案 |
| 57 | Shin Han | 12682 | 2.1 | 锚点为CICC 2025 FDSOI论文单篇年轻作者；带锚点检索无本人h-index档案，结果为无关同名/词组，无可见h数值。 |
| 58 | Sungmin Yoo | 12783 | 2.1 | 锚点CICC 2022 converter论文，Samsung Electronics/Hyung-Min Lee合作者（亦写作Sung-Min Yoo）；无本人h档案，且有天文学同名混入，无可见h。 |
| 59 | Sungyong Park | 12784 | 2.1 | 锚点CICC 2025 FDSOI论文、Samsung Electronics单篇作者；检索无本人h档案，其余为结构工程等同名。 |
| 60 | Woonjae Lee | 13020 | 2.1 | 锚点CICC 2025 FDSOI论文、Samsung Electronics单篇作者；检索无本人h档案。 |
| 61 | Yashvardhan Biyani | 13137 | 2.1 | 锚点DAC 2024 Edge-AI/TU Delft CONVOLVE年轻作者；检索只有论文记录，无h-index档案。 |
| 62 | Yongmin Lee | 13197 | 2.1 | 锚点TCAS-I 2022 SC energy-harvesting interface、SKKU Yoonmyung Lee组；检索混入化学家Yong-Min Lee、电池方向教授等同名，无可确认的本人h，同名存疑。 |
| 63 | Federico Faccio | 13783 | 1.5 | 本人为CERN辐射效应/DC-DC converter方向，锚点匹配；但exaly F Faccio档案版本2025-02-01过时，且同行评审口径30篇/1,301引用/h=17与documents口径42篇/1,894引用/h=18冲突，留空。 |
| 64 | Hojae Chon | 13879 | 1.5 | 锚点TBioCAS 2026 adiabatic supply stimulation；Korea University实验室页显示2025-03以MS/PhD加入，年轻学生无h档案。 |
| 65 | Jaesoon Joo | 13927 | 1.5 | 锚点TBioCAS 2026同一论文；检索无本人h档案。 |
| 66 | Jin-Hyoung Kim | 13988 | 1.5 | 锚点IEEE Sensors Journal 2023 multisplit ring MEMS传感器、Korea University Hyung-Min Lee组；检索混入医学/生态毒理同名，无本人h，同名存疑。 |
| 67 | Joonghoon Kang | 14023 | 1.5 | 锚点TBioCAS 2026论文，Korea University 2023-09加入的MS/PhD学生；无本人h，导师Hyung-Min Lee指标不得误填。 |
| 68 | Junho Song | 14038 | 1.5 | 锚点TCAS-II 2025 reconfigurable 3-level buck converter；ORCID仅2项works无h，另有脊柱外科等同名混入。 |
| 69 | Seunghyun Park | 14405 | 1.5 | 锚点TIE 2022 microbolometer CMOS thermal imager；常见名，检索无锚点一致的h档案。 |
| 70 | Sonia Mazzucchi | 14468 | 1.5 | 本人University of Trento数学系教授、锚点LiDAR论文匹配；但数值严重冲突：exaly镜像31篇/410引用/h=10（2025-02-01版）vs alphaXiv 89篇/1,724引用/h=19 vs ResearchGate 62篇/562引用，碎片档案且冲突，留空。 |
| 71 | Byunghun Lee | 14925 | 0.9 | 锚点TIE 2022 microbolometer论文；exaly档案77篇/1,781引用/h=23，但实际打开页面含前列腺活检、食品工程、SiGe HBT等无关论文，属合并档案；且二次检索alphaXiv为93篇/2,283引用/h=24未再现同值，留空。 |
| 72 | Cheol-Ung Cha | 14948 | 0.9 | 锚点2023 multisplit ring MEMS传感器论文；检索无本人h档案。 |
| 73 | Gyu-Hyeong Cho | 15033 | 0.9 | 本人KAIST教授/IEEE Fellow锚点匹配；但数值冲突：exaly（2026-12-18快照，实际打开核对）226篇/5,843引用/h=40 vs AD Scientific Index h=58/13,860引用/270 works vs KAIST旧新闻211+篇/9,650+引用/h=50，引用明显碎片化，留空。 |
| 74 | Kyu-Sik Shin | 15133 | 0.9 | 锚点2023 multisplit ring MEMS传感器，本人KETI Smart Sensor Research Center MEMS研究者；检索无可见h。 |
| 75 | Nicolò Broseghini | 15210 | 0.9 | 锚点2024 histogram-less LiDAR，University of Trento物理系学生邮箱；年轻作者无h档案。 |
| 76 | Adrien Jules Louis Madron Du Vigné | — | — | EPFL博士助理（导师Nicolai Cramer，2025），有CAAC论文；检索到的h页属导师Nicolai Cramer不得误填，本人无h。 |
| 77 | Alberto Fabrizio | — | — | EPFL/Corminboeuf组锚点匹配（SPAHM、OSCAR、electron density learning）；实际打开exaly为29篇/1,472引用/h=17（2026-12-18快照），但两次独立换词检索均未再现该数值，复核未通过，按规则留空。 |
| 78 | Alex Kruchkov | — | — | EPFL/Rønnow组锚点匹配（BEC of light、magic-angle graphene）；exaly Alexander Kruchkov档案19篇/1,601引用/h=13但版本2025-02-01过时且缺2024-2025后续论文，碎片/过时，留空。 |
| 79 | Aman Sharma | — | — | EPFL/Rønnow组确有2024-2025合作论文；但为极常见名，检索混入EPFL UAV、AIST、IIT Delhi等多位同名，无锚点一致的h，导师指标不得误填。 |
| 80 | Andreas Mann | — | — | EPFL/Carbone组确有ultrafast TaS2/cuprate论文；常见名无本人h档案，检索中Matthias Mann高h与本人无关不得误填。 |
| 81 | Annabell Martin | — | — | EPFL/Corminboeuf组，确有Nature Chemistry 2024 fluorogenic polymethine dyes等工作；检索无h档案。 |
| 82 | Antonio Prlj | — | — | EPFL/Corminboeuf组锚点匹配；exaly主档案36篇/1,130引用/h=21（documents口径38篇/1,236引用/h=22），另一镜像30篇/1,111引用/h=22，版本均约2025-02-01，数值冲突且过时，留空。 |
| 83 | Aragorn Laverny | — | — | EPFL/Cramer组确有chiral cyclopentadienyl/C-H functionalization论文，后续MIT Radosevich组；检索无h档案。 |
| 84 | Arthur Despois | — | — | 仅见EPFL Cramer组2025博士及论文，无本人h档案可见 |
| 85 | Baihua Ye | — | — | EPFL Cramer组Science等论文可锚定，但无本人h档案可见 |
| 86 | Bastien Dalla Piazza | — | — | 检索h54/64属EPFL Graph Search页面中他人（导师圈），非本人；无本人h档案 |
| 87 | Benoît Audic | — | — | 仅见EPFL Cramer组2021博士及论文，无本人h档案可见 |
| 88 | Benoît Truc | — | — | EPFL Carbone组/Protonica可锚定，但无本人h档案可见 |
| 89 | Bernhard Andreaus | — | — | EPFL 2002博士后转燃料电池/Inficon，论文可锚定但无本人h档案可见 |
| 90 | Bertrand Mesot | — | — | 仅见EPFL Bourlard组2008语音识别博士论文，无本人h档案可见 |
| 91 | Bertrand Vileno | — | — | EPFL Forró组后Strasbourg EPR方向可锚定，ScienceDirect仅9篇碎片且无h数值 |
| 92 | Bhushan Hegde | — | — | 仅见EPFL Rønnow组2021博士记录，检索h数值均属同页他人，无本人h档案 |
| 93 | Bin Su | — | — | 常见名：EPFL Girault组后浙江大学电化学教授可锚定，但检索h档案为清华/NUS等同名他人，无可核本人档案 |
| 94 | Boodsarin Sawatlon | — | — | EPFL Corminboeuf组后Chulalongkorn可锚定，但无本人h档案可见 |
| 95 | Bram Van Den Bossche | — | — | 检索h3属KU Leuven生物力学Bram Van Den Bosch同近名他人；EPFL Cramer组本人无h档案 |
| 96 | Branimir Lukic | — | — | EPFL Forró组布朗运动论文可锚定，但无本人h档案可见 |
| 97 | Branimir Radisavljevic | — | — | EPFL Kis组MoS2代表作可锚定，但仅见导师exaly共著表碎片（3篇），无本人完整h档案 |
| 98 | Brayan Alves | — | — | EPFL Van De Ville组MRSI论文可锚定，但无本人h档案可见 |
| 99 | Brian Alan Tappy-Sifringer | — | — | 仅见EPFL Alahi组2024博士答辩，无本人h档案可见 |
| 100 | Brian Irving Carlsen | — | — | 检索h36属LSU内分泌Brian A Irving同名他人；EPFL Graetzel组钙钛矿本人无h档案 |
| 101 | Brian T. Murray | — | — | 常见名：Michigan Hayes组1994博士/GM测试方向可锚定，但无本人h档案可见 |
| 102 | Brice Perruche | — | — | EPFL Girault组2011博士及光伏论文可锚定，但无本人h档案可见 |
| 103 | Brunella Marta Spinelli | — | — | EPFL Thiran组源定位论文可锚定，但无本人h档案可见 |
| 104 | Bálint Náfrádi | — | — | exaly档案98篇/3053引/h30打开核对混入WHO/ILO职业健康负担论文，与EPFL Forró组凝聚态/钙钛矿方向并存，系合并档案，留空 |
| 105 | Bénédikt Minh Dang Tran | — | — | EPFL Vaudenay组密码学论文可锚定，但无本人h档案可见 |
| 107 | Camilo Guzman | — | — | 常见名：EPFL Forró组后Euro-BioImaging可锚定，RG 71篇/2019引无h数值，exaly命中为同名他人 |
| 108 | Carine Viornery | — | — | 仅见EPFL Graetzel组2001博士及钛表面论文/专利，无本人h档案可见 |
| 109 | Carlos Gilberto Morales Guio | — | — | exaly打开为57篇/8046引/h26（2027-01-02版），但二次换词检索仅再现旧快照52篇/7614引/h25，同值未复现且快照冲突，留空 |
| 110 | Carlotta Guiducci | — | — | AD档案检索三次均h28/2442引/95 works且EPFL生物工程锚点合，但browser.open打开页抽取不到指标数值，未能打开核对，留空 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 5 + 留空 105 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand66.csv` 5 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand66.csv` 与 `docs/hindex-expand66.md` 两文件，未改既有文件，未 build/commit/push。
