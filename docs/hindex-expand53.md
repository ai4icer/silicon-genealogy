# h-index Expand53（2027-01-02）

基线 HEAD `f7b9164`。口径全沿用 `docs/hindex-expand52.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- 初报暂填 12 人，汇总复核剔除 1 人（#40 Bernd Sturmfels：AD Scientific Index 片段 Total h=92 与 Research.com h=88 跨源冲突，且 AD 打开页未渲染指标、独立复查未再现 92，改留空），**最终填上 11 人，留空 99 人，限流未检索 0 人，填充率 11/110=10.0%**。
- 候选构成：110 人全部 score 空（姓名序 Alessandro Crespi → Charles H. Wilts，多为 EPFL/Caltech/UC Berkeley 导师端点，含 Expand52 新入图导师边端点，排名/score 记「—」），无 Top1000 候选。
- 未尝试且无 h 池 2,043 人（全部 score 空）；本批后余 1,933 人。
- 基线 graph persons 21,693，图内已有 `h_index` 3,011 人；`data/hindex.csv` 主表 3,010 行（graph 比主表多 1 人，沿 Expand49–52 披露，原因未在本子任务追查）。本批并入后主表应为 3,010+11=3,021 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 451/1000（45.1%），本批无 Top1000 候选，并入后仍 451/1000。
- 来源分布（11 条）：exaly 4、AD Scientific Index 2、Bohrium 2、Robotics Center（OpenAlex 口径）1、alphaXiv 1、NUS 官方页（Google Scholar 口径）1。
- 输出 `data/hindex_expand53.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，11 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 11 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 10 | Andrea Lovera | 5 | exaly | 8 篇、699 citations（快照 2026-12-18），档内含 Mechanisms of Fano Resonances in Coupled Plasmonic Systems（ACS Nano 2013）、等离激元天线二次谐波与捕获，EPFL NAM 实验室/Olivier Martin 锚点一致；复核再现 8/699/h=5 |
| 13 | Andrej Bicanski | 11 | exaly | 18 篇，档内含 2011–2013 EPFL 蝾螈 CPG/步态论文（与 Ijspeert 合作）、后期空间记忆与 2025 蝾螈脊髓论文，锚点一致（alphaXiv 29 papers 为不同收录口径）；复核再现 h=11 |
| 16 | Auke Ijspeert | 76 | Robotics Center（OpenAlex 口径） | 截至 2026-10-19、25,427 citations，EPFL 全职教授/BioRob 主任、生物机器人与运动控制锚点一致；证据页已打开核实，EPFL CV 2016 年 h=54、2019 年 h=63 为过时值不采用；复核确认身份、无现行冲突 h |
| 27 | Benjamin Gallinet | 22 | AD Scientific Index | Google Scholar 源，Total h=22、3,573 citations、i10=32，CSEM/EPFL NAM 等离激元、与 Olivier J. F. Martin 的 Fano 共振代表作锚点一致（旧 Scinapse h=18 为不同收录口径）；复核再现 Total h=22 |
| 41 | Bilal Demir | 1 | Bohrium | EPFL、2 papers、16 citations，两篇均为与 Jean-Philippe Thiran 合作的高分辨率深度估计/全向成像，2020 年 EPFL 博士锚点一致，化学/医学同名 exaly h=22 已排除；复核再现 h=1 |
| 56 | Boubacar Kanté | 28 | Bohrium | UC Berkeley EECS、109 papers、4,230 citations，超表面/拓扑光子学/光学超材料与 BerkSEL 方向锚点一致；复核再现 109/4,230/h=28 |
| 61 | Brice Bathellier | 24 | exaly | 64 篇、约 2.0K citations（数据版 2026-12-18），EPFL 2007 博士（导师 Gerstner）、嗅觉/听觉系统神经科学、现 Institut Pasteur 锚点一致，旧 2025 碎片档不采用；证据页已打开，复核确认 64 篇/约 2,045 citations、无冲突现值 |
| 65 | Bruno Crosignani | 27 | exaly | 101 篇、4,524 citations，代表作 Spatial Solitons in Photorefractive Media 等光折变孤子/非线性光学与 Caltech/Yariv 合作锚点一致，Bohrium 4 篇碎片 h=5 自相矛盾不采；复核再现 101/4,524/h=27 |
| 77 | Canberk Sönmez | 5 | alphaXiv | 10 papers、159 citations、i10=3，EPFL 研究生、FPGA 加速器与 Scale-out Systolic Arrays，Chext/HBMex 与 Paolo Ienne 共著锚点一致；复核再现 159/h=5 |
| 101 | Changhong Zhao | 36 | AD Scientific Index | CUHK、EE、Total h=36、5,538 citations（页面约 36 天前抓取），CUHK 官方页确认 Caltech 2016 师从 Steven Low、电力系统/OPF 方向，华北电力同名 h=37 已区分；复核同值 36 无冲突 |
| 102 | Changhuei Yang | 86 | NUS 官方页（Google Scholar 口径） | 官方页写明 h=86（Google Scholar，2026 年 8 月）、引用 >34,000，Caltech 2005–2026 Myers 讲席、生物光子学/计算成像锚点一致；复核同值无冲突 |

## 留空

以下 99 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Alessandro Crespi | — | — | EPFL BioRob/Ijspeert 锚点确认，但 exaly 档案（25 篇/3,977 引/h=19）混入米兰-比可卡同名本科生 2025 SoftwareX 论文，合并档案留空 |
| 2 | Alessandro Pazzaglia | — | — | EPFL BioRob/Salamandra 锚点确认，无可见可用 h |
| 3 | Alexander Spröwitz | — | — | EPFL Roombots/BioRob、后 KU Leuven 锚点确认；alphaXiv 仅 Papers 128，Metrics 定向查询无 h；AD 片段 h=11 归属不明不采用 |
| 4 | Alexandre Tuleu | — | — | EPFL BioRob 锚点确认，无可见可用 h |
| 5 | Alexandros Anastasiadis | — | — | EPFL UNFoLD/BioRob、鳗形游泳机器人锚点确认，无可见可用 h |
| 6 | Ali Reza Manzoori | — | — | EPFL BioRob 髋关节外骨骼锚点确认，无可见可用 h |
| 7 | Alice Julie Bruel | — | — | EPFL BioRob、脊髓通路/上肢控制锚点确认，无可见可用 h |
| 8 | Amirreza Razmjoo Fard | — | — | EPFL/Idiap 锚点确认；alphaXiv 仅 Papers 21，Metrics 定向查询无 h；h=69 为化工方向 Amir Razmjou 他人 |
| 9 | Andrea Di Russo | — | — | EPFL BioRob SimGait 锚点确认，无可见可用 h |
| 11 | Andreas Kern | — | — | 与 Olivier Martin 的等离激元代表作锚点部分确认，同名污染严重，无锚点绑定的可用 h |
| 12 | Andrei Kiselev | — | — | EPFL NAM、多极散射/混合纳米天线锚点确认，无可见可用 h |
| 14 | Arash Farhang | — | — | EPFL NAM、混合等离激元超材料/SPR 锚点确认，无可见可用 h |
| 15 | Astha Gupta | — | — | EPFL BioRob/Salamandra 锚点确认，常见名未暴露匹配 h 档案 |
| 17 | Banafsheh Abasahl | — | — | EPFL NAM 锚点确认；唯一带 h 的 exaly 档案仅 2 篇/h=2，遗漏 2012–2015 EPFL 论文，碎片与已知记录矛盾 |
| 18 | Barry E. Ambrose | — | — | Caltech/Goodman 锚点确认，无可见可用 h |
| 19 | Bartlomiej Romanowicz | — | — | 未暴露可用 h 或锚点充分的作者档案，结果多为同名及导师 Renaud 本人档案 |
| 20 | Bartu Karakurt | — | — | EPFL/Matioli 2025、微等离子 CO₂ 锚点吻合，无可见 h |
| 21 | Bear Xiong | — | — | UC Berkeley/Song+Listgarten 双导师锚点吻合，无可见 h |
| 22 | Beat Liver | — | — | EPFL/Faltings 1996 锚点仅见导师名单，命中 h 页均为导师本人 |
| 23 | Bedri Cag Cetin | — | — | Caltech/Burdick 机器人锚点可核，命中 h=18 为 Utah State 的 Cetiner Bedri 异人，本人无 h |
| 24 | Behram H. Bharucha | — | — | UC Berkeley 1961/Bergen 锚点吻合，无可见 h |
| 25 | Ben Y. Zhao | — | — | UC Berkeley 2004/Joseph 锚点吻合；本人主页摘要 h=84 但打开重定向失败，二次检索同现 79/74/66/63/58 多值，跨源冲突 |
| 26 | Benjamin Cary | — | — | UC Berkeley/Tikhomirov 实验室锚点吻合，无可见 h |
| 28 | Benjamin Nathaniel Early | — | — | 仅核得 Caltech 1970 毕业记录，无可见 h |
| 29 | Benjamin Recht | — | — | UC Berkeley 机器学习优化锚点吻合；exaly 摘要 h=47、打开页 h=49，旧片段另示 30/19，数值冲突 |
| 30 | Benjamin Weitz | — | — | UC Berkeley 2017/Raghavendra、SoS 锚点吻合，无可见 h（命中为导师） |
| 31 | Benoit Mory | — | — | EPFL 2011/Thiran、医学图像分割锚点吻合，无可见 h（h=94 为导师） |
| 32 | Benoît Desbiolles | — | — | EPFL LMIS4/Renaud、nanovolcano 锚点吻合，无可见 h |
| 33 | Benoît Walter Denkinger | — | — | EPFL 2023/Atienza、可重构阵列锚点吻合，无可见 h |
| 34 | Berfin Simsek | — | — | EPFL 2023/Gerstner 锚点吻合，无可见 h |
| 35 | Berke Erbas | — | — | EPFL LMIS/Brugger、t-SPL 锚点吻合，无可见 h |
| 36 | Bernard Charles Reardon | — | — | 未返回可核的本人档案或 h，仅通用 h-index 数据库文献 |
| 37 | Bernard L. Peuto | — | — | UC Berkeley 1974/Graham 锚点吻合，无可见 h |
| 38 | Bernard Owen Steenson | — | — | 未返回可核的本人学术档案或 h |
| 39 | Bernd Albert Illing | — | — | EPFL/Gerstner 计算神经科学锚点可对应；alphaXiv 仅 Papers 15，Metrics 定向查询无 h |
| 40 | Bernd Sturmfels | — | — | 复核剔除改留空：AD 片段 Total h=92（38,513 citations、i10=297）与 Research.com h=88（34,059 citations、530 篇）跨源冲突，AD 打开页未渲染指标且独立复查未再现 92，exaly 38/45 为碎片 |
| 42 | Billy Ying Bui Lau | — | — | 仅 NEC Electronics 专利发明人线索，无与 Middlebrook/Caltech 1987 锚点一致的学术 h 档案 |
| 43 | Bin Jin | — | — | AD 片段虽示 EPFL/Süsstrunk 方向与 Total h=3，但同档 OpenAlex Scholarly Works 224 与其博士阶段规模明显不相称，疑同名合并/自相矛盾 |
| 44 | Björn Hartmann | — | — | UC Berkeley EECS/HCI 锚点明确；Research.com 为 Computer Science D-index 53 非全域 h，alphaXiv Metrics 无 h，exaly h=13 碎片，AD 协作者片段 h=65 为约 275 天前旧抓取且非本人页 |
| 45 | Blaine Nelson | — | — | UC Berkeley 2010/Joseph、对抗机器学习锚点明确，无锚点一致 h |
| 46 | Blake P. Wood | — | — | UC Berkeley 1991/Lichtenberg、Los Alamos 等离子体锚点明确，无本人 h |
| 47 | Blythe Chadwick Deckman | — | — | Caltech 2000/Rutledge 锚点可对应，后续主要产业/专利，无学术 h 档案 |
| 48 | Bo Lu | — | — | Caltech MEMS/Tai 2012 锚点明确，同名极多，无锚点一致 h |
| 49 | Boaz Salik | — | — | 仅确认与 Yariv 的 Caltech 合作线索，检索 h 均为导师或无关人物 |
| 50 | Boi Faltings | — | — | EPFL AI/多智能体锚点明确；AD Total h=71 仅见约 306 天前 subject rankings 列表页无本人页复核，属过时数值，exaly h=10/19 碎片 |
| 51 | Bojan Vrcelj | — | — | Caltech/Vaidyanathan 锚点明确，检索 h=89 为导师数值 |
| 52 | Bongkoo Kang | — | — | UC Berkeley 1986/Lichtenberg、POSTECH 锚点可对应，无锚点一致 h |
| 53 | Bor-Long M. Twu | — | — | 未找到与 Schwarz/UC Berkeley 1975 锚点一致的本人档案或 h |
| 54 | Bor-Yeu Tsaur | — | — | Caltech 1980、MIT Lincoln Laboratory/Kopin 锚点明确，无本人 h |
| 55 | Borching Su | — | — | Caltech 2008/Vaidyanathan、NTU 锚点明确；唯一可见 h=89 与导师指标相符，属导师指标误植/合并污染 |
| 57 | Brammert Ottens | — | — | EPFL/Faltings 锚点吻合；仅 exaly 2025-02-01 碎片档（1 篇同行评审/16 文档、h=1），与实际多篇 DCOP/Spotify 论文不符 |
| 58 | Brian Christopher Smith | — | — | UC Berkeley 1994/Rowe、连续媒体锚点吻合，两轮检索无可见 h，常见名风险高 |
| 59 | Brian D. Whetten | — | — | UC Berkeley 2000/Ferrari、可靠组播锚点吻合，无作者 h 档案 |
| 60 | Brian Van Straalen | — | — | UC Berkeley 2018/Colella、LBNL 锚点吻合，检索 h=51 为导师 Colella 本人 |
| 62 | Bruce A. Mah | — | — | UC Berkeley 1996/Ferrari、Tenet/IP-over-ATM 锚点吻合，两轮检索无可见 h |
| 63 | Bruce Hoeneisen-Frost | — | — | Bruce Hoeneisen 与 Mead 1972 MOS scaling 经典作锚点吻合，无 h 档案 |
| 64 | Bruce Stephen Levine | — | — | 检索均为 Bruce R. Levin、David/Ross Levine 等同名/近名他人，无 Caltech/Roy Gould 锚点下 h |
| 66 | Bruno Olshausen | — | — | UC Berkeley 视觉神经科学/sparse coding 锚点吻合；仅 Top2% 2022 版 h=34 过时，Research.com 打开页无 h，alphaXiv 定向查询无 Metrics |
| 67 | Bruno Schmitt Antunes | — | — | EPFL 2022/De Micheli、tweedledum 量子编译锚点吻合，两轮检索无 h |
| 68 | Bryan Eric Feldman | — | — | UC Berkeley 2007/O'Brien 锚点吻合；Bohrium 档案称 8 篇却 h=10 且混入无关作，合并/自相矛盾 |
| 69 | Bunsen Fan | — | — | UC Berkeley 1978/Gustafson、超短腔染料激光锚点吻合，无 h 档案 |
| 70 | Buse Unlu | — | — | EPFL 2026/Moser、双光子聚合/TVAM 锚点吻合，新近博士无 h |
| 71 | Byoungho Lee | — | — | SNU/3D 显示纳米光子、UC Berkeley 1993 锚点吻合；跨源冲突 Wikipedia h=75、exaly 2026-12-29 h=77、AD 协作者页 h=91，另有 62/70 过时值 |
| 72 | Byung-Jun Yoon | — | — | Caltech 2007/Vaidyanathan、Texas A&M/Brookhaven 锚点吻合，alphaXiv Metrics 及多轮检索无本人 h |
| 73 | Bénédicte Demaurex | — | — | EPFL PV-Lab/Ballif、硅异质结太阳能锚点吻合，两轮检索无 h（Research.com 为 Nicolas Demaurex 他人） |
| 74 | Bénédicte Marie Maréchal Mortamet | — | — | EPFL/CIBM/Thiran、结构 MRI 锚点吻合，两轮检索无 h |
| 75 | Camilla Baj-Rossi | — | — | EPFL/De Micheli/Carrara 2015 锚点吻合，无本人 h |
| 76 | Camillo Stefanucci | — | — | EPFL/Kayal、衬底耦合锚点吻合，无本人 h |
| 78 | Canran Wang | — | — | Caltech/Wei Gao、iCares/PillTrek 锚点吻合，无本人 h（结果 h 为导师或同名人） |
| 79 | Carine Rognon | — | — | EPFL/Floreano、FlyJacket 锚点吻合，无本人 h |
| 80 | Carl Christian Sten Dominic Senning | — | — | 未返回可核的本人档案/h，结果多为导师 Andreas Burg 或无关项 |
| 81 | Carl Edward Baum | — | — | Caltech/Papas/EMP 锚点吻合；exaly 片段同行评审 h=6 与全部文档 h=7 两口径且仅 12/22 篇碎片，口径冲突 |
| 82 | Carl Elliot Patton III | — | — | exaly 主档检索 h=35、打开页 h=36，另有 C E Patton 碎片档 77 篇 h=24，碎片/数值冲突 |
| 83 | Carl James Buczek | — | — | 仅 Caltech 旧名录锚点，无本人 h |
| 84 | Carlos Eisenberg | — | — | EPFL/Faltings、约束优化锚点吻合，无本人 h（结果 h 为导师） |
| 85 | Carlos J. Tavora | — | — | Berkeley/Otto J.M. Smith/1970 电力系统稳定锚点吻合，无本人 h |
| 86 | Carlos Roberto González Palacios | — | — | Caltech/Abu-Mostafa/Perona 锚点吻合，无本人 h |
| 87 | Carlos Stein Naves de Brito | — | — | EPFL/Gerstner、突触可塑性锚点吻合，无本人 h |
| 88 | Carlotta Gastaldi | — | — | EPFL/Ionescu、负电容/铁电锚点吻合，无本人 h |
| 89 | Carolin Drieschner | — | — | EPFL/Renaud、fish-gut-on-chip 锚点吻合，无本人 h（结果 h 为导师） |
| 90 | Caroline Lemieux | — | — | UC Berkeley/Koushik Sen/UBC、fuzzing 锚点吻合，无本人 h |
| 91 | Carolyn Louise Beck | — | — | Caltech/Doyle、Illinois 教授锚点吻合；alphaXiv 仅 Papers 205，Metrics 定向查询仍无 h |
| 92 | Carver A. Mead | — | — | Caltech/VLSI/神经形态锚点吻合；Research.com 页未显示 h 且为学科口径风险，无可核全域 h |
| 93 | Catalina Paz Alvarez Inostroza | — | — | EPFL NAL/Argyraki、QoE/gaming latency 锚点吻合，无可见 h |
| 94 | Catherine Erine | — | — | EPFL POWERlab/Matioli 2021、GaN 锚点吻合，无可见 h |
| 95 | Cavour Wei-Hou Yeh | — | — | 仅 Caltech 1957 学位记录，无 h 档案 |
| 96 | Cem Alper | — | — | EPFL NanoLab/Ionescu 2017、Tunnel-FET 锚点吻合，无可见 h |
| 97 | Cesar Torres | — | — | Bohrium 显示 UT Arlington、h=15、29 篇，但最新作停在 2024、缺 2025/2026 作，碎片/过时；Paulos/Berkeley 2019 锚点本身吻合 |
| 98 | Chaitanya Kumar Rao | — | — | Caltech/Hassibi 2007 无线锚点吻合，无 h；同名 IIT Kanpur 航空人已排除 |
| 99 | Chakravarthi V. Ravi | — | — | Berkeley/Graham 1970 锚点吻合，后转产业，无 h 档案（h=49/11 均为他人） |
| 100 | Chang Seo Park | — | — | Bohrium 显示 Google、h=7、仅 10 篇，缺 Concurrent Breakpoints 等作且含归属存疑条目，碎片；Sen/Berkeley 2012 锚点吻合 |
| 103 | Changlin Pang | — | — | Caltech MEMS/Tai 2008、神经探针锚点吻合，无可见 h |
| 104 | Changsoon Choi | — | — | Caltech/Scherer 2025、中红外/纳米孔锚点吻合，无可见 h |
| 105 | Changyan Di | — | — | EPFL/Urbanke、LDPC 锚点吻合，无可见 h |
| 106 | Charalampos Vourtsis | — | — | AD 显示 EPFL、h=5、95 citations，但页面日期 2026-01-13、抓取约 353 天前，数值过时且二次检索无新鲜数值；Floreano 锚点吻合 |
| 107 | Charles Albert Schaffner | — | — | Caltech/Grettenberg 1968 论文锚点吻合，无 h 档案 |
| 108 | Charles Elachi | — | — | Caltech/Papas 1971、JPL/遥感锚点吻合；仅 Research.com 学科 D-index=45，非全域 h 不填 |
| 109 | Charles Grosjean | — | — | Caltech MEMS/Tai 2001 锚点吻合，无可见 h；同名免疫学博士生已排除 |
| 110 | Charles H. Wilts | — | — | 仅 Caltech Wilts 奖相关记录，无 h 档案 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 11 人全部完成二次独立检索复核，补充/定向查询（alphaXiv Metrics 等）亦全部完成，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 11 + 留空 99 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand53.csv` 11 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
