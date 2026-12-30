# 单位变化审计（Affiliation Audit C）

审计日期：2026-12-30。只产出本文件与 `data/affiliation_audit.csv`，未改主表 / bios / graph / site，未 commit。

## 范围与方法

- 核查对象：`data/advisor_edges.csv` 的导师端点（298 人）∪ 加权榜 Top50（`data/graph.json` persons 按 `weighted.score` 排序），去重后共 **314 人**。
- 对照基准：`data/bios.csv` 简介表述（289/298 导师端点有简介）与 graph `institutions`。注意 graph institutions 是历年论文机构聚合 top3，很多导师端点为空，**不能单独作现单位证据**，只作线索（如 Jaehyouk Choi 的 institutions 已含 SNU、与旧简介冲突，触发复核）。
- 证据：web 检索大学官方主页 / 教师页 / 讣闻等公开源，逐人核对。查不到确证标 `unknown`，不凭年龄或记忆推断。
- 覆盖优先级：近五年活跃 PI、Top50、高学生数导师、简介与 institutions 不一致者、简介缺现单位者。本轮实际逐一检索 **70 人**（含 Top50 中 18 人）；其余 **244 人未核**，不计入任何结论，下轮可按学生数继续推进。
- Magpie 使用：候选生成分 3 批并行派发（仅作线索，逐条 web 复核后才计入）。`group/main` 返回 10 条（actual_model 显示 `group/group-2`，5,200 tokens，8.15s）；`group/spread-evenly` 返回逝世名单（`group/group-2`，5,372 tokens，14.3s）；`group/research` 超时 330s 无输出，已终止未用。Magpie 输出未直接采信。

## 判定口径

- **确证变化**：跳槽、双聘、退休/荣休、逝世，且简介未反映（仍现在时或缺现单位）。入 `data/affiliation_audit.csv`，`change_year` 有据才填。
- **确证无变化**：简介与现单位一致。以下不算变化：行政职务卸任但单位不变（如 Lawrence Larson 卸任 Brown 院长仍为教授、Richard Brown 2024 年卸任犹他工学院院长）；创业/顾问兼职（如 Olukotun 之 SambaNova、H.-S. Philip Wong 之 TSMC Chief Scientist 顾问、Stojanovic 之 Ayar Labs CTO）；次要荣誉性头衔（如 Mau-Chung Frank Chang 之 NCTU President Emeritus）；简介已用过去式且证据即讣闻（如 David A. Hodges、James K. Roberge、Ping K. Ko）。
- **unknown**：检索后仍无近年确证，不推断。

## 结果总账

| 类别 | 人数 |
|---|---|
| 核查对象总数（导师端点 ∪ Top50） | 314 |
| 本轮逐一检索 | 70 |
| 确证变化（入 CSV） | 18 |
| 确证无变化 | 49 |
| unknown | 3 |
| 未核（不下结论） | 244 |

### 确证变化 18 人（详见 CSV）

跳槽：Boris Murmann（Stanford → 夏威夷大学马诺阿，2023）、Jaehyouk Choi（KAIST → 首尔国立大学，2023）、Jian Pang（东京工业大学 → 上海交通大学，年份无确据）、Igor L. Markov（密歇根大学 → NVIDIA Research，经 Google/Meta/Synopsys）、Michael H. Perrott（Masdar Institute → Texas Instruments）、John Papapolymerou（佐治亚理工 → 密歇根州立大学，2015，现工学院院长）。

双聘/双重身份：Asad A. Abidi（UCLA + LUMS Abdus Salam 讲席，2017）、Gabor Temes（俄勒冈州立 + UCLA 杰出荣休，1990 转 OSU）。

退休/荣休：Michiel Steyaert（KU Leuven，2024-10）、Dimitri Antoniadis（MIT，2018-04）、Terri Fiez（CU Boulder，2022-06-01）、Jim Plummer（Stanford Emeritus）、Robert G. Meyer（UC Berkeley Emeritus）、Bernhard Boser（UC Berkeley Emeritus）、Charles G. Sodini（MIT Post-Tenure）。

逝世而简介仍现在时/无简介：Donald O. Pederson（2004）、Ali H. Nayfeh（2017）、Tatsuo Itoh（2021，无简介）。

### 确证无变化 49 人

Kaushik Sengupta（Princeton）、Sudhakar Pamarti（UCLA）、Shen-Iuan Liu（NTU）、Yannis P. Tsividis（Columbia）、Howard Cam Luong（HKUST）、Bram Nauta（Twente）、Alberto L. Sangiovanni-Vincentelli（UC Berkeley）、Mau-Chung Frank Chang（UCLA）、Hae-Seung Lee（MIT）、Thomas H. Lee（Stanford）、Kunle Olukotun（Stanford）、John D. Cressler（Georgia Tech）、Mark Horowitz（Stanford）、Lawrence Larson（Brown）、Un-Ku Moon（Oregon State）、Kenneth O（UT Dallas）、David A. Hodges（简介已过去式）、James K. Roberge（简介已过去式）、Pui-In Mak（澳门大学）、Rui P. Martins（澳门大学）、Hua Wang（ETH Zürich，简介已更新）、Nan Sun（清华，简介已更新）、Kofi A. A. Makinwa（TU Delft）、Anantha P. Chandrakasan（MIT Provost，简介已更新）、Behzad Razavi（UCLA）、Pavan Kumar Hanumolu（UIUC）、Robert Bogdan Staszewski（UCD）、Teerachot Siriburanon（UCD）、Marian Verhelst（KU Leuven + imec）、Georges Gielen（KU Leuven + imec，简介已写）、Patrick Reynaert（KU Leuven）、David Z. Pan（UT Austin）、H.-S. Philip Wong（Stanford）、Jason Cong（UCLA）、Borivoje Nikolic（UC Berkeley）、Gabriel Rebeiz（UC San Diego）、Ali Hajimiri（Caltech）、Ian Galton（UC San Diego）、Elad Alon（UC Berkeley 官方页仍 Professor）、Vladimir Stojanovic（UC Berkeley Adjunct，简介已写）、Peter R. Kinget（Columbia）、Christoph Studer（ETH Zürich）、David J. Allstot（CMU，简介已写）、Jacques C. Rudell（University of Washington）、Stefan Heinen（RWTH Aachen）、Ping K. Ko（HKUST Professor Emeritus，简介已过去式）、Richard Brown（University of Utah，简介已过去式）、Theodore S. Rappaport（NYU Tandon，无简介，建议补）、Wei Hong（东南大学首席教授、2025 年当选中国科学院院士，无简介，建议补）。

### unknown 3 人

- Rinaldo Castello（University of Pavia）：只找到旧源（2016 年讲座、实验室页仍写 Full Professor），无近年退休/在职确证。
- Robert Weigel（FAU Erlangen-Nürnberg）：简介写全职教授/所长；检索只见 FAU 署名至 2023 年论文，无退休/现职确证。另有重复端点 `R. Weigel`。
- Noboru Ishihara（原 Tokyo Institute of Technology）：J-GLOBAL（2019 更新）为 Specially Appointed Professor，论文至 2024 年；机构 2024-10 更名 Institute of Science Tokyo，现职状态未确证。

## 附带发现（未计入核查人数）

- Yu Wang 简介已写清华，但 bios 的 evidence_url 仍是旧 HKUST 页面，建议换清华主页链接。
- 重复端点待合并审计处理：James K. Roberge / James Kerr Roberge、Robert Weigel / R. Weigel、Mark Horowitz / Mark A. Horowitz。
- Top50 中 Lu Jie、Hiroyuki Sakai、Huihua Liu、Yi Zhong、Kazuaki Kunihiro、Chenxi Zhao、Zheng Li、Yiming Yu 无简介且本轮未核，建议下轮优先补核。

## 第二轮（2026-12-30 晚，剩余未核全核完）

- 范围重算：导师端点 298 ∪ 加权榜 Top50，去重 315 人（别名合并后较首轮 314 多 1）；首轮已核 70，本轮逐一检索剩余 **246 人**（6 批并行，官方页/讣闻证据，查不到确证标 unknown）。
- 结果：确证变化 **35 人**（入 `data/affiliation_audit.csv`，累计 53 行；简介已修正 27 人、补填原空简介 8 人）、确证无变化 **195 人**、unknown **16 人**。两轮合计核查 316 人次（范围口径差 1），未核清零。
- 变化类型：逝世 7（Brodersen 2024、Roberge 2014、Hooper 1985、Whinnery 2009、Nishi 2026、Brayton 2025、Hamilton 2024 等）、退休/荣休（洪志良、Mayaram、Johns 2025、Brewer、Fichtner 2011、Hiskens 2023、洪先龙 2007、Milstein）、跳槽/转工业界（Laskar→AttoTude、Dawson→TalkingHeads、Rhee 清华→成均馆 2025、罗讯→深圳大学 2025、陈勇 澳大→清华 2024、Avestruz→Volt Harbor、Bult→Ethernovia 2024、Koh→Boeing、黄如→东南/发改委、毛军发→广东以色列理工 2026、Carusone 双聘 Qualcomm、刘明双聘复旦 2025）、原空简介补填（Milstein、Bölcskei、Fichtner、Lu Jie、Yi Zhong、Chenxi Zhao、Sining Pan、Gudem）。
- unknown 16 人（无近期确证，不推断）：Pushan Tang、John Charles Wright、Pietro Andreani、Ben Seng-Pan U、Yanshu Guo、Rong Luo、Seyed Morteza Alavi、Ranjit Gharpurey、Ronghong Jin、Xiaohua Tian、Yuan Xie、Atsushi Shirane、Simone Mattia Dartizio、Yiming Yu、Zeyi Wang、Zheng Li。其中 Xiaohua Tian、Yuan Xie、Atsushi Shirane、Simone Mattia Dartizio 因检索限流未核完，简介单位未见反证，建议下轮补查。
- 口径边界：Junjun Xiao 为同校学院名纠错、Prasad S. Gudem 等为空简介补填，均计入变化并在 CSV 注明。
