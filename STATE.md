# STATE — 芯谱 Silicon Genealogy

更新：2027-01-02

## 当前规模
- 学者 24,850，师承边 10,152（主表 10,154 条，2 条端点未入图），合作边 115,408，入图论文 9,239（第七十二圈 pool72 选 18 位薄覆盖学者、18 位完整净增 77 篇，含补查上轮 429 未完三位 Fei Guo/Fei Qiao/Fei Shan，Crossref 35 槽位全 200、0 次 429；师承 +100 边；简介 +220；h-index +3（候选 110 人，填充率 2.7%）；中文名 +3（核查 20 人，确证 3 人）；机构归属 +40（OpenAlex 无 key 署名采集，样本非空 40/40））。
- h-index 3,142 人（带来源与日期，同名存疑不填）。
- 中文名与简介覆盖见 README 与 data/ 各表。

## 口径
- 论文与排名均为库内覆盖，非全生涯、非质量排名。
- 师承边逐条带公开证据；争议边隐藏；诚信记录只收官方撤稿/更正源。
- venue 分档与作者角色系数见 docs/data-model.md。
- 通讯作者覆盖率在排名页披露，当前带标记 152/9,239（1.6%）。2027-01-02 第六十九轮验 OpenCitations Meta（收录 36/40=90.0%、阳性对照命中 1/2，但记录无通讯作者字段、标记 0/40、真值召回 0/3）与 zbMATH Open（收录 0/40、标记 0/40、召回 0/3；正对照证明路线可用），均未过门不批量（见 docs/corresponding-expand69.md）；此前 NDL/IA/OSTI/J-STAGE/OSF/engrXiv/Wikidata/ORCID/BASE/Scilit/出版方落地页/PubMed/DOAJ/CiNii/arXiv/CORE/TechRxiv/Semantic Scholar/DataCite/INSPIRE-HEP/HAL/fatcat/OpenAIRE/Europe PMC/Crossref/Unpaywall 验证见 docs/corresponding-expand68.md 至 expand49。判据不降、不以首位/末位作者冒充，距 80% 仍差约 78.4 个百分点（约 7,240 篇）。
- 待逐 DOI 复核 77 篇（pool72 新增 77 篇；第六十九轮已核清 pool71 156 篇、修正候选 0、Crossref 0 次 429，见 docs/papers-recheck-2027-01-02-round69.md。venue 标签 canonical 为 ESSCIRC），复核状态随数据更新披露。机构归属覆盖 1,807/24,850（7.3%，见 inst-data；本轮 OpenAlex 无 key 逐 DOI 署名采集 +40 人、样本机构非空 40/40，配额口径不明宜注册 key 后低频批量，署名路线理论上限约 66%）。有实质记录学者（论文≥2/有简介/师承端点）16,783 人、简介覆盖 16,321 人（97.2%）、导师端点简介 732/736（99.5%，缺 4 位为本轮新入 EPFL 导师，下轮优先补）、加权 Top1000 h 覆盖 457/1000，本站趣味拟号覆盖实质学者 16,783/16,783 节点，非本人称号。六度实测平均最短路径 5.68 步（400 源点精确 BFS，≤6 步 75.0%）。

## 数据质量
- 别名合并、重名拆分、单位核查持续进行，确证才改、存疑保留披露。
- 排除名单见 data/person_exclusions.csv。
