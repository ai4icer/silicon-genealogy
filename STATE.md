# STATE — 芯谱 Silicon Genealogy

更新：2027-01-02

## 当前规模
- 学者 24,249，师承边 9,952（主表 9,954 条，2 条端点未入图），合作边 112,434，入图论文 9,006（第七十圈 pool70 选 18 位薄覆盖学者、18/18 完成净增 44 篇，Crossref 0 次 429；师承 +100 边；简介 +220；h-index +10（候选 110 人，填充率 9.1%）；中文名 +2（核查 20 人，确证 2 人）；机构归属 +40（OpenAlex 无 key 署名采集，核查 42 人存疑剔除 2 人））。
- h-index 3,132 人（带来源与日期，同名存疑不填）。
- 中文名与简介覆盖见 README 与 data/ 各表。

## 口径
- 论文与排名均为库内覆盖，非全生涯、非质量排名。
- 师承边逐条带公开证据；争议边隐藏；诚信记录只收官方撤稿/更正源。
- venue 分档与作者角色系数见 docs/data-model.md。
- 通讯作者覆盖率在排名页披露，当前带标记 152/9,006（1.7%）。2027-01-02 第六十七轮验 OSTI.GOV API 与 J-STAGE WebAPI（各命中 0/40、通讯标记 0/40、阳性对照召回 0/2），均未过门不批量（见 docs/corresponding-expand67.md）；此前 OSF/engrXiv/Wikidata/ORCID/BASE/Scilit/出版方落地页/PubMed/DOAJ/CiNii/arXiv/CORE/TechRxiv/Semantic Scholar/DataCite/INSPIRE-HEP/HAL/fatcat/OpenAIRE/Europe PMC/Crossref/Unpaywall 验证见 docs/corresponding-expand66.md 至 expand49。判据不降、不以首位/末位作者冒充，距 80% 仍差约 78.3 个百分点（约 7,053 篇）。
- 待逐 DOI 复核 44 篇（pool70 新增 44 篇；第六十七轮已核清 pool69 36 篇、修正候选 0、Crossref 0 次 429，见 docs/papers-recheck-2027-01-02-round67.md。venue 标签 canonical 为 ESSCIRC），复核状态随数据更新披露。机构归属覆盖 1,726/24,249（7.1%，见 inst-data；本轮 OpenAlex 无 key 逐 DOI 署名采集 +40 人，配额口径不明宜注册 key 后低频批量，署名路线理论上限约 66%）。有实质记录学者（论文≥2/有简介/师承端点）16,409 人、简介覆盖 15,881 人（96.8%）、导师端点简介 724/727（99.6%）、加权 Top1000 h 覆盖 455/1000，本站趣味拟号覆盖实质学者 16,409/16,409 节点，非本人称号。六度实测平均最短路径 5.76 步（400 源点精确 BFS，≤6 步 74.6%）。

## 数据质量
- 别名合并、重名拆分、单位核查持续进行，确证才改、存疑保留披露。
- 排除名单见 data/person_exclusions.csv。
