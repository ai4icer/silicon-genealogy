# h-index 扩围批次 D（2026-12-30）

- 基线：主表 `data/hindex.csv` 27 人 + 批次 A 53 人 + 批次 B 56 人 + 批次 C 35 人 = **171 人**；本批只新增 `data/hindex_batchD.csv` 与本文档，未改其他文件，未 commit。
- 目标名单 **52 人**（导师端点缺 h 者），目标填 ≥30 人；实际已填 **30 人**，留空 **22 人**。合并后总人数 171 + 30 = **201 人**，达标。
- CSV 列：`name,h,source_url,source_label,date`，日期统一 `2026-12-30`，名字用图内 canonical 原样；留空者不写行（沿批次 B/C 惯例）。已填数值范围 **9–86**。

## 方法与口径（重要）

- 未直连 OpenAlex / Semantic Scholar API（429 约束下不轰接口）；全部数值来自公开网页检索（AD Scientific Index、alphaXiv、exaly、Bohrium、Epsilon Atlas、Rankless、Research.com、Scinapse、Top 2% Scientists 等），`source_label` 如实标注来源；基于 OpenAlex 数据的页面（Epsilon Atlas、Rankless、Scinapse）已注明。Scholar 未直查，无验证码事件。
- **混合口径警告**（延续批次 B/C）：Google Scholar 系（AD / alphaXiv）通常高于 exaly / OpenAlex 系（Epsilon Atlas / Rankless / Scinapse），Research.com D-index 与 Top 2%（Scopus）又是另两套口径。本批数值不可直接当作同口径排名；合并入主表前建议统一口径或保留 source_label 分层展示。例：Seng-Pan U alphaXiv 37 vs exaly 25；Ian Hiskens Epsilon/OpenAlex 51 vs Research.com D=59；Ray T. Chen Research.com D=59（本人讲座自报 HIndex 66，约 2024）；Qinghai Song Epsilon/OpenAlex 64（其他 OpenAlex 系页面 69）。
- 逐人以机构＋方向消歧后才填。同名高风险确证：Yugen Li = Woogeun Rhee（李裕根，成均馆大学/清华集成电路学院讲席，低噪声时钟/PLL，exaly 记录 233 篇/2.9K 引/h=24，Rankless 23 旁证）；Fred Wang = Fei (Fred) Wang（UT Knoxville、前 Virginia Tech CPES，Rankless 522 篇/15.5K 引/h=59，页面引用学科分类异常但代表作均为功率电子）；Jiawei Xu = 复旦生物医学 IC（alphaXiv 126 篇/3,083 引/h=27，非澳门大学同名徐佳唯）；Ming Liu = 中科院微电子所刘明（SEMICON China 简介自报 WoS H-Index=32，非 被排除节点）；Bo Zhang = 电子科技大学张波（校方新闻自报 SCI 100+/EI 300+/H 指数 24）；Tian-Ling Ren = 清华任天令（Epsilon/OpenAlex 816 篇/29,754 引/h=86，NobleID 84、PICO 83 旁证）。
- 拒绝的拆分/合并/同名记录（未采用）：Qiang Li exaly h=55 与 Research.com 记录均为光子学同名者（Optics Express 方向，非 CPES 功率电子本人）；Thomas H. Lee exaly 记录为哈佛医学院心脏科同名者（170 篇/h=57，非 Stanford RF CMOS 本人）；Tsung-Hsien Lin exaly 196 篇/h=33 记录引用机构以中山大学为主，疑为光电方向同名者（另有高雄医学大学心脏科同名者 h=40），与台大电机本人无法确证区分；Ru Huang Science Explorer 多条拆分记录（91 篇/h=10、28 篇/h=7 等，alphaXiv 记录为 Emory 数值计算同名者）；Zhiqun Li exaly 63 篇/h=8 与 Concepedia/OpenAlex 26 篇/h=14 两源冲突且均不完整（本人 80+ 篇）；Aijiao Cui exaly 仅 10 篇/h=5 为拆分（OpenAlex 双作者 ID 拆分）；Xun Luo exaly 记录学科以 Surgery 为主系合并记录；Zheng Wang exaly 电子科大记录仅 1 篇/h=1 为拆分，其余为 UT Austin 拓扑光子等同名者；Zeyi Wang 检索结果全为电池/材料/EEG 同名者；Gabor Temes Research.com 33 篇、exaly 146 文档/h=19 均为拆分（与批次 C 结论一致）；Dejan Marko Markovic exaly 12 篇/h=6 拆分、alphaXiv 为 Meta Reality Labs 音频方向同名者（与批次 C 一致）；Kenneth O exaly 55 篇/h=16 明显拆分；Joy Laskar exaly 文章作者表 63 篇/h=21 为拆分（本人 600+ 篇）；Kartikeya Mayaram exaly 21 拆分（改用 Research.com 31）；Weifeng Sun exaly 14 篇/h=4 拆分（改用 Scinapse/OpenAlex 26）；Tian-Ling Ren exaly 213 篇/h=42、Science Explorer 23 篇/h=8 均为拆分；Liang Zhen Science Explorer 18 篇/h=9 拆分（exaly 与 Epsilon 同为 72）；Jingkai Qin exaly 8 篇/h=6 拆分小记录（主记录 52 篇/2.1K 引/h=22）；Noboru Ishihara exaly 21 篇/h=5 拆分、Science Explorer h=0 无效（主记录 98 篇/530 引/h=13）。
- 个别已填值带保留：Zhangwen Tang Rankless/OpenAlex 41 篇/404 引/h=9，篇数偏少疑拆分，属保守值；Bo Zhang 校方新闻自报年份偏旧，保守值；Ming Liu SEMICON 简介自报（210 SCI+67 会议、WoS 引 3,780）年份偏旧，保守值；Weifeng Sun Scinapse 479 篇篇数偏高，口径如实标注；Kazuya Masu exaly 209 文档/h=19（J-GLOBAL 记 296 篇，记录不完整，保守值）；Antonio Liscidini exaly PDF 镜像为 2025-02-01 版（64 篇/1,605 引/h=16）；Al-Thaddeus Avestruz exaly 较新页 84 篇/h=18（另一页 83 篇/h=17）。

## 留空名单（22 人）及原因

| 姓名 | 原因 |
|---|---|
| Paul R. Gray | UC Berkeley 模拟 IC 身份确证（150+ 篇），Research.com 页未露 D-index 数值表，两轮检索未得公开 h |
| Joy Laskar | Georgia Tech RF 身份确证（600+ 篇），exaly 记录为拆分（63 篇/h=21），无可信总 h |
| Qiang Li | Virginia Tech CPES 功率电子身份确证（2026-05 转香港大学），公开 h 记录均为光子学同名者，不填 |
| Zeyi Wang | 清华计算机系 EDA 实验室身份确证，检索结果全为电池/材料/EEG 同名者，无可信 h |
| Kenneth O | UT Dallas 毫米波/TxACE 身份确证，exaly 55 篇/h=16 为拆分，无可信总 h |
| Francesco Svelto | Pavia RF/前校长身份确证，Research.com 页未露数值且主题混入光子学，无可信 h |
| Xun Luo | 电子科大（2025 转深圳大学）RF/毫米波滤波器身份确证，exaly 记录为合并记录（学科以 Surgery 为主），其余为同名者 |
| Na Yan | 复旦微电子闫娜身份确证（RF/毫米波、100+ 篇），中英文两轮检索未得公开 h |
| Zheng Wang | 电子科大王政 RF/毫米波/太赫兹硅基 IC 身份确证，exaly 本人记录仅 1 篇为拆分，其余为同名者 |
| Gabor Temes | Oregon State / UCLA delta-sigma 身份确证（500+ 出版物），Research.com/exaly 均为拆分记录（批次 C 留空，本批重试仍无可信 h） |
| Dejan Marko Markovic | UCLA 低功耗 VLSI/神经调控身份确证，exaly 拆分、alphaXiv 同名他人、Research.com 页未露数值（批次 C 留空，本批重试仍无可信 h） |
| James Kerr Roberge | MIT EECS 教授，2014 年逝世，未找到公开 h |
| John Charles Wright | MIT PSFC 等离子体 RF 建模身份确证，alphaXiv 页 543 篇疑合并且未露 Metrics 数值，不填 |
| Joel L. Dawson | MIT EECS / Eta Devices RF PA 身份确证，未找到公开 h（批次 C 留空，本批重试仍无） |
| Terri Fiez | Oregon State / CU Boulder 模拟混合信号身份确证（150+ 篇），exaly 两条均为拆分（5 篇/h=4、10 文档/h=4） |
| David A. Hodges | UC Berkeley EECS，2022 年逝世（130 篇），未找到公开 h |
| Ping K. Ko | Berkeley BSIM / HKUST 工程院长高平身份确证，未找到公开 h |
| Ru Huang | 北大黄如院士身份确证，公开记录为多条拆分（h=10/7 等）或同名者，无可信总 h |
| Zhiqun Li | 东南大学信息学院李智群 RF/毫米波 IC 身份确证，exaly h=8 与 OpenAlex 系 h=14 两源冲突且均不完整，不填 |
| Aijiao Cui | 哈工大深圳崔爱娇 IC 测试/硬件安全身份确证，exaly 仅 10 篇/h=5 为拆分，OpenAlex 双 ID 拆分 |
| Thomas H. Lee | Stanford CMOS RF 身份确证，公开 h 记录为哈佛心脏科同名者，本人无可信 h 页 |
| Tsung-Hsien Lin | 台大电机身份确证，但与中山大学光电、高雄医学大学心脏科两位同名者记录无法确证区分，不填 |

## 后续建议

1. 合并前统一口径：优先 Scholar 系或 OpenAlex 系二选一，另一系数值需换源复核；Zhangwen Tang（疑拆分）、Bo Zhang 与 Ming Liu（自报旧值）、Kazuya Masu（记录不完整）合并时优先复核。
2. 留空 22 人中，Paul R. Gray、Joy Laskar、Kenneth O、Gabor Temes、Dejan Marko Markovic、Thomas H. Lee、Ru Huang 预计生涯 h 不低，待 OpenAlex API 恢复或 Scholar 公开页可达后优先补；Tsung-Hsien Lin 需先做三同名者记录级消歧。
3. 数值逐人网页核实，模型线索未作数值依据。
