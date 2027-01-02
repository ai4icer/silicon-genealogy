# 扩批69 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand69.csv`（100 边，列同
`advisor_edges_expand68.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 10,054 行边，追加后应为
10,154）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
c527d06（Expand68 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–68——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。

取表说明：expand68 已知余量六表（Rufer 34、Cherkaoui 20、Mondada
17、Bouri 12、Boutillon 23、Chong 39）子集凑不出恰 100，本批新查核
EPFL people 整表两张补充候选池：Murat Kunt 46+1=47、Marc Ilegems
15+1=16（另查核 Michel Declercq 21+5=26 入余量，见下）。组合取
Murat Kunt 47 + Rachid Cherkaoui 20（11+9）+ Francesco Mondada 17
（16+1）+ Marc Ilegems 16（15+1）= 恰 100 边；四整表全取、不拆表
凑数，本批重抓实测规模与 expand68 记录一致（Cherkaoui、Mondada），
新表 Kunt、Ilegems 为本批首次查核实测。EPFL 名单年份照页原文记
（含记 2026 的 1 条：Jérôme Brender）。100 条论文链接中 77 条带编号
（dx.doi.org/10.5075/epfl-thesis-*）、23 条链接无编号
（…/epfl-thesis-，Kunt 表 17 条、Ilegems 表 6 条），note 均照页
原文记录并注明无编号。共同指导 codirector 名单 12 条（Murat Kunt
页 1 条：Alexandre Alahi 2011；Rachid Cherkaoui 页 9 条：Laurent
Fabre 2013、Elvira Kägi-Kolisnychenko 2009、Theodoros Kyriakidis
2015、Gaspard Lugrin 2016、Ira Nagel 2013、Mostafa Nick 2016、
Marco Pignati 2017、Elena Vdovina Beck 2007、Ji Hyun Yi 2023；
Francesco Mondada 页 1 条：Julia Fink 2014；Marc Ilegems 页 1 条：
Julien Dorsaz 2006），note 均已标注 companion、不主张唯一导师。
批内同论文双边 0 例。同论文另一导师边已在既有边内 10 条：
Alexandre Alahi（2011，epfl-thesis-5070，既有 Pierre Vandergheynst
边）、Maryam Bahramipanah（2016，epfl-thesis-7070）、Francesco
Gerini（2024，epfl-thesis-10437）、Lorenzo Zanni（2017，
epfl-thesis-7665）、Mostafa Nick（2016，epfl-thesis-7008）、Marco
Pignati（2017，epfl-thesis-7724）、Ji Hyun Yi（2023，
epfl-thesis-9487）（以上 6 条既有 Mario Paolone 边）、Laurent Fabre
（2013，epfl-thesis-5842）、Theodoros Kyriakidis（2015，
epfl-thesis-6613）、Ira Nagel（2013，epfl-thesis-5629）（以上 3 条
既有 Maher Kayal 边），note 已注明 same-thesis 边已存在、合并时挂
同一学生节点。

同名身份核查：图内同名节点（graph persons 24,560 条按姓名归一化
精确匹配）学生命中 12 名：上述 10 名为同论文既有 stub 节点，合并
时挂同一节点；Pascal Frossard（Kunt 表 2001，epfl-thesis-2322）
图内为 stub 节点且已作 42 名 EPFL 学生之导师，合并时挂同一节点；
Marco Mattavelli（Kunt 表 1997，论文链接无编号）图内有同名节点
（TBioCAS 2022–2023 论文 2 篇），与本 EPFL 论文作者是否同一人未
核实，note 已锚定 EPFL people 页名单并注明身份核实前勿合并
（不判同、不判异）。别名候选核查（同首名+同姓、中间名不同）：
0 例。常见名另有 Stefan Fischer（1997，链接无编号）、Chuang Gu
（1995，链接无编号）、Frédéric Jordan（1999，epfl-thesis-1972）、
Philippe Schmid（1999，epfl-thesis-2045）、Stefan Winkler（2001，
epfl-thesis-2313）、Ji Hyun Yi（2023，epfl-thesis-9487）、Julia
Fink（2014，epfl-thesis-6329）、Marcel Brunner（2000，
epfl-thesis-2290）、Christian Dill（1999，epfl-thesis-1923）、
Daniel Ochoa（2001，epfl-thesis-2332）图内无同名节点（Ji Hyun Yi
为上述同论文 stub），note 已锚定论文 DOI/名单并注明勿直接挂同名
节点；Marco Mattavelli 亦同标锚定。导师侧：Murat Kunt、Rachid
Cherkaoui、Francesco Mondada、Marc Ilegems 图内均无同名节点、无
既有边（导师边/学生边均 0），合并时新建节点。导师全名核名依据：
四位均以 people 页 og:title/页内原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Murat Kunt「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/murat.kunt?lang=en | 46 + 1 人（1994–2011） | 47 | 本批新查核整表；17 条论文链接无编号，note 已照录注明；Marco Mattavelli 同名身份未核实、Stefan Fischer、Chuang Gu、Frédéric Jordan、Philippe Schmid、Stefan Winkler 常见名 note 已锚定核身份；Pascal Frossard 挂图内既有 stub 节点 |
| EPFL people 页 Rachid Cherkaoui「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/rachid.cherkaoui?lang=en | 11 + 9 人（2007–2024） | 20 | expand68 余量整表，本批重抓实测规模一致；9 条同论文另一导师边已在既有边内（Mario Paolone 6 条、Maher Kayal 3 条），note 已注明；Ji Hyun Yi 常见名 note 已锚定核身份 |
| EPFL people 页 Francesco Mondada「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/francesco.mondada?lang=en | 16 + 1 人（2010–2026） | 17 | expand68 余量整表，本批重抓实测规模一致；Julia Fink 常见名 note 已锚定核身份 |
| EPFL people 页 Marc Ilegems「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/marc.ilegems?lang=en | 15 + 1 人（1995–2006） | 16 | 本批新查核整表；6 条论文链接无编号，note 已照录注明；Marcel Brunner、Christian Dill、Daniel Ochoa 常见名 note 已锚定核身份 |

合计入边 100 条（phd 100，其中共同指导 codirector 名单 12 条、
companion 标注 12 条），年份 1994–2026，导师 4 位，学生 100 名
（批内双边 0 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 10,055 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 10,055 比主表 10,054 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–68 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Murat Kunt、Rachid Cherkaoui、Francesco Mondada、
  Marc Ilegems 均无既有导师边、无既有学生边。
- 学生中 10 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 90 名无既有学生边。77 条带编号论文 DOI 与既有边 note
  重叠 10 例（即上述 10 条同论文边），批内同论文双边 0 例。图内
  同名核查（graph persons 24,560 条按姓名归一化精确匹配）：学生
  命中 12 名（10 名同论文既有 stub 节点合并挂同一节点、1 名
  Pascal Frossard 既有 stub 导师节点合并挂同一节点、1 名同名身份
  未核实）；别名候选 0 例。端点入图：学生端 12/100 条边命中图内
  同名节点（其中 11 条应挂同一节点、1 条同名身份未核实应先核身份
  再决定挂接/新建），导师端 0/4 入图、合并时新建。

## 抽检说明

- 四页 curl 抓取 HTTP 200（Murat Kunt 37,330、Rachid Cherkaoui
  35,645、Francesco Mondada 51,805、Marc Ilegems 51,784 字节），
  导师全名与名单逐人核对（46+1、11+9、16+1、15+1），原始抓页存
  私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目（姓名+年份）与论文 DOI 链接在对应页原文
  对应分区（主导/codirector）逐字命中、导师全名在页 og:title
  命中、codirector 标注与页上名单分区 100/100 一致、四整表全
  覆盖无缺漏无多余、列名与 expand68 一致、与既有边重叠 0、
  内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（本批重抓实测，主导+codirector，均主表
  无其导师边）**：Alfred Rufer 34+0
  （https://people.epfl.ch/alfred.rufer?lang=en）、Mohamed Bouri
  3+9（https://people.epfl.ch/mohamed.bouri?lang=en）、Michel
  Declercq 21+5（https://people.epfl.ch/michel.declercq?lang=en，
  本批新查核）。查核已入边勿重取：Dario Floreano（43+0 已全在
  主表）、Romain Fleury（7+1 已全在主表，本批复核确认），及
  expand68 清单所列各导师与本批四位。Berkeley EECS Faculty 整表
  索引余 5 张学生边已全部在既有边（见 expand43），勿重取。
- **候选整表（未入本批，供下轮组合，沿 expand65–68 记录，本批
  重抓 HTTP 200 且整表条目数实测一致）**：Emmanuel Boutillon
  （Université Bretagne Sud / Lab-STICC）个人页「Former
  PhD-Students」整表 23 人
  （http://www-labsticc.univ-ubs.fr/~boutillon/anglais.html，
  多条记共同指导机构、个别条目年份/学位机构须逐条另核，其中
  Camille Monire 一条页上未记年份）；Edwin K. P. Chong（Colorado
  State University）页「Past PhD Students」整表 39 人
  （https://www.engr.colostate.edu/~echong/gradstudents.shtml，
  其中 Sanjiv Bavishi 一条未记 PhD 年份、取时须另核，Bowen Li
  记 Ph.D. November 2026）。取时重抓核规模与措辞后再用。
- **下轮恰 100 组合提示**：已知余量整表规模为 Rufer 34、Bouri
  12、Declercq 26、Boutillon 23、Chong 39，其中 Bouri 12 +
  Declercq 26 + Boutillon 23 + Chong 39 = 恰 100（本批已穷举
  核对，为余量五表唯一恰 100 子集），但 Boutillon、Chong 两表
  含年份/学位机构待逐条另核条目（见上），取时须先核清再入；
  若核后规模变化或条目存疑，不得拆表凑数，须再新查核整表补充
  候选池后重新组合。

## Magpie 使用

未用 Magpie：新整表经公开搜索定位后逐页亲自核措辞已达标，事实
逐页核、模型线索不作证据，故无需 research 组找线索（实际模型/
token：无）。
