# 芯谱论文覆盖第七十六圈（18 位完整，净增 173；Heiner Bauer 补查仍 500）

日期：2027-01-02。本批产出 `papers_pool76.csv`（净增 173 篇）与本文件，未改 graph/site/主表，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第七十五圈「余量供下圈」队列在当前基线复算续排取满 18 位，18 位全部完整，本圈无 429。另在 18 位之外优先补查 Heiner Bauer 机构限定一槽，第五次返回 HTTP 500，无净增，不计入 18 位完整数口径。

## 选人（余量队列在当前基线复算）

基线 `data/graph.json`（学者 25,335、论文 9,352，HEAD 30f6af7 Expand72）。第七十五圈余量队列在当前基线按同排序（last_year、paper_count、姓名升序）复算，18 位均为 2 篇/2023、有简介、领域标签非空，姓名未出现在既往 pool 已选表：Marco Mattavelli、Marek S. Rylko、Maria Eugenia Inda、Md Jubayer Shawon、Mengming Zhang、Mengwei Si、Michael P. Beakes、Min Luo、Ming-Wei Weng、Mingyen Lee、Minkyu Je、Minwo Wang、Mohamed Khalil Bouchoucha、Mohanalingam Kathaperumal、Mutee ur Rehman、Myungjun Kim、Nanshu Lu、Nathan Slager。队列中 Maurice Beghetti、Mustafa Besirli 与本批先选的 Marco Mattavelli 共享图内两篇（TBioCAS 2022/2023 implantable wireless），Miguel Jimenez 与本批先选的 Maria Eugenia Inda 共享图内两篇（JSSC 2023/CICC 2021 bioluminescence detector），按同簇规则跳过并记 deferred；Martin Anderson、Mattias Palm、My-Chien Yee 已在往圈选过、跳过不重选；第七十五圈余量中的 Mohsen Imani 在当前基线已非 2 篇/2023（pool75 入图后篇数/年份已变），自然退出队列。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Marco Mattavelli→Ecole Polytechnique Federale de Lausanne（经 Catherine Dehollain 簇推定）、Marek S. Rylko→Dartmouth College（经 Charles R. Sullivan 簇推定）、Maria Eugenia Inda→Massachusetts Institute of Technology（经 Anantha P. Chandrakasan 簇推定）、Md Jubayer Shawon→University of Idaho（经 Vishal Saxena 簇）、Mengming Zhang→Huazhong University of Science and Technology（经 Ang Hu 簇）、Mengwei Si→Purdue University（经 Peide D. Ye 簇，本批论文署名含 Purdue 与 Shanghai Jiao Tong University 两地、ORCID 一致）、Michael P. Beakes→IBM Thomas J. Watson Research Center（经 Daniel J. Friedman 簇）、Min Luo→Princeton University（经 Minjie Chen 簇推定）、Ming-Wei Weng→National Yang Ming Chiao Tung University（经 Kuan-Neng Chen 簇推定）、Mingyen Lee→Tsinghua University（经 Huazhong Yang 簇，本批论文署名一致）、Minkyu Je→Korea Advanced Institute of Science and Technology（经 Sang-Gug Lee/Sohmyung Ha 簇，本批论文署名一致）、Minwo Wang→California Institute of Technology（经 Azita Emami 簇）、Mohamed Khalil Bouchoucha→STMicroelectronics（经 Andreia Cathelin 簇）、Mohanalingam Kathaperumal→Georgia Institute of Technology（经 Madhavan Swaminathan 簇推定）、Mutee ur Rehman→Georgia Institute of Technology（经 Madhavan Swaminathan 簇推定）、Myungjun Kim→Korea Advanced Institute of Science and Technology（经 SeongHwan Cho 簇）、Nanshu Lu→University of Texas at Austin（经 David Z. Pan 簇推定）、Nathan Slager→University of Michigan（经 Euisik Yoon 簇推定）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：按同排序（同簇去重规则对下批已选者重新执行）在 Nathan Slager 之后续排前列为 Nathan Tessema Ersaro、Neha Bajpai、Ningjie Wei、Niraj K. Jha、Olav Tirkkonen、Panagiotis Giounanlis、Paul R. Genssler、Peidi Chen、Peilin Song、Peishuo Li、Peixian Li、Peng Mike Li、Peng Zhan、Pengchuan Yang、Phillip Nadeau、Piero Malcovati、Prasad Gudem、Praveen Dwivedi、Qi Zhu、Qiang Li (Nan Sun circle)、Qijun Liu、Qilin Zheng、Qing Liu、Qingpeng Zhu、Qingshan Li、Quan Nguyen、Quang Le、Qurat ul Ain、Ramon Overwater、Richard Miru George、Rimon Gadelrab 等（均为 2 篇/2023，当前基线复算；Niraj K. Jha 与本圈 Min Luo 同篇两篇、Qijun Liu 与本圈 Maria Eugenia Inda 同篇两篇、Phillip Nadeau 与本圈 Maria Eugenia Inda 同篇两篇，下圈若选其同簇者须按规则跳过并记 deferred）；Martin Anderson、Mattias Palm、My-Chien Yee、Robert Hägglund、Roland Strandberg 已在往圈选过、跳过不重选；本圈 deferred 的 Maurice Beghetti、Miguel Jimenez、Mustafa Besirli 与第五十二至七十五圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理；Heiner Bauer 机构限定已连续五轮 HTTP 500（第七十三圈两次、第七十四圈一次、第七十五圈一次、本圈一次），下圈可再优先补查一槽。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Marco Mattavelli | rf/rfic | Ecole Polytechnique Federale de Lausanne | 2 | 0 | 完整 |
| Marek S. Rylko | power | Dartmouth College | 2 | 0 | 完整 |
| Maria Eugenia Inda | analog | Massachusetts Institute of Technology | 2 | 0 | 完整 |
| Md Jubayer Shawon | serdes | University of Idaho | 2 | 0 | 完整 |
| Mengming Zhang | adc/pll | Huazhong University of Science and Technology | 2 | 0 | 完整 |
| Mengwei Si | device | Purdue University | 2 | 47 | 完整 |
| Michael P. Beakes | pll/serdes | IBM Thomas J. Watson Research Center | 2 | 0 | 完整 |
| Min Luo | power | Princeton University | 2 | 0 | 完整 |
| Ming-Wei Weng | analog | National Yang Ming Chiao Tung University | 2 | 0 | 完整 |
| Mingyen Lee | adc/digital/eda | Tsinghua University | 2 | 11 | 完整 |
| Minkyu Je | power/rf/rfic | Korea Advanced Institute of Science and Technology | 2 | 115 | 完整 |
| Minwo Wang | analog/serdes | California Institute of Technology | 2 | 0 | 完整 |
| Mohamed Khalil Bouchoucha | analog | STMicroelectronics | 2 | 0 | 完整 |
| Mohanalingam Kathaperumal | digital/eda/rf/rfic | Georgia Institute of Technology | 2 | 0 | 完整 |
| Mutee ur Rehman | analog/rf/rfic | Georgia Institute of Technology | 2 | 0 | 完整 |
| Myungjun Kim | analog/power | Korea Advanced Institute of Science and Technology | 2 | 0 | 完整 |
| Nanshu Lu | digital/eda/pll | University of Texas at Austin | 2 | 0 | 完整 |
| Nathan Slager | adc/analog | University of Michigan | 2 | 0 | 完整 |

合计净增 **173 篇**（唯一 DOI 173，逐人合计亦 173，批内无合著重复）。18 位之外补查 Heiner Bauer 机构限定一槽 HTTP 500、净增 0，不计入上表。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒，与本轮 DOI 逐篇复核串行共用同一 Crossref 预算。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；Heiner Bauer 仅补机构限定一槽（`query.author=Heiner Bauer` + `query.affiliation=Technische Universitaet Dresden`）。请求账目：计划 37 槽位（18 位 ×2 + Heiner Bauer 补查 1），共发出 37 次请求，36 次 200、1 次 HTTP 500（Heiner Bauer 机构限定，连续第五次）、0 次 429；36 个成功槽位中 33 个返回满页 1000 条（Mohamed Khalil Bouchoucha 机构限定 25 条、Mohanalingam Kathaperumal 主查询 53 条与机构限定 40 条为全量）。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第七十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第七十五圈一致。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（连字符名须两段齐全、首字母不算、中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk/live demonstration 等非研究条目。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 173 篇构成：Minkyu Je 115 篇——ISCAS 26、JSSC 15、A-SSCC 14、TBioCAS 14、VLSI 14、CICC 8、SSCL 7、ISSCC 7、TCAS-II 6、TCAS-I 3、OJ-SSCS 3、ESSCIRC/TED 各 1，2021–2026，署名 KAIST（多篇无署名但 ORCID 0000-0003-4580-2771 在 49 篇一致）、合著 Sohmyung Ha（86 篇）/Gichan Yun/Sein Oh 簇与图内 OJ-SSCS 2023 一致；其中 ISCAS 2021 一篇标题含「Error Correction」被非研究正则误标、人工核为研究论文后入图。Mengwei Si 47 篇——TED 21、EDL 15、VLSI 6、IEDM 3、Nature Electronics/JEDS 各 1，2021–2026，ORCID 0000-0003-0397-7741 在 38 篇一致，署名 Purdue University 与 Shanghai Jiao Tong University 两地（合著 Peide D. Ye 21 篇、Zhiyu Lin/Zehao Lin 簇贯穿两地，与图内 TED 2023 一致；无 ORCID 的 9 篇均带 Purdue/SJTU 署名且合著同簇）。Mingyen Lee 11 篇——DAC 2、ASP-DAC 2、JSSC 2、ICCAD/TCAS-II/A-SSCC/CICC/TCAS-I 各 1，2022–2025，署名 Tsinghua University、ORCID 0000-0002-5076-4645 在 5 篇一致，合著 Yiming Chen/Yongpan Liu/Huazhong Yang/Xueqing Li 簇与图内两篇一致。
- 同名/存疑剔除 15 篇：Min Luo 14 篇（Wuhan University 密码学簇 9 篇 ORCID 0000-0002-1819-9332、EPFL Drazen Dujic 簇 TIE/TPEL 2021 两篇 ORCID 0000-0002-3172-0938、Shanghai Jiao Tong University TII 2024、Hunan Institute of Science and Technology IEEE Sensors Journal 2025、Harbin Institute of Technology Weihai TAES 2026，合著圈与图内 Princeton MagNet 簇均无交集；EPFL 两篇主题与磁性材料相近但无合著/署名证据，按存疑剔除，合并时可复核）；Myungjun Kim 1 篇（JSSC 2026 3D NAND，署名 Samsung Electronics Flash Design Team，合著圈与图内 KAIST SeongHwan Cho 簇无交集）。非研究剔除 5 篇（Minkyu Je 的 SSCL 2022 Erratum、TBioCAS 2022 与 2024 两篇 Methodological Review、ISSCC 2024 Tutorial；Nanshu Lu 的 Nature Electronics 2022 Author Correction）。venue 误归剔除 0 篇。年份存疑剔除 0 篇。near-miss（姓名不精确、未入候选）9 篇：Mengwei Si 7 篇（署名「M. Si」、Purdue 署名，IEDM 2021–2023）、Ming-Wei Weng 1 篇（Wei-Che Weng，IEDM 2025）、Mohamed Khalil Bouchoucha 1 篇（署名「M. Khalil Bouchoucha」、STMicroelectronics 署名，ESSCIRC 2023），均按首字母不算口径未入。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–75 各批次）+ `data/graph.json` papers：DOI 集合 9,300、归一标题 9,359（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 230 篇，其中已有重复 37 篇、同名/存疑剔除 15 篇、非研究剔除 5 篇、净增逐人合计 173 篇（唯一 DOI 173）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类口径，按学者方向人工归类（Mengwei Si 全 device、Mingyen Lee 全 digital/EDA、Minkyu Je 按标题关键词归类），合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISCAS 26、TED 22、VLSI 20、JSSC 17、A-SSCC 15、EDL 15、TBioCAS 12、CICC 9、TCAS-II 7、ISSCC 6、SSCL 6、TCAS-I 4、IEDM 3、OJ-SSCS 3、ASP-DAC 2、DAC 2、ESSCIRC 1、ICCAD 1、JEDS 1、Nature Electronics 1。
- 年份：2021 22、2022 34、2023 24、2024 36、2025 35、2026 22。
- topic：device 48、digital/EDA 35、analog/mixed-signal 33、power 21、transceiver/RF 15、ADC/DAC 9、sensor/reference 7、PLL 4、VCO/oscillator 1。

## 复核与漏检披露

- **请求账目**：37 槽位共发出 37 次请求，36 次 200、1 次 HTTP 500、0 次 429。18 位完整；18 位之外的 Heiner Bauer 机构限定补查第五次 HTTP 500（第七十三圈两次、第七十四圈一次、第七十五圈一次、本圈一次），其主查询第七十三圈已完整但无精确匹配，机构限定仍未完，如实披露，下圈可再优先补查其机构限定一槽。
- 逐 DOI 复核：本批未做抽样复核；173 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Marco Mattavelli 83、Marek S. Rylko 4、Maria Eugenia Inda 836、Md Jubayer Shawon 960、Mengming Zhang 29、Mengwei Si 793、Michael P. Beakes 353、Min Luo 996、Ming-Wei Weng 900、Mingyen Lee 15、Minkyu Je 892、Minwo Wang 3、Mohamed Khalil Bouchoucha 517、Mohanalingam Kathaperumal 44、Mutee ur Rehman 973、Myungjun Kim 224、Nanshu Lu 413、Nathan Slager 354。Min Luo 996、Mutee ur Rehman 973、Md Jubayer Shawon 960 接近满页上限（均为常见名），截断风险最高，其净增为下限口径。图内论文召回：Md Jubayer Shawon 的图内 ISSCC 2023、Nathan Slager 的图内 TBioCAS 2022（BioCAS 会议版）未在 venue 候选中出现（Michael P. Beakes 图内 TCAS-I 2012、Nanshu Lu 图内 JSSC 2019 在窗口外，不计漏检），其余窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的完整 15 位（Marco Mattavelli、Marek S. Rylko、Maria Eugenia Inda、Md Jubayer Shawon、Mengming Zhang、Michael P. Beakes、Min Luo、Ming-Wei Weng、Minwo Wang、Mohamed Khalil Bouchoucha、Mohanalingam Kathaperumal、Mutee ur Rehman、Myungjun Kim、Nanshu Lu、Nathan Slager）候选 1–16 篇全重复或同名/非研究剔除，不代表无论文，见方法节。
