# 扩批64 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand64.csv`（100 边，列同
`advisor_edges_expand63.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,554 行边，追加后应为
9,654）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
521c28c（Expand63 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–63——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接/
论文题名），evidence_note 逐条引原文并标注导师全名核名依据；合著
不作证据；争议/存疑不入（本批新增争议隐藏 0 条，expand38 的
Rebeiz 争议边仍留置、未补入，见下）。共同指导各边都入并在 note
标注 codirector/co-advised (companion)、不主张唯一导师；
relation_type 全记 phd。

取表说明：expand63「EPFL people 整表余量」8 表（30/30/27/18/18/
8/6/6，合计 143）无子集恰 100，本批新发现整表来源补齐组合：
University of Michigan EECS John P. Hayes 个人页「Former PhD
Students」整表 38 人（University of Southern California 5 人 +
University of Michigan 33 人，页内分节标题明示学位机构，编号
1–38，1978–2023，页脚 Updated March 2025）+ EPFL 余量四表
Serge Vaudenay 30、Esther Amstad 18、Oleg Yazyev 7+1、
Jean-Philippe Brantut 6（合计 62），38+62=恰 100 边；五整表
全取、不拆表凑数。EPFL 四页取时重抓核规模与名单原文，实测与
expand63 记录一致。EPFL 名单年份照页原文记（含 Serge Vaudenay
主名单记 2026 的 1 条 Laurane Marco、Jean-Philippe Brantut
主名单记 2026 的 2 条 Tabea Nelly Clara Bühler、Francesca
Orsi）。EPFL 62 条论文链接全部带编号
（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。共同指导
7 条：EPFL codirector 名单 1 条（Priya Ranjan Baral 2022，
Oleg Yazyev 页 codirector 分节）与 Hayes 页明记 co-advised
6 条（Jia-yi Chen 2006 co-advised with M. P. Flynn、George
Viamontes 2006 与 Smita Krishnaswamy 2008 co-advised with
I. L. Markov、Kenneth M. Zick 2010 co-advised with
J.H. Holland、Dae Young Lee 2012 co-advised with
D.D. Wentzloff、Fang Zhang 2020 co-advised with Y. Shi），
note 均已标注 companion、不主张唯一导师；其中 3 条同论文另一
导师边已在既有边内（George Viamontes→Igor L. Markov、Smita
Krishnaswamy→Igor L. Markov、Dae Young Lee→David D.
Wentzloff 2012），note 已注明 same-thesis 边已存在、合并时挂
同一学生节点；其余 4 条共同指导边的 companion 主导边均不在
既有边内。批内共同指导 0 例。Hayes 页 John P. Shen 论文题名中
β 以 Symbol 字体渲染为 b，note 已还原为 β-networks。

同名身份核查：图内同名节点（graph persons 23,576 条按姓名归一化
精确匹配）学生命中 6 名，全在 Hayes 表：George Viamontes、
Smita Krishnaswamy、Dae Young Lee 为上述同论文既有 stub
节点，合并时挂同一节点；Krishnendu Chakrabarty（1995）图内
有同名节点（数字电路/EDA 论文簇），note 已注明合并前核身份；
Feng Gao（Michigan 2005）与图内既有学生边 Feng Gao→Tomás
Palacios（MIT 2014）判为不同人，note 已锚定论文题名并注明勿
合并；Fang Zhang（Michigan 2020、co-advised with Y. Shi）与
图内同名节点（模拟/混合信号论文 2022–2026）判为不同人，note
已锚定并注明勿直接挂同名节点。EPFL 四表 62 名学生图内同名
节点 0 名。别名候选核查（同首名+同姓、中间名不同）：Yi Lu
（2006，epfl-thesis-3491）与图内 Yi-Chen Lu、Jia-yi Chen
（2006）与图内 Jia Chen 均判为不同人，note 已注明、合并时
新建节点。常见名另有 Simon Fischer（2008，epfl-thesis-4040）、
Gwangbae Choi（2020，epfl-thesis-8258）、Huachuan Du（2019，
epfl-thesis-9778）、Chuen-Ru Li（2023，epfl-thesis-10533）、
Tianyu Yuan（2025，epfl-thesis-11203）、Ran Zhao（2024，
epfl-thesis-10468）、Yifei Guan（2023，epfl-thesis-10286）、
HyungWon Kim（1999）、Sungsoon Cho（2009）、Chien-Chih Yu
（2012）图内无同名节点，note 已锚定论文 DOI/题名并注明勿直接
挂同名节点；Yi Lu、Feng Gao、Fang Zhang、Jia-yi Chen 亦同标
常见名锚定。导师侧：Serge Vaudenay、Esther Amstad、Oleg
Yazyev、Jean-Philippe Brantut、John P. Hayes 图内均无同名
节点、无既有边（导师边/学生边均 0），合并时新建节点。导师
全名核名依据：EPFL 四位以 people 页 og:title/页内原文为准，
John P. Hayes 以 Michigan EECS 个人页 title 与页首标题为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Serge Vaudenay「Past EPFL PhD Students」 | https://people.epfl.ch/serge.vaudenay?lang=en | 30 人（2005–2026） | 30 | expand63 余量整表，本批重抓实测规模一致；无 codirector 名单；Yi Lu、Simon Fischer、Gwangbae Choi 常见名 note 已锚定核身份，Yi Lu 与图内 Yi-Chen Lu 判不同人、note 已注明 |
| EPFL people 页 Esther Amstad「Past EPFL PhD Students」 | https://people.epfl.ch/esther.amstad?lang=en | 18 人（2018–2025） | 18 | expand63 余量整表，本批重抓实测规模一致；无 codirector 名单；Huachuan Du、Chuen-Ru Li、Tianyu Yuan、Ran Zhao 常见名 note 已锚定核身份 |
| EPFL people 页 Oleg Yazyev「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/oleg.yazyev?lang=en | 7 + 1 人（2015–2023） | 8 | expand63 余量整表，本批重抓实测规模一致；Yifei Guan 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion |
| EPFL people 页 Jean-Philippe Brantut「Past EPFL PhD Students」 | https://people.epfl.ch/jean-philippe.brantut?lang=en | 6 人（2022–2026） | 6 | expand63 余量整表，本批重抓实测规模一致；无 codirector 名单 |
| University of Michigan EECS John P. Hayes 页「Former PhD Students」（USC 分节 + Michigan 分节） | https://web.eecs.umich.edu/~jhayes/ | 5 + 33 人（1978–2023） | 38 | 本批新发现整表来源（非 EPFL），编号 1–38 全取；学位机构按页内分节标题记（USC 5、Michigan 33）；co-advised 6 人 note 已标注 companion，其中 3 人同论文另一导师边已在既有边内、note 已注明；Feng Gao、Fang Zhang 与图内同名判不同人，Krishnendu Chakrabarty 合并前核身份，Jia-yi Chen 与图内 Jia Chen 判不同人，HyungWon Kim、Sungsoon Cho、Chien-Chih Yu 常见名 note 已锚定核身份 |

合计入边 100 条（phd 100，其中共同指导名单 7 条、companion
标注 7 条），年份 1978–2026，导师 5 位，学生 100 名（无批内
双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,555 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,555 比主表 9,554 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–63 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Serge Vaudenay、Esther Amstad、Oleg Yazyev、
  Jean-Philippe Brantut、John P. Hayes 均无既有导师边、无既有
  学生边。
- 学生中 4 名已有既有学生边（Feng Gao 为同名不同人，余 3 名为
  同论文另一导师，见取表说明）；其余 96 名无既有学生边。EPFL
  62 条带编号论文 DOI 与既有边 note 重叠 0 例。图内同名核查
  （graph persons 23,576 条按姓名归一化精确匹配）：学生命中
  6 名（3 名同论文既有 stub 节点合并挂同一节点、1 名合并前
  核身份、2 名判不同人）；别名候选 2 例（Yi Lu vs Yi-Chen Lu、
  Jia-yi Chen vs Jia Chen，均判不同人、note 已注明）。

## 抽检说明

- 五页 curl 抓取 HTTP 200（EPFL 四页 43,139 / 38,690 / 54,145 /
  43,683 字节，Hayes 页 32,998 字节），导师全名与名单逐人核对
  （Serge Vaudenay 30+0、Esther Amstad 18+0、Oleg Yazyev
  7+1、Jean-Philippe Brantut 6+0、John P. Hayes USC 5 +
  Michigan 33），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目（姓名+年份）与论文 DOI 链接/题名在对应
  页原文对应分区（主导/codirector、USC/Michigan 分节）逐字
  命中、导师全名在页 og:title/title 命中、codirector/co-advised
  标注与页上名单分区/原文标记 100/100 一致、五整表全覆盖无
  缺漏无多余、列名与 expand63 一致、与既有边重叠 0、内部重复
  对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率自查：
  100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（本批取四表后更新，规模为本批重抓实测，
  主导+codirector）**：Nicolai Cramer 30+0、Henrik M. Rønnow
  25+2、Fabrizio Carbone 15+3、Lenka Zdeborová 6+0（合计 81
  边）。注意：此 4 表无子集恰 100，下一轮仍须新发现整表来源
  补齐组合（如取全部 81 需外源整表恰 19 边；或 EPFL 子集
  75/63/57 等 + 外源整表 25/37/43 边），不得拆表凑数。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批
  口径。余量表同名预核（本批抓页顺带核，取时重核）：Henrik M.
  Rønnow 表 Arash Alahgholipour Omrani（2013，
  epfl-thesis-5682）同论文 Andras Kis 边、Lin Yang（2017，
  epfl-thesis-7547）同论文 László Forró 边已在既有边内
  （companion、挂同一节点），Shuang Wang 图内有同名节点；
  Nicolai Cramer 表 Sung Hwan Park、Yang Sun 图内有同名节点；
  Fabrizio Carbone 表 Hui-Yuan Daniel Chen 与图内 Hui Chen
  为别名候选。四位导师图内均无同名节点、无既有边。
  已入边勿重取：expand63 清单所列各导师，及本批 Serge
  Vaudenay、Esther Amstad、Oleg Yazyev、Jean-Philippe
  Brantut、John P. Hayes。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。
- **新发现候选整表（未入本批，供下轮组合）**：Emmanuel Boutillon
  （Université Bretagne Sud / Lab-STICC）个人页「Former
  PhD-Students」整表 23 人
  （http://www-labsticc.univ-ubs.fr/~boutillon/anglais.html，
  本批抓页实测 23 条）；本批组合用不上（23 与 EPFL 余量 8 表
  任一子集均不凑 100），且该页多条记共同指导机构、个别条目
  年份/学位机构须逐条另核，取时重抓核规模与措辞后再用。

## Magpie 使用

未用 Magpie：外源整表经公开搜索发现后逐页亲自核措辞已达标，
事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
