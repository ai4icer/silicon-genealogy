# 扩批68 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand68.csv`（100 边，列同
`advisor_edges_expand67.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,954 行边，追加后应为
10,054）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
6704f4a（Expand67 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–67——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。

取表说明：expand67「查核未入」余量给出的恰 100 组合中取第一组
整组：Nicola Marzari 26+1、Mario Paolone 24+9、Drazen Dujic 22+0、
Arjen Lenstra 11+2、Giulia Tagliabue 5+0，27+33+22+13+5=恰 100 边；
五整表全取、不拆表凑数，本批重抓实测规模与 expand67 记录一致。
EPFL 名单年份照页原文记（含记 2026 的 10 条）。100 条论文链接
全部带编号（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。
共同指导 codirector 名单 12 条（Nicola Marzari 页 1 条：Mohammad
Tohidivahdat 2023；Mario Paolone 页 9 条：Arooj Akbar 2022、
Mohammad Azadifar 2018、Maryam Bahramipanah 2016、Konstantina
Christakou 2015、Francesco Gerini 2024、Ramanunni Parakkal Menon
2017、Gina Kristin Steinke 2017、Zhaoyang Wang 2020、Lorenzo Zanni
2017；Arjen Lenstra 页 2 条：Aymeric Genet 2024、Novak Kaluderovic
2022），note 均已标注 companion、不主张唯一导师。批内同论文双边
0 例。同论文另一导师边已在既有边内 2 条：Aymeric Genet（2024，
epfl-thesis-9214，既有 Serge Vaudenay 边）、Novak Kaluderovic
（2022，epfl-thesis-8974，既有 Serge Vaudenay 边），note 已注明
same-thesis 边已存在、合并时挂同一学生节点。

同名身份核查：图内同名节点（graph persons 24,249 条按姓名归一化
精确匹配）学生命中 3 名：Aymeric Genet、Novak Kaluderovic 为上述
同论文既有 stub 节点，合并时挂同一节点；Min Luo（Dujic 表 2018，
epfl-thesis-8801）图内有同名节点（TPEL 2023 MagNet 论文 2 篇），
与本 EPFL 论文作者是否同一人未核实，note 已锚定论文 DOI 并注明
身份核实前勿合并（不判同、不判异）。别名候选核查（同首名+同姓、
中间名不同）：0 例。常见名另有 Changpeng Lin（2025，
epfl-thesis-11036）、Junfeng Qiao（2024，epfl-thesis-10724）、
Rahul Gupta（2023，epfl-thesis-9851）、Ji Hyun Yi（2023，
epfl-thesis-9487）、Yihui Zuo（2021，epfl-thesis-8819）、
Zhaoyang Wang（2020，epfl-thesis-7488）、Xiaotong Du（2024，
epfl-thesis-10464）、Seongil Kim（2020，epfl-thesis-8445）、
Shuo Liu（2025，epfl-thesis-10684）、Tianyu Wei（2024，
epfl-thesis-10744）、Jiaming Ma（2024，epfl-thesis-10571）、
Johanna Becker（2024，epfl-thesis-10405）、Paolo Romano（2016，
epfl-thesis-6906）、Andrea Miele（2015，epfl-thesis-6603）图内无
同名节点，note 已锚定论文 DOI 并注明勿直接挂同名节点；Min Luo
亦同标常见名锚定。导师侧：Nicola Marzari、Mario Paolone、Drazen
Dujic、Arjen Lenstra、Giulia Tagliabue 图内均无同名节点、无既有边
（导师边/学生边均 0），合并时新建节点。导师全名核名依据：五位均
以 people 页 og:title/页内原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Nicola Marzari「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/nicola.marzari?lang=en | 26 + 1 人（2016–2026） | 27 | expand67 余量整表第一组，本批重抓实测规模一致；Changpeng Lin、Junfeng Qiao 常见名 note 已锚定核身份 |
| EPFL people 页 Mario Paolone「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/mario.paolone?lang=en | 24 + 9 人（2015–2026） | 33 | expand67 余量整表第一组，本批重抓实测规模一致；Rahul Gupta、Ji Hyun Yi、Yihui Zuo、Zhaoyang Wang、Johanna Becker、Paolo Romano 常见名 note 已锚定核身份 |
| EPFL people 页 Drazen Dujic「Past EPFL PhD Students」 | https://people.epfl.ch/drazen.dujic?lang=en | 22 人（2018–2025） | 22 | expand67 余量整表第一组，本批重抓实测规模一致；无 codirector 名单；Min Luo 图内同名身份未核实、Xiaotong Du、Seongil Kim、Shuo Liu、Tianyu Wei 常见名 note 已锚定核身份 |
| EPFL people 页 Arjen Lenstra「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/arjen.lenstra?lang=en | 11 + 2 人（2010–2024） | 13 | expand67 余量整表第一组，本批重抓实测规模一致；Aymeric Genet、Novak Kaluderovic（均 codirector）同论文 Serge Vaudenay 边已在既有边内，note 已注明；Andrea Miele 常见名 note 已锚定核身份 |
| EPFL people 页 Giulia Tagliabue「Past EPFL PhD Students」 | https://people.epfl.ch/giulia.tagliabue?lang=en | 5 人（2024–2026） | 5 | expand67 余量整表第一组，本批重抓实测规模一致；无 codirector 名单；Jiaming Ma 常见名 note 已锚定核身份 |

合计入边 100 条（phd 100，其中共同指导 codirector 名单 12 条、
companion 标注 12 条），年份 2010–2026，导师 5 位，学生 100 名
（批内双边 0 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,955 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,955 比主表 9,954 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–67 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Nicola Marzari、Mario Paolone、Drazen Dujic、Arjen
  Lenstra、Giulia Tagliabue 均无既有导师边、无既有学生边。
- 学生中 2 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 98 名无既有学生边。100 条带编号论文 DOI 与既有边 note
  重叠 2 例（即上述 2 条同论文边），批内同论文双边 0 例。图内
  同名核查（graph persons 24,249 条按姓名归一化精确匹配）：学生
  命中 3 名（2 名同论文既有 stub 节点合并挂同一节点、1 名同名
  身份未核实）；别名候选 0 例。端点入图：学生端 3/100 条边命中
  图内同名节点（其中 2 条为同论文 stub 应挂同一节点、1 条同名
  身份未核实应先核身份再决定挂接/新建），导师端 0/5 入图、合并
  时新建。

## 抽检说明

- 五页 curl 抓取 HTTP 200（Nicola Marzari 31,203、Mario Paolone
  53,577、Drazen Dujic 47,392、Arjen Lenstra 29,675、Giulia
  Tagliabue 38,738 字节），导师全名与名单逐人核对（26+1、24+9、
  22+0、11+2、5+0），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目（姓名+年份）与论文 DOI 链接在对应页原文
  对应分区（主导/codirector）逐字命中、导师全名在页 og:title
  命中、codirector 标注与页上名单分区 100/100 一致、五整表全
  覆盖无缺漏无多余、列名与 expand67 一致、与既有边重叠 0、
  内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（expand67 第一组五表本批已取完，以下为
  余量整表，规模为本批重抓实测、与 expand67 记录一致，主导+
  codirector，均主表无其导师边）**：Alfred Rufer 34+0
  （https://people.epfl.ch/alfred.rufer?lang=en）、Rachid
  Cherkaoui 11+9（https://people.epfl.ch/rachid.cherkaoui?lang=en）、
  Francesco Mondada 16+1
  （https://people.epfl.ch/francesco.mondada?lang=en）、Mohamed
  Bouri 3+9（https://people.epfl.ch/mohamed.bouri?lang=en）。
  查核已入边勿重取：Dario Floreano（43+0 已全在主表），及
  expand67 清单所列各导师与本批五位。Berkeley EECS Faculty 整表
  索引余 5 张学生边已全部在既有边（见 expand43），勿重取。
- **候选整表（未入本批，供下轮组合，沿 expand65–67 记录，本批
  重抓 HTTP 200 且整表条目数实测一致）**：Emmanuel Boutillon
  （Université Bretagne Sud / Lab-STICC）个人页「Former
  PhD-Students」整表 23 人
  （http://www-labsticc.univ-ubs.fr/~boutillon/anglais.html，
  多条记共同指导机构、个别条目年份/学位机构须逐条另核）；Edwin
  K. P. Chong（Colorado State University）页「Past PhD Students」
  整表 39 人
  （https://www.engr.colostate.edu/~echong/gradstudents.shtml，
  其中 Sanjiv Bavishi 一条未记 PhD 年份、取时须另核，Bowen Li
  记 Ph.D. November 2026）。取时重抓核规模与措辞后再用。
- **下轮恰 100 组合提示**：已知余量整表规模为 Rufer 34、
  Cherkaoui 20、Mondada 17、Bouri 12、Boutillon 23、Chong 39，
  六表任一子集均凑不出恰 100（本批已穷举核对），不得拆表凑数；
  下轮须先新查核整表补充候选池，再组合恰 100。

## Magpie 使用

未用 Magpie：整表由 expand67 余量第一组（27+33+22+13+5）整组取用、
逐页亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
