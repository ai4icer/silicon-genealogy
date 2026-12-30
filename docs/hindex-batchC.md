# h-index 扩围批次 C（2026-12-30）

- 基线：主表 `data/hindex.csv` 27 人 + 批次 A 53 人 + 批次 B 56 人 = **136 人**；本批只新增 `data/hindex_batchC.csv` 与本文档，未改其他文件，未 commit。
- 目标名单 **40 人**，目标填 ≥25 人以补足总人数 ≥150；实际已填 **35 人**，留空 **5 人**。合并后总人数 136 + 35 = **171 人**，达标。
- CSV 列：`name,h,source_url,source_label,date`，日期统一 `2026-12-30`；留空者不写行（沿批次 B 惯例）。

## 方法与口径（重要）

- 未直连 OpenAlex / Semantic Scholar API（429 约束下不轰接口）；全部数值来自公开网页检索（AD Scientific Index、alphaXiv、exaly、Bohrium、Epsilon Atlas、Research.com、Top Italian Scientists、Top 2% Scientists Lookup、professors.wtf、Science Explorer 等），`source_label` 如实标注来源；基于 OpenAlex 数据的页面（Epsilon Atlas、Science Explorer）已注明。
- **混合口径警告**（延续批次 B）：Google Scholar 系（AD / alphaXiv）通常高于 exaly / OpenAlex 系（Epsilon Atlas / Science Explorer）。本批数值不可直接当作同口径排名；合并入主表前建议统一口径或保留 source_label 分层展示。例：David Blaauw AD 109（本人 2024 CV 自报 107，OpenAlex 系约 91）；Drew Hall AD/alphaXiv 44（本人 2025-01 CV 自报 39）；Man-Kay Law alphaXiv 41 vs exaly 26；Zhangming Zhu AD 46 vs exaly 42。
- 逐人以机构＋方向消歧后才填。同名高风险确证：John Long = John R. Long（Waterloo ECE 现职，曾任 TU Delft 电子研究实验室主任、Toronto，RF/mm-wave；Science Explorer 记录主机构为 TU Delft、189 作品/3,063 引，与其履历吻合）；Drew Hall = Drew A. Hall（UCSD ECE 生物传感，AD 与 alphaXiv 同为 44）；Andrea Mazzanti = Pavia 电子工程/RF（与 Bologna 化学同名者 55、Pavia 心脏病同名者 40 区分，Scopus 口径 36 旁证）；Ahmed Elkholy = UIUC/Broadcom 时钟与频率合成（非电力系统同名者 Ahmed M. Elkholy）；Amr Elshazly = Intel PLL/VCO（professors.wtf Intel 工程列表，方向标签 PLL/VCO 与本人吻合）。
- 拒绝的拆分/合并/同名记录（未采用）：Andrea Mazzanti exaly 63（多同名合并）；Robert W. Brodersen exaly 拆分记录 22（改用 Top 2% 2023 career-long Scopus 口径 53，287 篇/15,496 引）；John R. Long exaly 拆分记录 16（48 文档，改用 Science Explorer/OpenAlex 29）；Euisik Yoon OpenAlex 拆分双记录 53 与 22（Epsilon Atlas 取了拆分小记录 22 不可用，改用 exaly 239 篇/8,514 引/h=49 的稳妥值，Research Journal Rank 主记录为 53，合并时可再议）；Dejan Marko Markovic exaly 拆分记录 6 与 alphaXiv 同名者（Meta Reality Labs 音频方向，非 UCLA 本人）；Guohao Dai 生物工程同名者 alphaXiv 41 / exaly 36（非上海交大 EDA 本人）。
- 个别已填值带保留：Robert G. Meyer exaly 52 篇/3,741 引/h=32，篇数偏少疑有拆分，属保守值；Peter Asbeck 取 exaly PDF 版 246 篇/10,369 引/h=57（网页版为 201 篇/47，取较新记录）；Fabio Sebastiano exaly 44（本人 CV 自报 Google h=45，接近）；Lawrence E. Larson AD 76（本人 CV 曾自报 75）；Rashaunda Henderson exaly 9（76 篇/460 引，数值低但记录完整）；Yanshu Guo exaly 10（54 篇/271 引，上海交大集成电路学院、低温 CMOS 方向确证）。

## 留空名单（5 人）及原因

| 姓名 | 原因 |
|---|---|
| Gabor Temes | Oregon State / UCLA delta-sigma ADC 身份确证，但公开页未露可信生涯 h（Research.com 记录仅 33 篇为拆分，professors.wtf 列表值未捕获个人页确认），不填 |
| Dejan Marko Markovic | UCLA ECE 低功耗 VLSI/神经调控身份确证，exaly 为拆分记录（12 篇/h=6）、alphaXiv 为同名他人、AD/Research.com 页未露数值，无可信 h |
| Joel L. Dawson | MIT EECS / Eta Devices RF PA 身份确证，未找到公开 h 数值页 |
| Guohao Dai | 上海交大 EDA/稀疏计算身份确证，公开 h 记录均为生物工程同名者（41/36）或本人拆分小记录，无可信总 h |
| Howard C. Luong | 与批次 A 已有的 Howard Cam Luong（HKUST，h=46）为同一人，重复不填、不计入新增 |

## 后续建议

1. 合并前统一口径：优先 Scholar 系或 OpenAlex 系二选一，另一系数值需换源复核；Euisik Yoon（49 vs 53）、Robert G. Meyer（疑拆分）合并时优先复核。
2. 留空 4 人（Howard 除外）待 OpenAlex API 恢复或 Scholar 公开页可达后补；Gabor Temes、Dejan Marko Markovic 预计生涯 h 不低，值得优先补。
