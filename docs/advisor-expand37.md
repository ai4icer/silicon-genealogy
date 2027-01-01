# 扩批37 师承边（+110 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand37.csv`（110 边，列同
`advisor_edges_expand36.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD d1c6cb9（`git pull --ff-only` 因
多分支配置报错未执行，HEAD 与任务基线一致、工作区开工时干净）；并行批次
文件（name_zh 等 expand37 产出）未触碰。

口径：沿用 expand7–36——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批争议
隐藏 0 条）。Caltech Alumni 表不区分共同指导，relation_type 按 Thesis
Type 记（本批 110 条均为 phd，不主张唯一导师）；共同指导组
'Cuk, Middlebrook' 15 名学生两边都入并在 note 标注 joint advisors。

取表说明：按 expand36 留置清单顺序续取 Caltech EE Alumni 整表
'Cuk, Middlebrook' 15 人×2 边=30 + Bruck 14 + Perona 14 + Doyle 14 +
Middlebrook 13 + George 13 = 98 边，未满 100，再顺延下一组 Pickering 12，
合计 110 边（整表实测行数与留置清单逐组一致）。George 姓氏有歧义，
已先核全名（见下表）：13 篇论文题全为全息/激光光学/散斑方向、年份
1964–1975，与 Nicholas George 的方向与 Caltech 在职年份（1960–1977）
唯一吻合，整组入边，未跳过。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表 Advisors='Cuk, Middlebrook' / 'Bruck' / 'Perona' / 'Doyle' / 'Middlebrook' / 'George' / 'Pickering' 七整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批七组 95 行学生 | 110 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；95 行 Thesis Type 均为 phd、Institution 均为 California Institute of Technology；共同指导组 15 行每人记 2 边 |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Slobodan Ćuk（Cuk，共同指导组） | 15 | 1980–1997 | Caltech CHIC 官方页 https://chic.caltech.edu/group/caltech-peg-cuk/ 明文「Dr. Slobodan Ćuk was a full-time Professor of Electrical Engineering at the California Institute of Technology until January 1, 2000」且「more than 30 students obtained their Ph.D. degree in Power Electronics under Dr. Ćuk's guidance」；开关变换器/功率电子方向与本组 15 篇论文题吻合。expand33 已有 Cuk 单独组 9 边，本批为共同指导组、学生不重叠 |
| R. David Middlebrook（Middlebrook，共同指导组 + 单独组） | 28（15+13） | 1962–1997 | Franklin Institute 官方页 https://fi.edu/en/awards/laureates/r-david-middlebrook 明文「R. David Middlebrook is a Fellow of the IEEE and a Fellow of the IEE (UK). He founded the Power Electronics Group at Caltech in 1970」；Caltech 官方讣告（calteches.library.caltech.edu）补「R. David Middlebrook, emeritus professor of electrical engineering… joined Caltech as an assistant professor in 1955… became emeritus in 1998」「In 1970, he founded the Caltech Power Electronics Group, which graduated 36 PhD students」。功率电子/开关变换器（早期晶体管/器件）方向与在职年份与两组 28 篇论文题吻合。导师名按官方通行写法记 R. David Middlebrook |
| Jehoshua Bruck（Bruck） | 14 | 1999–2024 | Caltech 官方页 https://www.evolution.caltech.edu/people 明文「Jehoshua Bruck Gordon and Betty Moore Professor of Computation and Neural Systems and Electrical Engineering」；信息论/编码/分布式存储方向与本组 14 篇论文题（DNA 存储纠错、闪存重写码等）吻合 |
| Pietro Perona（Perona） | 14 | 1997–2022 | Caltech EAS 官方页 https://www.eas.caltech.edu/people/perona 明文「Pietro Perona Allen E. Puckett Professor of Electrical Engineering; Director, Information Science and Technology … Assistant Professor, Caltech, 1991-96; Professor, 1996-2008」且研究兴趣「machine vision, artificial intelligence, perception, neuroscience」；机器视觉/视觉识别方向与 1991 年起在职与本组 14 篇论文题及年份吻合。图内已有 Pietro Perona 节点（学生边入既有导师节点） |
| John C. Doyle（Doyle） | 14 | 1987–2015 | Caltech Directory 官方页 https://www.directory.caltech.edu/personnel/doyle 明文「John C. Doyle Faculty John Doyle Jean-Lou Chameau Professor of Control and Dynamical Systems, Electrical Engineering, and Bioengineering, Emeritus … Associate Professor of Electrical Engineering, 1987-91; Professor, 1991-2001」；鲁棒控制/不确定系统方向与 1985 年起在职与本组 14 篇论文题（H-infinity、结构奇异值、模型降阶等）及年份吻合 |
| Nicholas George（George） | 13 | 1964–1975 | University of Rochester 官方页 https://www.hajim.rochester.edu/optics/people/faculty/george_nicholas/index.html 明文「Nicholas George is the Joseph C. Wilson Professor of Electronic Imaging … Previously he was a professor of applied physics and electrical engineering at the California Institute of Technology」；SPIE 讣告补「Professor of Applied Physics and Electrical Engineering at the California Institute of Technology for 17 years from 1960–1977」及全息/激光散斑贡献。**姓氏消歧**：本组 13 篇论文题全为 holography/laser/speckle 光学方向（1964–1975），与 Nicholas George 方向及在职年份唯一吻合，故整组记 Nicholas George |
| William Hayward Pickering（Pickering） | 12 | 1949–1960 | Physics Today（AIP）讣告 https://physicstoday.aip.org/obituaries/william-hayward-pickering 明文「William Hayward Pickering, director of NASA's Jet Propulsion Laboratory from 1954 to 1976 and an emeritus professor of electrical engineering at Caltech」；NAE Memorial Tributes 补「He joined the Caltech faculty in 1936, becoming a full professor of electrical engineering in 1946」。Caltech EE 教授身份与 1949–1960 年份吻合（JPL 官网页 curl 返回 403，未用作证据） |

合计入边 110 条，全部 phd，年份 1949–2024，导师 7 位，学生 95 名。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 6,845 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。导师中 Slobodan Ćuk、Pietro Perona 已有既有边/节点，其余
  5 位此前均无既有导师边。
- 本批学生此前已有另一导师边：1 名——Siddharth Jain（Bruck 组，
  Caltech 2019，「Decoding the Past」）与既有边 Siddharth Jain→
  William J. Welch（UC Berkeley 2007，视觉运动心理物理）同名；两人
  分属不同校、不同导师、年份差 12 年、方向不合，判定同名异人，
  本边证据确凿故入，合并须分节点（note 已标注 homonym split）。
- 图内同名核查（graph persons 18,955 人按姓名归一化精确匹配）：
  学生中 2 名有同名节点——上述 Siddharth Jain（同名异人，须另建
  节点）与 Dragan Maksimović（Cuk/Middlebrook 组，Caltech 1989，
  PWM/准谐振变换器论文；图内节点有 2024 年 FCML 变换器论文，
  方向吻合，判定同一人，合并时可并入既有节点，note 已标注）。
  其余 93 名无同名节点。导师中 Slobodan Ćuk、Pietro Perona 图内
  已有节点；R. David Middlebrook、Jehoshua Bruck、John C. Doyle、
  Nicholas George、William Hayward Pickering 图内无同名记录
  （合并时新建）。
- 姓名规范化 3 处（note 逐条标注表内原文）：表内「Slobodan M. Ćuk」
  （Middlebrook 单独组 1977）记为 Slobodan Ćuk，与图内导师节点
  同一人；表内 First Name 'Farhad' / Last Name 'Barzegar, Farhad'
  （重名数据瑕疵）记 Farhad Barzegar；表内 First Name
  'Paul George, Jr.' / Last Name 'Thiene' 记 Paul George Thiene Jr.。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200，1,290,022 字节，与
  expand36 同规模）解析 818 行，表头 Year/First Name/Last Name/
  Thesis Type/Title/Institution/Doi/Option/Advisors 逐字核对；七组
  95 行逐行核 Year/姓名/Thesis Type/Title/Institution/Advisors。
- 脚本逐条回核：95/95 行的年份、First Name、Last Name、论文题、
  Institution、Advisors 均在来源页原文（HTML 反转义后）中逐字
  命中；写出 CSV 后独立复核一遍，110/110 条 note 所引论文题逐字
  命中、与既有边重叠 0、内部重复 0。抽检准确率自查：110/110 无误。
- 7 位导师核名页均亲自 curl 打开（HTTP 200）核原文措辞；Pickering
  的 JPL 官网页 403，改用 Physics Today + NAE 两源，未绕过。

## 查核未入 / 留后续批次（不凑数）

- **Caltech EE Alumni 余部**：全表 818 行除 expand33 Cuk 组（9 行）、
  expand34 三组（116 行）、expand35 四组（109 行）、expand36 五组
  （104 行）与本批七组（95 行）外余 385 行、142 个 Advisors 取值
  （含 Unknown 与空值）。可按导师整组续取（行数 / 年份）：
  Gould 11（1960–1995）、Posner 11（1978–1993）、McCann 11
  （1950–1964）、Effros 10（2002–2026）、Martel 10（1962–1988）、
  Low 8（2006–2022）、Bridges 8（1982–2005）、Faraon 7
  （2018–2022）、Nicolet 7（1964–1996）、Marandi 6（2023–2025）、
  Sridhar 6（1969–1970）、Grettenberg 6（1967–1969）、Atwater 5、
  Abu-Mostafa 5、'Humphrey, Wilts' 5（共同指导组）、Sorensen 5、
  Mackeown 5、Vahala 4、Weinreb 4、Pierce 4、'Field, Gould' 4
  （共同指导组）等；姓氏→全名须逐组核官方页后才可入边，共同指导
  组两边都入并标注。
- 已大部入既有边、勿整组重取：Hajimiri 35 行、Emami 12 行
  （expand35 实测学生大部已有同姓导师边，续取前逐对查重）。
- Advisors='Unknown' 39 行与空值 12 行不可入。余部 masters 共 14
  行，后续取组时 relation_type 记 ms。

## Magpie 使用

未用 Magpie：取表顺序由 expand36 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名（含 George 消歧）逐组核官方页、逐行亲自核
措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组找
线索（实际模型/token：无）。
