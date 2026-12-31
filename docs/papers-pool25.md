# 芯谱论文覆盖第二十五圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool25.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool25-raw/`（不进公开仓）。

## 选人

避开前二十四圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位（候选池 88 位，领域计数 pll 86、analog 32、rf 11，其余领域 0 位；按稀有度排序取 rf 11 位全取，再取 analog 中按入图篇数/姓名序前 7 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Yuhan Ding | rf | University of Electronic Science and Technology of China | 2 | 0 |
| Saleh Karman | pll/rf | Politecnico di Milano | 9 | 0 |
| Tailong Xu | analog/pll/rf | University of Macau（入选 2 篇署名 Hefei University，见消歧） | 9 | 2 |
| Zhengkun Shen | analog/pll/rf | Peking University | 9 | 0 |
| Zonglin Ye | pll/rf | University of Electronic Science and Technology of China | 9 | 1 |
| Yuhwan Shin | pll/rf | Korea Advanced Institute of Science and Technology | 10 | 0 |
| Hanli Liu | pll/rf | Tokyo Institute of Technology | 11 | 0 |
| Haoming Zhang | analog/pll/rf | University of Tokyo | 11 | 1 |
| Hongyu Ren | analog/pll/rf | Institute of Microelectronics of the Chinese Academy of Sciences | 11 | 1 |
| Seyeon Yoo | pll/rf | Qualcomm | 16 | 0 |
| Taeho Seong | analog/pll/rf | Qualcomm | 16 | 0 |
| Chenkang Ning | analog/pll | ShanghaiTech University | 2 | 0 |
| Hyeong-Seok Oh | analog | University of California, Berkeley | 2 | 0 |
| Parham Davami | analog/pll | ETH Zurich | 2 | 1 |
| Wubo Qin | analog/pll | University of Electronic Science and Technology of China | 2 | 0 |
| Haoyang Li | analog/pll | Samsung Semiconductor | 3 | 0 |
| Long He | analog/pll | ETH Zurich | 3 | 2 |
| Longxiang Hou | analog/pll | University of Electronic Science and Technology of China | 3 | 0 |

合计净增 **8 篇**（唯一 DOI，逐人合计亦 8 篇）。其余 12 位净增 0（venue 候选依次 Yuhan Ding 2、Saleh Karman 4、Zhengkun Shen 7、Yuhwan Shin 10、Hanli Liu 6、Seyeon Yoo 9、Taeho Seong 7、Chenkang Ning 2、Hyeong-Seok Oh 2、Wubo Qin 2、Haoyang Li 3、Longxiang Hou 3 篇，其中同名/存疑剔除 0/0/0/0/1/0/0/0/0/0/3/0 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求 + 1 次重试 = 37 请求，35 个 200、2 个 500（Long He 机构补召回首查与间隔后重试均 Crossref 服务端 500 ContentTooLong，未再重试）、**无 429**；18 位主查询全部完成，机构补召回未完成 1 位（Long He，如实披露）。未调用 OpenAlex（共享额度为 0、无免费 key）。
- venue 口径同第二十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十四圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。本批候选 container 逐一核对无子串误归。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 0 篇；Haoyang Li 的 TCSI 2026「Guest Editorial」为同名他人条目，计入同名剔除）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 8 篇中机构署名与上表锚一致 6 篇、其余 2 篇逐类核对保留——Tailong Xu 入选 2 篇均署名 Hefei University（图内机构锚 University of Macau），其中 MWTL 2026 篇 ORCID 与其图内已入图篇全为同一值，ISSCC 2023 篇合著者 Zhikuang Cai、Xin Wang、Zixuan Wang、Yunjin Yin、Wenjing Zhang、Yufeng Guo 6 人全在图内合著圈，判定同一人（合并时建议补机构轨迹）。同名/存疑剔除 13 篇：Hanli Liu 的 ISCAS 2026 无源 LoRa 标签 1 篇（署名 Zhejiang University、合著簇与图内东京工业大学簇零重合、无 ORCID 佐证，按存疑剔除）；Haoming Zhang 的 TVLSI 2025 处理器 1 篇（署名 Wuhan Top-AI Semiconductor，ORCID 与图内东京大学簇不同）；Hongyu Ren 的重庆大学牵引逆变器/IGBT 状态监测簇 3 篇与南京理工大学 UAV/IoV 簇 1 篇（均无一篇署名微电子所）；Haoyang Li 的清华大学计算机系图学习簇 2 篇（同一 ORCID、与 Samsung 簇无关）与香港理工大学 TCSI 2026 Guest Editorial 1 篇；Long He 的 PMSM 预测控制簇 3 篇（同一 ORCID、合著簇零重合）与杭州智元研究院外骨骼控制 TMECH 2026 1 篇。拼音同名风险较高者（Haoming Zhang、Hongyu Ren、Haoyang Li、Long He、Hanli Liu）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–24 各批次）+ `data/graph.json` papers：DOI 集合 7,097、归一标题 7,160（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 116 篇，其中已有 95 篇剔除（DOI 命中 95、仅标题命中 0）、非研究剔除 0 篇、同名存疑剔除 13 篇，逐人净增 8 篇、唯一 DOI 8 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇——Parham Davami 的 OJ-SSCS 2026 为图内已入图 A-SSCC 2025「A Fractional Spur Compensation Technique in Digital PLLs with over 30dB Spur Suppression」的期刊扩展版关系，不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：MWTL 2、A-SSCC 1、ESSCIRC 1、ISCAS 1、ISSCC 1、OJ-SSCS 1、VLSI 1。
- 年份：2026 4、2025 2、2024 1、2023 1。
- topic：PLL 3、digital/EDA 2、analog/mixed-signal 1、transceiver/RF 1、VCO/oscillator 1。

## 复核与漏检披露

- **无 429**；18 位主查询全部完成，机构补召回 17/18 完成，Long He 机构补召回 Crossref 服务端 500（ContentTooLong）首查+重试 2 次均失败、未再重试，其召回完整性残余风险最高（主查询末位 998、图内 3 篇本批候选 0 篇已入图命中，疑截断漏召回）。
- 逐 DOI 复核：本批未做抽样复核；8 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（Haoming Zhang 入选篇含「Ximing Wang Wang」「Tetsuya Lizuka」疑注册库笔误，合并时核对）。
- 主查询精确匹配末位位置：Yuhan Ding 472、Saleh Karman 381、Tailong Xu 271、Zhengkun Shen 496、Zonglin Ye 424、Yuhwan Shin 21、Hanli Liu 837、Haoming Zhang 972、Hongyu Ren 982、Seyeon Yoo 104、Taeho Seong 280、Chenkang Ning 8、Hyeong-Seok Oh 984、Parham Davami 218、Wubo Qin 50、Haoyang Li 975、Long He 998、Longxiang Hou 210。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Haoyang Li 图内 3 篇本批候选 0 篇已入图命中，与 Long He 同为截断风险最高。
- 净增 0 的 12 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 4 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
