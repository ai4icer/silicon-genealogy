# h-index expand27 (2027-01-01)

- 基线：HEAD 58e079d，graph persons 17,048，图内已有 `h_index` 2,743 人，`data/hindex.csv` 主表 2,742 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 284 人，取前 110 人；其中有战力分 27 人（战力第 143–12,495 名，Top1000 内 15 人，score 0.5–94.4），其余 83 人为 score 为空的师承端点（多为 UC Berkeley Ren Ng / Vern Paxson / William M. Kahan / Elwyn R. Berlekamp / Brian A. Barsky / Sanjit A. Seshia 组及 MIT/Georgia Tech/清华/哈工大等导师端点，以师承边学位机构与方向为身份锚点））。结果：填上 **13 人**，留空 **97 人**，填充率 13/110≈11.8%（上轮 Expand26 为 25/110≈22.7%）。输出 `data/hindex_expand27.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,742+13=2,755 行。
- 来源分布：exaly 3、PICO Portal（OpenAlex 口径）1、There's An AI For That 1、AI Wiki（转述 Google Scholar）1、Research.com D-Index 1、PaperPulse 1、CollegeMonteCarlo 1、AD Scientific Index 1、Bohrium 1、官方 CV（自报 Scholar）1、个人主页自报 1（13 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，另对高价值留空者第二轮定向复查）：仅当机构、方向、论文量/代表作与图内锚点一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex（PICO Portal label 注明 OpenAlex 口径者为页面自述口径）。
- **填充率偏低主因**：前两批（候选 1–55，含 Paul R. Gray、Donald O. Pederson、Thomas H. Lee、Phillip E. Allen、Terri Fiez、Joel L. Dawson、Dejan Marko Markovic 等资深学者）锚点多可确认，但 Research.com / AD Scientific Index 页面抓取文本不显示 h/D-Index 数值，exaly 等记录多为碎片或同名合并，按口径全部留空（0/55）；后两批填 12 人，第二轮复查补 Ren Ng 1 人。个别取舍：Vern Paxson 106 为 Research.com D-Index 学科 h（非 total h）；Matthew Tancik、Daniel J. Fremont 记录覆盖偏小、h 可能为下限；Ren Ng 的 PICO Portal 页抓取文本无论文题名，以 87 works / 23,257 citations / i10 53 的量级与计算成像锚点匹配填入并在 label 注明；Zijiang Yang 锚点疑混两人（Berkeley 1997 Barsky 组图形学 vs Western Michigan 形式化验证者为 UPenn 2003 博士），留空并建议核对谱系边；Thomas H. Lee 的 Research.com 页混入医学同名者、exaly 仅 18 篇碎片，留空。自检：13 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（15–106）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、AI Wiki 转述、官方 CV、PaperPulse）通常高于 exaly/PICO（OpenAlex）系，Research.com D-Index 为学科 h，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（97 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录、聚合页数值不可见或无公开记录）。

| name | reason |
|---|---|
| Bowen Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Li Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Basem Abdelaziz Abdelmagid | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zheng Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tao Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongyuan Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Seungjong Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ruichang Ma | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiyu He | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Moonhyung Jang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michihiro Ide | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marco Saif | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chen Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiuyu Peng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles A. Lynch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhi-Xia Du | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fengyi Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiangtao Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingbo Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Keling Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vivek Roy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiong-Sen Wu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhuozhu Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mingqiu Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manman Cui | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zhenxin Hu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas H. Lee | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James Kerr Roberge | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul R. Gray | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dejan Marko Markovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daryl Egbert Hooper | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Donald O. Pederson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mitchell D. Trott | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joel L. Dawson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Terri Fiez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaofang Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gerald DeJean | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rong Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zeyi Wang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jim Plummer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Phillip E. Allen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gary S. May | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaohua Tian | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Prasad S. Gudem | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Laurence B. Milstein | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Andreou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yu Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haifeng Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lei Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yongtan Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sherif H. K. Embabi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joseph T. Rahmeh | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sahand N Negahban | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Arash Ali Amini | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hannah Doyle | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Atsunobu Kotani | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Utkarsh Singhal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Cecilia Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Grace Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Pratul Srinivasan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul Pearce | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William Marczak | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mobin Javed | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Matthias Vallentin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kurt Thomas | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Druv Pai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yichao Zhou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Douglas S. Greer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| William M. Kahan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerome T. Coonen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David G. Hough | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David S. Wolfe | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Elwyn R. Berlekamp | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Earl T. Cohen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Denis L. Baggi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fu-Chung Huang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Todd Jerome Kosloff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lillian Chu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael S. Downes | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Daniel D. Garcia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijiang Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark A. Halstead | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Edward Hohmeyer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Paul S. Heckbert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark E. Dippé | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jane P. Wilhelms | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Steven D. Upstill | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ameesh Shah | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Adwait Godbole | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sahil Bhatia | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Federico Mora | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kevin Cheang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Marcell Vazquez-Chanlatte | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Benjamin Caulfield | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ankush Desai | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Rohit Sinha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bryan Brady | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
