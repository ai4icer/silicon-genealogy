# h-index 扩围批次 E（2026-12-30）

- 基线：主表 `data/hindex.csv` **171 人**（已合并批次 A/B/C）；本批只新增 `data/hindex_batchE.csv` 与本文档，未改主表，未 commit。工作区另有批次 D/F 文件（未合并），不计入本批基线。
- 目标名单 **52 人**，目标填 ≥30 人；实际已填 **38 人**，留空 **14 人**。若仅合并本批，总人数 171 + 38 = **209 人**。
- CSV 列：`name,h,source_url,source_label,date`，日期统一 `2026-12-30`，姓名用图内 canonical 原样；留空者不写行（沿批次 B/C 惯例）。本批 52 人与现有 h-index 表无重名重复。

## 方法与口径（重要）

- 未直连 OpenAlex / Semantic Scholar API，未直连 Google Scholar（无验证码事件）；全部数值来自公开网页检索（exaly、AD Scientific Index、alphaXiv、Epsilon Atlas、Rankless、College Monte Carlo、JournalsWorld、本人 CV、Palsberg CS h 名单等），`source_label` 如实标注来源；基于 OpenAlex 数据的页面已注明。
- **混合口径警告**（延续批次 B/C）：Google Scholar 系（AD / alphaXiv / 本人 CV / Palsberg）通常高于 exaly / OpenAlex 系（Epsilon Atlas / Rankless / College Monte Carlo）。本批数值不可直接当作同口径排名；合并入主表前建议统一口径或保留 source_label 分层展示。例：Chris Mi alphaXiv 100 vs exaly 89；Ali H. Nayfeh alphaXiv 104 vs OpenAlex 系 80；Minjie Chen alphaXiv 42 vs exaly 33；Ronald Dreslinski AD 47 vs OpenAlex 系 37；Ramesh Harjani AD 47 vs OpenAlex 系 36；Edoardo Charbon 取 OpenAlex 系 69（601 篇），exaly 为 58；Valeria M. Bertacco 取 OpenAlex 系 40，exaly 为 31。
- 逐人以机构＋方向消歧后才填。高风险确证：Richard Brown = Richard B. Brown（Utah/Michigan 固态化学传感器与低功耗微系统，AD 记录机构为 University of Utah，h=43、12,117 引）；Stefan Heinen = RWTH Aachen 集成模拟/RF（exaly 主记录含其 PLL 论文，拒绝医学/肾病/血管外科及 Vector Institute 同名记录）；Reza Lotfi = Ferdowsi/TU Delft 低功耗模拟（代表作 double-tail comparator、SAR ADC 电容 DAC 吻合，拒绝 Yazd 工业工程同名者 25）；Yuan Xie = UCSB VLSI/EDA（NVSim、Tianjic 等代表作吻合，拒绝眼科同名者 38 及信号分离同名者 9）；Siyang Liu = 东南大学集成电路学院高压 GaN（exaly 记录论文为 GaN HEMT/功率器件，与本人吻合）；Minjie Chen = Princeton 功率电子（alphaXiv 机构与方向吻合）；Jin Liu、Jianhui Wu、Xiaofang Zhou、Rong Luo 同名记录均未确证属本人，全部拒绝（见留空表）。
- 拒绝的拆分/合并/同名记录（未采用）：Jacques C. Rudell exaly 10 篇/h=7（明显拆分）；Pushan Tang exaly 12 篇/h=2（严重拆分/收录不全）；Douglas J. Hamilton Rankless h=14（主题混入 sociology/political science 等污染）；William G. Oldham exaly 17 篇/h=6（拆分，改用 Rankless/OpenAlex 155 篇/h=27）；Thomas A. Henzinger exaly 269 篇/h=48（拆分，改用 JournalsWorld 775 作品/45,806 引/h=101）；Chris Verhoeven exaly 13 篇/h=4 与护理学同名记录 h=6；Jin Liu exaly 119 篇/h=30 经打开核对为混凝土/土木方向同名者；Rong Luo exaly 123 篇/h=24 合作者为 Jing Gan、Fei Xing 等，非清华非易失处理器团队；Xiaofang Zhou exaly h=69 为数据库方向同名者；Jianhui Wu exaly 185 篇/h=16 独作率 41% 异常、疑多同名合并，未确证。
- 个别已填值带保留：Robert Weigel exaly 快照波动（737 篇/h=45 为所取快照，另见 42/43 及 1,228 篇/h=53 的扩张记录，合并时复核）；Deepak Divan exaly 最新记录 480 篇/21,629 引/h=66（旧快照 260 篇/h=31，记录扩张，Bohrium Scholar 系为 84）；Mona Jarrahi exaly 最新 472 篇/10,027 引/h=47（旧快照 395 文档/h=41）；Duncan Callaway exaly Disciplines 页 125 篇/h=39（PDF 页 80 篇/h=29，取较新较全者；Top 2% 页面 h=15 为 2023 single-year 口径，非生涯 h，已拒绝）；Eric Brewer 58 为 Palsberg 名单 2020-01-02 更新的 Google Scholar 口径，数值偏旧，未找到更新的可信公开值，合并时优先复核；Lucien J. Breems exaly 23 篇/h=13 篇数偏少疑拆分，属保守值；David A. Johns exaly 38 篇/622 引/h=15（教材引用未充分计入，保守值）；Xianlong Hong exaly 363 篇/h=22（Bohrium Scholar 系为 32）；Ruixue Ding exaly h=17（Scinapse 口径 171 篇/h=23 作旁证）；Mingoo Seok 43 为本人 CV 自报（2025 年 5 月，Google Scholar）。

## 留空名单（14 人）及原因

| 姓名 | 原因 |
|---|---|
| Asad M. Madni | UCLA MEMS/GyroChip 身份确证（200+ 篇），公开页只有传记/荣誉，未露可信生涯 h |
| Jacques C. Rudell | UW RF 身份确证，exaly 仅 10 篇/h=7 为明显拆分，无可信主记录 |
| Douglas J. Hamilton | Arizona EE（1930–2024）身份确证，Rankless 记录主题污染（混入社会学/政治学等），不可信 |
| Daryl Egbert Hooper | La Trobe/Melbourne/GEC 晶体管放大器（1930–1985）身份确证，未找到公开 h 页 |
| Donald O. Pederson | Berkeley SPICE（1925–2004）身份确证，未找到公开 h 数值页 |
| Mitchell D. Trott | MIT/ArrayComm/HP/Google 信号处理身份确证，未找到公开 h 数值页 |
| Pushan Tang | 复旦 ASIC 重点实验室 EDA/形式验证身份确证，exaly 仅 12 篇/h=2 疑严重拆分，无更好源 |
| Jianhui Wu | 东南大学国家 ASIC 中心 RF/混合信号身份确证，候选 exaly 记录独作率异常疑多同名合并，未确证不填 |
| Chris Verhoeven | TU Delft 微电子/模拟/RF/纳卫星身份确证，公开记录为拆分小记录或护理学同名者，无可信 h |
| Jin Liu | UT Dallas 模拟/高速通信/生物医学身份确证，同名记录众多，候选 h=30 经核对为混凝土方向同名者，全部拒绝 |
| Xiaofang Zhou | 复旦微电子处理器/系统芯片身份确证，公开 h 记录为数据库方向同名者（69），无本人可信记录 |
| Gerald DeJean | Raytheon RF 光子集成电路身份确证（70+ 篇），未找到公开 h 数值页 |
| Rong Luo | 清华电子工程非易失处理器身份确证，候选 exaly h=24 合作者与本人团队不符，医学同名记录拒绝，无可信 h |
| John R. Whinnery | UC Berkeley EE（1916–2009）身份确证，exaly 为 27 文档/h=12 拆分记录（另一记录 75 篇/3,467 引未露 h），不填 |

## 方法备注

- 数值全部来自公开网页检索并逐人消歧核实，模型线索未作数值依据。

## 后续建议

1. 合并前统一口径：优先 Scholar 系或 OpenAlex 系二选一，另一系数值需换源复核；优先复核 Eric Brewer（2020 年旧值）、Robert Weigel（快照 42–53 波动）、Deepak Divan 与 Mona Jarrahi（记录扩张）、Lucien J. Breems 与 David A. Johns（疑拆分保守值）。
2. 留空 14 人待 OpenAlex API 恢复、Scholar 公开页可达或本人 CV 出现后补；其中 Asad M. Madni、Donald O. Pederson、John R. Whinnery、Jin Liu 预计生涯 h 不低，值得优先补。
