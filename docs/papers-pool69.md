# 芯谱论文覆盖第六十九圈（18 位完整，净增 36）

日期：2027-01-02。本批产出 `papers_pool69.csv`（净增 36 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第六十八圈「余量供下圈」队列在当前基线复算，1 位因同簇去重跳过并以队列续排替补，18 位全部完成抓取与分析。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 23,914、论文 8,926，HEAD 73d6ee2 Expand65）。第六十八圈余量队列前 18 位（Stephen Weinreich、Suhong Moon、Tzu-Chien Hsueh、Xiangyu Chen、Yan Zhuang、Yi-En Hsu、Young-Kyu Choi、Yuhan Wen、Yun Heo、A. Serdar Yonar、Abhishek Ray、Aditya Iyer、Adrian Ildefonso、Aishwarya Gunaputi Sreenivasulu、Akira Matsuoka、Alain Gravel、Alessandro Catania、Alex J. Hanson）复算：18 位均为有简介、领域标签非空、姓名未出现在既往 pool 文档，全部符合薄覆盖口径（Stephen Weinreich 至 Yun Heo 入图 1 篇、last_year 2023，其余入图 2 篇、last_year 2023）；其中 Alessandro Catania 与 Aishwarya Gunaputi Sreenivasulu 同篇（JSSC 2023），按同簇去重规则跳过并记为 deferred。替补按同排序（last_year、paper_count、姓名升序）队列在 Alex J. Hanson 之后续排、同簇去重后取首位：Alexander Yarovoy（2 篇/2023，有简介、领域标签非空、姓名未出现在既往 pool 文档）。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Stephen Weinreich→Stanford University（经 Boris Murmann 簇，图内 JSSC 2023 署名一致）、Suhong Moon→University of California, Berkeley（经 Elad Alon/Ali M. Niknejad 簇，图内 TCAS-I 2023 署名一致）、Tzu-Chien Hsueh→University of California, San Diego（简介现职，图内 TMTT 2023 署名一致）、Xiangyu Chen→The University of Tokyo（经 Tetsuya Iizuka 簇，图内 VLSI 2023 署名一致）、Yan Zhuang→Tsinghua University（经 Yu Wang 簇推定，图内 ISCAS 2023 实际署名 North China University of Technology）、Yi-En Hsu→National Taiwan University（简介硕士校，图内 VLSI 2023 合著 Shen-Iuan Liu）、Young-Kyu Choi→University of California, Los Angeles（经 Jason Cong 簇推定，图内 TCAD 2023 与本批论文实际署名均为 Inha University）、Yuhan Wen→Princeton University（经 Kaushik Sengupta 簇推定，图内 TBioCAS 2023 实际署名 Smith College）、Yun Heo→Georgia Institute of Technology（经 Sung Kyu Lim 簇推定，图内 TCAD 2023 实际署名 Samsung Engineering Company Ltd.）、A. Serdar Yonar→IBM Research（图内 VLSI 2022/SSCL 2023 署名 IBM Research Europe, Zurich，一致）、Abhishek Ray→Arizona State University（经 Bertan Bakkaloglu 簇，图内署名一致）、Aditya Iyer→Georgia Institute of Technology（经 Sung Kyu Lim 簇，图内署名一致）、Adrian Ildefonso→Georgia Institute of Technology（经 John D. Cressler 簇推定，图内 TED 2023 与本批论文实际署名均为 U.S. Naval Research Laboratory）、Aishwarya Gunaputi Sreenivasulu→Delft University of Technology（经 Fabio Sebastiano/Masoud Babaie 簇，图内署名一致）、Akira Matsuoka→The University of Tokyo（经 Tetsuya Iizuka 簇，图内署名一致）、Alain Gravel→University of Michigan（经 David D. Wentzloff 簇推定，图内 TCAS-I 2023 实际署名 Everactive Inc.）、Alex J. Hanson→Dartmouth College（经 Charles R. Sullivan 簇推定，图内 TPEL 2023 与本批论文实际署名均为 University of Texas at Austin）、Alexander Yarovoy→Delft University of Technology（经 Cicero S. Vaucher 簇，图内 TAES 2022/TMTT 2023 署名一致）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Amir Laufer、Anand Bulusu、Anchit Proch、Andreas Kurth、Arindam Mallik、Arslan Riaz、Atul Wokhlu、Bahlakoana Mabetha、Bao H. Lam、Benoît Piranda、Bernardo Tacca、Bert Moons、Binbin Chen、Bochao Zhao、Byeonghwa Cho、Caolei Pan、Chenggang Li、Chih-Sheng Chang、Ching-Hao Hsu、Chris Marshall、Chun Zhang、Dabin Wu、Danyu Yang、David J. Perreault、David M. Giuliano、Debjyoti Bhattacharjee、Deisy Formiga Mamedes、Deniz Onural、Diederik Verkest、Diego Barrettino 等（均为 2 篇/2023，当前基线复算）。本圈同簇 deferred（Alessandro Catania）与第五十二至六十八圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Stephen Weinreich | analog | Stanford University | 1 | 1 | 完整 |
| Suhong Moon | serdes | University of California, Berkeley | 1 | 2 | 完整 |
| Tzu-Chien Hsueh | analog/serdes/trx | University of California, San Diego | 1 | 4 | 完整 |
| Xiangyu Chen | device | The University of Tokyo | 1 | 0 | 完整 |
| Yan Zhuang | adc | Tsinghua University | 1 | 0 | 完整 |
| Yi-En Hsu | analog | National Taiwan University | 1 | 0 | 完整 |
| Young-Kyu Choi | eda | University of California, Los Angeles | 1 | 1 | 完整 |
| Yuhan Wen | rf/rfic | Princeton University | 1 | 0 | 完整 |
| Yun Heo | eda | Georgia Institute of Technology | 1 | 0 | 完整 |
| A. Serdar Yonar | adc | IBM Research | 2 | 0 | 完整 |
| Abhishek Ray | analog/power | Arizona State University | 2 | 0 | 完整 |
| Aditya Iyer | digital | Georgia Institute of Technology | 2 | 0 | 完整 |
| Adrian Ildefonso | device | Georgia Institute of Technology | 2 | 1 | 完整 |
| Aishwarya Gunaputi Sreenivasulu | adc | Delft University of Technology | 2 | 0 | 完整 |
| Akira Matsuoka | adc | The University of Tokyo | 2 | 0 | 完整 |
| Alain Gravel | power | University of Michigan | 2 | 0 | 完整 |
| Alex J. Hanson | power | Dartmouth College | 2 | 3 | 完整 |
| Alexander Yarovoy | rf/rfic | Delft University of Technology | 2 | 24 | 完整 |

合计净增 **36 篇**（唯一 DOI 36，逐人合计亦 36，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；36 个槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十八圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第六十八圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批未发现 venue 误归。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认；连字符名须两段齐全），入 CSV 用图内 canonical 名（Alexander G. Yarovoy 归一为 Alexander Yarovoy）；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。Suhong Moon 的 DAC 2024「Late Breaking Results: Differential and Massively Parallel Sampling of SAT Formulas」为 proceedings-article 研究条目，按研究条目计入并在此披露。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 36 篇构成：Alexander Yarovoy 24 篇——IEEE Sensors Journal/TGRS/TMTT/TVT 2021 至 TAP/TGRS 2026，署名 Delft University of Technology Microwave Sensing, Signals and Systems (MS3) 组、合著 Francesco Fioranelli/Nikita Petrov/Oleg Krasnov 簇与其图内 TAES 2022/TMTT 2023 全程一致（2026 年 2 篇 ORCID 0009-0003-4777-6228；数篇无署名/ORCID，合著圈与雷达方向一致，认定为本人）。Tzu-Chien Hsueh 4 篇——TCAS-I 2022/2023、MWTL 2023、OJ-SSCS 2025，署名 University of California, San Diego、ORCID 0000-0002-8596-6976 与其图内 TMTT 2023 一致。Alex J. Hanson 3 篇——TPEL 2022/2023/2024，署名 University of Texas at Austin、ORCID 0000-0002-6288-7247 与其图内 TPEL 2021/2023 一致。Suhong Moon 2 篇——DAC 2024、ASP-DAC 2025，署名 University of California, Berkeley、ORCID 0000-0001-5886-8281 与其图内 TCAS-I 2023 一致。Stephen Weinreich 1 篇——SSCL 2022，署名 Stanford University、ORCID 0000-0003-4193-0071、合著 Boris Murmann，与其图内 JSSC 2023 一致。Young-Kyu Choi 1 篇——DATE 2026，署名 Inha University Department of Computer Engineering 与其图内 TCAD 2023 一致、HLS 加速方向一致。Adrian Ildefonso 1 篇——TED 2022，署名 U.S. Naval Research Laboratory、ORCID 0000-0003-0533-3982 与其图内 EDL 2021/TED 2023 一致。
- 同名/存疑剔除 23 篇：Yan Zhuang 17 篇（署名 Dalian University of Technology 机器人/LiDAR 定位方向 IEEE Sensors Journal/TIE/TITS/TMECH/TII/TCSI 共 13 篇、ORCID 0000-0002-7640-4330 一致的同一同名簇，Chongqing University CGRA 映射/架构 ICCAD 2022/DAC 2023 共 2 篇，Jilin University 地球物理反演 TGRS 2023 1 篇，Shanghai Jiao Tong University 移动端 LLM TNET 2026 1 篇，均非图内 ISCAS 2023 时间数字转换器本人）；Xiangyu Chen 3 篇（纠删码 TCOM 2021、University of Macau 图像去反射 TCSI 2023、Harbin Institute of Technology 无线电机 TPEL 2024，ORCID/合著圈均与图内 VLSI 2023 氧空位 FET 本人无交集）；Yun Heo 2 篇（实为 Yun Jung Heo，署名 Kyung Hee University 机械工程 RFIC 2023/IEEE Sensors Journal 2026，非图内 TCAD 2023 本人）；Young-Kyu Choi 1 篇（视频编码 TCSI 2021，ORCID 0000-0002-9250-4470 与图内 TCAD 2023 本人 ORCID 0000-0001-5829-4425 不同，剔除）。venue 误归剔除 0 篇，非研究剔除 0 篇，年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–68 各批次）+ `data/graph.json` papers：DOI 集合 8,874、归一标题 8,892（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 84 篇，其中已有重复 25 篇、同名/存疑剔除 23 篇、净增逐人合计 36 篇（唯一 DOI 36）。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TGRS 6、IEEE Sensors Journal 5、TAP 4、TAES 3、TMTT 3、TPEL 3、TCAS-I 2、TVT 2、ASP-DAC 1、DAC 1、DATE 1、MWTL 1、OJ-SSCS 1、SSCL 1、TED 1、TSP 1。
- 年份：2021 4、2022 10、2023 7、2024 8、2025 4、2026 3。
- topic：transceiver/RF 20、analog/mixed-signal 8、digital/EDA 2、wireline/optical 2、device 2、power 1、VCO/oscillator 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完成分析。
- 逐 DOI 复核：本批未做抽样复核；36 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Stephen Weinreich 3、Suhong Moon 291、Tzu-Chien Hsueh 34、Xiangyu Chen 1000、Yan Zhuang 989、Yi-En Hsu 2、Young-Kyu Choi 933、Yuhan Wen 1000、Yun Heo 1000、A. Serdar Yonar 103、Abhishek Ray 284、Aditya Iyer 932、Adrian Ildefonso 432、Aishwarya Gunaputi Sreenivasulu 2、Akira Matsuoka 596、Alain Gravel 94、Alex J. Hanson 509、Alexander Yarovoy 281。Xiangyu Chen、Yuhan Wen、Yun Heo 1000（满页截断）、Yan Zhuang 989、Young-Kyu Choi 933、Aditya Iyer 932 接近上限，截断风险最高，其净增为下限口径。图内论文召回：窗口内图内论文除 Yi-En Hsu 的 VLSI 2023（VLSI-TSA/DAT，venue 口径排除，未入候选）、Alain Gravel 的 ISSCC 2023 与 Aditya Iyer 的 ICCAD 2023 未在 venue 候选中出现外，其余均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的 11 位（Xiangyu Chen、Yan Zhuang、Yi-En Hsu、Yuhan Wen、Yun Heo、A. Serdar Yonar、Abhishek Ray、Aditya Iyer、Aishwarya Gunaputi Sreenivasulu、Akira Matsuoka、Alain Gravel）候选 0–18 篇全重复或同名剔除，不代表无论文；其中 Xiangyu Chen、Yan Zhuang、Yun Heo 净增 0 含同名剔除，见方法节。
