# 芯谱论文覆盖第六十六圈（18 位完整，净增 39）

日期：2027-01-02。本批产出 `papers_pool66.csv`（净增 39 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第六十五圈「余量供下圈」续排前 18 位，18 位全部完成抓取与分析。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 23,424）。第六十五圈余量续排前 18 位在当前基线逐一复算，均仍符合口径（有简介、领域标签非空、入图 2 篇、last_year 2022、姓名未出现在既往 pool 文档），无不符合者、无替补。Yen-Yu Chao 与 Yuan Cheng Qian 为同簇合著者（图内两篇相同）、Yifan Xing 与 Yu-Rui Chen 为同簇合著者（图内两篇相同），按续排名单同批入选；Yifan Xing 与 Yu-Rui Chen 本批净增中有 4 篇共同合著，批内只计一次（见下）。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Xiaoying Wang→Nanyang Technological University（经 Chirn Chye Boon 簇）、Xingchen Shen→Fudan University（经 Fan Ye/Junyan Ren 簇）、Xuefan Jin→Sungkyunkwan University（经 Jung-Hoon Chun 簇）、Yan Xiong→University of Michigan（经 David T. Blaauw 簇推定，图内两篇实际署名 Arizona State University）、Yanbo He→Purdue University（经 Dana Weinstein/Shreyas Sen 簇）、Yandong Luo→Georgia Institute of Technology（经 Shimeng Yu 簇）、Yanni Zhang→Xidian University（经 Jincheng Zhang/Yue Hao 簇）、Yanqing Zhang→NVIDIA（经 Haoxing Ren 簇）、Yen-Yu Chao→National Taiwan University（经 Shen-Iuan Liu 簇）、Yifan Xing→National Taiwan University（经 C. W. Liu 簇）、Yin-Hua Yu→Nanjing University of Science and Technology（经 Wen Wu 簇）、Yisheng Wang→Nanyang Technological University（经 Kaixue Ma/Yuanjin Zheng 簇）、Yongtae Kim→Korea University（经 Chulwoo Kim 簇推定，图内 TCAS-II 2022 实际署名 Kyungpook National University）、Yu Xu→Xidian University（经 Jincheng Zhang/Yue Hao 簇）、Yu-Chen Liu→Xidian University（经 Yue Hao 簇）、Yu-Rui Chen→National Taiwan University（经 C. W. Liu 簇）、Yuan Cheng Qian→National Taiwan University（经 Shen-Iuan Liu 簇）、Yufei Xing→Xidian University（经 Jincheng Zhang/Yue Hao 簇）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Yuguang Zhang、Yuka Onizuka、Yuke Wang、Yun-Wen Chen、Yusuf Leblebici、Yusuke Uemichi、Zachary Colter、Zainab F. Khan、Zefu Zhao、Zhaoqing Feng、Zhaoyang Weng、Zhekan Ni、Zhen He、Zheng Qu、Zhenzhong Chen、Zhiqiang Yu、Zhiqun Li、Zonghoon Lee 等（均为 2 篇/2022，当前基线复算）。第五十二至六十五圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Xiaoying Wang | rf/rfic | Nanyang Technological University | 2 | 0 | 完整 |
| Xingchen Shen | adc/analog | Fudan University | 2 | 0 | 完整 |
| Xuefan Jin | pll/rf/rfic | Sungkyunkwan University | 2 | 0 | 完整 |
| Yan Xiong | digital/eda/serdes | University of Michigan | 2 | 0 | 完整 |
| Yanbo He | device/pll | Purdue University | 2 | 0 | 完整 |
| Yandong Luo | digital/eda | Georgia Institute of Technology | 2 | 9 | 完整 |
| Yanni Zhang | device | Xidian University | 2 | 2 | 完整 |
| Yanqing Zhang | analog/digital/eda | NVIDIA | 2 | 6 | 完整 |
| Yen-Yu Chao | analog/pll | National Taiwan University | 2 | 0 | 完整 |
| Yifan Xing | device | National Taiwan University | 2 | 5 | 完整 |
| Yin-Hua Yu | analog/rf/rfic | Nanjing University of Science and Technology | 2 | 2 | 完整 |
| Yisheng Wang | pll/rf/rfic | Nanyang Technological University | 2 | 4 | 完整 |
| Yongtae Kim | analog/pll | Korea University | 2 | 1 | 完整 |
| Yu Xu | device | Xidian University | 2 | 0 | 完整 |
| Yu-Chen Liu | device | Xidian University | 2 | 0 | 完整 |
| Yu-Rui Chen | device | National Taiwan University | 2 | 14 | 完整 |
| Yuan Cheng Qian | analog/pll | National Taiwan University | 2 | 0 | 完整 |
| Yufei Xing | device/pll | Xidian University | 2 | 0 | 完整 |

合计净增 **39 篇**（唯一 DOI 39，逐人合计 43，批内合著重复 4 篇为 Yifan Xing 与 Yu-Rui Chen 共同合著）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 35 个槽位返回满页 1000 条，Yanqing Zhang 机构补召回 323 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第六十五圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧），本批未新发现误归类型。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认；连字符名如 Yu-Chen/Yu-Rui/Yin-Hua/Yen-Yu 须两段齐全，仅首段相同者不认，如 Yu Liu 不作 Yu-Chen Liu），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 39 篇构成：Yu-Rui Chen 14 篇——EDL/TED 2022 至 EDL 2026，署名 National Taiwan University、ORCID 与其图内两篇一致（IEDM/VLSI 会议篇无 ORCID，靠 C. W. Liu 合著簇认定）。Yandong Luo 9 篇——DATE/ISCAS/IEDM 2021 至 VLSI 2024，署名 Georgia Institute of Technology 或合著 Shimeng Yu 簇，ORCID 与其图内 TCAD 2022 一致。Yanqing Zhang 6 篇——DAC 2022/2023/2025、DATE 2024/2025、ICCAD 2024，署名 NVIDIA、合著 Haoxing Ren 簇。Yifan Xing 5 篇——EDL 2022、JEDS/TED/VLSI 2023，署名 National Taiwan University、合著 C. W. Liu 簇，ORCID 与其图内 JEDS 2022 一致；其中 4 篇与 Yu-Rui Chen 共同合著。Yisheng Wang 4 篇——IMS 两篇、ISCAS、TCAS-II 2021，合著 Kaixue Ma/Kiat Seng Yeo/Yuanjin Zheng 簇。Yanni Zhang 2 篇——EDL 2021 两篇，ORCID 与其图内 EDL 2022 一致、合著 Jincheng Zhang/Yue Hao 簇。Yin-Hua Yu 2 篇——TAP 2021、TCAS-II 2024（署名 Huawei 2012 Lab），ORCID 与其图内两篇全程一致。Yongtae Kim 1 篇——TSG 2024 署名 Kyungpook National University，ORCID 与其图内 TCAS-II 2022 一致；机构锚推定有误不影响认定，依据为 ORCID。
- 同名/存疑剔除 19 篇：Yanqing Zhang 11 篇（署名 Xi'an University of Technology 的 TPEL 2021/2022、TIE 2022、TPEL 2024 三篇、TIE 2025、TPEL 2025 两篇、TPEL 2026 共 10 篇电机控制方向，及署名 Shanghai University 的 TGRS 2026 一篇，均非 NVIDIA 本人）；Yanbo He 3 篇（署名 Shenzhen University 的 TMC 2024/2025、署名 Beijing Jiaotong University 的 TITS 2025，非 Purdue University 本人）；Xiaoying Wang 1 篇（TPDS 2021 图计算方向、合著 Wenguang Chen，非 Nanyang Technological University 本人）；Xingchen Shen 1 篇（IEEE Sensors Journal 2026 署名 Xidian University Hangzhou Institute of Technology，非 Fudan University 本人）；Yan Xiong 1 篇（TSE 2026 署名 University of Science and Technology of China，非本人）；Yanni Zhang 1 篇（TCSI 2023 署名 Northeast Normal University、ORCID 与本人不一致）；Yu-Chen Liu 1 篇（TAP 2025 作者实为 Yu Cheng Liu，非 Yu-Chen Liu 本人）。非研究剔除 1 篇（Yandong Luo 的 TCAS-I 2021 综述性文章 RRAM for Compute-in-Memory: From Inference to Training）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–65 各批次）+ `data/graph.json` papers：DOI 集合 8,744、归一标题 8,762（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 93 篇，其中已有重复 30 篇、同名/存疑剔除 19 篇、非研究剔除 1 篇、净增逐人合计 43 篇（唯一 DOI 39）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TED 7、EDL 6、DATE 5、VLSI 5、DAC 3、IEDM 2、IMS 2、ISCAS 2、TCAS-II 2、ICCAD 1、JEDS 1、TAP 1、TSG 1、TVLSI 1。
- 年份：2021 11、2022 5、2023 10、2024 8、2025 4、2026 1。
- topic：analog/mixed-signal 11、device 11、digital/EDA 8、transceiver/RF 5、power 3、PLL 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完成分析。
- 逐 DOI 复核：本批未做抽样复核；39 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Xiaoying Wang 1000、Xingchen Shen 923、Xuefan Jin 241、Yan Xiong 1000、Yanbo He 993、Yandong Luo 876、Yanni Zhang 997、Yanqing Zhang 760、Yen-Yu Chao 57、Yifan Xing 605、Yin-Hua Yu 916、Yisheng Wang 976、Yongtae Kim 271、Yu Xu 974、Yu-Chen Liu 987、Yu-Rui Chen 961、Yuan Cheng Qian 981、Yufei Xing 869。Xiaoying Wang、Yan Xiong 1000 末位顶满，Yanni Zhang 997、Yanbo He 993 与 Yu-Chen Liu 987 接近上限，截断风险最高，其净增为下限口径。图内论文召回：窗口内图内论文除 Xiaoying Wang 的 ISSCC 2021 与 Yanqing Zhang 的 DATE 2021 未在 venue 候选中出现外，其余均出现（Xuefan Jin 图内 2020、Yen-Yu Chao 与 Yuan Cheng Qian 图内 A-SSCC 2019、Yisheng Wang 图内 TMTT 2017、Yongtae Kim 图内 CICC 2008 在年份窗外，不计），主查询召回不完备，净增为下限口径。
- 净增 0 的 10 位（Xiaoying Wang、Xingchen Shen、Xuefan Jin、Yan Xiong、Yanbo He、Yen-Yu Chao、Yu Xu、Yu-Chen Liu、Yuan Cheng Qian、Yufei Xing）候选 1–5 篇全重复或同名剔除，不代表无论文；其中 Yanbo He 净增 0 含同名剔除 3 篇，见方法节。
