# h-index expand28 (2027-01-01)

- 基线：HEAD 4285360，graph persons 17,224，图内已有 `h_index` 2,756 人，`data/hindex.csv` 主表 2,755 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 350 人，取前 110 人；其中有战力分 76 人（战力第 854–12,471 名，Top1000 内 1 人，score 0.9–34.0），其余 34 人为 score 为空的师承端点（Laura Waller / John D. Kubiatowicz / Robert Wilensky 组，以师承边学位机构与方向为身份锚点））。结果：填上 **17 人**，留空 **93 人**，填充率 17/110≈15.5%（上轮 Expand27 为 13/110≈11.8%）。Top1000 内新增 **0 人**（唯一 Top1000 候选 Gwennaël Diverrez 第 854 名无可见 h 数值，留空）。输出 `data/hindex_expand28.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,755+17=2,772 行。
- 来源分布：exaly 9、alphaXiv 5、AD Scientific Index 2、Research.com 1（17 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，另对 Gwennaël Diverrez、Manuel J. Barragan、Andreas Kaiser、Robert Wilensky 第二轮定向复查，均无可填数值）：仅当机构、方向、论文量/代表作与图内锚点一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429（仅 James C. Mayfield 第二次补充检索一次工具失败、未重试，首次检索已完成），未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex。
- **填充率偏低主因**：候选 1–76 多为法国 FD-SOI/Edge-AI 工业界与青年作者（IMS Bordeaux、IEMN Lille、TIMA Grenoble、STMicroelectronics 等），公开源多无本人 h 数值或仅碎片/同名记录（如 Sylvain Bourdel exaly 碎片 8 篇/h=5 与其 80+ 篇量级不符、Christophe Jégo 与 Tifenn Hirtzlin 聚合页数值不可见，均留空）；后段 Berkeley 师承端点填 9 人。个别取舍：M. Khalil Bouchoucha 与 Mohamed Khalil Bouchoucha 经 TIMA 博士论文页与合著圈核实为同一人，只填全名一处、缩写节点留空防重复计数；Dekai Wu 的 Research.com 31 为学科口径 D-Index/h、非必然 total h；Nathalie Deltimple 的 alphaXiv 15 与 exaly 碎片 8 口径差异已在 label 注明；Robert Wilensky 聚合记录混入同名医学作者，留空。自检：17 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（4–69）、URL/label 非空、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：AD Scientific Index（Scholar 系）通常高于 exaly/alphaXiv 系，Research.com 为学科 h，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（93 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）；原因统一记为无可隔离的作者级 h 数值（同名/合并/碎片记录、聚合页数值不可见或无公开记录）。M. Khalil Bouchoucha 与 Mohamed Khalil Bouchoucha 为同一人、已填全名节点，此处留空为防重复。

| name | reason |
|---|---|
| Gwennaël Diverrez | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Guillaume Tochou | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hongkun Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Soufiane Mourrane | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sylvain Clerc | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| David Gaidioz | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiao Leng | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robin Benarrouch | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiacheng Xie | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Naftali Weiss | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gregory Cooke | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qingxian Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Haokai Yang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Joaquin A. Cornejo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| M. Khalil Bouchoucha | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Romane Dumont | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastien Sadlo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Manuel J. Barragan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Andreas Kaiser | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Chechun Kuo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Zijian Zhao | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jiahao Li | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Qiqi Luo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sylvain Bourdel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Raphael Gras | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dominique Bousquet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sebastien Marchal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sylvain Biard | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Peter Schvan | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Xiaoxiong Zhang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Filipe Pouget | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Emilien Taly | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Julien Poupon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Weimin Xue | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Huanbiao Xu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amelie Poullot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nicolas Lebouleux | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tarun Chawla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christophe Jégo | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Tifenn Hirtzlin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Vincent Heinrich | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nathan Bain | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Ali Oudrhiri | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Lucille Krauth | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Alexandre Blampey | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christophe Le Blanc | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stefano Bernabovi | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anne Lafage | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Anas Benalla | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Bruno Paille | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jerome Potot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Didier Gueze | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Damien Riquet | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephane Lacouture | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Roberto Guizzetti | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christophe-Victor Mangano | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Christophe Lecocq | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Stephane Hulot | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mourad Djouder | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Olivier Weber | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robin Wilson | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Fabien Nimsgern | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Franck Arnaud | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aoran Han | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Dayana A. Pino-Monroy | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Scheer | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Philippe Cathelin | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Jean-Michel Fournier | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Charles Dove | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Neerja Aggarwal | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Amit Kohli | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Kristina Monakhova | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Linda Liu | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Gautam Gunjala | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Regina Eckert | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Kellman | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Aamod Shanker | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mathias Weiden | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Eric Chen | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nemanja Isailovic | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Yatish Patel | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Mark Whitney | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Patrick Randolph Eaton | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Byung-Gon Chun | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Hakim Weatherspoon | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Sean C. Rhea | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Brent ByungHoon Kang | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Robert Wilensky | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Michael Schiff | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Thomas Arthur Phelps | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| Nigel G. Ward | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
| James C. Mayfield | no isolable author-level h-index found in searched public sources (homonym/merged/fragmentary or no record) |
