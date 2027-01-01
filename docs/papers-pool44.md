# 芯谱论文覆盖第四十四圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool44.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool44-raw/`（不进公开仓）。

## 选人（续第四十三圈新口径队列）

按第四十三圈文档「余量供下圈」的新口径队列续选，基线 HEAD b80e452（Expand40）的 `data/graph.json`。复算口径：候选池为姓名未出现在 pool1–42 文档、且非第四十三圈已选 18 位与 deferred 11 位（第四十三圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,275 位）；按（last_year 升序、paper_count 升序、姓名升序）排序，复算前 40 位与第四十三圈保存的 queue_next 逐位一致，队列续排无跳变。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 15 位，见「余量供下圈」）。由此取 18 位：Qi Wang、Weixin Gai、Youngwoo Jo（以上 2 篇/2018），Biying Xu、Chio-In Ieong、Gautam R. Gangasani（以上 1 篇/2019），Ahmad Sharkia、Ang Hu、Christian Mayr、Fahim ur Rahman、Fanyi Meng、Gerasimos Vlachogiannakis、Gian Nicola Angotzi、Herbert Knapp、Junyoung Song、Yong-Hun Kim（以上 2 篇/2019），Anirudh Praveen Kankuppe Raghavendra Swamy（1 篇/2020）、Bo Xiang（2 篇/2020）。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Weixin Gai 的 Peking University、Ahmad Sharkia 的 University of British Columbia、Ang Hu 的 Huazhong University of Science and Technology、Christian Mayr 的 Technische Universität Dresden、Fahim ur Rahman 的 University of Washington、Fanyi Meng 的 Tianjin University、Gerasimos Vlachogiannakis 的 Delft University of Technology、Gian Nicola Angotzi 的 Italian Institute of Technology、Herbert Knapp 的 Infineon Technologies、Junyoung Song 的 Korea University、Yong-Hun Kim 的 KAIST 出自各自 bio；其余为合著簇机构（Qi Wang→Intel、Bo Xiang→Intel，均经 Yongping Fan；Youngwoo Jo→KAIST，经 SeongHwan Cho；Biying Xu→University of Texas at Austin，经 David Z. Pan/Nan Sun 簇；Chio-In Ieong→University of Macau，经 Pui-In Mak/Rui P. Martins；Gautam R. Gangasani→Columbia University，经 Peter R. Kinget；Anirudh Praveen Kankuppe Raghavendra Swamy→imec，经 Jan Craninckx）。

余量供下圈：新口径队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Chen-Ting Ko、Dawei Ye、Federico Pepe、Jianhui Wu、Jung-Hoon Chun、Kang-Chun Peng、Kee-Won Kwon、Sangdon Jung、Shufu Wang、Wei Zheng、Yucai Zhang、Yuguang Liu、Zhenqi Chen、Zhiwei Zong（以上 2 篇/2020），其后 Abraham Gonzalez、Alessandro Dago、Ameer Haj-Ali、Behrooz Abiri、Cameron Hill、Ching-Hua Wang、Chris Mi、Chun-Xun Lin 等（1 篇/2021）。本批 deferred 15 位（与本批已选者同簇）：Syed Feruz Syed Farooq（2 篇/2018，与 Qi Wang 共享图内论文）、Dongsheng Liu、Holger Eisenreich、Kefeng Zhang、Luca Berdondini、Marco Crepaldi、Sewook Hwang（以上 2 篇/2019）、Sehoon Park（1 篇/2020）、Dan Zhang、Dong-Seok Kang（2 篇/2020）、Hye-Jung Kwon、Seung-Jun Bae（2 篇/2021）、Charis Basetas（2 篇/2022）、Nanshu Lu（2 篇/2023）、Young-Soo Sohn（2 篇/2026）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十三圈 deferred 11 位本圈未重新入队（按队列续排口径），仍待后续圈次处理，其中 Yohan Frans 入图已增至 3 篇/2022。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Qi Wang | analog/pll | Intel | 2 | 0 |
| Weixin Gai | analog/digital/pll | Peking University | 2 | 19 |
| Youngwoo Jo | analog/pll/power | KAIST | 2 | 1 |
| Biying Xu | eda | University of Texas at Austin | 1 | 0 |
| Chio-In Ieong | pll | University of Macau | 1 | 0 |
| Gautam R. Gangasani | pll | Columbia University | 1 | 0 |
| Ahmad Sharkia | analog/pll/rf | University of British Columbia | 2 | 2 |
| Ang Hu | adc/analog/pll/rf/rfic/trx | Huazhong University of Science and Technology | 2 | 15 |
| Christian Mayr | adc/analog/digital/pll | Technische Universität Dresden | 2 | 6 |
| Fahim ur Rahman | analog/digital/pll/power | University of Washington | 2 | 0 |
| Fanyi Meng | pll/power/rf/rfic | Tianjin University | 2 | 85 |
| Gerasimos Vlachogiannakis | analog/pll/rf | Delft University of Technology | 2 | 0 |
| Gian Nicola Angotzi | analog/digital/pll/rf/rfic/trx | Italian Institute of Technology | 2 | 0 |
| Herbert Knapp | analog/device/pll/rf/rfic | Infineon Technologies | 2 | 6 |
| Junyoung Song | analog/pll/serdes | Korea University | 2 | 10 |
| Yong-Hun Kim | analog/pll/serdes | KAIST | 2 | 0 |
| Anirudh Praveen Kankuppe Raghavendra Swamy | pll | imec | 1 | 0 |
| Bo Xiang | analog/pll | Intel | 2 | 0 |

合计净增 **144 篇**（唯一 DOI；逐人合计亦 144 篇，批内无合著重复）。其中 Fanyi Meng 一人 85 篇（天津大学微电子学院毫米波/太赫兹簇 2022–2026 高产，见消歧），占本批 59%。净增 0 的 10 位（Qi Wang、Biying Xu、Chio-In Ieong、Gautam R. Gangasani、Fahim ur Rahman、Gerasimos Vlachogiannakis、Gian Nicola Angotzi、Yong-Hun Kim、Anirudh Praveen Kankuppe Raghavendra Swamy、Bo Xiang）不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），一趟完成，未触发硬停/续跑。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 6 位（Anirudh Praveen Kankuppe Raghavendra Swamy 的 imec 18 条、Bo Xiang 的 Intel 55 条、Herbert Knapp 的 Infineon Technologies 111 条、Qi Wang 的 Intel 384 条、Youngwoo Jo 的 KAIST 390 条、Chio-In Ieong 的 University of Macau 556 条，其净增为下限口径）；其余 12 位机构补召回均返回满页 1000 条。18 位主查询均满页 1000 条。
- venue 口径同第四十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十三圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（Fahim ur Rahman 的 given 另容「Fahim」单名形式），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 4 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 144 篇构成：Fanyi Meng 85 篇全部署名 Tianjin University（多为 School of Microelectronics），ORCID 0000-0003-0989-3119 在其中 73 篇一致（余 12 篇无 ORCID，合著簇连续：Kaixue Ma 43 篇、Keping Wang 30 篇、Nengxu Zhu 29 篇），方向为毫米波/太赫兹前端、Doherty PA、倍频器与电源变换，与图内天津大学时期方向连续；Weixin Gai 19 篇为 Peking University 高速有线/光互连簇（15 篇署名 Peking University，期刊篇 ORCID 0000-0002-7162-2427 一致；3 篇无署名但合著 Xiao Xiang/Linqi Shi/Liangxiao Tang 在图内合著圈；1 篇 ISCAS 2021 无署名无图内合著，但作者 Boyang Zhang/Haowei Niu/Bingyi Ye/Kai Sheng 与署名篇为同一北大簇，整簇保留）；Ang Hu 15 篇为 Huazhong University of Science and Technology 簇（13 篇署名 HUST、1 篇署名 Tel Aviv University 但合著 Dongsheng Liu 且 ORCID 一致、1 篇无署名合著 Dongsheng Liu/Xuecheng Zou），ORCID 多为 0000-0003-0199-1873（TCAS-II 2023 一篇 ORCID 作 0000-0003-0787-6964，但署名 HUST 且合著圈一致，保留并在此披露）；Junyoung Song 10 篇为 Incheon National University 时期产出（与图内 Korea University 锚不一致），ORCID 0000-0002-7994-7234 在 6 篇一致，合著 Chulwoo Kim/Sewook Hwang 与图内合著圈连续，整簇保留；Christian Mayr 6 篇为 TU Dresden 神经形态/神经记录簇（5 篇署名 TU Dresden，有 ORCID 者 3 篇均为 0000-0003-3502-0872；DATE 2021 一篇无署名，合著 Seyed Mohammad Ali Zeinolabedin 与署名篇同一簇）；Herbert Knapp 6 篇署名 Infineon Technologies（TMTT 2022 一篇无署名但合著 Badou Sene/Daniel Reiter/Nils Pohl 在图内合著圈），有 ORCID 者 5 篇均为 0000-0001-8260-0023；Ahmad Sharkia 2 篇署名 University of British Columbia、合著 Shahriar Mirabbasi/Sudip Shekhar 在图内合著圈，ORCID 0000-0003-2260-7674 一致；Youngwoo Jo 1 篇（CICC 2023）署名 Samsung Electronics（与 KAIST 锚不一致，姓名与 PLL 方向连续，保留）。
- 同名/存疑剔除 21 篇：Qi Wang 4 篇（TCOM 2023/2024/2026 三篇署名 Zhejiang University、ORCID 一致为 0000-0002-8079-2161，6G 计算网络方向；IEEE Sensors Journal 2025 一篇署名 Tiangong University、ORCID 0000-0002-5339-5427，电阻抗成像方向，均与图内 Intel 的 Qi Wang 无关）；Fahim ur Rahman 4 篇（全部署名 University of Florida，硬件安全/IP 保护方向，合著 Farimah Farahmandi/Mark Tehranipoor，与图内 University of Washington/Intel 的 ADPLL 的 Fahim ur Rahman 无关；另有 1 篇 DAC 2022 同簇论文已在图内、计重复）；Christian Mayr 1 篇（TIE 2021 署名 AVL List GmbH, Graz，ORCID 0000-0002-0779-366X，发动机台架辨识方向，与 TU Dresden 的 Christian Mayr 无关）；Fanyi Meng 12 篇整簇外剔除（Harbin Institute of Technology 超表面/液晶方向 7 篇，ORCID 一致为 0000-0001-8748-9520；Shenzhen University 水下定位 TGRS 2025、Northeastern University 软件重构 TSE 2024、China University of Mining and Technology 双电机控制 TMECH 2023、CUHK-Shenzhen CSI-BERT TMC 2026、Harbin Institute of Technology 湿度传感 MWTL 2023 各 1 篇，ORCID 互不相同，均与图内天津大学的 Fanyi Meng 无关）。
- venue 误归剔除 6 篇：Christian Mayr 的 BioCAS 会议论文 4 篇（2021/2022/2025/2026，container 为 IEEE Biomedical Circuits and Systems Conference，含「Biomedical Circuits and Systems」误归 TBioCAS 期刊，BioCAS 会议不在 venue 口径内，身份本身无疑——署名 TU Dresden 或同一神经记录簇）；Gian Nicola Angotzi 的 BioCAS 2021 会议论文 1 篇（同上误归，合著 Luca Berdondini，身份无疑）；Qi Wang 的 Cartaphilus 2025 一篇（container 含「tap」子串误归 TAP，西班牙语文学方向，亦为同名）。年份存疑剔除 0 篇。
- 非研究剔除 4 篇：Biying Xu 的 ICCAD 2022「Session details」条目（署名 Cadence，身份未核、非研究条目剔除）；Christian Mayr 的 TBioCAS 2021「Comprehensive Survey」（期刊综述）；Fanyi Meng 的 TCAS-II 2022「Recent Progress of Silicon-Based Millimeter-Wave SoCs」（综述）与 TPEL 2024「Comment on …」（评论条目）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–43 各批次）+ `data/graph.json` papers：DOI 集合 7,825、归一标题 7,886（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 176 篇，其中已有重复 1 篇（Fahim ur Rahman 的 DAC 2022，DOI 已在图内）、同名/存疑剔除 21 篇、venue 误归剔除 6 篇、非研究剔除 4 篇、年份存疑剔除 0 篇，净增逐人合计 144 篇、唯一 DOI 144 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇（Weixin Gai 的 ISSCC 2023 PAM-4 发射机与既有 CICC 2024 同题材论文 Jaccard 0.60，不同 DOI/venue/作者构成，为不同论文，保留并在此披露）。批次内有会议→期刊扩展版 3 组（Weixin Gai 的 ISSCC 2022 光接收机与 JSSC 2023 扩展版、ISSCC 2022 有线收发机与 JSSC 2023 扩展版；Junyoung Song 的 A-SSCC 2022 PAM-3 收发机与 SSCL 2023 扩展版），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订（如 Ang Hu 的 A-SSCC 2022 后量子处理器因标题含「Modulus」误归 VCO/oscillator）。
- 未用 Magpie：选人按新口径队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：MWTL 25、TCAS-II 19、TMTT 17、JSSC 15、ISSCC 12、TCAS-I 11、ISCAS 10、IMS 7、TPEL 4、TVLSI 4、A-SSCC 3、SSCL 3、CICC 2、TAP 2、VLSI 2、DATE 1、ESSCIRC 1、RFIC 1、TBioCAS 1、TED 1、TGRS 1、TIE 1、TII 1。
- 年份：2026 36、2025 38、2024 21、2023 23、2022 18、2021 8。
- topic：transceiver/RF 46、analog/mixed-signal 46、wireline/optical 19、digital/EDA 9、VCO/oscillator 7、power 7、sensor/reference 5、PLL 3、ADC/DAC 2。

## 复核与漏检披露

- **无 429**：36 槽位一趟全部 200（其中 6 位机构补召回返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；144 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Qi Wang 997、Weixin Gai 155、Youngwoo Jo 210、Biying Xu 913、Chio-In Ieong 41、Gautam R. Gangasani 未命中、Ahmad Sharkia 9、Ang Hu 989、Christian Mayr 994、Fahim ur Rahman 648、Fanyi Meng 964、Gerasimos Vlachogiannakis 未命中、Gian Nicola Angotzi 846、Herbert Knapp 735、Junyoung Song 968、Yong-Hun Kim 999、Anirudh Praveen Kankuppe Raghavendra Swamy 未命中、Bo Xiang 981。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yong-Hun Kim 末位 999、Qi Wang 997、Christian Mayr 994、Ang Hu 989、Bo Xiang 981、Fanyi Meng 964、Junyoung Song 968 截断风险最高（Fanyi Meng 净增 85 篇仍为下限口径），Gautam R. Gangasani、Gerasimos Vlachogiannakis、Anirudh Praveen Kankuppe Raghavendra Swamy 主查询前 1000 无精确匹配（原始响应中仅见同姓他人），其净增 0 为下限口径。Chio-In Ieong 精确匹配靠前（末位 41），其 2021–2026 产出在原始响应中为脉冲神经网络/EEG/机器人方向、venue 均不在口径内，净增 0 非截断所致；Ahmad Sharkia、Weixin Gai、Youngwoo Jo 精确匹配靠前，召回较完整。
- 净增 0 的 10 位中，Qi Wang、Fahim ur Rahman 为 venue 候选全系同名他人，Biying Xu、Gian Nicola Angotzi 为候选仅非研究/venue 误归条目，Chio-In Ieong 为产出 venue 不在口径内，Gautam R. Gangasani、Gerasimos Vlachogiannakis、Yong-Hun Kim、Anirudh Praveen Kankuppe Raghavendra Swamy、Bo Xiang 为 venue 候选 0 篇，均不代表无论文。
