# h-index expand23 (2027-01-01)

- 基线：`data/hindex.csv` 主表 2,656 人（HEAD c010c94，graph persons 16,472，图内已有 `h_index` 2,657 人）。候选 **108 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者仅剩 108 人，不足目标约 110 人，已全量纳入；其中 6 人为新入图论文作者（战力第 10,770–12,250 名），102 人为新入图师承端点（UC Berkeley CS 三棵师承树：Canny/Karp/Dan Klein，图内论文数 0，战力第 16,341–16,442 名），Top1000 内 0 人）。结果：填上 **28 人**，留空 **80 人**。输出 `data/hindex_expand23.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,656+28=2,684 人。填充率 28/108≈25.9%。
- 来源分布：Elamur 5、alphaXiv 3、exaly 3、Palsberg 3、AD Scientific Index 3、Bohrium 2、Research.com 2、PaperPulse 2、College Monte Carlo 1、Top 2% 1、ORCID 1、ScienceDirect 1、Simons 1（22 条 label 带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批、批内串行一次一查）：仅当机构、方向、论文量/代表作与图内信息一致时填值（本轮 102 名师承端点图内无论文，以师承边学位机构 UC Berkeley 与导师/学生关系、毕业年份为身份锚点核对来源机构与方向）；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL；h 数值须在检索摘要或打开页面中可见才填。各批全程未出现 browser.search 429，限流未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（Elamur 等 label 注明 OpenAlex 口径者为页面自述口径）。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、PaperPulse 镜像）通常高于 exaly/Bohrium/Elamur（OpenAlex）系；Research.com 为 D-Index、Palsberg 名单为 2020 年旧 Scholar 快照、Top 2% Scientists/ScienceDirect 为 Scopus 口径、College Monte Carlo 等聚合站为派生口径，均在 source_label 标注并带 caution，合并保留不裸比。Mohit Bansal h=109 为 PaperPulse（Scholar 镜像，55,024 引用）口径，与 OpenAlex 口径 66 差异大，已带 caution。自检：28 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（7–109）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 108 一一对应无遗漏。

## 留空名单及原因（80 人）

下表为候选 108 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录或无公开记录）。

| name | reason |
|---|---|
| Ximing Wang Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tetsuya Lizuka | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Meng Ning | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Shanwen Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kailei Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohui Su | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hellina Hailu Nigatu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Chan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roshan Rao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philippe Laban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jinkyu Kim | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Biye Jiang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pablo Paredes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huasha Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andy Carle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keng-hao Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Divya Lalitha Ramachandran | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jingtao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard Edward Honicky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tye Lawrence Rattenbury | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Richard C. Davis | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthew Boon Tian Kam | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ana Ramirez Chang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Tong Nguyen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yitao Duan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Scott Alan Carter | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Francesca A. Barrientos | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul B. Horton II | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ashutosh G. Rege | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brian V. Mirtich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aaron S. Wallack | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Archibald L. Cobbs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory P. Heinzinger | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul E. Jacobs | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Luqman Hodgkinson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bonnie Kirkpatrick | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manikandan Narayanan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Samantha J. Riesenfeld | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sourav Chatterji | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amoolya Singh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric H.-S. Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| George W. Hartzell III | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Abhijit Sahay | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lee A. Newberg | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sandra S. Irani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lisa Hellerstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yanjun Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan A. Frankle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Danny Soroker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prabhakar L. Ragde | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James P. Richardson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Narendra K. Karmarkar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael G. Luby | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Faith E. Fich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Barbara B. Simons | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert M. MacGregor | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Reiji Nakajima | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kellogg S. Booth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anne G. Cottrell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| L. Peter Deutsch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tomasz Kowaltowski | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Norman A. Zadeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ysmar V. Silva-Filho | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Felix A. P. Weintraub | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert M. Keller | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jessy Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charlie Snell | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eve Fleisig | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicholas Tomlin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Catherine Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Lin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel Fried | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jonathan K. Kummerfeld | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Hall | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anna Rafferty | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aditi Shrikumar | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dave Golland | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Burkett | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
