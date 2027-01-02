# 扩批63 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand63.csv`（100 边，列同
`advisor_edges_expand62.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,454 行边，追加后应为
9,554）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
df23669（Expand62）；并行批次文件未触碰。

口径：沿用 expand7–62——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand62「EPFL people 整表余量」恰 100 四表组合示例
（取时重抓四页核规模与名单原文，实测与 expand62 记录一致：Xile Hu
31+0=31 边、Dimitri Van De Ville 22+5=27 边、Patrick Thiran
16+7=23 边、Denis Gillet 18+1=19 边，合计恰 100 边）；四整表全取、
不拆表凑数。四页同源同口径（people.epfl.ch，Past EPFL PhD Students
名单带论文 DOI 链接）；codirector 名单按先例入边并在 note 标注
codirector/companion、不主张唯一导师。四位导师全名以 people 页
og:title/页内原文为准。名单年份照页原文记（含 Xile Hu 主名单记 2026
的 3 条、Dimitri Van De Ville 主名单记 2026 的 3 条、Denis Gillet
主名单记 2026 的 1 条）。本批 100 条论文链接全部带编号
（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。codirector
名单 13 条（Dimitri Van De Ville 5、Patrick Thiran 7、Denis Gillet
1）note 已标注 companion、不主张唯一导师；其中 4 条 codirector 边
（Florence Bénézit 2009、Frédéric Worm 2006、Runwei Zhang 2015、
Steven Adriaan Roelofsen 2017）同论文另一导师边（分别为 Martin
Vetterli、Paolo Ienne、Martin Vetterli、Alcherio Martinoli）已在
既有边内，note 已注明 same-thesis 边已存在、合并时挂同一学生节点；
其余 9 条 codirector 边的 companion 主导边均不在既有边内。另主名单
2 条（Denisa Gabriela Ghita 2012、Farid Movahedi Naini 2014）同
论文另一导师边（Katerina Argyraki、Martin Vetterli）已在既有边内，
note 同样注明 same-thesis、挂同一学生节点，不主张唯一导师。批内
共同指导 0 例。

同名身份核查：图内同名节点（graph persons 23,424 条按姓名归一化
精确匹配）学生命中 6 名，即上述同论文既有边 6 名（Denisa Gabriela
Ghita、Farid Movahedi Naini、Florence Bénézit、Frédéric Worm、
Runwei Zhang、Steven Adriaan Roelofsen，均为同论文 stub 节点，
合并时挂同一节点）；其余 94 名无图内同名节点。别名候选核查（同
首名+同姓、中间名不同）：David Nguyen（2019，epfl-thesis-9094，
Dimitri Van De Ville codirector 名单）与图内 David Tong Nguyen
（UC Berkeley、导师 John F. Canny、2008 年）判为不同人，note 已
注明、合并时新建节点。常见名另有 Lichen Bai（2021，
epfl-thesis-8229）、Miyeon Chang（2026，epfl-thesis-11569）、
Runze Mao（2020，epfl-thesis-8067）、Weiyan Ni（2021，
epfl-thesis-8710）、Yeonji Oh（2015，epfl-thesis-6732）、Peng Ren
（2012，epfl-thesis-5567）、Weijin Wang（2025，epfl-thesis-11351）、
Xingyu Wu（2023，epfl-thesis-10060）、Xiangli Yi（2021，
epfl-thesis-9062）、Zhiwei Huang（2026，epfl-thesis-11313）、
Ping-Keng Jao（2020，epfl-thesis-7696）、Xuan Hung Nguyen（2008，
epfl-thesis-4043）、Na Li（2015，epfl-thesis-6315）图内无同名节点，
note 已锚定论文 DOI 并注明勿直接挂同名节点；David Nguyen 与
Runwei Zhang 亦同标常见名锚定。导师侧：Xile Hu、Dimitri Van De
Ville、Patrick Thiran、Denis Gillet 图内均无同名节点、无既有边
（导师边/学生边均 0），合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Xile Hu「Past EPFL PhD Students」 | https://people.epfl.ch/xile.hu?lang=en | 31 人（2011–2026） | 31 | expand62 余量整表，本批重抓实测规模一致；无 codirector 名单；Lichen Bai、Miyeon Chang、Runze Mao、Weiyan Ni、Yeonji Oh、Peng Ren、Weijin Wang、Xingyu Wu、Xiangli Yi 常见名 note 已锚定核身份 |
| EPFL people 页 Dimitri Van De Ville「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/dimitri.vandeville?lang=en | 22 + 5 人（2011–2026） | 27 | expand62 余量整表，本批重抓实测规模一致；Zhiwei Huang、Ping-Keng Jao、David Nguyen 常见名 note 已锚定核身份，David Nguyen 与图内 David Tong Nguyen 判不同人、note 已注明；codirector 5 人 note 已标注 companion |
| EPFL people 页 Patrick Thiran「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/patrick.thiran?lang=en | 16 + 7 人（2000–2023） | 23 | expand62 余量整表，本批重抓实测规模一致；Xuan Hung Nguyen、Runwei Zhang 常见名 note 已锚定核身份；主名单 Denisa Gabriela Ghita、Farid Movahedi Naini 与 codirector Florence Bénézit、Frédéric Worm、Runwei Zhang 同论文另一导师边已在既有边内，note 已注明；codirector 7 人 note 已标注 companion |
| EPFL people 页 Denis Gillet「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/denis.gillet?lang=en | 18 + 1 人（2002–2026） | 19 | expand62 余量整表，本批重抓实测规模一致；Na Li 常见名 note 已锚定核身份；codirector Steven Adriaan Roelofsen 同论文 Alcherio Martinoli 边已在既有边内，note 已注明 companion |

合计入边 100 条（phd 100，其中 codirector 名单 13 条、companion
标注 13 条），年份 2000–2026，导师 4 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,455 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,455 比主表 9,454 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–62 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Xile Hu、Dimitri Van De Ville、Patrick Thiran、
  Denis Gillet 均无既有导师边、无既有学生边。
- 学生中 6 名已有既有学生边（同论文另一导师，见取表说明）；其余
  94 名无既有学生边。100 条带编号论文 DOI 与既有边 note 重叠 6 例
  （即上述同论文 6 条，note 已注明）。图内同名核查（graph persons
  23,424 条按姓名归一化精确匹配）：学生命中 6 名（均为同论文既有
  stub 节点、合并挂同一节点）；别名候选 1 例（David Nguyen vs
  David Tong Nguyen，判不同人、note 已注明）。

## 抽检说明

- EPFL 四页 curl 抓取 HTTP 200（40,195 / 40,013 / 45,375 / 39,549
  字节），导师全名与名单逐人核对（Xile Hu 31+0、Dimitri Van De
  Ville 22+5、Patrick Thiran 16+7、Denis Gillet 18+1），原始抓页
  存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页 og:title 命中、codirector 标注与页上名单
  分区位置 100/100 一致、四整表全覆盖无缺漏无多余、与既有边重叠
  0、内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（沿 expand62 本批已取四表后更新，规模为
  expand62 记录、取时重抓核规模，主导+codirector）**：
  Serge Vaudenay 30+0、Nicolai Cramer 30+0、Henrik M. Rønnow
  25+2、Esther Amstad 18+0、Fabrizio Carbone 15+3、Oleg Yazyev
  7+1、Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0（合计 143
  边）。注意：此 8 表规模（30/30/27/18/18/8/6/6）无任一子集恰
  100，下一轮须新发现整表来源补齐组合（或与 EPFL 外整表拼恰
  100），不得拆表凑数。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  已入边勿重取：expand62 清单所列各导师，及本批 Xile Hu、Dimitri
  Van De Ville、Patrick Thiran、Denis Gillet。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand62 余量整表组合（四整表恰 100）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
