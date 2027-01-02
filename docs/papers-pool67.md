# 芯谱论文覆盖第六十七圈（18 位完整，净增 40）

日期：2027-01-02。本批产出 `papers_pool67.csv`（净增 40 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第六十六圈「余量供下圈」续排前 18 位在当前基线复算，2 位不符合口径以队列续排替补，18 位全部完成抓取与分析。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 23,576、论文 8,835，HEAD 521c28c Expand63）。第六十六圈余量续排前 18 位复算：16 位仍符合口径（有简介、领域标签非空、入图 2 篇、last_year 2022、姓名未出现在既往 pool 文档）；Yun-Wen Chen（入图 10 篇、last_year 2026）与 Zefu Zhao（入图 8 篇、last_year 2025）因第六十六圈 Yu-Rui Chen/Yifan Xing 净增合著篇合并入图后已非薄覆盖，不符合口径，剔除并记录。替补按同排序（last_year、paper_count、姓名升序）队列在 Zonghoon Lee 之后续排、同簇去重后取前 2 位：Abhijit Davare、Anand Rajaram（均为 1 篇/2023，有简介、领域标签非空、姓名未出现在既往 pool 文档）。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Yuguang Zhang→Institute of Semiconductors, Chinese Academy of Sciences（经 Jian Liu/Zhao Zhang 簇推定，图内 TCAS-I 2022 实际署名 Wuhan Research Institute of Posts and Telecommunications）、Yuka Onizuka→Columbia University（经 Peter R. Kinget 簇）、Yuke Wang→University of California, Santa Barbara（经 Yuan Xie 簇）、Yusuf Leblebici→EPFL（经 Alix Trouillet/Catherine Dehollain 簇，图内 JSSC 2022 署名一致）、Yusuke Uemichi→IBM T. J. Watson Research Center（经 Bodhisatwa Sadhu 簇）、Zachary Colter→University of Michigan（经 Ronald Dreslinski 簇）、Zainab F. Khan→Stanford University（经 Subhasish Mitra 簇）、Zhaoqing Feng→Xidian University（经 Jincheng Zhang/Yue Hao 簇）、Zhaoyang Weng→Tsinghua University（经 Hanjun Jiang/Zhihua Wang 簇，图内 JSSC 2022 实际署名 Nanyang Technological University）、Zhekan Ni→Fudan University（经 Fan Ye/Junyan Ren 簇，图内 ISCAS 2022 实际署名 Hangzhou Dianzi University）、Zhen He→Institute of Semiconductors, Chinese Academy of Sciences（经 Liyuan Liu/Nanjian Wu 簇推定，图内两篇实际署名 Tsinghua University 与 Chongqing University）、Zheng Qu→University of California, Santa Barbara（经 Yuan Xie 簇）、Zhenzhong Chen→Nanjing University of Science and Technology（经 Wen Wu 簇）、Zhiqiang Yu→Southeast University（经 Wei Hong/Chao Yu 簇）、Zhiqun Li→Southeast University（其简介明示）、Zonghoon Lee→Stanford University（经 H.-S. Philip Wong/Eric Pop 簇推定，图内两篇实际署名 Ulsan National Institute of Science and Technology/Institute for Basic Science）、Abhijit Davare→University of Minnesota（经 Sachin S. Sapatnekar 簇推定，图内 ASP-DAC 2023 实际署名 Intel Labs）、Anand Rajaram→NVIDIA（经 Haoxing Ren 簇）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Dan Wang、David Moore、Desmond A. Kirkpatrick、Fatemeh Aghlmand、Friedemann Zenke、Hyung-Min Lee、Jaehyun Park、Jeffrey Fredenburg、Katie Neilson、Kourosh Hakhamaneshi、Lauren Hoang、Lixue Xia、Min Xie、Ming Jin、Minsik Cho、Ning Wang、Pieter Abbeel、Pouyan Keshavarzian 等（均为 1 篇/2023，当前基线复算；Desmond A. Kirkpatrick 与本批 Abhijit Davare 同簇，下批去重时须重新执行）。第五十二至六十六圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Yuguang Zhang | serdes | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 0 | 完整 |
| Yuka Onizuka | pll | Columbia University | 2 | 0 | 完整 |
| Yuke Wang | analog/digital/eda | University of California, Santa Barbara | 2 | 0 | 完整 |
| Yusuf Leblebici | digital/eda/rf/rfic | EPFL | 2 | 3 | 完整 |
| Yusuke Uemichi | rf/rfic | IBM T. J. Watson Research Center | 2 | 0 | 完整 |
| Zachary Colter | analog | University of Michigan | 2 | 0 | 完整 |
| Zainab F. Khan | device/digital/eda | Stanford University | 2 | 0 | 完整 |
| Zhaoqing Feng | device | Xidian University | 2 | 2 | 完整 |
| Zhaoyang Weng | rf/rfic | Tsinghua University | 2 | 0 | 完整 |
| Zhekan Ni | adc/analog | Fudan University | 2 | 0 | 完整 |
| Zhen He | analog/digital/eda | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 0 | 完整 |
| Zheng Qu | analog | University of California, Santa Barbara | 2 | 0 | 完整 |
| Zhenzhong Chen | rf/rfic | Nanjing University of Science and Technology | 2 | 7 | 完整 |
| Zhiqiang Yu | rf/rfic | Southeast University | 2 | 21 | 完整 |
| Zhiqun Li | rfic/trx | Southeast University | 2 | 6 | 完整 |
| Zonghoon Lee | device | Stanford University | 2 | 0 | 完整 |
| Abhijit Davare | eda | University of Minnesota | 1 | 0 | 完整 |
| Anand Rajaram | eda | NVIDIA | 1 | 1 | 完整 |

合计净增 **40 篇**（唯一 DOI 40，逐人合计亦 40，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 34 个槽位返回满页 1000 条，Yusuf Leblebici 机构补召回 8 条、Anand Rajaram 机构补召回 17 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十六圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第六十六圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批新发现误归 1 篇：IEICE Transactions on Communications（container 含 Transactions on Communications 被误归 TCOM），已剔除（见下）。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认；连字符名须两段齐全），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 40 篇构成：Zhiqiang Yu 21 篇——MWTL/TAP/TCAS-II/TMTT 2021 至 TAP/TMTT 2026，署名 Southeast University（State Key Laboratory of Millimeter Waves）、ORCID 0000-0002-9654-7742 与其图内 TMTT 2022 全程一致、合著 Jianyi Zhou/Wei Hong 簇。Zhenzhong Chen 7 篇——TAP 2024、MWTL/TMTT 2025、MWTL/TAP/TCAS-II/TVT 2026，署名 Ningbo University、ORCID 0000-0002-3962-2822 与其图内两篇一致（机构锚南京理工大学为其图内时期署名，现署名宁波大学不影响认定，依据为 ORCID）。Zhiqun Li 6 篇——TCAS-II 2023/2024 两篇、TCAS-I 2025 两篇与 2026，署名 Southeast University、ORCID 0000-0001-7851-1108 与其图内 TCAS-I 2022 一致。Yusuf Leblebici 3 篇——TCAS-I/TVLSI 2021（合著 Ayca Akkaya/Firat Celik 的 EPFL 簇）、ISCAS 2026 署名 Sabanci University（姓名独特、方向为 wireline DSP，认定为本人）。Zhaoqing Feng 2 篇——EDL 2021、TED 2022，ORCID 0000-0001-9883-8757 与其图内两篇一致、合著 Jincheng Zhang/Yue Hao 簇。Anand Rajaram 1 篇——DAC 2024 署名 NVIDIA、合著 Haoxing Ren 簇。
- 同名/存疑剔除 26 篇：Zhenzhong Chen 19 篇（署名 Wuhan University 遥感/视频编码方向 ORCID 0000-0002-7882-1066 的 TCSI/TGRS/ISCAS 共 18 篇，及无 ORCID 的 TKDE 2022 推荐系统一篇，均非宁波大学本人）；Yuke Wang 2 篇（署名 Sun Yat-sen University 的 TCSI 2024、署名 Hunan University 车辆方向的 TVT 2026，非 UC Santa Barbara 本人）；Zhiqiang Yu 2 篇（署名 Guilin University of Electronic Technology 的 IEEE Sensors Journal 2024、署名 Yunnan Minzu University 的 TAES 2026，ORCID 均与本人不一致）；Yuguang Zhang 1 篇（署名 Yanshan University 控制方向的 TCAS-I 2025）；Zhen He 1 篇（署名 Harbin Institute of Technology 交通方向的 TITS 2026）；Zheng Qu 1 篇（署名 Northwestern Polytechnical University 的 TCSI 2026，ORCID 与其图内 TCAD 2022 不一致）。venue 误归剔除 1 篇（Yuguang Zhang 名下 IEICE Transactions on Communications 2024，非 IEEE TCOM 且署名 Northwestern Polytechnical University 网络安全方向，亦非本人）。非研究剔除 0 篇，年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–66 各批次）+ `data/graph.json` papers：DOI 集合 8,783、归一标题 8,801（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 96 篇，其中已有重复 29 篇、同名/存疑剔除 26 篇、venue 误归剔除 1 篇、净增逐人合计 40 篇（唯一 DOI 40）。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TAP 11、TMTT 9、TCAS-II 6、MWTL 4、TCAS-I 4、DAC 1、EDL 1、ISCAS 1、TED 1、TVLSI 1、TVT 1。
- 年份：2021 4、2022 5、2023 4、2024 5、2025 11、2026 11。
- topic：transceiver/RF 19、analog/mixed-signal 14、device 2、wireline/optical 2、digital/EDA 2、ADC/DAC 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完成分析。
- 逐 DOI 复核：本批未做抽样复核；40 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Yuguang Zhang 998、Yuka Onizuka 2、Yuke Wang 997、Yusuf Leblebici 354、Yusuke Uemichi 84、Zachary Colter 36、Zainab F. Khan 735、Zhaoqing Feng 380、Zhaoyang Weng 5、Zhekan Ni 5、Zhen He 995、Zheng Qu 994、Zhenzhong Chen 907、Zhiqiang Yu 999、Zhiqun Li 749、Zonghoon Lee 279、Abhijit Davare 4、Anand Rajaram 361。Zhiqiang Yu 999、Yuguang Zhang 998、Yuke Wang 997、Zhen He 995 与 Zheng Qu 994 接近上限，截断风险最高，其净增为下限口径。图内论文召回：窗口内图内论文除 Yuguang Zhang 的 JSSC 2022、Zainab F. Khan 的 Nature Electronics 2021、Zheng Qu 的 TCAD 2022 一篇（Tensor-Train）与 Zhiqiang Yu 的 TMTT 2021 未在 venue 候选中出现外，其余均出现（Zhiqun Li 图内 TVLSI 2020 在年份窗外，不计），主查询召回不完备，净增为下限口径。
- 净增 0 的 12 位（Yuguang Zhang、Yuka Onizuka、Yuke Wang、Yusuke Uemichi、Zachary Colter、Zainab F. Khan、Zhaoyang Weng、Zhekan Ni、Zhen He、Zheng Qu、Zonghoon Lee、Abhijit Davare）候选 1–4 篇全重复或同名/误归剔除，不代表无论文；其中 Yuguang Zhang、Yuke Wang、Zhen He、Zheng Qu 净增 0 含同名剔除，见方法节。
