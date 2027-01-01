# 扩批62 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand62.csv`（100 边，列同
`advisor_edges_expand61.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,354 行边，追加后应为
9,454）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
5a70e56（Expand61）；并行批次文件未触碰。

口径：沿用 expand7–61——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand61「EPFL people 整表余量」五表组合（取时重抓五页
核规模与名单原文，实测与 expand61 记录一致：Romain Fleury 7+1=8 边、
Andras Kis 23+1=24 边、Francesco Stellacci 27+1=28 边、Kevin
Sivula 23+5=28 边、Vincenzo Savona 12+0=12 边，合计恰 100 边）；
五整表全取、不拆表凑数。选表优先 IC 相关方向：Fleury 为 RF/电磁
超表面方向、Kis 为纳米电子器件方向。五页同源同口径（people.epfl.ch，
Past EPFL PhD Students 名单带论文 DOI 链接）；codirector 名单按先例
入边并在 note 标注 codirector/companion、不主张唯一导师。五位导师
全名以 people 页 og:title/页内原文为准。名单年份照页原文记（含 Kis
主名单记 2026 的 1 条、Stellacci 主名单记 2026 的 1 条、Sivula 主
名单记 2026 的 3 条、Savona 主名单记 2026 的 1 条）。本批 100 条
论文链接全部带编号（dx.doi.org/10.5075/epfl-thesis-*），无无编号
链接。codirector 名单 8 条（Fleury 1、Kis 1、Stellacci 1、Sivula
5）note 已标注 companion、不主张唯一导师；其中 Sivula 的 5 条
codirector 边（Jérémie Minh-Châu Brillet 2012、Maurin Cornuz 2013、
Ludmilla Steier 2016、Marcel Roland Schreier 2017、Meng Xia 2024）
同论文主导边（Michael Graetzel，expand61 入图）已在既有边内，note
已注明 companion 主导边已存在；其余 3 条 codirector 边的 companion
主导边均不在既有边内。批内共同指导 0 例。

同名身份核查：图内同名节点（graph persons 23,213 条按姓名归一化
精确匹配）学生命中 8 名：上述 Sivula codirector 5 名（已是 Graetzel
主导边节点，合并时挂同一节点）；Zhe Zhang（2024，epfl-thesis-10469）
图内同名节点为 UCSD、导师 Gabriel Rebeiz、2021 年的另一人，判为
不同人，note 已注明、合并时新建节点；Zhenyu Wang（2024，
epfl-thesis-10608）与 Dan Zhang（2023，epfl-thesis-10560）图内各有
同名节点（分别 2 篇 2025–2026、2 篇 2019–2020），与本批 EPFL 论文
作者是否同一人未证实，note 已锚定论文 DOI 并注明勿直接挂同名节点。
别名候选核查（同首名+同姓、中间名不同）：Ming-Wei Chen（2017，
epfl-thesis-7735）与图内 Ming-Shuan Chen、Ming-Jeh Chen 中间名不同、
判为不同人，note 已注明、合并时新建节点。常见名另有 Zhi Luo（2018，
epfl-thesis-8181）、Ting Mao（2024，epfl-thesis-10553）、Ding Ren
（2026，epfl-thesis-12065）、Heyun Wang（2024，epfl-thesis-11131）、
Yong Zhu（2023，epfl-thesis-10366）、Yongpeng Liu（2021，
epfl-thesis-8554）、Xiaoyun Yu（2017，epfl-thesis-7609）、YeonJu Kim
（2023，epfl-thesis-10636）、Yanfei Zhao（2022，epfl-thesis-9648）、
Marie Müller（2017，epfl-thesis-7906）、Maria Ricci（2015，
epfl-thesis-6568）图内无同名节点，note 已锚定论文 DOI 并注明勿直接
挂同名节点。其余学生无图内同名节点。导师侧：Andras Kis 图内有同名
节点、且已有既有学生边（导师 László Forró，2003），合并时挂同一
节点；Romain Fleury、Francesco Stellacci、Kevin Sivula、Vincenzo
Savona 图内均无同名节点、无既有边（导师边/学生边均 0），合并时
新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Romain Fleury「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/romain.fleury?lang=en | 7 + 1 人（2021–2025） | 8 | expand61 余量整表，本批重抓实测规模一致；RF/电磁方向；名单逐人带 EPFL 论文 DOI 链接；Zhe Zhang 与图内同名节点判不同人、note 已注明；codirector 1 人 note 已标注 companion |
| EPFL people 页 Andras Kis「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/andras.kis?lang=en | 23 + 1 人（2012–2026） | 24 | expand61 余量整表，本批重抓实测规模一致；纳米电子器件方向；Ming-Wei Chen 别名候选 note 已注明不同人，Zhenyu Wang、Yanfei Zhao 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion；导师本人已有既有学生边（László Forró） |
| EPFL people 页 Francesco Stellacci「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/francesco.stellacci?lang=en | 27 + 1 人（2013–2026） | 28 | expand61 余量整表，本批重抓实测规模一致；Zhi Luo、Ting Mao、Ding Ren、Heyun Wang、Yong Zhu、Marie Müller、Maria Ricci 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion |
| EPFL people 页 Kevin Sivula「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/kevin.sivula?lang=en | 23 + 5 人（2012–2026） | 28 | expand61 余量整表，本批重抓实测规模一致；Dan Zhang、Yongpeng Liu、Xiaoyun Yu、YeonJu Kim 常见名 note 已锚定核身份；codirector 5 人 note 已标注 companion 且同论文 Graetzel 主导边已在既有边内 |
| EPFL people 页 Vincenzo Savona「Past EPFL PhD Students」 | https://people.epfl.ch/vincenzo.savona?lang=en | 12 人（2007–2026） | 12 | expand61 余量整表，本批重抓实测规模一致；无 codirector 名单 |

合计入边 100 条（phd 100，其中 codirector 名单 8 条、companion
标注 8 条），年份 2007–2026，导师 5 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,355 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,355 比主表 9,354 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60/61 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Romain Fleury、Francesco Stellacci、Kevin Sivula、
  Vincenzo Savona 均无既有导师边、无既有学生边；Andras Kis 无既有
  导师边、有 1 条既有学生边（László Forró）。
- 学生中 6 名已有既有学生边：Sivula codirector 5 名（主导边均为
  Michael Graetzel，同论文）与 Zhe Zhang（既有边为 UCSD 的另一同名
  人，见同名核查）；其余 94 名无既有学生边。100 条带编号论文 DOI
  与既有边 note 重叠 5 例（即 Sivula codirector 5 条同论文主导边，
  note 已注明）。图内同名核查（graph persons 23,213 条按姓名归一化
  精确匹配）：学生命中 8 名（5 名 companion 既有节点、1 名判不同人、
  2 名身份未证实）；别名候选 1 例（Ming-Wei Chen，判不同人、note
  已注明）。

## 抽检说明

- EPFL 五页 curl 抓取 HTTP 200（41,237 / 42,759 / 43,606 / 37,764 /
  35,351 字节），导师全名与名单逐人核对（Fleury 7+1、Kis 23+1、
  Stellacci 27+1、Sivula 23+5、Savona 12+0），原始抓页存私有工作
  目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页 og:title 命中、codirector 标注与页上名单
  分区位置 100/100 一致、五整表全覆盖无缺漏无多余、与既有边重叠
  0、内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（沿 expand61 本批已取五表后更新，规模为
  expand61 记录、取时重抓核规模，主导+codirector；下列均已与既有边
  查重、整表重复边 0 条）**：
  Xile Hu 31+0、Serge Vaudenay 30+0、Nicolai Cramer 30+0、
  Dimitri Van De Ville 22+5、Henrik M. Rønnow 25+2、Patrick Thiran
  16+7、Esther Amstad 18+0、Denis Gillet 18+1、Fabrizio Carbone
  15+3、Oleg Yazyev 7+1、Jean-Philippe Brantut 6+0、Lenka
  Zdeborová 6+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Xile Hu 31 + Dimitri Van
  De Ville 27 + Patrick Thiran 23 + Denis Gillet 19（四表）；Xile
  Hu 31 + Dimitri Van De Ville 27 + Esther Amstad 18 + Fabrizio
  Carbone 18 + Jean-Philippe Brantut 6（五表）。
  已入边勿重取：expand61 清单所列各导师，及本批 Romain Fleury、
  Andras Kis、Francesco Stellacci、Kevin Sivula、Vincenzo Savona。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand61 余量整表组合（五整表恰 100）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
