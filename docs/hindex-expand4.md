# h-index expand4 (2026-12-31)

- 基线：`data/hindex.csv` 主表 338 人（本批未修改主表，未 build、未 push）。batchA–F 已并入主表；batchG 有 10 人未并入主表（Tsung-Hsien Lin、Andrea Leonardo Lacaita、Ronan van der Zee、Taekwang Jang、Ray Chen、Seyed Morteza Alavi、Lucien Breems、Douglas J. Hamilton、Bin Gao、Xi Fu），本批已剔除、不重复填。
- 候选：120 人 = 导师端点（advisor 侧）尚无 h 者 22 人（按学生数降序）+ `graph.json` persons `weighted.score` 降序尚无 h 者补足至 120 人；池中端点标记共 63 人。排除：主表/任一 batch 已有、历批 docs 留空表已尝试者、别名重复。
- 结果：填上 **72 人**，留空 **48 人**（72+48=120）。导师端点 22 人全部填上；端点标记 63 人中填 47、空 16。输出 `data/hindex_expand4.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2026-12-31。并入主表后覆盖将达 338+72=410 人（batchG 未并入的 10 人另计）。
- 别名剔除（主表已有 h，不重复填，首 token+末 token 归一化比对）：Michiel S. J. Steyaert=Michiel Steyaert（h=82）、John R. Long=John Long（h=29）、Alyssa B. Apsel、Chi-Hang Chan、Krste Asanovic、David T. Blaauw、Martin D. F. Wong、James Buckwalter、Gabriel Rebeiz、Howard C. Luong 等。

## 方法与口径警告

- 逐人公开源检索（每批 6 人并行）：exaly（33 人）、Epsilon Atlas（16 人）、AD Scientific Index（4 人）、alphaXiv（3 人）、Science Explorer（3 人）、大学 CV（2 人）、Valency Hub（2 人）、Rankless（2 人），及 Research.com、citationmap、LabCompass、Wikipedia、PICO Portal、professors.wtf、Bohrium 各 1 人；仅当机构、方向、论文量与图内信息一致时填值，同名存疑留空。`source_url` 逐字抄检索结果给出的完整 URL。
- OpenAlex API 本批首次调用即 429、Semantic Scholar API paper/batch 返回 429，均硬停未再重试；epsilonatlas/scienceexplorer/rankless/Valency 等 OpenAlex 衍生站的搜索摘要仍在用并在 `source_label` 标注。
- **混合口径不可裸比**：Scholar 系来源（AD Scientific Index、alphaXiv、citationmap、大学 CV 自报）通常高于 exaly/OpenAlex 系；拆分/部分记录、疑合并记录在 `source_label` 逐行标注（如 partial、caution、lower bound、记录机构），逐行以来源与日期为准。
- 个别取舍：Jae-Yoon Sim exaly 两快照 32/34 取 34（alphaXiv 44 疑混等离子体同名未用）；Youngcheol Chae exaly 33、alphaXiv 42 取后者并标 Scholar 口径；Dawn Tilbury 取 exaly 30（AD 摘要 h=59 的 URL 为他人页未用）；Yongsun Lee 取 epsilon Samsung 记录 h=20（rankless h=18 含铁电 hafnia 同名论文未用）；Chanwoong Hwang 取 exaly h=10（AMiner h=13 未用）；Jiaqi Gu exaly ASU 记录 h=21 与 rankless h=21 一致；Yuanming Zhu 取 epsilon h=11（professors.wtf h=17 未用）；Cheng-Ru Ho epsilon h=9、exaly h=8 取前者；Subhasish Mitra Valency h=77（Concepedia h=70、findprofessor h=71）；Liangbo Lei 取 exaly 2026-12-18 快照 h=7（旧快照 h=6）。

## Top 5（本批新高）

1. Stephen Forrest — h=183（Wikipedia citing Research.com (2024 figure; Scholar-scale)）
2. Kurt Keutzer — h=124（citationmap (Google Scholar, Nov 2026)）
3. Sayeef Salahuddin — h=77（exaly）
3. Subhasish Mitra — h=77（Valency Hub (OpenAlex-derived)）
5. Jeffrey Fessler — h=71（Epsilon Atlas (OpenAlex)）

其后：Doug Noll h=70（Michigan CV，2019 年 Scholar 口径，下限）、Theodore B. Norris h=65、Leung Tsang h=63、Stéphane Lafortune h=61、Michael Peter Kennedy h=51。

## 留空名单及原因（48 人）

| name | reason |
|---|---|
| Gengzhen Qi | no author-level h-index record found (only article pages) |
| Nan Wu | common name; records found belong to other Nan Wus (Hohai etc.), Tsinghua cryo-CMOS record not isolated |
| He Qian | records split/ambiguous (partial 25-paper record h9; no clear full-career figure) |
| Bowen Wang | common name; multiple unverified records (h1-h18), Xidian record not isolated |
| Dongyi Liao | only partial 2-publication record found |
| Yu Zhao | common name; exaly h12 record affiliation unverified, other records merged |
| Haijun Shao | no author-level h-index record found |
| Xiongjie Zhang | no author-level h-index record found (early-career, 15-16 works) |
| Guglielmo De Filippi | no author-level h-index record found |
| Dongfan Xu | no author-level h-index record found |
| Mohamed Badr Younis | no author-level h-index record found (PhD student) |
| Junjie Gu | no Fudan record found (exaly record is Kunming namesake) |
| Yue Wu | common name; no Macau VCO record isolated |
| Jingzhi Zhang | h-index figure in tutorial listing not clearly attributable to him |
| Jieyu Li | no author-level h-index record found (PhD student) |
| Kiseo Kang | no author-level h-index record found |
| Xibi Chen | no author-level h-index record found (2026 PhD) |
| Mahmoud A. Khalil | no author-level h-index record found (PhD student) |
| Mario Mercandelli | no author-level h-index record found |
| Qingfeng Zhang | common name; UESTC record not isolated (SUSTech namesake dominates) |
| Seungjong Lee | no author-level h-index record found |
| Xiang Gao | common name; Zhejiang records merged with environmental-engineering namesake (h64-65), clean subsampling-PLL record partial (16 papers to 2021) with h figure not reliably readable |
| Jinchen Wang | no author-level h-index record found (MIT PhD student) |
| Riccardo Moleri | no author-level h-index record found (PhD student) |
| Yanan Sun | common name; SJTU micro-nano record confirmed but no h-index figure found |
| Yuhwan Shin | only partial 3-article exaly record found (PR h-index 2) |
| Xiaohua Huang | common name; records found belong to nanotech/biosensing namesakes, TU Delft bioelectronics record not isolated |
| Yijie Li | common name; exaly record (77 publications) appears merged, Fudan PhD record not isolated |
| Soroush Araei | no author-level h-index record found (MIT PhD) |
| Hyojun Kim | no author-level h-index record found |
| Fei Tan | common name; Macau record not isolated with h figure (NLP namesake dominates) |
| Xiyu He | no author-level h-index record found (PhD student) |
| Zezheng Liu | no author-level h-index record found (doctoral student) |
| Zhizhan Yang | no author-level h-index record found |
| Hanli Liu | no author-level h-index record found |
| Zhong Gao | no author-level h-index record found (PhD candidate) |
| Zhaowen Wang | records found belong to namesakes (computer vision); Columbia PLL record not isolated with h figure |
| Shiyan Sun | no author-level h-index record found |
| Mostafa Gamal Ahmed | no author-level h-index record found |
| Hangxing Liu | only partial article-page PR h-index found (6 articles vs 11 in graph) |
| Chih-Wei Yao | no author-level h-index record found |
| Dongwon Lee | only partial article-page PR h-index found (4 articles vs 10 in graph) |
| Pietro Salvi | no author-level h-index record found |
| Yun Wang | common name; no author-level h-index record found for Tokyo Tech PLL researcher |
| Colin Weltin-Wu | no author-level h-index record found |
| Hans Herdian | no author-level h-index record found |
| Marvin Joshi | no author-level h-index record found (PhD candidate) |
| Haochen Zhang | common name; Macau record shows no h figure, other records belong to namesakes |
