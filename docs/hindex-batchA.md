# h-index 扩围批次 A（2026-12-30）

目标 55 人（导师端点 + 加权榜前列），填上 **53 人**，留空 2 人。数据在 `data/hindex_batchA.csv`，列与主表 `data/hindex.csv` 一致（`name,h,source_url,source_label,date`），`name` 与图内节点名逐字一致，与主表 27 人无重叠。本批次未改主表/graph/site，未 commit，待合并时再并入主表。

## 方法与口径

- OpenAlex 与 Semantic Scholar API 当时 429 硬停，未调用；全部数值来自 web 检索公开页，逐人核对机构 + 方向消歧，同名存疑不填。
- 来源优先级沿用主表先例：AD Scientific Index / alphaXiv / 本人主页或 CV 的 Google Scholar 值优先，其次 exaly 最新版、Epsilon Atlas 等 OpenAlex 口径、AMiner、Scopus Top 2%。`source_label` 写清口径，跨口径数值不可直接横比（Google Scholar 通常最高，OpenAlex/exaly 次之，Scopus 最低）。
- 典型口径差示例：Mark Horowitz 本批取 OpenAlex 103（Google Scholar 2020 年已 127）；Krste Asanović 取 OpenAlex 56（AD 合作者栏 Google Scholar 77）；Robert K. Brayton 取 Scopus 2023 career-long 46（2025-01-10 已逝，Berkeley EECS 页确认）。
- 消歧要点：Yong Chen 为澳门大学→清华电子系的 Yong "Nick" Chen（alphaXiv 35），未用同名 OpenAlex h=64 档案；Vladimir Stojanovic 取 exaly 50（OpenAlex 档案混入贝尔格莱德同名机构）；Sung Kyu Lim exaly 档案拆分（37/48 两版），取 OpenAlex 54；Payam Heydari AD 本人页未检索到（合作者栏显示 Google Scholar 47），取可溯源的 Concepedia/OpenAlex 40；Carlo Samori exaly 27 与本人 2019 CV 的 Scopus 28 互证。

## Top 值

| 学者 | h | 口径 |
|---|---|---|
| Alberto L. Sangiovanni-Vincentelli | 132 | Google Scholar |
| Chenming Hu | 114 | OpenAlex |
| H.-S. Philip Wong | 114 | OpenAlex |
| William J. Dally | 113 | Google Scholar |
| Jason Cong | 106 | Google Scholar |
| Eric Pop | 106 | Google Scholar |
| Mark Horowitz | 103 | OpenAlex |
| Tomás Palacios | 97 | exaly |
| Manos M. Tentzeris | 93 | Google Scholar |

## 留空名单（2 人）

- **Na Yan**（澳门大学模拟/RF）：公开档案同名拆分严重，检索到的 exaly/alphaXiv 档案均为他人（联邦学习、地球科学等），无可消歧的可靠值，不填。
- **Paul R. Gray**（UC Berkeley 模拟）：Research.com 有本人页但不露数值，其余公开源未找到带机构消歧的 h 值，不填。

## 来源分布（53 人）

exaly 16、alphaXiv 8、Epsilon Atlas (OpenAlex) 8、AD Scientific Index 7、本人主页/CV/实验室页 4、其他公开聚合（Valency Hub、ScienceExplorer、College Monte Carlo、Concepedia、Research Journal Rank、AMiner、Top Italian Scientists、Academia Europaea、CORE 提交件、Top 2% Lookup）10。
