# h-index 扩围批次 F（2026-12-30）

- 基线：主表 `data/hindex.csv` 27 人 + 批次 A 53 人 + 批次 B 56 人 + 批次 C 35 人 = **171 人**（仓库无 batch D/E 的 hindex 文件）；本批只新增 `data/hindex_batchF.csv` 与本文档，未改其他文件，未 commit。
- 目标名单 **51 人**，目标填 ≥28 人；实际已填 **30 人**，留空 **21 人**。若合并，总人数 171 + 30 = **201 人**。
- CSV 列：`name,h,source_url,source_label,date`，日期统一 `2026-12-30`；留空者不写行（沿批次 B/C 惯例）；名字用图内 canonical 原样。

## 方法与口径（重要）

- 未轰 OpenAlex / Semantic Scholar API，未直连 Google Scholar（无验证码触发）；全部数值来自公开网页检索（exaly、alphaXiv、AD Scientific Index、Bohrium、Epsilon Atlas、ScienceDirect/Scopus、Rankless、OpenAlex 公开页、Top Italian Scientists、Science Official、Scinapse、findprofessor、会议讲者简介等），`source_label` 如实标注来源与口径。
- **混合口径警告**（延续批次 B/C）：Google Scholar 系（AD / alphaXiv / Top Italian Scientists）通常高于 exaly / OpenAlex 系（Epsilon Atlas / Rankless / OpenAlex）。本批数值不可直接当作同口径排名；合并入主表前建议统一口径或保留 source_label 分层展示。例：Jinfeng Kang alphaXiv 61 vs exaly 38、Epsilon/OpenAlex 51；C. P. Wong exaly 132 vs Epsilon/OpenAlex 146；Shan X. Wang AD 72 vs Epsilon/OpenAlex 54；Wei Hong 会议简介自报 h-factor 80 vs Science Official 95。
- 逐人以机构＋方向消歧后才填。高风险确证：C. P. Wong = Ching-Ping Wong（Georgia Tech 封装/材料，792 篇）；W. Fichtner = Wolfgang Fichtner（ETH 器件仿真，701 篇）；Huaqiang Wu = 清华吴华强（忆阻器存算，exaly 419 篇与 Epsilon/OpenAlex 同为 76）；Wei Hong = 东南洪伟（毫米波/天线，APMC 2024 简介自报 400+ 篇、h-factor 80）；Hongtao Xu = 复旦微电子 RF 收发机（exaly 167 篇，文章列表为 JSSC/RF 方向，与校方 150+ 篇吻合）；Kuang Zhang = 哈工大微波/超表面（exaly 279 篇，期刊构成与 Qun Wu 组吻合）；Qun Wu = 哈工大天线/超材料（Scinapse 133 篇）；Shan X. Wang = Stanford 磁学/生物传感（AD 27,748 引）。
- 拒绝的拆分/合并/同名记录（未采用）：Krishna C. Saraswat exaly 冲突值 67/91（改用 ScienceDirect/Scopus 85）；Yoshio Nishi exaly 拆分记录 10/11；Ronghong Jin exaly 拆分记录 6；Xiaohua Ma Epsilon 拆分记录 10（改用 Science Official 47，西电 GaN 396 作品）；Helmut Bölcskei exaly 37 疑拆分（改用 OpenAlex 50，AMiner 54 旁证）；Luca Benini Epsilon 85 疑拆分（改用 Top Italian Scientists 136，与 Scholar 截图 137 接近）。
- 个别已填值带保留：Sven Mattisson exaly 8（31 文档，Ericsson/Lund 产业界，身份确证但疑拆分，属保守下限）；Qun Wu Scinapse 19（页面较旧，生涯值预计更高）；Wei Hong 80 为 2024 年会议简介自报值，非数据库口径；Theodore S. Rappaport findprofessor 聚合值 106（501 作品，NYU WIRELESS 身份确证）。

## 留空名单（21 人）及原因

| 姓名 | 原因 |
|---|---|
| Jim Plummer | Stanford EE 前院长身份确证（500+ 论文），exaly 仅拆分记录 h=15，Research.com 记录混入医学同名者，无可信生涯 h |
| Jayathi Murthy | Oregon State 校长、机械/传热身份确证（330+ 论文），未找到公开 h 数值页 |
| Qianqian Huang | 北大 TFET 方向，exaly 记录 h=9/27 篇疑拆分，其余多为同名他人（钙钛矿、气象等），Science Explorer 北大记录 h=10 领域构成存疑，不填 |
| Phillip E. Allen | Georgia Tech 模拟教材作者身份确证，未找到公开 h 数值页 |
| Gary S. May | UC Davis 校长、Georgia Tech ECE 身份确证（200+ 论文），未找到公开 h 数值页 |
| Chao Yu | 东南大学毫米波功放/数字预失真身份确证（200+ 论文），公开 h 记录均为同名他人，未找到本人可信 h |
| Xiaohua Tian | 上交电子工程系无线网络/IoT 身份确证，exaly h=20/67 篇疑拆分，未找到完整记录复核，不填 |
| Bin Xia | 上交有两位同名者（无线通信教授与微波无源器件副教授），图内指谁不明，存疑不填 |
| Qi Yu | 电子科大集成电路学院 Bohrium 记录 h=23/234 篇，但文章构成混杂疑合并同名者，存疑不填 |
| Prasad S. Gudem | Qualcomm 前 VP、UCSD 兼职身份确证，未找到公开 h 数值页 |
| Laurence B. Milstein | UCSD ECE emeritus、扩频通信身份确证，未找到公开 h 数值页 |
| Anne-Johan Annema | Twente IC Design 身份确证，仅找到 2017 年校方新闻自报 h=20，过旧不填（可作下限参考） |
| Ronan A. R. van der Zee | Twente IC Design 身份确证，AD 页未露数值，未找到其他公开 h |
| Andreas Andreou | Johns Hopkins ECE 身份确证，exaly h=13/70 篇明显拆分（本人论文远多于此），无完整记录，不填 |
| Yu Zhou | 同名者众多（川大、厦大、深大 CS 等），图内机构未确证，存疑不填 |
| Haifeng Zhang | 同名者众多（南邮光子/天线、中科院材料、北航传感、哈工大等），且南邮记录 496 篇与本人简介 120+ 篇不符疑合并，存疑不填 |
| Junjun Xiao | 同名者众多（哈工大深圳光子、冶金、化工等），图内机构未确证，存疑不填 |
| Lei Xu | 同名者众多（中科大微电子、NTU 纳米光子、安徽大学集成电路等），图内机构未确证，存疑不填 |
| Mingjiang Wang | 至少两位相关同名者（哈工大深圳语音/AI 芯片与 SAR/雷达方向），exaly 亦有拆分记录 h=3 与 h=13 两条，存疑不填 |
| Yongtan Liu | 哈工大雷达、两院院士身份确证，未找到公开 h 数值页 |
| Wim Dehaene | KU Leuven ESAT-MICAS 身份确证，Research.com 页未露数值，未找到其他公开 h |

## 方法备注

- 数值全部来自公开网页检索并逐人消歧核实，模型线索未作数值依据。

## 后续建议

1. 合并前统一口径：优先 Scholar 系或 OpenAlex 系二选一；Wei Hong（自报 80）、Qun Wu（Scinapse 旧值 19）、Sven Mattisson（疑拆分 8）合并时优先复核。
2. 留空者中 Jim Plummer、Jayathi Murthy、Gary S. May、Yongtan Liu、Andreas Andreou、Chao Yu 预计生涯 h 不低，待 Scholar 公开页或 OpenAlex 恢复后优先补；Bin Xia、Yu Zhou、Haifeng Zhang、Junjun Xiao、Lei Xu、Mingjiang Wang 需先从图上下文确认机构再补。
