# 芯谱论文覆盖第六十五圈（18 位完整，净增 73）

日期：2027-01-02。本批产出 `papers_pool65.csv`（净增 73 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第六十四圈「余量供下圈」续排前 18 位，18 位全部完成抓取与分析（Xiaoran Wang 主查询首次连接中断后补抓成功，见下）。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 23,213）。第六十四圈余量续排前 18 位在当前基线逐一复算，均仍符合口径（有简介、领域标签非空、入图 2 篇、last_year 2022、姓名未出现在既往 pool 文档），无不符合者、无替补。Takuya Fujimura 与 Tsuyoshi Miura 为同簇合著者（图内两篇相同），按续排名单同批入选，两人净增均为 0、批内无重复计数。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Takuya Fujimura→Tokyo Institute of Technology（经 Atsushi Shirane/Kenichi Okada 簇）、Tanvi Sharma→Purdue University（经 Kaushik Roy 簇）、Thomas D. Anthopoulos→King Abdullah University of Science and Technology、Tian Yang→NVIDIA（经 Haoxing Ren 簇）、Tianao Ding→Southeast University（经 Dixian Zhao 簇）、Troy Beukema→IBM、Tsuyoshi Miura→Tokyo Institute of Technology（经 Atsushi Shirane/Kenichi Okada 簇）、Tugce Kobal→University College Dublin（经 Anding Zhu 簇）、Udit Rawat→Purdue University（经 Dana Weinstein 簇）、Vadim Tsinker→University of Michigan（经图内合著簇推定，图内 VLSI 2022 实际署名 InvenSense Inc.）、Vladimir Vesely→Oregon State University（经 Un-Ku Moon 簇）、Weican Wu→ShanghaiTech University（经 Xufeng Kou 簇推定，图内两篇实际署名 Shanghai IC Research and Development Center）、Weiqiang Liu→Shanghai Jiao Tong University（经 Honglan Jiang 簇推定，候选实际署名 Nanjing University of Aeronautics and Astronautics，见方法节）、Wesley H. Brigner→Sandia National Laboratories（经图内合著簇推定，图内两篇实际署名 University of Texas at Dallas）、Wonho Lee→KAIST（经 Songcheol Hong 簇）、Xiao Zhang→Xidian University（经 Yintang Yang 簇）、Xiaoning Zhang→University of Electronic Science and Technology of China（经 Chenxi Zhao/Kai Kang 簇）、Xiaoran Wang→Southern Methodist University（经 Ping Gui 簇）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Xiaoying Wang、Xingchen Shen、Xuefan Jin、Yan Xiong、Yanbo He、Yandong Luo、Yanni Zhang、Yanqing Zhang、Yen-Yu Chao、Yifan Xing、Yin-Hua Yu、Yisheng Wang、Yongtae Kim、Yu Xu、Yu-Chen Liu、Yu-Rui Chen、Yuan Cheng Qian、Yufei Xing、Yuguang Zhang、Yuka Onizuka 等（均为 2 篇/2022，当前基线复算）。第五十二至六十四圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Takuya Fujimura | rf/rfic | Tokyo Institute of Technology | 2 | 0 | 完整 |
| Tanvi Sharma | device/digital/eda | Purdue University | 2 | 1 | 完整 |
| Thomas D. Anthopoulos | device/rf/rfic | King Abdullah University of Science and Technology | 2 | 4 | 完整 |
| Tian Yang | analog | NVIDIA | 2 | 0 | 完整 |
| Tianao Ding | pll | Southeast University | 2 | 0 | 完整 |
| Troy Beukema | adc/serdes | IBM | 2 | 0 | 完整 |
| Tsuyoshi Miura | rf/rfic | Tokyo Institute of Technology | 2 | 0 | 完整 |
| Tugce Kobal | trx | University College Dublin | 2 | 0 | 完整 |
| Udit Rawat | device/pll | Purdue University | 2 | 1 | 完整 |
| Vadim Tsinker | analog/pll | University of Michigan | 2 | 0 | 完整 |
| Vladimir Vesely | adc | Oregon State University | 2 | 0 | 完整 |
| Weican Wu | adc/rf/rfic | ShanghaiTech University | 2 | 0 | 完整 |
| Weiqiang Liu | adc/digital/eda | Shanghai Jiao Tong University | 2 | 62 | 完整 |
| Wesley H. Brigner | analog/device | Sandia National Laboratories | 2 | 0 | 完整 |
| Wonho Lee | trx | KAIST | 2 | 3 | 完整 |
| Xiao Zhang | power/rf/rfic | Xidian University | 2 | 1 | 完整 |
| Xiaoning Zhang | rf/rfic | University of Electronic Science and Technology of China | 2 | 1 | 完整 |
| Xiaoran Wang | pll/rf/rfic | Southern Methodist University | 2 | 0 | 完整 |

合计净增 **73 篇**（唯一 DOI 73，逐人合计亦 73，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 37 次请求（Xiaoran Wang 主查询首次连接中断 IncompleteRead、补抓 1 次成功），36 次 200、1 次连接中断、0 次 429；其中 33 个槽位返回满页 1000 条，Tian Yang 机构补召回 356 条、Troy Beukema 机构补召回 4 条、Wesley H. Brigner 机构补召回 945 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第六十四圈修正后规则一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧），本批未新发现误归类型。TCSI 含 Transactions on Circuits and Systems for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。标题含 Error Correction 的研究论文不因 correction 字样剔除（本批 Weiqiang Liu 两篇据此保留）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 73 篇构成：Weiqiang Liu 62 篇——DATE/ISCAS/TCAS-I/TCAS-II/TVLSI 2021 起至 ISCAS/TCAD/TCAS-I/TVLSI 2026，绝大多数 ORCID 与其图内 TNANO 2022 一致、署名 Nanjing University of Aeronautics and Astronautics 或合著 Chenghua Wang/Ke Chen/Bi Wu/Maire O'Neill/Jie Sun 簇；机构锚推定有误不影响认定，依据为 ORCID 与合著圈。Thomas D. Anthopoulos 4 篇——Nature Electronics 2023/2024/2025 两篇，ORCID 与其图内两篇一致。Wonho Lee 3 篇——SSCL 2023、MWTL 2024 署名 University of California at Santa Barbara，TMTT 2025 署名 Intel Labs，ORCID 与其图内两篇全程一致。Tanvi Sharma 1 篇——TCSI 2025 署名 Purdue University、合著 Kaushik Roy，ORCID 与其图内两篇一致。Udit Rawat 1 篇——TUFFC 2023 署名 Purdue University、合著 Dana Weinstein，ORCID 与其图内 TUFFC 2022 一致。Xiao Zhang 1 篇——TAP 2026 署名 Xidian University、合著 Jiandong Li 簇，与机构锚一致。Xiaoning Zhang 1 篇——MWTL 2023 署名 University of Electronic Science and Technology of China、合著 Chenxi Zhao/Kai Kang 簇，ORCID 与其图内两篇一致。
- 同名/存疑剔除 16 篇：Xiaoran Wang 8 篇（IEEE Sensors Journal 2021 电子鼻、署名 Shenzhen University 的 IEEE Sensors Journal 2024/2025、署名 Tianjin University 的 TPEL 2025、署名 Sun Yat-sen University 的 TCOM 2026 两篇与 TVT 2026 两篇，均非 Southern Methodist University 本人）；Xiaoning Zhang 6 篇（ORCID 与本人不一致的 TII 2021、TNET 2021、TVT 2023、TMC 2025，署名 Shandong University 的 TED 2025，署名 Xi'an Jiaotong University 的 TIE 2026）；Weiqiang Liu 1 篇（TPEL 2025 署名 Southwest Jiaotong University、无本人 ORCID，非本人）；Xiao Zhang 1 篇（TKDE 2025 署名 Beijing Jiaotong University，非 Xidian University 本人）。非研究剔除 3 篇（Thomas D. Anthopoulos 的 Nature Electronics 2023 Publisher Correction 一篇、Weiqiang Liu 的 TCAS-I 2022 Editorial 与 TCAS-I 2025 Guest Editorial 两篇）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–64 各批次）+ `data/graph.json` papers：DOI 集合 8,671、归一标题 8,689（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 125 篇，其中已有重复 33 篇、同名/存疑剔除 16 篇、非研究剔除 3 篇、净增 73 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISCAS 19、TCAS-I 10、TCAS-II 8、TVLSI 8、TCAD 5、DATE 4、Nature Electronics 4、TNANO 3、DAC 2、MWTL 2、ASP-DAC 1、JSSC 1、SSCL 1、TAP 1、TCSI 1、TIFS 1、TMTT 1、TUFFC 1。
- 年份：2021 11、2022 6、2023 10、2024 13、2025 18、2026 15。
- topic：digital/EDA 30、analog/mixed-signal 26、VCO/oscillator 7、transceiver/RF 4、power 2、device 2、ADC/DAC 1、sensor/reference 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 37 次请求，36 次 200、1 次连接中断（Xiaoran Wang 主查询首次 IncompleteRead，补抓成功）、0 次 429，18 位全部完成分析。
- 逐 DOI 复核：本批未做抽样复核；73 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Takuya Fujimura 302、Tanvi Sharma 998、Thomas D. Anthopoulos 886、Tian Yang 998、Tianao Ding 2、Troy Beukema 0、Tsuyoshi Miura 892、Tugce Kobal 175、Udit Rawat 573、Vadim Tsinker 914、Vladimir Vesely 75、Weican Wu 226、Weiqiang Liu 998、Wesley H. Brigner 362、Wonho Lee 656、Xiao Zhang 991、Xiaoning Zhang 961、Xiaoran Wang 1000。Xiaoran Wang 1000 末位顶满，Tanvi Sharma、Tian Yang、Weiqiang Liu 998 与 Xiao Zhang 991 接近上限，截断风险最高，其净增为下限口径；Troy Beukema 主查询精确匹配 0（候选全靠机构补召回），主查询召回不完备。图内论文召回：15 位图内两篇均在 venue 候选中出现；Xiao Zhang 图内 TCAS-II 2022 与 TAP 2022 均未在候选中出现（Vadim Tsinker 图内 ISSCC 2010、Xiaoran Wang 图内 TCAS-I 2017 在年份窗外，不计），主查询召回不完备，净增为下限口径。
- 净增 0 的 11 位（Takuya Fujimura、Tian Yang、Tianao Ding、Troy Beukema、Tsuyoshi Miura、Tugce Kobal、Vadim Tsinker、Vladimir Vesely、Weican Wu、Wesley H. Brigner、Xiaoran Wang）候选 1–9 篇全重复或同名剔除，不代表无论文；其中 Xiaoran Wang 净增 0 含同名剔除 8 篇，见方法节。
