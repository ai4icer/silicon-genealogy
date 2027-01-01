# 扩批39 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand39.csv`（100 边，列同
`advisor_edges_expand38.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 22f9c50；并行批次文件未触碰。

口径：沿用 expand7–38——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导组两边都入并在 note 标注 companion edge、不主张唯一导师；
relation_type 按 Thesis Type 记（phd 99 条、masters 1 条记 ms）。

取表说明：按 expand38 留置清单顺序续取 Caltech EE Alumni 整表
Atwater 5 + Abu-Mostafa 5 + 'Humphrey, Wilts' 5 + Sorensen 5 +
Mackeown 5 + Vahala 4 + Weinreb 4 + Pierce 4 + 'Field, Gould' 4 +
Burdick 3 + Murray 3 + Ho 3 + 'McEliece, Posner' 3 + Humphrey 3
= 56 行学生（共同指导组展开后 68 边），之后按整组行数降序（同行数
按整表出现顺序，与 expand38 留置清单排序一致）续取 2 行整组
Gao + Wang + Chandrasekaran + 'Effros, Ho' + Zmuidzinas +
'Pine, Tai' + Sideris + 'Mayer, Nicolet' + 'Mayer, McGill' + Mayer +
Wilts + Fender = 24 行学生（展开后 32 边），入边恰达 100，未拆组。
姓氏→全名逐组以该组学生论文的 CaltechTHESIS 官方记录 Advisors
字段消歧（见下表），无整组跳过；Gao（Wei Gao，生物电子方向）、
Wang（Lihong Wang，光声成像方向）、Ho（Tracey C. Ho，网络编码
方向）、Pierce（John Robinson Pierce）、Field（Lester M. Field）、
Mayer（James Walter Mayer）等有歧义姓氏均由官方记录唯一确定。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表上述 26 整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批 26 组 80 行学生 | 100 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；80 行 Institution 均为 California Institute of Technology，Thesis Type phd 79 行 + masters 1 行（Mackeown 组 Albert William Atwood Jr.，1933，记 ms）；共同指导 7 组（Humphrey/Wilts、Field/Gould、McEliece/Posner、Effros/Ho、Pine/Tai、Mayer/Nicolet、Mayer/McGill）两边都入 |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Harry Albert Atwater（Atwater） | 5 | 2010–2025 | CaltechTHESIS 官方记录 https://thesis.caltech.edu/5938/ 明文「Advisors: Atwater, Harry Albert」（Michael David Kelzenberg，2010） |
| Yaser Said Abu-Mostafa（Abu-Mostafa） | 5 | 1991–2023 | CaltechTHESIS https://thesis.caltech.edu/3725/ 明文「Advisors: Abu-Mostafa, Yaser S.」（Amir Atiya，1991）；图内已有 Yaser Said Abu-Mostafa 节点，取图内全名合并 |
| Floyd Bernard Humphrey + Charles H. Wilts（'Humphrey, Wilts'，共同指导） | 10（5+5） | 1967–1972 | CaltechTHESIS https://thesis.caltech.edu/3874/ 明文「Advisors: Humphrey, Floyd Bernard; Wilts, Charles H.」（Carl Elliot Patton III，1967） |
| Royal Wasson Sorensen（Sorensen） | 5 | 1935–1952 | CaltechTHESIS https://thesis.caltech.edu/16824/ 明文「Advisors: Sorensen, Royal Wasson」（Jesse Edward Hobson，1935） |
| Samuel Stuart Mackeown（Mackeown） | 5（含 ms 1） | 1933–1944 | CaltechTHESIS https://thesis.caltech.edu/16814/ 明文「Advisors: Mackeown, Samuel Stuart」（Albert William Atwood Jr.，1933，masters 记 ms） |
| Kerry J. Vahala（Vahala） | 4 | 2001–2018 | CaltechTHESIS https://thesis.caltech.edu/6152/ 明文「Advisors: Vahala, Kerry J.」（Ming Cai，2001） |
| Sander Weinreb（Weinreb） | 4 | 2009–2013 | CaltechTHESIS https://thesis.caltech.edu/2531/ 明文「Advisors: Weinreb, Sander」（Joseph Cheney Bardin，2009） |
| John Robinson Pierce（Pierce） | 4 | 1975–1983 | CaltechTHESIS https://thesis.caltech.edu/14378/ 明文「Advisors: Pierce, John Robinson」（Dhiraj Kumar Sharma，1975）；语音/图像编码方向与 John Robinson Pierce 吻合 |
| Lester M. Field + Roy W. Gould（'Field, Gould'，共同指导） | 8（4+4） | 1956–1959 | CaltechTHESIS https://thesis.caltech.edu/996/ 明文「Advisors: Field, Lester M.; Gould, Roy Walter」（William W. Buchman，1956）；Gould 取既有边/图内名 Roy W. Gould 合并 |
| Joel Wakeman Burdick（Burdick） | 3 | 1994–2016 | CaltechTHESIS https://thesis.caltech.edu/4177/ 明文「Advisors: Burdick, Joel Wakeman」（Bedri Cag Cetin，1994） |
| Richard M. Murray（Murray） | 3 | 2007–2014 | CaltechTHESIS https://thesis.caltech.edu/3625/ 明文「Advisors: Murray, Richard M.」（Zhipu Jin，2007）；图内已有 Richard M. Murray 节点（2023 CMOS 荧光传感器论文，Caltech 控制/生物电路方向一致，判定同一人） |
| Tracey C. Ho（Ho） | 3 | 2010–2013 | CaltechTHESIS https://thesis.caltech.edu/5279/ 明文「Advisors: Ho, Tracey C.」（Tao Cui，2010）；网络编码方向唯一消歧 |
| Robert McEliece + Edward C. Posner（'McEliece, Posner'，共同指导） | 6（3+3） | 1994 | CaltechTHESIS https://thesis.caltech.edu/4975/ 明文「Advisors: Posner, Edward C.; McEliece, Robert J.」（Dimitrios Antsos，1994）；McEliece 取既有边/图内名 Robert McEliece 合并 |
| Floyd Bernard Humphrey（Humphrey） | 3 | 1976–1980 | 同上 https://thesis.caltech.edu/3874/「Humphrey, Floyd Bernard」；本组最早一篇 CaltechTHESIS https://thesis.caltech.edu/10063/ 亦明文「Advisors: Humphrey, Floyd Bernard」（Yoshitaka Suezawa，1976） |
| Wei Gao（Gao） | 2 | 2026 | CaltechTHESIS https://thesis.caltech.edu/18542/ 明文「Advisors: Gao, Wei」（Jiahong Li，2026）；植入式生物电子/智能绷带方向唯一消歧；图内已有 Wei Gao 节点（2021 生物燃料电池能量收集论文，方向吻合，判定同一人） |
| Lihong Wang（Wang） | 2 | 2019–2026 | CaltechTHESIS https://thesis.caltech.edu/11501/ 明文「Advisors: Wang, Lihong」（Lei Li，2019）；光声层析方向唯一消歧 |
| Venkat Chandrasekaran（Chandrasekaran） | 2 | 2020 | CaltechTHESIS https://thesis.caltech.edu/13622/ 明文「Advisors: Chandrasekaran, Venkat」（Utkan Onur Candogan，2020） |
| Michelle Effros + Tracey C. Ho（'Effros, Ho'，共同指导） | 4（2+2） | 2010–2012 | CaltechTHESIS https://thesis.caltech.edu/5904/ 明文「Advisors: Effros, Michelle; Ho, Tracey C.」（Sukwon Kim，2010） |
| Jonas Zmuidzinas（Zmuidzinas） | 2 | 2000–2012 | CaltechTHESIS https://thesis.caltech.edu/480/ 明文「Advisors: Zmuidzinas, Jonas」（Goutam Chattopadhyay，2000） |
| Jerome Pine + Yu-Chong Tai（'Pine, Tai'，共同指导） | 4（2+2） | 1995–2007 | CaltechTHESIS https://thesis.caltech.edu/4268/ 明文「Advisors: Tai, Yu-Chong; Pine, Jerome」（Svetlana Tatic-Lucic，1995） |
| Athanasios Sideris（Sideris） | 2 | 1990–1993 | CaltechTHESIS https://thesis.caltech.edu/1824/ 明文「Advisors: Sideris, Athanasios」（Davut Kavranoglu，1990） |
| James Walter Mayer + Marc-Aurele Nicolet（'Mayer, Nicolet'，共同指导） | 4（2+2） | 1975–1980 | CaltechTHESIS https://thesis.caltech.edu/6893/ 明文「Advisors: Nicolet, Marc-Aurele; Mayer, James Walter」（Joseph Shao-Ying Feng，1975） |
| James Walter Mayer + Thomas Conley, Jr. McGill（'Mayer, McGill'，共同指导） | 4（2+2） | 1975 | CaltechTHESIS https://thesis.caltech.edu/14392/ 明文「Advisors: Mayer, James Walter; McGill, Thomas C.」（Tsu-wei Frank Lee，1975）；图内已有 Thomas Conley, Jr. McGill 节点，取图内全名合并 |
| James Walter Mayer（Mayer） | 2 | 1974 | CaltechTHESIS https://thesis.caltech.edu/14060/ 明文「Advisors: Mayer, James Walter」（Eriabu Lugujjo，1974） |
| Charles H. Wilts（Wilts） | 2 | 1964–1971 | 同上 https://thesis.caltech.edu/3874/「Wilts, Charles H.」；本组最早一篇 CaltechTHESIS https://thesis.caltech.edu/3483/ 亦明文「Advisors: Wilts, Charles H.」（René Clément Collette，1964） |
| Derek H. Fender（Fender） | 2 | 1965–1969 | CaltechTHESIS https://thesis.caltech.edu/156/ 明文「Advisors: Fender, Derek H.」（George Wood Beeler，1965） |

合计入边 100 条（phd 99 + ms 1），年份 1933–2026，导师 28 位，
学生 80 名，整组 26 组。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 7,055 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。本批学生此前均无另一导师边。
- 导师既有情况：Roy W. Gould、Edward C. Posner、Michelle Effros、
  Marc-Aurele Nicolet、Robert McEliece、Yu-Chong Tai 已有既有导师边
  与图内节点（note 已标注，合并入既有节点）；Yaser Said Abu-Mostafa、
  Thomas Conley, Jr. McGill、Richard M. Murray、Wei Gao 图内已有
  同名节点（后两位方向核对判定同一人，note 已标注）；其余 18 位
  图内无同名记录（合并时新建）。
- 图内同名核查（graph persons 19,255 人按姓名归一化精确匹配，另做
  名+姓变体扫描）：学生中 2 名有同名节点——Goutam Chattopadhyay
  （Zmuidzinas 组，Caltech 2000 毫米/亚毫米接收机论文；图内节点
  2023 毫米波谱仪论文，方向吻合，判定同一人，合并时可并入既有
  节点，note 已标注）；Lei Li（Wang 组，Caltech 2019 光声层析
  论文；图内节点为 2024 微波滤波器论文，方向不合，判定同名异人，
  合并须分节点，note 已标注 homonym split）。其余 78 名无同名
  节点（名+姓变体扫描仅 Ming-Chieh Lee 与图内 Ming-Hao Lee
  名不同，非同一人）。
- 姓名规范化 3 处（note 标注表内原文）：表内 First Name
  'Carl Elliot, III' 记 Carl Elliot Patton III、'Albert William, Jr.'
  记 Albert William Atwood Jr.、'Leonard William, Jr.' 记
  Leonard William Brownlow Jr.。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200，1,290,022 字节，与
  expand36–38 同规模）解析 818 行，表头 Year/First Name/Last Name/
  Thesis Type/Title/Institution/Doi/Option/Advisors 逐字核对；26 组
  80 行逐行核 Year/姓名/Thesis Type/Title/Institution/Advisors。
- 26 组各取最早一篇学生论文的 CaltechTHESIS 官方记录（经表内 Doi
  解析）亲自 curl 打开，26/26 HTTP 200，Advisors 字段逐字核对并
  引入 note（CSV 内引用 24 个不同记录 URL，Humphrey/Wilts 单人组
  复用共同指导组记录且本组记录亦已核，见上表）。
- 写出 CSV 后独立复核：100/100 条 note 所引论文题在来源页原文
  （HTML 反转义后）逐字命中、与既有边重叠 0、内部重复 0、
  Rebeiz 不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **Caltech EE Alumni 余部**：全表 818 行除 expand33 Cuk 组（9 行）、
  expand34 三组（116 行）、expand35 四组（109 行）、expand36 五组
  （104 行）、expand37 七组（95 行）、expand38 十二组（101 行）与
  本批 26 组（80 行）外余 204 行。其中可按导师整组续取 106 行/
  100 组：2 行组 6 组——Golomb 2、Langmuir 2、'McCann, Wilts' 2
  （共同指导组，两边都入并标注）、MacNeal 2、Lindvall 2、
  Maxstadt 2（含 masters 1，记 ms）；其后 1 行组 94 组（共同指导
  的 1 行组展开边数 >1，取组时逐组核）。姓氏→全名须逐组核官方页
  （CaltechTHESIS Advisors 字段可用）后才可入边，消歧不了整组
  跳过并披露。
- 已大部入既有边、勿整组重取：Hajimiri 35 行、Emami 12 行
  （续取前逐对查重）。
- Advisors='Unknown' 39 行与空值 12 行不可入。余部 masters 共 13
  行，后续取组时 relation_type 记 ms。

## Magpie 使用

未用 Magpie：取表顺序由 expand38 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名（含 Gao/Wang/Ho/Pierce/Field/Mayer 消歧）
逐组核 CaltechTHESIS 官方记录、逐行亲自核措辞已达标，事实逐页核、
模型线索不作证据，故无需 research 组找线索（实际模型/token：无）。
