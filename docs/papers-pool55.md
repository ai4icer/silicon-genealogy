# 芯谱论文覆盖第五十五圈（选 18 位，Crossref 429 硬停，仅 4 位完整 + pool54 遗留槽补抓，净增 0）

日期：2027-01-02。本批只写 `data/papers_pool55.csv`（仅表头，净增 0 篇）与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `pool55-raw/`（不进公开仓）。本批先补抓第五十四圈遗留槽（Zichao Ye 机构补召回，净增 0，见下），再续排选 18 位；Crossref 在第 10 个请求（Alessandro Nadalini 主查询）返回 429，按口径硬停不绕、未重试，其后 14 位（Alessandro Nadalini 起至 Burak Gonen）两槽均未抓，待下圈优先续抓，不得视为已查无净增。

## 选人（续第五十四圈余量队列，当前基线复算）

基线 HEAD b84807e 的 `data/graph.json`（学者 21,593、论文 8,451）。候选池沿用第五十四圈口径复算并顺延一圈（姓名未出现在 pool1–50 文档、且非第五十一/五十二/五十三/五十四圈已选与 deferred——pool51–54 文档含余量队列名单，故该四圈以已选/deferred 名单排除而非全文匹配；有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池 2,154 位），按（last_year 升序、paper_count 升序、姓名升序）排序。因基线图已较第五十四圈时更新，复算队列前端插入 Arian Maleki（2 篇/2021）、Charles Jeon（2 篇/2021，与 Arian Maleki 同簇 deferred）、Yiru Wang（1 篇/2022）三位，排在第五十四圈保存的余量队列（2 篇/2022 起）之前；其后依次为第五十四圈余量前列。贪心同簇去重后选 18 位：Arian Maleki、Yiru Wang、Ajibayo Adeyeye、Albert Gural、Alessandro Nadalini、Alhad Daftardar、Ali Afsahi、Ali Kiaei、Alix Trouillet、Amitoj Singh、Ana Claudia Arias、Anita Flynn、Armina Khakpour、Beomkon Kim、Bingzheng Liu、Binjie Zhu、Bogdan Govoreanu、Burak Gonen。其中 Arda Uran（与 Alix Trouillet 共享图内论文）、Brian Richards（与 Anita Flynn 共享）按同簇规则 deferred 并顺延补位至 Burak Gonen。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Arian Maleki→Cornell University（经 Christoph Studer 簇）；Yiru Wang→Hong Kong University of Science and Technology（经 C. Patrick Yue，其图内 IEEE Sensors Journal 2022 实际署名该校）；Ajibayo Adeyeye→Georgia Institute of Technology（经 Manos M. Tentzeris，图内两篇署名该校）；Albert Gural→Stanford University（经 Amin Arbabian/Boris Murmann 簇，图内 JSSC 2022 署名该校）；Alessandro Nadalini→University of Bologna（经 Luca Benini/Davide Rossi 簇）；Alhad Daftardar→University of Michigan（经 David D. Blaauw/Ronald Dreslinski 簇）；Ali Afsahi→Broadcom（经 Hooman Darabi 簇）；Ali Kiaei→Texas Instruments（经 Baher Haroun 簇）；Alix Trouillet→EPFL（经 Yusuf Leblebici/Catherine Dehollain 簇）；Amitoj Singh→Samsung（图内 ISSCC 2022/RFIC 2021 5G 射频前端簇）；Ana Claudia Arias→University of California, Berkeley（经 Rikky Muller/Jan M. Rabaey 簇）；Anita Flynn→University of California, Berkeley（经 Borivoje Nikolic/Elad Alon 簇）；Armina Khakpour→California Institute of Technology（经 Ali Hajimiri 簇）；Beomkon Kim→Samsung Electronics（图内 ISSCC 2022/JSSC 2022 接收机簇）；Bingzheng Liu→Xidian University（经 Zhangming Zhu 簇）；Binjie Zhu→Tsinghua University（经 Hanjun Jiang/Zhihua Wang 簇）；Bogdan Govoreanu→imec（经 Iuliana P. Radu/Jan Craninckx 簇）；Burak Gonen→Delft University of Technology（经 Kofi A. A. Makinwa 簇）。

待下圈优先续抓（本批已选但因 429 未抓，两槽均未发出，Alessandro Nadalini 主查询一槽已发并得 429）：Alessandro Nadalini、Alhad Daftardar、Ali Afsahi、Ali Kiaei、Alix Trouillet、Amitoj Singh、Ana Claudia Arias、Anita Flynn、Armina Khakpour、Beomkon Kim、Bingzheng Liu、Binjie Zhu、Bogdan Govoreanu、Burak Gonen 共 14 位，下圈须先于余量队列续抓并逐 DOI 查重。

余量供下圈：14 位续抓之后，队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Burhan Ahmad Mudassar、Can Cui、Carl W. Fuller、Ce Shen、Chandrakanth Reddy Chappidi、Changting Pi、Chi-Yang Tseng、Christoph Preissl、Christopher Sutardja、Chulmin Choi、Chun Lee、Corey Hu、Da Wei、Daniel Lopez、Davide Brunelli、Deboleena Roy、Diego Pena-Colaiocco、Donald Bethune、Dongfang Guan、Duixian Liu、Edith Beigne、Enrico Tabanelli 等（均为 2 篇/2022）。本批 deferred 30 位（与本批已选者共享图内论文）：Charles Jeon（2 篇/2021，与 Arian Maleki）、Arda Uran、Cosimo Aprile、Florian Fallegger、Stephanie P. Lacour、Volkan Cevher、Yusuf Leblebici（以上与 Alix Trouillet）、Brian Richards、Sean Huang（与 Anita Flynn）、Debopriyo Chowdhury、Sida Li（与 Ali Afsahi）、Efraim Eland（与 Burak Gonen）、Fahd A. Mohiyaddin、Rohith Acharya（与 Bogdan Govoreanu）、Hariharan Nagarajan、Omar Elsayed（与 Amitoj Singh）、Inyup Kang、Jong-Hyun Jang、Joohan Kim（与 Beomkon Kim）、Jasmine Jan、Jonathan Ting（与 Ana Claudia Arias）、Jielun Tan、Yan Xiong（与 Alhad Daftardar）、Ryan Smith（与 Ali Kiaei）、Shulin Feng、Xianglong Duan（与 Binjie Zhu）、Zainab F. Khan（与 Albert Gural），其余均为 2 篇/2022；另 Rohan Doshi（2 篇/2024，与 Albert Gural）、Alexander Grill（2 篇/2025，与 Bogdan Govoreanu）、Danny Wan（2 篇/2025，与 Bogdan Govoreanu）。其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第五十一圈 deferred 17 位、第五十二圈 deferred 5 位、第五十三圈 deferred 6 位、第五十四圈 deferred 9 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Zichao Ye（pool54 遗留槽） | power | University of California, Berkeley | 1 | 0 | 机构补召回已补抓 |
| Arian Maleki | analog | Cornell University | 2 | 0 | 完整 |
| Yiru Wang | rf/rfic | Hong Kong University of Science and Technology | 1 | 0 | 完整 |
| Ajibayo Adeyeye | rf | Georgia Institute of Technology | 2 | 0 | 完整 |
| Albert Gural | analog | Stanford University | 2 | 0 | 完整 |
| Alessandro Nadalini | digital/eda/rf/rfic | University of Bologna | 2 | — | 主查询 429 硬停 |
| Alhad Daftardar | digital/eda/serdes | University of Michigan | 2 | — | 未抓 |
| Ali Afsahi | power | Broadcom | 2 | — | 未抓 |
| Ali Kiaei | rf/rfic | Texas Instruments | 2 | — | 未抓 |
| Alix Trouillet | digital/eda/rf/rfic | EPFL | 2 | — | 未抓 |
| Amitoj Singh | rf/rfic | Samsung | 2 | — | 未抓 |
| Ana Claudia Arias | analog | University of California, Berkeley | 2 | — | 未抓 |
| Anita Flynn | digital/eda | University of California, Berkeley | 2 | — | 未抓 |
| Armina Khakpour | rf/rfic | California Institute of Technology | 2 | — | 未抓 |
| Beomkon Kim | pll | Samsung Electronics | 2 | — | 未抓 |
| Bingzheng Liu | serdes | Xidian University | 2 | — | 未抓 |
| Binjie Zhu | digital/eda | Tsinghua University | 2 | — | 未抓 |
| Bogdan Govoreanu | analog/digital/eda | imec | 2 | — | 未抓 |
| Burak Gonen | adc | Delft University of Technology | 2 | — | 未抓 |

合计净增 **0 篇**（唯一 DOI 0，`data/papers_pool55.csv` 仅表头）。已完整抓取的 4 位与 Zichao Ye 补抓槽净增均为 0，不代表无论文（见漏检披露）；未抓 14 位净增未知。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。先发 pool54 遗留槽：Zichao Ye `query.author=Zichao Ye` + `query.affiliation=University of California, Berkeley`；再每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 37 槽位（遗留槽 1 + 18 人 × 2），共发出 10 次请求，9 次 200、1 次 429（Alessandro Nadalini 主查询）硬停不绕、未重试，余 27 槽位未发出；其中 Ajibayo Adeyeye 机构补召回返回 197 条，其余 8 个 200 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十四圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批已抓部分非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。Zichao Ye 补抓槽召回 venue 候选 4 篇 TPEL，均署名 University of California, Berkeley、ORCID 一致、合著 Robert C. N. Pilawa-Podgurski/Seth R. Sanders 簇，身份确证，但 4 篇 DOI 均已在图内（1 篇）或第五十四圈批次（3 篇），净增 0——pool54 遗留槽至此补齐。Arian Maleki 2 篇 TSP 均为图内论文（合著 Charles Jeon/Christoph Studer，ORCID 一致）。Ajibayo Adeyeye 5 篇（IMS 2、MWTL 1、TMTT 2）均署名 Georgia Institute of Technology 或合著图内簇、ORCID 一致，其中图内 2 篇、其余 3 篇已在既有批次。Albert Gural 2 篇（JSSC 2022 署名 Stanford University、TCAS-I 2021 合著 Amin Arbabian 簇）均为图内论文。Yiru Wang 图内 IEEE Sensors Journal 2022 署名 Hong Kong University of Science and Technology 且合著 Babar Hussain/C. Patrick Yue，为重复。
- 同名/存疑剔除 4 篇（均为 Yiru Wang 名下，与其 Hong Kong University of Science and Technology 图内簇无合著交集、ORCID 不一致或缺失，身份未证）：EDL 2023（署名 Nanjing University of Posts and Telecommunications，压电能量收集）、TVT 2024（署名 Peking University，ORCID 与图内篇不同）、TVT 2026（署名 Worcester Polytechnic Institute）、TED 2026（署名 Huazhong University of Science and Technology）。venue 误归剔除 0 篇。非研究剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–54 各批次）+ `data/graph.json` papers：DOI 集合 8,399、归一标题 8,458（去 ISSCC session 编号前缀）；已抓部分 venue 候选逐人合计 18 篇（Zichao Ye 4、Arian Maleki 2、Yiru Wang 5、Ajibayo Adeyeye 5、Albert Gural 2），其中已有重复 14 篇、同名/存疑剔除 4 篇、venue 误归剔除 0 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增 0 篇。写盘后复查：CSV 仅表头，与既有 DOI/归一标题重叠均为 0（无行）。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal）；本批无净增行，未实际标注。
- 未用 Magpie：选人按第五十四圈余量队列与当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：无净增。
- 年份：无净增。
- topic：无净增。

## 复核与漏检披露

- **请求账目**：计划 37 槽位共发出 10 次请求，9 次 200、1 次 429 硬停（第 10 个请求，Alessandro Nadalini 主查询，响应体为空，未重试不绕），余 27 槽位未发出。Zichao Ye 机构补召回槽已补齐（200，满页 1000 条，净增 0）。Alessandro Nadalini 起 14 位待下圈优先续抓，其净增未知，本批 0 净增仅覆盖已完整抓取的 4 位与补抓槽。
- 逐 DOI 复核：本批无净增行，无需复核；候选字段来自 Crossref 检索 API 注册库记录。
- 主查询精确匹配末位位置：Arian Maleki 32、Yiru Wang 1000、Ajibayo Adeyeye 47、Albert Gural 17（Zichao Ye 本批仅机构补召回槽，无主查询末位）。Yiru Wang 末位顶满 1000，截断风险最高，其净增 0 为下限口径，合并时可再以 ORCID/OpenAlex author id 复查；其余 3 位精确匹配靠前，召回较完整。
- 净增 0 的已抓 5 人（Zichao Ye 补抓槽 + 4 位完整）均为 venue 候选全部重复或同名剔除，不代表无论文；未抓 14 位不得引用本批作无产出结论。
