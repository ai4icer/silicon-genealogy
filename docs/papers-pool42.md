# 芯谱论文覆盖第四十二圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool42.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool42-raw/`（不进公开仓）。

## 选人

按第四十一圈文档「余量供下圈」建议口径取 18 位：命名余量 8 位（Daibashish Gangopadhyay 起至 Hasnain Lakdawala 止）+「入图 1 篇且 last_year ≥2021」5 位（Ashish Kumar、Qixian Ye、Ruitao Ma、Shijie Li、Jia-Rong Chang）+「2–28 篇、last_year <2010」前 5 位（Jay Maxey、Hongyi Chen、Yao-Huang Kao、Yi-Bin Hsieh、Sang-Heung Lee），机构锚/领域从 `data/graph.json` 查。下表「补前入图篇数」为当前 graph（HEAD 22f9c50，Expand38 已合并）`paper_count`，18 位篇数/last_year 经当前 graph 复核：除 Ryuichi FUJIMOTO 现 3 篇/2022（第四十一圈标注 2 篇/2012，Expand38 合并的 Hiroyuki Kobayashi JSSC 2022 为其合著、已入图）外，其余 17 位与第四十一圈标注一致。

余量供下圈：仅剩 5 位——「2–28 篇、last_year <2010」余 2 位（Adnan Gundel、William N. Carr，各 2 篇/2007）+ 单篇薄覆盖 3 位（Anuranjan Jha 1 篇/2015、Dae Young Lee 1 篇/2015、Shih-Han Ku 1 篇/2013，机构锚依次 Marvell、Samsung Electronics、National Taiwan University）。薄覆盖候选池至此基本见底，5 位不足一圈 18 位，下圈需新口径（待定，非既定规则）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Daibashish Gangopadhyay | adc/pll/rf | University of Washington | 4 | 0 |
| Te-Wen Liao | pll | National Chiao Tung University | 4 | 0 |
| David J. Allstot | analog/pll/rf/rfic | University of Washington | 5 | 6 |
| I-Ting Lee | pll/rf/trx | National Taiwan University | 6 | 0 |
| Jacques C. Rudell | analog/pll/rf/rfic/trx | University of Washington | 2 | 9 |
| Ryuichi FUJIMOTO | analog/pll/rf/rfic | Toshiba | 3 | 1 |
| Subhanshu Gupta | adc/analog/pll/rf/rfic | University of Washington | 2 | 23 |
| Hasnain Lakdawala | adc/analog/pll/rf/rfic | Intel | 3 | 0 |
| Ashish Kumar | pll | imec | 1 | 0 |
| Qixian Ye | analog/pll/rf | Xidian University | 1 | 0 |
| Ruitao Ma | analog/rf/rfic | Hong Kong University of Science and Technology | 1 | 1 |
| Shijie Li | analog/pll | Xidian University | 1 | 0 |
| Jia-Rong Chang | analog | National Taiwan University | 1 | 0 |
| Jay Maxey | analog/pll | Texas Instruments | 2 | 0 |
| Hongyi Chen | analog/pll/rf | Tsinghua University | 2 | 0 |
| Yao-Huang Kao | analog/pll/rf | Chung-Hua University | 2 | 0 |
| Yi-Bin Hsieh | analog/pll/serdes | National Chiao Tung University | 2 | 0 |
| Sang-Heung Lee | analog/pll/rf/rfic | Electronics and Telecommunications Research Institute | 3 | 0 |

合计净增 **40 篇**（唯一 DOI；逐人合计亦 40 篇，批内无合著重复）。净增 0 的 13 位（Daibashish Gangopadhyay、Te-Wen Liao、I-Ting Lee、Hasnain Lakdawala、Ashish Kumar、Qixian Ye、Shijie Li、Jia-Rong Chang、Jay Maxey、Hongyi Chen、Yao-Huang Kao、Yi-Bin Hsieh、Sang-Heung Lee）venue 候选依次 0/0/0/0/5/1/2/1/0/3/0/0/0 篇，Ashish Kumar、Hongyi Chen 候选为同名/venue 误归剔除，Qixian Ye、Shijie Li、Jia-Rong Chang 候选为已有重复（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 38 次请求（36 个 200 + 2 个 429），分三趟完成——第一趟至 Ashish Kumar 机构补召回遇 **429 硬停**（此前 17 个 200），第二趟续跑补齐 Ashish Kumar 起至 Yao-Huang Kao 主查询（新增 14 个 200、累计 31/36）后在 Yao-Huang Kao 机构补召回再遇 **429 硬停**，第三趟续跑补齐剩余 5 请求（Yao-Huang Kao 机构补召回、Yi-Bin Hsieh 主+机构、Sang-Heung Lee 主+机构，5 个 200）至 36/36。续跑只跳过已 200 的槽位，429 槽位在下一趟重发，未在同一趟内重试。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 4 位（Daibashish Gangopadhyay 的 University of Washington 388 条、Ryuichi FUJIMOTO 的 Toshiba 20 条、Hasnain Lakdawala 的 Intel 0 条、Ashish Kumar 的 imec 187 条，其净增为下限口径）；其余 14 位机构补召回均返回满页 1000 条。18 位主查询均满页 1000 条。
- venue 口径同第四十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十一圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC，本批 Jacques C. Rudell 的 ESSERC 2024、Subhanshu Gupta 的 ESSERC 2025 即按此归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊，见 venue 误归剔除）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 2 篇：David J. Allstot 的 CICC 2022「Switched-Capacitor Circuits」，与 Un-Ku Moon、Gabor C. Temes 合著的 tutorial 式课程条目；Subhanshu Gupta 的 ISCAS 2023「A Review of CMOS Non-Foster Circuits」综述。两篇身份本身无疑，仅因非研究口径剔除）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 40 篇构成：Jacques C. Rudell 9 篇中 7 篇署名 University of Washington 与锚一致、2 篇无署名但合著簇一致（ISCAS 2021 全双工与 ESSCIRC 2022/ESSERC 2024 的 Xichen Li/Fucheng Yin 簇连续；CICC 2021 神经调制与 TCAS-I 2025 的 Mandal/Pamula/Pape/Sathe 簇连续）；Ryuichi FUJIMOTO 1 篇无署名、合著 Daisuke Miyashita、Jun Deguchi 均在图内 Toshiba/Kioxia 时期合著圈；Ruitao Ma 1 篇（ISSCC 2026 VCSEL 驱动）署名 Hong Kong University of Science and Technology 与锚一致，合著 Chik Patrick Yue 即图内 C. Patrick Yue（姓名变体），作者 given 作「Ruitao Matthew」。余 29 篇为两人转机构整簇：David J. Allstot 6 篇全部为 Oregon State University 时期产出（署名 Oregon State University 2 篇、无署名 3 篇、署名 University of California at Berkeley 1 篇），与图内 University of Washington 锚不一致且合著圈与图内零重叠，但其中 2 篇 TCAS-I 2023 作者 ORCID 一致为 0000-0002-2296-7728（Oregon State 与 UC Berkeley 署名各一，证明两署名同人），无署名 3 篇（ISCAS 2021 三篇）与该簇合著者（Jialin Liu、Bo Qiao/Ajmal Kayyil）及开关电容方向连续，判定为同一人由 University of Washington 转至 Oregon State University 后产出，整簇保留；Subhanshu Gupta 23 篇全部为 Washington State University 时期产出（署名 Washington State University 20 篇、无署名 3 篇），图内 University of Washington 锚为其博士时期，其中 14 篇作者 ORCID 一致为 0000-0003-4754-3451，无署名 3 篇（JSSC 2021、TCAS-II 2021、TCAS-I 2021）与该簇合著者（Erfan Ghaderi、Chung-Ching Lin、Danijela Cabric 等）连续，判定为同一人转至 Washington State University 后产出，整簇保留。ORCID 一致性：Subhanshu Gupta 净增 23 篇中 14 篇 ORCID 一致（余无 ORCID 但机构署名/合著簇一致）；David J. Allstot 净增 6 篇中 2 篇 ORCID 一致；Jacques C. Rudell 净增 9 篇中 1 篇（TCAS-I 2025）ORCID 为 0000-0002-8531-2999（图内无 ORCID 记录）；Ryuichi FUJIMOTO、Ruitao Ma 净增篇无 ORCID，靠合著圈/机构署名判定（Ruitao Ma 已有重复篇中 2 篇 ORCID 与图内 0009-0003-5840-5553 一致）。
- 同名/存疑剔除 6 篇：Ashish Kumar 3 篇整簇剔除（MWTL 2023、TCAS-II 2024、TCAS-I 2021 模拟预失真，署名 IIT Roorkee、合著 Meenakshi Rawat、ORCID 一致为 0000-0002-2222-3032，与图内 imec 的 Ashish Kumar 无关）；Hongyi Chen 3 篇整簇剔除（TVT 2025、TMC 2025、TWC 2025 车联网协同感知，署名 Xiamen University 人工智能研究院、合著 Zhiping Lin/Liang Xiao/Zefang Lv、ORCID 一致为 0009-0003-2099-3855，与图内 Tsinghua University 微电子的 Hongyi Chen 无关）。
- venue 误归剔除 3 篇：David J. Allstot 的 BioCAS 2021 神经记录前端论文（container 为 Biomedical Circuits and Systems Conference，误归 TBioCAS 期刊，BioCAS 会议不在 venue 口径内，身份本身无疑——署名 Oregon State University、合著 Jialin Liu 与其保留簇一致）；Ashish Kumar 的 ETCOM 2025 气胸分割论文（container 含「etcom」子串误归 TCOM，且署名 Chandigarh University、亦为同名他人）；Shijie Li 的 TrustCom 2021 卫星定位论文（container 缩写 TrustCom 含「tcom」子串误归 TCOM，署名 Beihang University、亦为同名他人，第三十二圈 TrustCom 误归同例）；年份存疑剔除 0 篇；非研究剔除 2 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–41 各批次）+ `data/graph.json` papers：DOI 集合 7,769、归一标题 7,830（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 60 篇，其中已有 9 篇剔除（DOI 命中 9、仅标题命中 0；Qixian Ye 与 Shijie Li 的 ISSCC 2025 同一篇在两人候选各计一次，唯一重复 DOI 8 个）、同名/存疑剔除 6 篇、venue 误归剔除 3 篇、非研究剔除 2 篇、年份存疑剔除 0 篇，净增逐人合计 40 篇、唯一 DOI 40 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版至少 3 组（David J. Allstot 的 ISCAS 2021 压缩感知 Σ-Δ 与 TCAS-I 2023 扩展版；Subhanshu Gupta 的 RFIC 2022 相位插值器与 JSSC 2023、ESSCIRC 2021 空间信号处理器与 JSSC 2022、RFIC 2024 真延时合并器与 JSSC 2025），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：RFIC 7、TCAS-I 7、ISCAS 6、ESSCIRC 5、JSSC 5、TCAS-II 3、CICC 2、ISSCC 2、TMTT 2、JEDS 1。
- 年份：2026 7、2025 6、2024 3、2023 4、2022 8、2021 12。
- topic：transceiver/RF 21、analog/mixed-signal 10、digital/EDA 4、sensor/reference 2、wireline/optical 1、ADC/DAC 1、PLL 1。

## 复核与漏检披露

- **两趟 429**（见上请求账目）：第一趟 Ashish Kumar 机构补召回、第二趟 Yao-Huang Kao 机构补召回各遇一次 429 硬停，第三趟续跑 5 请求全部 200，36 槽位最终全部完成（其中 4 位机构补召回返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；40 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Daibashish Gangopadhyay 未命中、Te-Wen Liao 未命中、David J. Allstot 11、I-Ting Lee 984、Jacques C. Rudell 61、Ryuichi FUJIMOTO 715、Subhanshu Gupta 69、Hasnain Lakdawala 1、Ashish Kumar 1000、Qixian Ye 136、Ruitao Ma 890、Shijie Li 997、Jia-Rong Chang 996、Jay Maxey 未命中、Hongyi Chen 984、Yao-Huang Kao 未命中、Yi-Bin Hsieh 未命中、Sang-Heung Lee 228。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Ashish Kumar 末位 1000、Shijie Li 997、Jia-Rong Chang 996、I-Ting Lee 与 Hongyi Chen 984 截断风险最高，Daibashish Gangopadhyay、Te-Wen Liao、Jay Maxey、Yao-Huang Kao、Yi-Bin Hsieh 主查询前 1000 无精确匹配，其净增为下限口径。David J. Allstot、Jacques C. Rudell、Subhanshu Gupta、Hasnain Lakdawala 精确匹配靠前，净增非截断所致。
- 净增 0 的 13 位为 venue 候选为 0、同名剔除或已有重复，不代表无论文。
