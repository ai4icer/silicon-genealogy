# 扩批70 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand70.csv`（100 边，列同
`advisor_edges_expand69.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 10,154 行边，追加后应为
10,254）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
f21383b（Expand69 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–69——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。
页上未记年份/学位机构的条目留空不猜（本批年份留空 2 条、机构留空
10 条，逐条理由见下）。

取表说明：本批采用 expand69 文档预留的恰 100 组合——Mohamed Bouri
12（3+9）+ Michel Declercq 26（21+5）+ Emmanuel Boutillon 23 +
Edwin K. P. Chong 39 = 恰 100 边；四整表全取、不拆表凑数，本批重抓
实测规模与 expand68/69 记录一致。EPFL 两表 38 条论文链接中 33 条带
编号（dx.doi.org/10.5075/epfl-thesis-*）、5 条链接无编号
（…/epfl-thesis-，均在 Declercq 表），note 均照页原文记录并注明
无编号。共同指导 21 条（Bouri codirector 名单 9 条、Declercq
codirector 名单 5 条、Boutillon 页明记联合指导机构/导师 7 条：
Joseph Jabour、Titouan Gendron、Kassem Saied、Vinh Hoang Son Le、
Aswhani Singh、Haisheng Liu、Camille Monière），note 均已标注
companion、不主张唯一导师。批内同论文双边 0 例。同论文另一导师边
已在既有边内 16 条：Ali Reza Manzoori（2024，epfl-thesis-10359）、
Zeynep Özge Orhan（2025，epfl-thesis-11153）、Romain Baud（2020，
epfl-thesis-7255）（以上 3 条既有 Auke Ijspeert 边）、Elahe Abdi
（2017，epfl-thesis-7343）、Jeremy Olivier（2016，
epfl-thesis-6947）、Amalric Louis Ortlieb（2019，
epfl-thesis-9104）、Tristan Hubert Vouga（2019，epfl-thesis-9823）
（以上 4 条既有 Hannes Bleuler 边）、Yogesh Singh Chauhan（2007，
epfl-thesis-3915，既有 Mihai Adrian Ionescu 边）、Guillaume Ding
（2009，epfl-thesis-4294）、Imre Kovacs（2009，epfl-thesis-4420）、
Nicolas Pillin（2010，epfl-thesis-4616）、Kanber Mithat Silay
（2012，epfl-thesis-5286）、Prakash Thoppay Egambaram（2010，
epfl-thesis-4822）（以上 5 条既有 Catherine Dehollain 边）、
Dominique Python（2002）、Matthias Bucher（2000）、Manfred
Punzenberger（2000）（以上 3 条既有 Christian Enz 边），note 已
注明 same-thesis 边已存在、合并时挂同一学生节点。

年份/机构口径：Boutillon 表 3 条记起止期间（Jabour
01/11/2020–14/12/2023、Gendron 01/01/2019–31/05/2022、Saied
01/09/2018–24/03/2022），degree_year 取结束年并在 note 注明；
Camille Monière 一条页上未记年份，年份留空（姓名按页 ISO-8859-1
原文作 Monière，expand69 记录作 Monire 系编码误读，本批更正）。
Chong 表 Sanjiv Bavishi 一条未记 PhD 年份（列于 1998 年 3 月与
2000 年 4 月条目之间），年份与机构均留空不推断；Bowen Li 记
Ph.D. November 2026，照页原文记 2026。学位机构：EPFL 两表记
École Polytechnique Fédérale de Lausanne；Boutillon 表无联合机构
的 14 条记 Université de Bretagne Sud（页自述 2000 年 9 月起任该校
教授），明记联合指导机构的 7 条与 1999/2000 年过渡期 2 条
（Olivier Gay-Bellile、Luis Gonzalez）机构留空并在 note 说明，
企业伙伴条目（NXP、RUBISOFT、Turbo-Concept）仍记该校并注明；
Chong 表按导师官方简历（Purdue ECE 1991 年 8 月–2001 年 8 月、
Colorado State University 2001 年 8 月起，简历页 URL 已写入每条
note）分记 Purdue University 7 条（1996–2001 年 7 月）与 Colorado
State University 31 条（2002–2026）。Chong 表学生名去掉页上括号
昵称（如 Xin ("Mandy") Liu 记 Xin Liu），note 引页上原形。

同名身份核查：图内同名节点（graph persons 24,850 条按姓名归一化
精确匹配）学生命中 22 名：上述 16 名为同论文既有节点（15 名 stub
节点、Yogesh Singh Chauhan 为图内既有学者节点），合并时挂同一
节点；Haisheng Liu、Junshan Zhang、Xin Liu、Hua Li、Zhi Zhang、
Yang Zhang 6 名图内同名节点与本批学生是否同一人未核实，note 已
锚定整表名单并注明身份核实前勿合并（不判同、不判异）。别名候选
核查（同首名+同姓、中间名不同）：图内另有 Yogesh S Chauhan 节点
与 Yogesh Singh Chauhan 疑似同一人，合并时先核身份再决定是否并
节点（本批边挂 Yogesh Singh Chauhan 节点）；其余命中（I-Jeng Wang、
Jung-Min Park、Dong-Won Shin）系连字符名拆分造成的首词相同，
非真实别名候选。导师侧：Mohamed Bouri、Michel Declercq、Emmanuel
Boutillon、Edwin K. P. Chong 图内均无同名节点、无既有边（导师边/
学生边均 0），合并时新建节点。导师全名核名依据：EPFL 两位以
people 页 og:title/页内原文为准，Boutillon、Chong 以个人页标题/
页内原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Mohamed Bouri「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/mohamed.bouri?lang=en | 3 + 9 人（2009–2025） | 12 | expand68/69 余量整表，本批重抓实测规模一致；7 条同论文另一导师边已在既有边内（Auke Ijspeert 3 条、Hannes Bleuler 4 条），note 已注明 |
| EPFL people 页 Michel Declercq「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/michel.declercq?lang=en | 21 + 5 人（1995–2012） | 26 | expand69 查核余量整表，本批重抓实测规模一致；5 条论文链接无编号，note 已照录注明；9 条同论文另一导师边已在既有边内（Mihai Adrian Ionescu 1 条、Catherine Dehollain 5 条、Christian Enz 3 条），note 已注明 |
| Emmanuel Boutillon 个人页「Former PhD-Students」 | http://www-labsticc.univ-ubs.fr/~boutillon/anglais.html | 23 人（1999–2023，另 1 人未记年份） | 23 | expand65–69 候选整表，本批重抓实测规模一致；联合指导 7 条、企业伙伴 3 条、期间记年 3 条、未记年份 1 条，口径见上；Haisheng Liu 同名身份未核实，note 已锚定核身份 |
| Edwin K. P. Chong 个人页「Past PhD Students」 | https://www.engr.colostate.edu/~echong/gradstudents.shtml | 39 人（1996–2026，另 1 人未记年份） | 39 | expand65–69 候选整表，本批重抓实测规模一致；学位机构按官方简历分 Purdue/CSU（简历页 https://www.engr.colostate.edu/~echong/bio.shtml 本批抓取核对）；Sanjiv Bavishi 未记年份留空；Junshan Zhang、Xin Liu、Hua Li、Zhi Zhang、Yang Zhang 同名身份未核实，note 已锚定核身份 |

合计入边 100 条（phd 100，其中共同指导 codirector/companion 标注
21 条），年份 1995–2026（另 2 条未记年份），导师 4 位，学生 100 名
（批内双边 0 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 10,155 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 10,155 比主表 10,154 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–69 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Mohamed Bouri、Michel Declercq、Emmanuel Boutillon、
  Edwin K. P. Chong 均无既有导师边、无既有学生边。
- 学生中 16 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 84 名无既有学生边。33 条带编号论文 DOI 与既有边 note
  重叠 13 例（即上述 16 条同论文边中带编号链接的 13 条），批内同
  论文双边 0 例。图内同名核查（graph persons 24,850 条按姓名归一化
  精确匹配）：学生命中 22 名（16 名同论文既有节点合并挂同一节点、
  6 名同名身份未核实）；别名候选 1 例（Yogesh S Chauhan，见上）。
  端点入图：学生端 22/100 条边命中图内同名节点（其中 16 条应挂
  同一节点、6 条同名身份未核实应先核身份再决定挂接/新建），导师端
  0/4 入图、合并时新建。

## 抽检说明

- 四页 curl 抓取 HTTP 200（Mohamed Bouri 46,612、Michel Declercq
  32,750、Boutillon 14,904、Chong 7,009 字节；Chong 简历页另抓
  6,540 字节核机构分界），导师全名与名单逐人核对（3+9、21+5、23、
  39），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目原文在对应页逐字命中（EPFL 条目含论文 DOI
  链接、Boutillon/Chong 条目含姓名+日期+论文题名/学位注记）、
  codirector 标注与页上名单分区/联合注记 21/21 一致、四整表全覆盖
  无缺漏无多余、列名与 expand69 一致、与既有边重叠 0、内部重复对
  0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率自查：100/100
  无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（本批重抓实测，主导+codirector，均主表
  无其导师边）**：Alfred Rufer 34+0
  （https://people.epfl.ch/alfred.rufer?lang=en）。expand68/69 已知
  余量至此只剩 Rufer 一张（34 条），凑不出恰 100；下轮须新查核
  整表补充候选池（EPFL 其他教授 people 页或校外整表）后重新组合，
  不得拆表凑数。查核已入边勿重取：expand69 清单所列各导师与本批
  四位。Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边
  （见 expand43），勿重取。

## Magpie 使用

未用 Magpie：四整表为 expand69 已定位的预留组合，逐页亲自核措辞
已达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
