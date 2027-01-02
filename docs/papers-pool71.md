# 芯谱论文覆盖第七十一圈（15 位完整、1 位部分、2 位未查，净增 156）

日期：2027-01-02。本批产出 `papers_pool71.csv`（净增 156 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第七十圈「余量供下圈」队列在当前基线复算选 18 位；Crossref 在第 32 槽位（Fei Guo 机构限定补召回）返回 429，按硬停口径立即停止全部 Crossref 查询、不绕，故 15 位完整、Fei Guo 部分（仅主查询）、Fei Qiao 与 Fei Shan 未查，留待下一轮优先补查。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 24,249、论文 9,006，HEAD 6704f4a Expand67）。第七十圈余量队列前列在当前基线按同排序（last_year、paper_count、姓名升序）复算：Debjyoti Bhattacharjee、Diederik Verkest 因第七十圈论文合并入图，入图篇数已升至 3、5 篇（last_year 仍 2023），按排序后移至全部 2 篇/2023 队列之后，本圈不选、亦不记 deferred，仍在余量队列中待后续圈次；其余队列成员均为 2 篇/2023。替补按同排序在队列中续排至 Fei Shan，取满 18 位：Chris Marshall、Chun Zhang、Dabin Wu、Danyu Yang、David J. Perreault、David M. Giuliano、Deisy Formiga Mamedes、Deniz Onural、Dian Zhou、Diego Barrettino、Dongdong Ma、Donglai Xu、Dongming Duan、Dongming Wang、Fanfan Li、Fei Guo、Fei Qiao、Fei Shan。18 位均为有简介、领域标签非空、姓名未出现在既往 pool 已选表，全部符合薄覆盖口径（均为入图 2 篇、last_year 2023）；18 位彼此不共享任一图内论文，无同簇去重跳过。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Chris Marshall→imec（经 Yao-Hong Liu/Christian Bachmann 簇，图内署名 imec-Netherlands，一致）、Chun Zhang→Tsinghua University（经 Zhihua Wang 簇，图内署名一致）、Dabin Wu→Tsinghua University（经 Huaqiang Wu 簇，图内署名一致）、Danyu Yang→University of Electronic Science and Technology of China（经 Yuandan Dong 簇，图内署名一致，本批另有 National University of Singapore 署名）、David J. Perreault→Massachusetts Institute of Technology（图内与本批论文署名一致）、David M. Giuliano→Princeton University（经 Minjie Chen 簇推定，图内与本批论文实际署名均为 pSemi Corporation）、Deisy Formiga Mamedes→University of Victoria（经 Jens Bornemann 簇，图内署名一致）、Deniz Onural→University of California, Berkeley（经 Vladimir Stojanovic 簇推定，图内实际署名 Boston University）、Dian Zhou→Fudan University（经 Xuan Zeng 簇推定，图内与本批论文实际署名 University of Texas at Dallas 与 Fudan University 并存）、Diego Barrettino→EPFL（经 Catherine Dehollain 簇，图内署名一致）、Dongdong Ma→Nanjing University of Science and Technology（经 Wen Wu/Tongde Huang 簇，图内署名一致）、Donglai Xu→Xidian University（经 Zhangming Zhu 簇推定，图内实际署名 Teesside University）、Dongming Duan→University of Electronic Science and Technology of China（经 Kai Kang 簇，图内署名一致）、Dongming Wang→Southeast University（经 Lianming Li 簇，图内 TCAS-II 2023 与本批论文署名一致）、Fanfan Li→Xidian University（经 Xiaohua Ma/Yue Hao 簇推定，图内与本批论文实际署名含 Westlake University、Zhejiang University 与 Xidian University）、Fei Guo→Xidian University（经 Xiaohua Ma/Yue Hao 簇推定，未及核本批署名）、Fei Qiao→Tsinghua University（经 Yu Wang/Huazhong Yang 簇推定，未查）、Fei Shan→Fudan University（经 Zhiliang Hong/Jiawei Xu 簇推定，未查）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：下一轮应优先补查本圈因 429 未查/部分的三位（Fei Guo 机构限定补召回、Fei Qiao、Fei Shan），再按队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Feng Lin、Filippo Schembari、Florian Kelber、Frank Gurkaynak、Frank Liu、Gangjun Xiao、Garrett J. Blair、Gerben Doornbos、Gordy Carichner、Goutam Chattopadhyay、Gregory Szczeszynski、H. Alan Mantooth、Hamed Abbasi Zadeh、Hanie Ghaedrahmati、Hanna Muller、Hanwen Gong、Haotian Lan、Haw Yang、Hayk Gevorgyan、Hazem Mohammed、He Zhu、Heiner Bauer、Heng-Shuang Zhang、Honglong Li、Hongxin Tang 等（均为 2 篇/2023，当前基线复算）；Debjyoti Bhattacharjee（3 篇/2023）、Diederik Verkest（5 篇/2023）在 2 篇队列之后。本圈无同簇 deferred；第五十二至七十圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Chris Marshall | rf/rfic | imec | 2 | 1 | 完整 |
| Chun Zhang | rf/rfic/serdes | Tsinghua University | 2 | 6 | 完整 |
| Dabin Wu | digital/eda | Tsinghua University | 2 | 1 | 完整 |
| Danyu Yang | analog/rf/rfic | University of Electronic Science and Technology of China | 2 | 4 | 完整 |
| David J. Perreault | power | Massachusetts Institute of Technology | 2 | 9 | 完整 |
| David M. Giuliano | power | Princeton University | 2 | 1 | 完整 |
| Deisy Formiga Mamedes | analog/rf/rfic | University of Victoria | 2 | 1 | 完整 |
| Deniz Onural | analog/rf/rfic | University of California, Berkeley | 2 | 1 | 完整 |
| Dian Zhou | analog/eda/rf/rfic | Fudan University | 2 | 35 | 完整 |
| Diego Barrettino | rf/rfic | EPFL | 2 | 1 | 完整 |
| Dongdong Ma | analog/rf/rfic | Nanjing University of Science and Technology | 2 | 1 | 完整 |
| Donglai Xu | analog | Xidian University | 2 | 0 | 完整 |
| Dongming Duan | rf/rfic | University of Electronic Science and Technology of China | 2 | 0 | 完整 |
| Dongming Wang | pll/rf/rfic | Southeast University | 2 | 91 | 完整 |
| Fanfan Li | analog/device | Xidian University | 2 | 4 | 完整 |
| Fei Guo | rf/rfic | Xidian University | 2 | 0 | 部分（主查询完成，机构补召回 429 未发） |
| Fei Qiao | adc/analog | Tsinghua University | 2 | — | 未查（429） |
| Fei Shan | analog | Fudan University | 2 | — | 未查（429） |

合计净增 **156 篇**（唯一 DOI 156，逐人合计亦 156，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 32 次请求，31 次 200、1 次 429（第 32 槽位 Fei Guo 机构限定补召回，立即硬停，其后 4 槽位未发，未换 IP/通道绕行，429 疑为同 IP 累计含并行批次触发）；31 个成功槽位中 28 个返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第七十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第七十圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批 venue 误归 2 篇（IEICE Transactions on Communications 误归 TCOM，见下）。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认，如 David John Perreault 认作 David J. Perreault；连字符名须两段齐全），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。标题含 Self-Review 的方法论文（Dian Zhou 2 篇）、Sparse-Correction 的算法论文（Dongming Wang 1 篇）与 invited 研究论文（Dian Zhou ASP-DAC 2024）按研究条目保留，不作 review/correction 剔除。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 156 篇构成：Dongming Wang 91 篇——TVT 38、TWC 25、TCOM 16、TITS 3、JSSC 2、TSP 2、CICC/IMS/ISSCC/RFIC/TMC 各 1，2021–2026，署名 Southeast University（National Mobile Communications Research Laboratory），ORCID 0000-0003-2762-6567 与其图内 TCAS-II 2023 一致、合著 Xiaohu You/Pengcheng Zhu/Jiamin Li 与 Lianming Li/Xu Wu 簇全程一致（数篇无署名/ORCID，合著圈与 massive MIMO/毫米波方向一致，认定为本人）。Dian Zhou 35 篇——TCAD 16、DAC 8、ASP-DAC 5、DATE 2、ICCAD 2、ISCAS 1、TVLSI 1，署名 University of Texas at Dallas 与 Fudan University，ORCID 0000-0002-2648-5232 与其图内 TCAS-I 2023/TMTT 2022 一致、合著 Xuan Zeng/Changhao Yan/Fan Yang 簇全程一致。David J. Perreault 9 篇——TPEL 8、CICC 1，署名 Massachusetts Institute of Technology、ORCID 0000-0002-0746-6191 与其图内 TPEL 一致、合著 Jeffrey H. Lang/Jessica D. Boles 簇一致。Chun Zhang 6 篇——A-SSCC/ISCAS/TVLSI 2025、SSCL/TCAS-I/VLSI 2026，署名 Tsinghua University、ORCID 0000-0001-9791-4500 与其图内 TCAS-I 2022 一致、合著 Cheng Nian/Fei Chen 簇一致。Danyu Yang 4 篇——IMS 2021、TAP 2024/2025、EDL 2025，ORCID 0000-0001-6201-9581 与其图内 TCAS-II 一致，署名 University of Electronic Science and Technology of China 与 National University of Singapore、合著 Yuandan Dong/Zhi Ning Chen 簇一致。Fanfan Li 4 篇——EDL 2021/2022/2024、IEDM 2022，合著 Hong Wang/Bowen Zhu/Xiaohua Ma 簇与其图内 IEDM 2023/TED 2022 一致。Chris Marshall 1 篇——IEEE Sensors Journal 2024，署名 imec Netherlands、ORCID 0000-0003-4081-1759 与其图内 SSCL 2023 一致。Dabin Wu 1 篇——ISSCC 2026，署名 Tsinghua University、合著 Huaqiang Wu/Bin Gao 簇与其图内 TCAS-I/II 2023 一致。David M. Giuliano 1 篇——TPEL 2023，署名 pSemi Corporation、合著 Ping Wang/Gregory Szczeszynski/Minjie Chen 簇与其图内 TPEL 一致。Deisy Formiga Mamedes 1 篇——TAP 2021，ORCID 0000-0002-8062-0722 与其图内 TMTT 2023 一致、合著 Jens Bornemann 簇一致。Deniz Onural 1 篇——Nature Electronics 2026，合著 Bozhi Yin/Hayk Gevorgyan/Vladimir Stojanović 簇与其图内 ESSCIRC 一致。Diego Barrettino 1 篇——ISCAS 2021，一作、传感系统方向与其图内植入式传感工作衔接、姓名区分度高，认定为本人。Dongdong Ma 1 篇——IMWS-AMP 2022，署名 Nanjing University of Science and Technology、合著 Kang Zhou/Tongde Huang/Wen Wu 簇与其图内 TCAS-II 2023 一致。
- 同名/存疑剔除 10 篇：Fei Guo 3 篇（主查询命中，Wuhan University 测绘 TGRS 2023、Central South University 计算机 TCSI 2026、Jiangsu University 机电 TMECH 2026，三者 ORCID 互不相同且均非图内 Xidian University 本人；其机构补召回因 429 未发，净增 0 为部分口径）；Dongdong Ma 3 篇（计算机视觉车道线检测 TITS 2021，ORCID 0000-0002-9321-0968 与图内本人不同；Dalian Jiaotong University 红外目标检测 TGRS 2025/2026，ORCID 0000-0003-1629-6822 一致的同一同名簇，均非图内本人 ORCID 0000-0001-6531-9678）；Chris Marshall 1 篇（意大利合著圈 LTE 到达时间估计 TMC 2021，无署名/ORCID，与图内 imec 本人合著圈无交集）；Chun Zhang 1 篇（Southeast University 电力电子 TPEL 2024，ORCID 0009-0009-6109-6927 与图内本人不同）；Dongming Wang 1 篇（Wuhan University of Technology 图像融合 IEEE Sensors Journal 2026，ORCID 0009-0009-8727-1068 与图内本人不同）；Fanfan Li 1 篇（Jiangsu University 微波传感器 MWTL 2025，合著圈与图内本人无交集）。venue 误归剔除 2 篇（Dongming Wang 名下 IEICE Transactions on Communications 2024/2026 各 1 篇，container 含 Transactions on Communications 被误归 TCOM，实为 IEICE 期刊非 IEEE TCOM）。非研究剔除 2 篇（Danyu Yang 的 TAP 2026 综述、Donglai Xu 的 IEEE Sensors Journal 2025 综述，标题均明示 Review）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–70 各批次）+ `data/graph.json` papers：DOI 集合 8,954、归一标题 9,013（去 ISSCC session 编号前缀）；已查 16 位（含 Fei Guo 部分）venue 候选逐人合计 197 篇，其中已有重复 27 篇、同名/存疑剔除 10 篇、venue 误归剔除 2 篇、非研究剔除 2 篇、净增逐人合计 156 篇（唯一 DOI 156）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TVT 38、TWC 25、TCAD 16、TCOM 16、TPEL 9、DAC 8、ASP-DAC 5、EDL 4、ISCAS 3、TAP 3、TITS 3、CICC 2、DATE 2、ICCAD 2、IMS 2、ISSCC 2、JSSC 2、TSP 2、TVLSI 2、A-SSCC 1、IEDM 1、IEEE Sensors Journal 1、IMWS-AMP 1、Nature Electronics 1、RFIC 1、SSCL 1、TCAS-I 1、TMC 1、VLSI 1。
- 年份：2021 11、2022 14、2023 14、2024 38、2025 26、2026 53。
- topic：transceiver/RF 88、digital/EDA 47、power 12、device 4、PLL 3、sensor/reference 1、wireline/optical 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 32 次请求，31 次 200、1 次 429 硬停，15 位完整、1 位部分（Fei Guo）、2 位未查（Fei Qiao、Fei Shan）。未查/部分三位本批净增不作 0 解读，下一轮优先补查。
- 逐 DOI 复核：本批未做抽样复核；156 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Chris Marshall 837、Chun Zhang 988、Dabin Wu 971、Danyu Yang 974、David J. Perreault 873、David M. Giuliano 963、Deisy Formiga Mamedes 24、Deniz Onural 49、Dian Zhou 247、Diego Barrettino 13、Dongdong Ma 952、Donglai Xu 324、Dongming Duan 276、Dongming Wang 999、Fanfan Li 972、Fei Guo 998。Dongming Wang 999、Fei Guo 998、Chun Zhang 988 接近满页上限，截断风险最高，其净增为下限口径。图内论文召回：David M. Giuliano 的 TPEL 2022、Dongdong Ma 的 MWTL 2021 未在 venue 候选中出现，Fei Guo 的图内 EDL/TED 2023 未在主查询候选中出现（机构补召回因 429 未发），其余窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的完整 2 位（Donglai Xu、Dongming Duan）候选 2–3 篇全重复或综述剔除，不代表无论文；Fei Guo 净增 0 为部分口径（主查询候选 3 篇全同名剔除，机构补召回未发），见方法节。
