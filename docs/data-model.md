# 数据模型 / Data model

## Person
| 字段 | 说明 |
|---|---|
| id | OpenAlex author id / `orcid:<id>` / `name:<归一化姓名>`（消歧 v1，见下） |
| name | 英文显示名 |
| name_zh | 中文名，可空；仅在有公开证据（见 `data/name_zh.csv` 的 evidence_url）时填写，绝不按拼音猜汉字/自创音译；中文界面优先显示中文名（英文括注），搜索支持中文名 |
| name_zh_type | `native` 本名（大学中文主页/机构中文页/中文署名，拼音与机构/方向核对一致）/ `transliteration` 通行译名（中文教材译本/出版社页/中文百科已通行的译法，站点标「译」与本名区分） |
| orcid | 可空 |
| institutions | 论文署名机构 Top 3（Crossref affiliation / OpenAlex） |
| fields | 领域标签：`pll`（仅 field_tags/bios 有证据者，2026-12-30 起无证据默认空标签）/ `analog` / `rf` / `adc` / `power` / `serdes`（二期批次）/ `digital` / `eda` / `device`（三期批次）/ `rfic`（射频集成电路，`rf` 的显式子集，与 `rf` 并存不更名，搜索 rf/rfic 互通）/ `rfid`（RFID/无源感知/反向散射）/ `trx`（收发机：无线/BLE/Wi-Fi/蜂窝/毫米波/有线 SerDes 收发，搜索 TRX/transceiver/收发机命中；主力产出为完整收发/接收/发射系统才标，纯 PLL/VCO/PA/LNA 单模块不标）（见 `data/field_tags.csv`），一人可多标签；判定看主力研究产出：数据转换架构归 `adc` 非 `analog`，设计芯片归 `digital`、设计工具归 `eda`，器件物理/工艺归 `device`、用器件做收发电路归 `rf`，时钟/抖动归 `pll`、完整有线链路归 `serdes` |
| bio_zh / bio_en | 学者简介，中英各 1–2 句（机构/职位 + 研究领域 + 代表性方向），见 `data/bios.csv`；每个事实须有公开证据（大学主页/实验室页/百科/出版社），`bio_evidence_url` 为证据页；查不到公开页者仅写图内可证信息（学位机构/领域/学生数）并在 bios.csv 标注 graph-only、证据留空；不编造头衔/奖项/年份。站点人物卡与搜索结果显示简介+领域标签，文本树显示中文短版 |
| venue_tier | 顶会顶刊库内计数（中性指标，非排名/总分）：顶会 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC，顶刊 JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；分 venue 计数+顶会/顶刊拆分+一作/通讯拆分+年份范围（通讯作者取 OpenAlex `authorships.is_corresponding` 公开标记，逐 DOI 存 `data/corresponding.csv` 并带 OpenAlex work 来源；无标记不拿末位冒充，通讯计数为下限）。仅覆盖图内入图论文（种子库匹配 + `data/papers_extra.csv` 补充入图论文，后者以公开检索为线索、逐篇以 DOI/venue 公开出处核实后录入；部分批次逐 DOI 复核待补，见 STATE.md），非全生涯发表记录；同名归属以消歧 v1 节点为准，存疑不另计 |
| weighted | 角色加权分（见下「venue 分档权重」与「作者角色系数」）：`score`=库内论文 Σw(venue)×角色系数、`recent`=2021–2026 子集、`first_corr`=一作或通讯论文的角色加权和、`corr`=通讯论文角色加权和、`tiers`=各档得分构成、`venues`=得分 Top 6 venue。库内覆盖口径、非全生涯、非质量排名 |
| h_index | `{h, source_url, source_label, date}`，见 `data/hindex.csv`（2026-12-30 定版 27 人）；逐人公开来源（Google Scholar 派生源/本人 CV/官方 bio 优先，其次 Bohrium/OpenAlex/exaly 等聚合库），各数据库口径差异大，显示必须带来源标签与日期、勿裸比；聚合库可能含同名合并，来源标签中标注 |
| topics | 方向标签（种子库 arch_technique）Top 4 |
| venues | venue 计数 |
| paper_count / first_year / last_year | 入图论文统计（仅种子圈内，非全部产出） |
| degree_institution / degree_year | 学位机构与年份，可空，师承核查后填充 |
| career_path | 职业路径列表，可空（如 PhD → postdoc → faculty/industry） |
| industry_destination | 工业界去向，可空（IC 毕业即进工业界是常态，必须收） |
| papers | 代表作（标题/venue/年份/DOI，至多 8） |

## Edge
- **合作边 coauthor**：合著自动生成，weight=合著篇数，附论文清单。图中蓝色。
- **师承边 advisor**：人工审核后入 `data/advisor_edges.csv`。图中橙色。
  - relation_type 枚举：`phd` / `ms` / `co-advised` / `postdoc`，显式标注不混为一谈；
  - confidence：`L1_verified`（学位论文导师栏/致谢、导师主页毕业生名单、本人 CV）
    / `L2_inferred`（强推断，UI 明确标推断）；
  - evidence_url 必填，无证据不入图。
- **候选队列** `data/advisor_candidates.csv`：固定末位合著启发式生成，
  status=`inferred_candidate`，仅供人工核查，**不进公开图、不作事实展示**。

## 消歧 v1 与已知局限
- 优先 OpenAlex author id，其次 ORCID，否则归一化姓名（去重音、小写）。
- 局限：同组同名两人可能合并；跨校升学同人可能拆分；Crossref 无作者 ID，
  姓名归一化是当前主路径。敏感记录展示前必须人工核验。
- 二期：机构轨迹 + 二度合著者重合聚类；Wikidata P184（doctoral advisor）作师承种子源。

## 数据源
种子：PLL/VCO 调研库 1,295 篇。补全：Crossref（当前默认）/ OpenAlex
（`--source openalex`，共享 IP 预算受限时自动硬停不重试）。
只用开放元数据与公开页面，不爬封闭数据库。

## venue 分档权重（2026-12-30）

角色加权分 = Σ w(venue) × 作者角色系数，对库内每篇入图论文按档赋分、
按作者角色折算求和；另列近五年（2021–2026）加权、一作/通讯加权与
通讯加权，与一作榜/通讯榜计数榜并存、读者自选。

## 作者角色系数（2026-12-30 定版）

乘在 venue 权重上，同一人多角色（如一作兼通讯）取最高系数、不叠加：

| 角色 | 系数 |
|---|---|
| 通讯作者 | 1.0 |
| 一作 | 1.0 |
| 共同一作 | 0.8 |
| 共同通讯 | 0.8 |
| 第二作者 | 0.5 |
| 其他作者 | 0.3 |

共同一作/共同通讯标记在 Crossref/OpenAlex 等公开元数据中普遍缺失，
不编造：无标记时按普通一作/通讯计，系数表保留 0.8 档待数据源补齐。
通讯作者取 OpenAlex `is_corresponding`（`data/corresponding.csv` 逐 DOI
带来源，NR=OpenAlex 无此 DOI）；无通讯标记的论文角色系数按作者顺序计
（一作 1.0/第二 0.5/其他 0.3），不以末位作者冒充通讯。

| 档 | 分 | Venue |
|---|---|---|
| T1 旗舰 | 10 | JSSC、ISSCC、Nature Electronics、IEDM |
| T2 核心 | 7 | VLSI、DAC、CICC、ESSCIRC/ESSERC、A-SSCC、RFIC、TCAS-I、TMTT、TCAD、TED |
| T3 重要 | 5 | TCAS-II、SSCL、MWTL（原 MWCL）、EDL、TVLSI、TBioCAS、IMS、TPEL、ICCAD、DATE、JEDS |
| T4 专题 | 3 | ISCAS、TIE、TVT、TWC、TCOM、TMC、TCSI、ASP-DAC、OJ-SSCS、IEEE Sensors Journal |
| T5 一般 | 2 | 其他 IEEE Transactions/Letters、区域 CAS 会（APCCAS、MWSCAS 等）、BCICTS 等专题会 |
| T6 其他 | 1 | 其他同行评议期刊/会议（兜底，每篇入库论文都有分） |

依据：按 IC 设计圈实际声望赋分，不按期刊分区（分区与圈内声望有
倒挂，如 TPEL 分区高于 JSSC，按分区赋分会让电源专题刊压过 JSSC）；
CORE/CCF 只作交叉参考（CORE 把 ISSCC 与一般 A 类并列，低估 IC
旗舰会；CCF 对 EDA 线有参考：DAC 为 A、ICCAD/DATE 为 B、
ASP-DAC 为 C、TCAD 为 A 期刊）。主锚点为国内 IC 学院公开分级
（浙大集成电路学院 2026 公开分级：顶级含 Nature Electronics、
JSSC、IEDM、ISSCC、VLSI、CICC；微电子学院推荐列表：JSSC/TCAS-I
A+、TCAD A、ISSCC/IEDM/VLSI/DAC A+、ICCAD/RFIC/A-SSCC/ESSCIRC/
CICC A、ISCAS B；上海科技大学目录：DAC/IEDM/ISSCC 为 A，
A-SSCC/CICC/ISCAS 为 B）。档间比压到约 1.4 倍（考核口径顶级:
高水平约 5:1，芯谱是申研导航不是考核），避免单篇旗舰碾压多年
专题积累、也避免专题方向学者被系统性埋没。TCAS-II 为 Express
Briefs 短文，故低于 TCAS-I 一档；DAC 于 2026-12-30 定版降一档（T1→T2=7），
VLSI 保持 T2=7 不降；两者均与 ISSCC/JSSC 旗舰档拉开差距。A-SSCC 于 2026-12-31 由 T3 升 T2=7，与 ESSCIRC 同档（亚洲/欧洲固态电路会议对等，清华分级两者同列 A 类）；同日 IMS 由 T2 降 T3=5（IMWS-AMP 标签不动、按原默认档）、ISCAS 由 T3 降 T4=3（顶会计数口径不变，只加权分变）、TPEL 由 T4 升 T3=5。Sensors 档位只含 IEEE Sensors Journal，MDPI 的 Sensors 不入此档。

交叉锚点（2026-12-31 补）：清华大学集成电路学院重要会议评级
（电子科学与技术、集成电路科学与工程两学科，2023 年修订）顶尖级
为 IEDM、ISSCC、DAC，A 类含 VLSI、CICC、RFIC、A-SSCC、ESSCIRC、
DATE、ISCAS 等，B 类含 ICCAD、ASP-DAC、MICRO、ASPLOS 等。与芯谱
六档对照：旗舰与 A 类核心（VLSI/CICC/RFIC/A-SSCC/ESSCIRC）位置
基本吻合，可作高校公开分级的交叉验证；分歧处芯谱不照搬——清华表
为学院考核口径，ISCAS 列 A、MICRO/ASPLOS 列 B 属学科地盘划分，
芯谱 ISCAS 置 T4、DAC 置 T2，与圈内实际声望一致（DAC 近年声望
下行、ISCAS 为覆盖面广的学会旗舰而非硬通货）。高校分级只作锚点，
不作赋分依据。

披露口径（随榜展示）：加权分是库内覆盖口径、非全生涯统计；权重
为编辑判断、可复议，不代表论文质量排名。专题 Transactions
（TPEL/TIE/TVT/TWC 等）分值低表示与 IC 设计核心的相关性低，
不表示刊物质量低；跨方向比较请优先看分领域榜（分领域内加权更
公平，如电源线内部 TPEL 不吃亏）。

venue 识别已扩至专题 Transactions（TPEL/TIE/TVT/TWC/TCOM/TSP/
TPDS/TMC/TCSI/TAES/TAP/TGRS/TITS/TSG/TII/TMECH/TNANO/TUFFC/
TEMC/TNET/TIFS/TKDE/TSE 等，长名与缩写均可归一），供后续补
论文入图；未明列的 Transactions/Letters 落 T5、其余落 T6。

## 排名板块口径（site/rankings.html）
多榜单而非单一总分：角色加权分、近五年加权、一作/通讯加权、通讯加权、顶会+
顶刊总计数、顶会、顶刊、近五年活跃（2021–2026）、学生数（带
证据师承边计数）、一作、通讯、h-index（带来源）；每榜 Top 100，
可按十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/
digital/eda/device）或「未标注领域」筛选。全部为库内覆盖
（图内入图论文 + 已核师承边 + 带来源 h-index），非全生涯发表
记录、非学术质量排名；同名存疑不另计。纯前端静态，数据随
build_graph.py 构建生成（site/graph-data.js，含 meta 总数）。

## 官方撤稿/更正核查

入图论文逐 DOI 核查官方撤稿/更正：`scripts/collect_retractions.py`
查 Crossref `works/{doi}` 的 `updated-by` 字段（含 Crossref 收录的
Retraction Watch 数据与出版社声明关系），结果存 `data/retractions.csv`
（doi/status/声明 DOI/类型/日期/来源/官方链接/核查日期，断点续跑）。
只认官方声明：不使用 PubPeer 等匿名评论、不标记「争议作者」、不做
避雷名单。处理：`retracted`（含 withdrawal/removal）从 paper_count、
venue_tier 计数与角色加权分中剔除，论文条目保留并在人物卡显示
「已撤稿（官方）」徽章链到声明 DOI；`corrected`（correction/erratum/
corrigendum 等）保留计数、同样标注；`concern`（expression of concern）
保留计数并标注官方关注声明。覆盖范围为有 DOI 的入图论文，核查日期
与命中数随构建写入 stats 与排名页口径；新批次入图后重跑采集器即可。

## 趣味榜与六度实测（2026-12-31）
趣味榜（战力/桃李/开山/枢纽/六度）为中性呈现、非质量排名：战力=
100×[0.5·ln(1+加权分)/ln(1+max)+0.3·ln(1+h)/ln(1+max)+0.2·ln(1+学生数)
/ln(1+max)]，无 h 记录按 0 计，公式公开可复议；桃李=带证据后代总数，
开山=后代最深世代，枢纽=师承+合作图邻居数，六度=到全图平均最短
路径最小者。六度实测：师承+合作无向图最大连通圈内确定性抽 400 源点
精确 BFS，平均最短路径与 ≤6 步占比随构建生成（scripts/build_fun.py
→ site/fun-data.js），库内覆盖口径。

## 机构榜（2026-12-31）
机构榜（战力/顶会顶刊/近五年/学者/导师/学生/h 合计）为库内覆盖、
非机构质量排名：每位学者只归一个主机构（简介现职优先，其次论文
署名机构；中英文/缩写归一，存疑不并，东京工业大学并入东京科学
大学），无机构归属者不计且覆盖率随榜披露；论文按 DOI 去重、只计
顶会顶刊口径，h 合计只加有公开记录者并标注人数。预计算
scripts/build_institutions.py → site/inst-data.js，可复跑。

## 诨号（2026-12-31）
有实质记录的学者带武侠风诨号（本站趣味拟号、非本人称号，人物卡
与趣味榜显示「诨号·姓名」，中英双语）：覆盖口径为论文数≥2、有简介
或师承端点，共 5,853 个节点（5,852 行，同名节点共用一行），占全图
9,900 人的 59.1%。先行 504 个（手工号 32 + 战力 Top500 规则生成，
含指定青年学者 Cong Tao、Chenhui Zhou、Lei Li (HIT)、Yuxiao Zhao）
保留不覆盖。规则（scripts/build_nicknames.py 可复跑）：称号按战力
排名与资历代理（学生数/h/论文数/简介职称）分层——前列名宿/巨擘/
侠客/剑客，中段侠客/剑客/神手/巧匠，青年少侠/新锐/新秀，不称
宗师；前缀为机构简称（机构榜归属）+领域/主题词（简介与论文标题
判定），撞号以形容词变体消歧，中英文均保证不重名；生成行 basis
标注「规则生成」与战力名次。构建顺序：build_graph →
build_institutions → build_nicknames → build_graph → build_fun。
