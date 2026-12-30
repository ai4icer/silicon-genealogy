# h-index 扩围批次 B（2026-12-30）

- 仓库基线：`a71e13d`；主表 `data/hindex.csv`（27 人）未改动，本批只新增 `data/hindex_batchB.csv` 与本文档，未 commit。
- 目标名单实际 **72 人**（任务文字约 60 人）；已填 **56 人**，留空 **16 人**。
- CSV 列：`name,h,source_url,source_label,date`，日期统一 `2026-12-30`；留空者不写行。

## 方法与口径（重要）

- OpenAlex / Semantic Scholar API 当时 429，按约束硬停未轰接口；全部数值来自公开网页检索（AD Scientific Index、alphaXiv、exaly、Bohrium、Rankless、Epsilon Atlas、Science Explorer、PaperPulse、Valency Hub 等），`source_label` 如实标注来源；基于 OpenAlex 数据的页面已注明。
- **混合口径警告**：Google Scholar 系（AD / alphaXiv / PaperPulse）通常高于 exaly / OpenAlex 系（Rankless / Epsilon / Science Explorer）。本批数值不可直接当作同口径排名；合并入主表前建议统一口径或保留 source_label 分层展示。例：Xiyuan Tang PaperPulse 43 vs OpenAlex 27；Muhammad Ashraful Alam exaly 80 vs Scholar 系 96。
- 同名高风险者以机构＋方向＋合著圈确证后才填：Hao Xu（复旦 ADC/PLL，Abidi 圈）、Yi Zhong（清华电子工程 ADC，Nan Sun/Lu Jie 圈，非清华生命科学同名者）、Chun Wang（Science Tokyo，Okada 圈 sub-THz）、Huihua Liu（UESTC，Kai Kang 圈，exaly 记录 top authors 含 Yiming Yu）、Yuncheng Zhang（Science Tokyo，Okada 圈）、Masoud Babaie（TU Delft 微电子系）。
- 拒绝的拆分/合并/同名记录（未采用）：Rinaldo Castello exaly 74（混入 CMS 大型合作论文，改用 AD 51）；Zeyi Wang 电池方向同名者 22；Qiang Li 光子学同名者 exaly 199 篇/55 及磁性元件主题子集 37；Kenneth O exaly 55 篇/16（本人约 300 篇，严重拆分）；Francesco Svelto exaly 37 篇/17（严重拆分）；Joy Laskar exaly 198 篇/28 与 Georgia Tech 列表 375 篇不一致（拆分）；Dingxin Xu AD 页 H=42（明显合并错误，exaly 合著页仅 24 篇/209 引）；Hiroyuki Sakai exaly 拆分记录（front-end 6 与 15 并存）；Anding Zhu TOPSCINET 17（疑似单年指标，改用 exaly 233 篇/45）。
- 个别已填值带保留：Hao Xu exaly 38 篇/15 混入 1 篇无关低引论文，高引列表均为本人、h 不受影响；Mike Shuo-Wei Chen exaly 75 文档/18 低于 AMiner 旧记录 23，属保守下限；Yuncheng Zhang Valency 119 作品/26 与 Scinapse 18、ScienceOfficial 近 5 年 23 之间口径不一，取生涯口径并标注；Deming Chen AD 66 来自 collaborator 摘要（exaly 49）；Igor L. Markov 75 为 Wikiwand 引述的 Google Scholar 2025-08 数值（>21,000 引）。
- Magpie：请求 `group/main`，实际模型 `group/group-2`（transport windows），耗时 14.35 秒，token prompt 593 / completion 1,428 / 总计 2,021。Magpie 对全部 72 人 h 均返回 unknown，**未提供任何被采用的 h 数值**，仅作机构/同名风险线索；所有数值均经网页核实。

## 留空名单（16 人）及原因

| 姓名 | 原因 |
|---|---|
| Joy Laskar | exaly 记录拆分（198 篇/28 vs 375 篇列表），无可信生涯值 |
| Qiang Li | Virginia Tech CPES 功率电子身份确证，但仅有主题子集 37 与同名光子学记录 55，无可信总 h |
| Zeyi Wang | 清华计算机系 EDA 老学者，无确证记录；电池方向同名者 22 非本人 |
| Kenneth O | UT Dallas/TxACE 身份确证，exaly 55 篇/16 严重拆分（本人约 300 篇） |
| Francesco Svelto | Pavia 身份确证，exaly 37 篇/17 严重拆分 |
| Hiroyuki Sakai | Science Tokyo/Okada 圈确证，exaly 记录拆分冲突（6 vs 15） |
| Zheng Li | Okada 圈确证，同名风险极高，无可确证 h |
| Yang Jiang | 澳门大学 AMSV 电源变换确证，无 h 来源 |
| Yi Zhang | Okada 圈确证，同名风险极高，无可确证 h |
| Wenqian Wang | Okada 圈确证，无 h 来源 |
| Minzhe Tang | Okada 圈确证，exaly 合著页仅 29 篇/201 引无 h |
| Chenxin Liu | Okada 圈确证，exaly 拆分记录不一致（5 篇/3 vs 合著页 32 篇/351 引） |
| Sena Kato | Okada 圈确证，exaly 合著页仅 35 篇/261 引无 h |
| Yudai Yamazaki | Okada 圈确证，无 h 来源 |
| Michele Rossoni | Politecnico di Milano 数字 PLL 确证，无 h 来源 |
| Dingxin Xu | Okada 圈确证，AD H=42 为合并错误，未采用 |

## 后续建议

1. 合并前统一口径：优先 Scholar 系或 OpenAlex 系二选一，另一系数值需换源复核。
2. 留空 16 人待 OpenAlex API 恢复或 Scholar 公开页可达后补；年轻学者（Okada 圈多位）h 变化快，建议标注抓取日期使用。
