# Scholar 批次 A 日志 — 2021–2026 活跃但图内缺失/边薄课题组

日期：2026-12-30。只写批次文件，未改主表/graph/site，未 commit/push，协调者合并。
基线：主表 2,889 边 / 5,832 学者。查重：与 `data/advisor_edges.csv` 按
(student, advisor) 对比对，本批 55 条全部新增、内部无重复（脚本断言）。

## Scholar 检索（线索层，共 12 次，未遇限流）

说明：`site:scholar.google.com` 定向检索无索引结果后，改用带 "Google Scholar"
限定词的定向检索作线索（命中 Scholar 个人主页链接、大学主页与近期
ISSCC/JSSC/RFIC/ESSCIRC 出处）；未直接批量打开 Scholar，未遇验证码/429/
异常流量页，无需硬停。Scholar 只作线索，下表所有边/简介/中文名均打开公开页
（大学主页/实验室 alumni/Lirias 学位表/学位论文题名页/本人教师页）核措辞；
合著不作师承证据。

| # | 检索式 | 命中线索 | 核实结果 |
|---|---|---|---|
| 1 | site:scholar.google.com "Dejan Markovic" ISSCC JSSC UCLA | 无结果 | 改限定词检索（#2） |
| 2 | Google Scholar Dejan Markovic UCLA ISSCC JSSC citations profile | UCLA 教授页、ISSCC Lewis 奖；图内已以全名 Dejan Marko Markovic 入图（边 2：→Nikolic、Rashmi Nanda→他） | 补 Tsung-Han Yu 共导、Rathore 硕士、本人→Brodersen 共导半边，共 3 边 |
| 3 | Google Scholar "Payam Heydari" UC Irvine RFIC JSSC 2023-2025 | NCIC Labs、JSSC 2025 F-band 收发机两篇；图内导师边 0 | 本人 Alumni 整表 35 人，取 2014–2024 博士 9 边 |
| 4 | Google Scholar "Harish Krishnaswamy" Columbia ISSCC JSSC RFIC 2024-2025 | CoSMIC、全双工 JSSC 2024/ISSCC 2026；图内导师边 0 | Nagulu/Reiskarimian/Dinc/Jahnavi Sharma 4 边 |
| 5 | Google Scholar 上海交通大学 王国兴 ISSCC JSSC 射频 2023-2025 | 未直接命中王国兴学生；命中上交毛志刚/何卫锋 ISSCC 2023（李婕妤一作、导师何卫锋明文） | 何卫锋组 3 边（林初雄/李婕妤/裴秉玺）+简介中文名；王国兴学生整表查无，暂缓 |
| 6 | Google Scholar 南方科技大学 余浩 ISSCC JSSC 2023-2025 | 未命中余浩；命中中科大新 PI 郭昊（ISSCC 2024/2025 Lewis 奖、Scholar 主页链接）与 Jahyun Koo/Yunbo Huang Scholar 页 | 郭昊简介+中文名入册；其澳门大学博士导师明文查无（只有与 Mak/Martins 合著），不入边，暂缓 |
| 7 | Google Scholar "Georges Gielen" KU Leuven ESSCIRC ISSCC 2023-2024 | MICAS 页「已毕业博士 55+」、ISSCC 2023 神经接口；图内导师边 0、无简介 | Lirias CV PhD Theses 整表取 2020–2026 共 12 边（法学 Herbosch 排除、2027 Accepted 排除） |
| 8 | Google Scholar "Andrea Baschirotto" ISSCC ESSCIRC JSSC 2023-2025 | Milano-Bicocca 教授页、JSSC 2024/ESSCIRC 2023；图内 0 边 | 学生学位导师整表未定位（意大利论文库 supervisor 字段未打开），本批暂缓，未入边 |
| 9 | Google Scholar "Yuanjin Zheng" NTU ISSCC JSSC 2023-2025 | NTU 教授、ISSCC 2023/JSSC 2023 量子控制（清华合作）、Scholar 主页链接；图内导师边 0 | NTU 学位论文 supervisor 整表未定位，本批暂缓，未入边 |
| 10 | Google Scholar "Tetsuya Iizuka" Tokyo ISSCC JSSC PLL 2023-2025 | 东京大学新闻：Iizuka 组 ISSCC/JSSC 2025 级联 PLL，研究生 Haoming Zhang | 只有「研究生+组长」措辞、无学位导师明文与学位类型，不入边，暂缓（Haoming Zhang/Yuyang Zhu 主表已有简介） |
| 11 | Google Scholar "Marian Verhelst" KU Leuven ISSCC ESSCIRC 2023-2025 | MICAS 教授、DIANA JSSC 2023、ISSCC 2026；图内导师边 0、无简介 | Lirias CV 整表 14 边 + 本人→Dehaene 2008 共 15 边 |
| 12 | Google Scholar 电子科技大学 西安电子科技大学 ISSCC 2024-2025 JSSC 射频 | 命中电子科大新 PI：曹越峰（ISSCC 2024 远东杰出论文奖）、龚江（ISSCC/JSSC 时钟）、王成（ISSCC/JSSC 太赫兹/分子钟）、董元旦（导师明文）、西电李登全 | 王成经 MIT Han 组 alumni 入边（Han 组整表 7 边）；董元旦→Itoh/洪伟 2 边；曹越峰简介+中文名（边主表已有）；龚江边主表已有（→Babaie）；李登全边主表已有（→Nan Sun） |

限流情况：Scholar 线索检索 12 次（≤15 上限），无验证码、无 429、无异常流量页；
普通 web 核实亦无限流。未绕过任何访问控制，未批量抓取。

## 入边构成（55 条，全部 verified/L1）

| 组 | 边 | 证据源与口径 |
|---|---|---|
| Marian Verhelst（KU Leuven） | 14+1 | Lirias CV (u0043529) PhD Theses (sup.)/(cosup.) 整表，MICAS Alumni 全名/年份对照；含本人→Wim Dehaene 2008 |
| Georges Gielen（KU Leuven） | 12 | Lirias CV (u0005148) 同上；2020–2026 段，法学与 2027 Accepted 排除 |
| Payam Heydari（UC Irvine NCIC） | 9 | 本人 Alumni 页编号整表（35 人）取 2014–2024 博士；组级归属，note 明写（同 UCD Zhu 先例）；Razieh Abedi 条有 under supervision 明文 |
| Ruonan Han（MIT 太赫兹组） | 7 | 实验室 People 页 Alumni-PhD 整表（10 人中取有年份 7 人；Mina Kim/Muhammad Khan/Zhi Hu 年份未载暂缓）；组级归属 note 明写；含电子科大王成 2020 |
| Harish Krishnaswamy（Columbia CoSMIC） | 4 | Columbia EE 明文（Nagulu under supervision）、FlexICoN former PhD student（Reiskarimian/Dinc，组级 note 明写）、Caltech CHIC 谱系表（Jahnavi Sharma） |
| 何卫锋（上海交大） | 3 | 上交新闻「导师何卫锋」明文 2（林初雄/李婕妤，毕业年未载留空）+ 2018 博士拟录取名单「录取导师何卫锋」1（裴秉玺） |
| Dejan Marko Markovic（UCLA） | 2+1 | eScholarship 学位论文 Chair/Co-chair 题名页 2 + Berkeley 2006 名单补 Brodersen 共导半边 1；注意图内姓名形式为全名 Dejan Marko Markovic，勿建 Dejan Markovic 重复节点 |
| 董元旦（电子科大） | 2 | 本人教师页明文：博士导师 Tatsuo Itoh（UCLA 2012）、硕士导师洪伟（东南大学，年份未载留空） |

关系类型：phd 45 / co-advised 8 / ms 2。边涉及学者 63 人。

## 同名消歧（合并注意）

- `Cheng Wang (UESTC)` 王成：电子科大教授、MIT PhD 2020，与其他 Cheng Wang 区分，节点名带后缀。
- `Zheng Wang (UESTC)` 王政：UCI PhD 2014、电子科大教授；主表已有 Zheng Wang→Asif I. Khan（Georgia Tech PhD 2022）为另一人，且主表 Zheng Wang 简介/中文名实为电子科大王政——合并时请协调者决定是否把简介/中文名迁到 (UESTC) 节点，本批未改主表。
- 郭昊 Hao Guo：中科大微电子特任教授，与地学同名者无关，证据页已注明排除。
- Hui Liu（KU Leuven 2020，ΔΣ ADC）：常见名，未加后缀（图内无同名边/简介），合并时留意。
- Nagulu 毕业年：Columbia EE 页作 2022 年 2 月毕业，Northeastern 页教育栏作 PhD 2021；本批取 2022 并在 note 标注冲突。

## 简介/中文名/标签

- 简介 19 条：导师/新 PI 7（Gielen、Verhelst、何卫锋、郭昊、曹越峰、王成、董元旦）
  + 学生 12（林初雄、李婕妤、Nagulu、Reiskarimian、Xibi Chen、Mohamed Ibrahim、
  Nathan Monroe、Zisong Wang、Jonah Van Assche、Bert Moons、Vikram Jain、Nimish Shah）。
  郭昊/曹越峰无新增边，靠简介 stub 入图（威海批次先例）。
- 中文名 8 条（均 native、公开页证据）：何卫锋、林初雄、李婕妤、裴秉玺、董元旦、
  曹越峰、郭昊、王成。其余中国学生（Shirui Zhao、Man Shi、Peishuo Li、Linyan Mei、
  Jinchen Wang、Xibi Chen、Zisong Wang、Huan Wang、Jiaqi Wang、Xiaohua Huang 主表已有）
  无公开中文名证据，不按拼音猜，留空。
- 领域标签 85 条（已与主表 field_tags 去重）。

## 查无/暂缓（不凑数）

- 王国兴（上交）、余浩（南科大）：学生导师明文整表查无。
- Andrea Baschirotto、Yuanjin Zheng：活跃确认，学生 supervisor 整表未定位。
- Tetsuya Iizuka 组 Haoming Zhang：无学位导师明文。
- 郭昊博士导师：澳门大学论文库 supervisor 字段未打开，合著不作证据。
- Han 组 Mina Kim/Muhammad I. W. Khan/Zhi Hu：alumni 年份未载，暂缓。
- Gielen 2027 Accepted 三人（Yingping Chen 等）与 Verhelst 2027 Jun Yin：未毕业不入。
- 邵琳（何卫锋硕士生）：英文名公开证据未定位，不音译入边。

## 产出

- `data/advisor_edges_scholar_batchA.csv`：55 行
- `data/bios_scholar_batchA.csv`：19 行
- `data/name_zh_scholar_batchA.csv`：8 行
- `data/field_tags_scholar_batchA.csv`：85 行
- `docs/scholar-batchA.md`：本日志
- 未改主表/graph/site，未 commit/push。
