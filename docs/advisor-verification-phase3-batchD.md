# 三期批次D核查日志（二期遗留补核）

日期：2026-12-30。基线 commit 65d2d9f（4,158 学者 / 1,107 师承边 / 中文名 385 条）。
产出：`data/advisor_edges_phase3_batchD.csv` 37 条边、`data/name_zh_phase3_batchD.csv` 13 条、
`data/field_tags_phase3_batchD.csv` 39 条。未合并主表、未推送、未改 STATE/README。
去重：脚本按 student+advisor 归一化比对存量 1,107 条与批内，0 重复；name_zh/field_tags 已比对存量。
全程未触发 429。

## 1. TU Delft Makinwa 线（遗留 3 页）— 全部核到，入边 5

- Bahman Yousefzadeh → Kofi A. A. Makinwa，phd，2024。TU Delft Repository 记录页：
  Doctoral Thesis (2024)，contributor `K.A.A. Makinwa – Promotor`。
- Ugur Sonmez → Makinwa + Fabio Sebastiano，co-advised ×2，2020。EI 个人页：
  `PhD thesis (Mar 2020) … Promotor: Kofi Makinwa, Fabio Sebastiano`。
- Hui Jiang → Makinwa（Promotor）+ Stoyan Nihtianov（Copromotor），co-advised ×2，2019。
  Repository 记录页措辞如上。口径沿 batchA：Co-promotor/双 Promotor 记 co-advised、每位导师一条。

## 2. Virginia Tech CPES（限速遗留 3 条）— 全部核到，入边 3

- Xuning Zhang → Dushan Boroyevich，phd，2014。VTechWorks 记录页
  `dc.contributor.committeechair | Boroyevich, Dushan`，issued 2014-04-30；
  题名页 Dec 2013、版权 2014，年份取 2014 并在 note 注明冲突。
- Bin Li → Qiang Li，phd，2018。学位论文题名页 `Qiang Li (Chair)`，致谢 `my advisor, Dr. Qiang Li`。
- Junjie Feng → Qiang Li，phd，2020。题名页 `Qiang Li, Chair`，致谢同上。
- 三人中文名无公开汉字证据，未填。

## 3a. Wooley Academic Tree 15 人 — 入边 2（1 人共导）

- Bharadwaj S. Amrutur → Mark A. Horowitz（Principal Advisor）+ Bruce A. Wooley（coadvisor），
  co-advised ×2，Stanford，1999。学位论文致谢原文：
  `I thank my advisor Prof. Mark Horowitz … I thank my coadvisor Prof. Bruce Wooley`。
  口径：coadvisor 措辞明确，区别于上批排除的 associate advisor/reader，故入。
- 未入：本轮检索只见 Wooley 任 reader/associate advisor 的论文
  （Ming-Ju Edward Lee、Sunderarajan S. Mohan、Derek Shaeffer、Moon Jung Kim、Martin Krämer 等），
  非其博士生，不入。David K. Su、Brian P. Brandt、Sha Rabii 上批已查无导师措辞，未重复。
  Academic Tree 15 人名单本身未落盘、未逐人核完，仍为遗留；下一步逐人查 Stanford SearchWorks primary advisor 记录。

## 3b. Georgia Tech Laskar 约 32 人 — 入边 5（3 人）

- Padmanava Sen → Joy Laskar，phd，年份留空。GT Repository
  `dc.contributor.advisor | Laskar, Joy`；issued 2007 与转引 Thesis 2008 冲突，年份不填。
- Nuttapong Srirattana → Phillip E. Allen（Advisor）+ Joy Laskar（Co-Advisor），co-advised ×2，2005。
  学位论文批准页原文。
- Rana J. Pratap → Gary S. May（Advisor）+ Joy Laskar（Co-Advisor），co-advised ×2，2005。同上。
- 沿用上批 PhD-only 口径：检索偶遇 Laskar 指导的 MS 论文
  （Matthew Chung-Hin Leung 2008、Gopal B. Iyer 2010、Saravanan T K 2010）不在博士名单内，未入。
- 未核到导师原文、不入：Anh-Vu Pham（仅 GT PhD 1999 学位证据）、Bevin Perumana（仅 Academic Tree 线索+共著）、
  Saikat Sarkar（仅二手转引 Committee Chair，未打开 GT 原记录）。
  Kevin Shun-Chieh Chuang 上批已排除（导师 Gee-Kung Chang），未重入。
  约 32 人名单未逐人核完，仍为遗留；下一步 GT Repository 按 advisor 字段整表检索。

## 3c. Tentzeris CV 10 人 — 入边 7（4 人），余 6 人未入

证据源：Tentzeris CV（2025-11 版，存量边同源 URL）Graduated Ph.D. Students 列表，本轮亲自打开定位条目。

- Dane Thompson → Manos M. Tentzeris（Main advisor）+ John Papapolymerou（co-advisor），
  co-advised ×2，Georgia Tech，2006。全名 Dane Thompson 见 NASA/GT 论文作者行。
- Lara J. Martin → Tentzeris（Main advisor）+ C. P. Wong（coadvisor），co-advised ×2，
  Georgia Tech，2008。全名与 GT PhD 2008 见 IEEE 论文作者简介。
- Valeria Palazzari → Tentzeris + Luca Roselli，co-advised ×2，University of Perugia，2003。
  CV：`Equal advising load with co-advisor: Prof. L.Roselli`；全名见 IEEE 论文作者行。
- Eui Min Jung → Tentzeris，phd，Georgia Tech，2021。CV 毕业列表；全名见 IEEE AWPL 2021 作者行。
- 未入（全名或学位机构未双确认，不猜）：I.-K. Kim（Yonsei，共导 J.-G. Yook）、
  J. H. Lee（2007）、T. Wu（2011）、S. Kim（2011，Intel；与存量 Sangkil Kim 2014 非同一人）、
  H. Lee（2013）、Anya Traille（CV 仅记 LAAS-CNRS、共导 H. Aubert，学位授予机构未核到）。

## 3d. Rebeiz 新闻 alumni 约 11 人 — 入边 7

证据源：Michigan Radiation Laboratory 学位论文列表（Director 列），本轮亲自打开全表核措辞；
Curtis Ling 另有 Michigan ECE 官方故事页 `his advisor, Prof. Gabriel Rebeiz` 互证。

- Chen-Yu Chi → Gabriel Rebeiz，phd，Michigan，1995（Director: Rebeiz）。
- Curtis Ling → Rebeiz，1993。George V. Eleftheriades → Rebeiz，1993
  （此前讲座页 Katehi/Rebeiz 归属含糊，学位论文 Director 列定 Rebeiz，故入）。
- Walid Ali-Ahmad → Rebeiz，1993。Guan-Leng Tan → Rebeiz，2002。
- Jeremy Muldavin → Rebeiz，2001。Jad Rizk → Rebeiz，2003。
- 未入：Steven Mollenkopf（MS，thesis advisor 说法仅见二手转引，无原文）；
  UCSD 期 Yusuf Atesal、Ozgur Inac、Sang-Young Kim、Woorim Shin（PhD alumnus）、
  Bon-Hyun Ku（postdoc）——UCSD 新闻仅称 worked with Rebeiz / PhD alumnus，无导师措辞，
  未查到学位论文 Chair 页，不入，仍为遗留。

## 4. 东南大学/上海交大定向名单 — 入边 8，中文名新增 13

英文名为拼音对应（note 已标注），中文名均见原文页，绝不猜汉字；
刘斯扬/孙伟锋中文名存量已有，未重复。

东南大学（4 边）：
- Siyang Liu（刘斯扬）→ Weifeng Sun（孙伟锋），phd，年份留空。电子学院《人才培养工作简报》
  2013 年第 2 期优博基金申请表：刘斯扬 11 级、指导教师孙伟锋、硕博连读（上批 PDF 抓取失败遗留，本轮原件核到）。
- Jing Zhu（祝靖）→ Shengli Lu（陆生礼），phd，年份留空。同表：祝靖 11 级、指导教师陆生礼、硕博连读。
- Kuikui Fan（范奎奎）→ Zhangcheng Hao（郝张成），phd，年份留空。
  2020 年江苏省优秀博士学位论文名单：东南大学范奎奎《宽带毫米波平面天线与太赫兹天线的研究》导师郝张成；
  名单未载学位年份，不填。
- Qianyun Lu（陆倩云）→ Chao Yu（余超），ms，年份留空。
  2019 年江苏省优秀学术学位硕士学位论文名单：陆倩云《面向 5G 宽带射频功率放大器的数字预失真技术研究》导师余超。

上海交通大学（4 边）：
- Ziheng Ding（丁子恒）→ Ronghong Jin（金荣洪），phd，2021。上交电院官网：
  「指导教师是金荣洪教授」，2021 年获上交电子科学与技术博士学位，可重构天线/相控阵。
- Fengyuan Zhu（朱丰源）→ Xiaohua Tian（田晓华），phd，2025。上交新闻学术网：
  「指导教师为田晓华教授」，2025 届博士，近零功耗物联网芯片。
- Yan Zhang（张妍）→ Junfa Mao（毛军发）+ Bin Xia（夏彬），co-advised ×2，2025。
  上交新闻学术网：「导师：毛军发教授，副导师：夏彬副研究员」，2025 年获上交博士学位，微波无源器件。
- 未入：张子恒 → 朱逸萧（硕士，光互连方向，非模拟/RF/数字电路口径）；
  东南毕恒昌 → 孙立涛（石墨烯器件，口径外）等检索偶遇项未入。

## 5. Kaiyuan Yang（Michigan）— 未核到 Chair 页，入边 0

Michigan ECE Alumni in Academia 页原文仅 `Kaiyuan Yang (PHD 2017; Dennis Sylvester)`，
无 Advisor 措辞（与上批相同）。搜索摘要中 `Advisors: Richard Brown and Dennis Sylvester`
经核对属 Matthew R. Guthaus 条目，非 Kaiyuan Yang，未误入。
答辩题 `Circuit Techniques for Low-Power and Secure Internet-of-Things Systems`（2017-05-11）已确认，
但 Deep Blue 学位论文 chair/committee 字段与 Sylvester 组 alumni 页本轮未核到导师措辞，不入，仍为遗留。

## 汇总

| 项 | 入边 |
|---|---|
| 1 Makinwa | 5 |
| 2 VT CPES | 3 |
| 3 Wooley/Laskar/Tentzeris/Rebeiz | 2+5+7+7=21 |
| 4 东南/上交 | 8 |
| 5 Kaiyuan Yang | 0 |
| 合计 | 37 |

中文名新增 13 条（祝靖、陆生礼、范奎奎、郝张成、陆倩云、余超、丁子恒、金荣洪、
朱丰源、田晓华、张妍、毛军发、夏彬）；field_tags 新增 39 条（陆倩云存量已有，未重复）。

仍未核：Wooley Academic Tree 15 人名单逐人、Laskar 约 32 人余者（Pham/Perumana/Sarkar 等）、
Tentzeris 6 人（I.-K. Kim/J. H. Lee/T. Wu/S. Kim 2011/H. Lee/Anya Traille 全名或学位机构）、
Rebeiz UCSD 期 5 人 + Mollenkopf、Kaiyuan Yang Chair 页。
