# 芯谱论文覆盖第七十二圈（18 位完整，净增 77）

日期：2027-01-02。本批产出 `papers_pool72.csv`（净增 77 篇）与本文件，未改 graph/site/主表，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈先补查第七十一圈因 429 未完三位（Fei Guo 机构限定补召回、Fei Qiao、Fei Shan），再按第七十一圈「余量供下圈」队列在当前基线复算续排取满 18 位，18 位全部完成抓取与分析，本圈无 429。

## 选人（补查三位 + 余量队列在当前基线复算）

基线 `data/graph.json`（学者 24,560、论文 9,162，HEAD c527d06 Expand68）。第七十一圈余量队列在当前基线按同排序（last_year、paper_count、姓名升序）复算：Gregory Szczeszynski 因第七十一圈论文合并入图升至 3 篇/2023、Hayk Gevorgyan 升至 3 篇/2026，按排序后移至全部 2 篇/2023 队列之后，本圈不选、亦不记 deferred，仍在余量队列中待后续圈次；Debjyoti Bhattacharjee（3 篇/2023）、Diederik Verkest（5 篇/2023）同在 2 篇队列之后。其余队列成员均为 2 篇/2023。补查三位加队列续排 15 位取满 18 位：Fei Guo、Fei Qiao、Fei Shan、Feng Lin、Filippo Schembari、Florian Kelber、Frank Gurkaynak、Frank Liu、Gangjun Xiao、Garrett J. Blair、Gerben Doornbos、Gordy Carichner、Goutam Chattopadhyay、H. Alan Mantooth、Hamed Abbasi Zadeh、Hanie Ghaedrahmati、Hanna Muller、Hanwen Gong。18 位均为有简介、领域标签非空，补查三位外姓名未出现在既往 pool 已选表，全部符合薄覆盖口径（均为入图 2 篇、last_year 2023）；18 位彼此不共享任一图内论文，无同簇去重跳过。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Fei Guo→Xidian University（经 Xiaohua Ma/Yue Hao 簇，本批机构补召回召回其图内 EDL/TED 2023，署名 Xidian University 一致）、Fei Qiao→Tsinghua University（经 Yu Wang/Huazhong Yang 簇，图内与本批论文署名一致）、Fei Shan→Fudan University（经 Zhiliang Hong/Jiawei Xu 簇，图内 JSSC 2023 署名一致）、Feng Lin→Beijing University of Posts and Telecommunications（经 Houjun Sun 簇推定有误，本批论文实际署名 Beijing Institute of Technology，见漏检披露）、Filippo Schembari→University College Dublin（经 Robert Bogdan Staszewski 簇，图内署名一致）、Florian Kelber→Technische Universitaet Dresden（经 Christian Mayr 簇，图内署名一致）、Frank Gurkaynak→ETH Zurich（经 Luca Benini 簇，图内与本批论文署名一致）、Frank Liu→Oak Ridge National Laboratory（经 Narasinga Rao Miniskar/Jeffrey S. Vetter 簇，图内 ISCAS 2023 与本批论文署名一致；图内另一篇 ISSCC 数字 PLL 论文合著圈为 Samsung 簇，疑同名合并节点，本批只认 ORNL 簇）、Gangjun Xiao→University of Macau（经 Sai-Weng Sin/Rui P. Martins 簇推定，图内实际署名 Amicro Semiconductor Co., Ltd, Zhuhai）、Garrett J. Blair→University of California, Los Angeles（经 Jason Cong 簇，图内 ISCAS 2022 署名 UCLA、TBioCAS 2023 署名 NYU）、Gerben Doornbos→imec（推定，机构限定查询返回 0 条，本批 IEDM 2024 实际署名 Taiwan Semiconductor Manufacturing Company）、Gordy Carichner→University of Michigan（经 David T. Blaauw/Dennis Sylvester 簇，图内与本批论文署名一致）、Goutam Chattopadhyay→Jet Propulsion Laboratory（经 Adrian Tang/Mau-Chung Frank Chang 簇，图内与本批论文署名一致）、H. Alan Mantooth→University of Arkansas（经 Imam Al Razi/Yarui Peng 簇，图内与本批论文署名一致）、Hamed Abbasi Zadeh→University of California, San Diego（经 Patrick P. Mercier 簇，图内署名一致）、Hanie Ghaedrahmati→Ericsson（图内 ESSCIRC 2023 署名 Ericsson AB 一致）、Hanna Muller→ETH Zurich（经 Luca Benini/Michele Magno 簇，图内署名一致）、Hanwen Gong→Tsinghua University（经 Huaqiang Wu 簇，图内署名一致）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：按同排序（同簇去重规则对下批已选者重新执行）在 Hanwen Gong 之后续排前列为 Haotian Lan、Haw Yang、Hazem Mohammed、He Zhu、Heiner Bauer（与本圈 Florian Kelber 同篇两篇，下圈若选 Florian Kelber 同簇者须按规则跳过并记 deferred）、Heng-Shuang Zhang、Honglong Li、Hongxin Tang、Hongying Wang、Hoyeon Cho、Hsiu-Hsien Ting、Hu He（与本圈 Hanwen Gong 同篇两篇）、Hugh T. Blair（与本圈 Garrett J. Blair 同篇两篇）、Hyongmin Lee、Hyungil Chae、Imam Al Razi（与本圈 H. Alan Mantooth 同篇两篇）、Ioannis A. Papistas、Irina Alam、Jack Kee Yong、Jae-Young Ko 等（均为 2 篇/2023，当前基线复算）；Gregory Szczeszynski（3 篇/2023）、Debjyoti Bhattacharjee（3 篇/2023）、Diederik Verkest（5 篇/2023）在 2 篇队列之后，Hayk Gevorgyan（3 篇/2026）更后。本圈无同簇 deferred；第五十二至七十一圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Fei Guo | rf/rfic | Xidian University | 2 | 0 | 完整（主查询第七十一圈已完成，本圈补机构限定） |
| Fei Qiao | adc/analog | Tsinghua University | 2 | 17 | 完整 |
| Fei Shan | analog | Fudan University | 2 | 0 | 完整 |
| Feng Lin | analog/rf/rfic | Beijing University of Posts and Telecommunications | 2 | 4 | 完整 |
| Filippo Schembari | adc | University College Dublin | 2 | 0 | 完整 |
| Florian Kelber | digital/eda/rf/rfic | Technische Universitaet Dresden | 2 | 1 | 完整 |
| Frank Gurkaynak | digital/eda | ETH Zurich | 2 | 3 | 完整 |
| Frank Liu | digital/eda/pll | Oak Ridge National Laboratory | 2 | 2 | 完整 |
| Gangjun Xiao | adc | University of Macau | 2 | 0 | 完整 |
| Garrett J. Blair | digital/eda | University of California, Los Angeles | 2 | 0 | 完整 |
| Gerben Doornbos | device | imec | 2 | 1 | 完整 |
| Gordy Carichner | analog | University of Michigan | 2 | 1 | 完整 |
| Goutam Chattopadhyay | rf/rfic | Jet Propulsion Laboratory | 2 | 2 | 完整 |
| H. Alan Mantooth | power | University of Arkansas | 2 | 45 | 完整 |
| Hamed Abbasi Zadeh | power/rf/rfic | University of California, San Diego | 2 | 0 | 完整 |
| Hanie Ghaedrahmati | analog | Ericsson | 2 | 0 | 完整 |
| Hanna Muller | analog/rf/rfic | ETH Zurich | 2 | 1 | 完整 |
| Hanwen Gong | digital/eda | Tsinghua University | 2 | 0 | 完整 |

合计净增 **77 篇**（唯一 DOI 77，逐人合计亦 77，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。Fei Guo 本圈只发机构限定补召回 1 槽（主查询第七十一圈已完成，沿用其原始响应），其余 17 人每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 35 槽位（1 + 17×2），共发出 35 次请求，35 次 200、0 次 429；35 个槽位中 29 个返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第七十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第七十一圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批 venue 误归 1 篇（IEICE Transactions on Communications 误归 TCOM，见下）。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认，如 Frank K. Gurkaynak/Frank Gürkaynak 认作 Frank Gurkaynak、Hanna Müller 认作 Hanna Muller；复合姓 Hamed Abbasi Zadeh 认 family=Abbasi Zadeh 变体；H. Alan Mantooth 认 Alan Mantooth/Homer Alan Mantooth 变体，ORCID 与合著圈一致；连字符名须两段齐全），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk/live demonstration 等非研究条目。标题含 Overview/Fundamentals 的期刊文章（H. Alan Mantooth 3 篇）按既有批次先例保留，不作 review 剔除。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 77 篇构成：H. Alan Mantooth 45 篇——TPEL 26、TIE 7、TED 4、IEEE Sensors Journal 2、JEDS 2、TSG 2、EDL/TCAS-II 各 1，2021–2026，署名 University of Arkansas，ORCID 0000-0001-6447-5345 与其图内 TPEL 一致、合著 Quanming Luo/Yue Zhao/Zhong Chen/Pengyu Lai 簇全程一致。Fei Qiao 17 篇——ISCAS 5、TCAS-II 4、ASP-DAC 3、TCAS-I 2、DAC/DATE/TCAD 各 1（另 1 篇 ISCAS live demonstration 已剔，见下），署名 Tsinghua University、ORCID 0000-0002-5054-9590 与其图内论文一致、合著 Qi Wei/Li Luo/Huazhong Yang 簇全程一致。Feng Lin 4 篇——MWTL 2、TMTT 2，署名 Beijing Institute of Technology、ORCID 0000-0003-1262-6046 四篇一致、合著 Houjun Sun/Bo Li/Dehao Zhao 簇与其图内 TMTT 一致。Frank Gurkaynak 3 篇——DATE 2021、ISCAS 2023、TCAS-II 2025，署名 ETH Zurich、ORCID 0000-0002-8476-554X 与其图内论文一致、合著 Luca Benini 簇一致。Frank Liu 2 篇——ISCAS 2021、DATE 2023，署名 Oak Ridge National Laboratory、合著 Narasinga Rao Miniskar/Jeffrey S. Vetter 簇与其图内 ISCAS 2023 一致。Goutam Chattopadhyay 2 篇——TAP 2021（ORCID 0000-0001-7942-5025 与其图内 TCAS-II 一致）、IMS 2023（署名 California Institute of Technology/Jet Propulsion Laboratory，作者记 G. Chattopadhyay，合著 C. Jung-Kubiak 簇一致）。Florian Kelber 1 篇——ISCAS 2021，合著 Hector A. Gonzalez/Marco Stolba/Christian Mayr 簇与其图内论文一致。Gerben Doornbos 1 篇——IEDM 2024，署名 Taiwan Semiconductor Manufacturing Company、合著 Mark van Dal/Jeff Wu 簇与其图内 IEDM 2023/Nature Electronics 2023 一致。Gordy Carichner 1 篇——TVLSI 2025，署名 University of Michigan、合著 Inhee Lee 簇衔接。Hanna Muller 1 篇——DATE 2021，一作、合著 Luca Benini 簇与其图内论文一致。
- 同名/存疑剔除 12 篇：Fei Guo 4 篇（主查询第七十一圈已剔 3 篇：Wuhan University 测绘 TGRS 2023、Central South University 计算机 TCSI 2026、Jiangsu University 机电 TMECH 2026；本圈机构补召回新增 1 篇 Tianjin University 微电子 TED 2025，合著 Hongxia Guo 簇与图内 Xidian University 本人无交集，同剔）；Fei Shan 3 篇（Chungbuk National University a-IGZO TFT 簇 TED 2021/2022、JEDS 2022，ORCID 0000-0001-9040-9560 三篇一致的同一同名簇，与图内 Fudan University 本人方向/合著圈无交集）；Feng Lin 5 篇（交通流预测 TITS 2021、RIS 簇 IEEE Sensors Journal 2022 与 TVT 2025/2026 三篇 ORCID 0000-0003-0470-2192 一致的同一同名簇、ShanghaiTech University 的 Feng Han Lin TAP 2023）。venue 误归剔除 1 篇（Feng Lin 名下 IEICE Transactions on Communications 2021，container 含 Transactions on Communications 被误归 TCOM，实为 IEICE 期刊非 IEEE TCOM）。非研究剔除 4 篇（Fei Qiao 的 ISCAS 2026 Live Demonstration 1 篇、Goutam Chattopadhyay 的 TAP 2025 Editorial 1 篇、H. Alan Mantooth 的 TPEL 2021/2026 Review 各 1 篇）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–71 各批次）+ `data/graph.json` papers：DOI 集合 9,110、归一标题 9,169（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 131 篇，其中已有重复 37 篇、同名/存疑剔除 12 篇、venue 误归剔除 1 篇、非研究剔除 4 篇、净增逐人合计 77 篇（唯一 DOI 77）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TPEL 26、ISCAS 8、TIE 7、TCAS-II 6、DATE 4、TED 4、ASP-DAC 3、IEEE Sensors Journal 2、JEDS 2、MWTL 2、TCAS-I 2、TMTT 2、TSG 2、DAC 1、EDL 1、IEDM 1、IMS 1、TAP 1、TCAD 1、TVLSI 1。
- 年份：2021 18、2022 6、2023 10、2024 16、2025 14、2026 13。
- topic：power 26、digital/EDA 17、device 13、sensor/reference 12、transceiver/RF 6、analog/mixed-signal 2、VCO/oscillator 1。

## 复核与漏检披露

- **请求账目**：35 槽位共发出 35 次请求，35 次 200、0 次 429，18 位完整。第七十一圈因 429 未完三位本圈已补齐（Fei Guo 机构补召回召回其图内两篇、净增 0；Fei Qiao 净增 17；Fei Shan 净增 0，候选全同名或重复）。
- 逐 DOI 复核：本批未做抽样复核；77 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Fei Guo 998（第七十一圈主查询）、Fei Qiao 981、Fei Shan 994、Feng Lin 999、Filippo Schembari 7、Florian Kelber 238、Frank Gurkaynak 26、Frank Liu 777、Gangjun Xiao 25、Garrett J. Blair 978、Gerben Doornbos 894、Gordy Carichner 86、Goutam Chattopadhyay 917、H. Alan Mantooth 401、Hamed Abbasi Zadeh 4、Hanie Ghaedrahmati 478、Hanna Muller 10、Hanwen Gong 848。Feng Lin 999、Fei Guo 998、Fei Shan 994 接近满页上限，截断风险最高，其净增为下限口径。图内论文召回：Feng Lin 的图内 TMTT 2022/2023 两篇均未在候选中出现（主查询截断且机构锚推定有误、补召回未命中其 Beijing Institute of Technology 署名），Fei Shan 的 ISSCC 2022、Gerben Doornbos 的 IEDM 2023、Frank Liu 的无 DOI 的 ISSCC 论文未在 venue 候选中出现，其余窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的完整 8 位（Fei Guo、Fei Shan、Filippo Schembari、Gangjun Xiao、Garrett J. Blair、Hamed Abbasi Zadeh、Hanie Ghaedrahmati、Hanwen Gong）候选 2–6 篇全重复或同名/非研究剔除，不代表无论文，见方法节。
