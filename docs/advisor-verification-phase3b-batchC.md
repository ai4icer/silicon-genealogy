# Advisor verification — Phase 3b Batch C（二期遗留余者补全）

日期：2026-12-30。范围：Bruce Wooley（Stanford）、Joy Laskar / Manos Tentzeris（Georgia Tech）、Gabriel Rebeiz（UCSD）余下毕业生定向补全；Kaiyuan Yang Michigan 学位论文 Chair 原文再试。

## 证据纪律与方法

- 每条入边均打开公开原文页核措辞（advisor / Chair 等明确学位指导措辞）；`evidence_url` 为原文页，`evidence_note` 摘关键措辞。搜索摘要、Academic Tree 未验证名单、合著、同实验室、致谢感谢均不作证据。
- 模型线索仅作检索路径参考：Wooley 靠 Stanford SearchWorks/Stacks 核 Principal Adviser 与 committee 之别；Laskar 无维护中的 GEDC alumni 页、靠 Georgia Tech 学位库反查；Tentzeris ATHENA Lab team 页 Lab Alumni 仅近期名单（本批打开核对，最早到 2013 年 Trang Thai，早期余者不在页上）；Rebeiz 该线索未识别院校，未采用。模型说法未作任何边的证据。
- 去重：对 `data/advisor_edges.csv`（1,898 条边）做姓名归一化（去重音、去非字母数字、小写）(student, advisor) 比对；本批 13 条均非重复。field_tags 与存量比对，John Papapolymerou 已有 `rf` 标签不重复打；其余新增学者 12 人打 `rf`。
- 中文名：本批新增学者无公开汉字证据，`name_zh_phase3b_batchC.csv` 只有表头（新增 0），不按拼音猜汉字（Kwan-Woo Kim、Jong-Hoon Lee 等为韩国名）。

## 新增边 13 条（分导师）

### Joy Laskar 线：4 名学生、6 条边（含共导伙伴 2 条）

1. **Deukhyoun Heo → Joy Laskar，phd，Georgia Institute of Technology，2000**。WSU 托管 CV 原文：Georgia Institute of Technology「Doctor of Philosophy in Electrical Engineering, December 2000」，「Advisor: Pettit Professor Joy Laskar」。CV 页正文未印姓名，身份与拼写以 WSU 官方 profile（dheo，Deukhyoun Heo，GT PhD 2000，学位年份与 CV 一致）核定。此人不在 Academic Tree 32 人线索名单内，为学位库外新发现。
2. **Kwan-Woo Kim → Joy Laskar，phd，GT，2009**。GT Repository：`dc.contributor.advisor | Laskar, Joy`，author `Kim, Kwan-Woo`，Ph.D.，issued 2009-11-12。
3. **Kongpop U-yen → John Papapolymerou + Joy Laskar，co-advised ×2，GT，2006**。GT Repository 两行 advisor（Papapolymerou, John / Laskar, Joy），author `U-yen, Kongpop`，Ph.D.，issued 2006-11-17。
4. **Mikkel Andrey Thomas → Nan Marie Jokerst + Joy Laskar，co-advised ×2，GT，2008**。GT Repository 两行 advisor（Jokerst, Nan Marie / Laskar, Joy），author `Thomas, Mikkel Andrey`，Ph.D.，issued 2008-10-14。Nan Marie Jokerst 为存量新导师，同步打 `rf` 标签。

重复不入：Padmanava Sen → Joy Laskar 的 GT 记录页（advisor Laskar, Joy，issued 2007-11-06）本批复核确认，但存量已有该边（年份因 2007/2008 冲突留空），不重复入。GT 学位库同检索浮现的 Joshua Bergman（2004）、Anand Raghavan（2007）、Nuttapong Srirattana（2005，Allen+Laskar 共导）、Sangwoong Yoon（2004）均为存量边，不重复入。

排除：Guizhen Zheng（2005 PhD）GT 记录 advisor 为 John Papapolymerou、Laskar 仅 committeeMember，致谢措辞含糊冲突，不入 Laskar 边。Arun Rachamadugu、Nicolas Dudebout、Eric A. Juntunen、Gopal B. Iyer 为 Laskar 指导的 M.S. 论文，沿前批 Laskar PhD-only 口径不入。Kevin Shun-Chieh Chuang 导师为 Gee-Kung Chang（前批已排除），勿重入。

### Manos M. Tentzeris：4 条边（PhD 3 + MS 1）

1. **Jong-Hoon Lee → Manos M. Tentzeris，phd，GT，2007**（CV 余者 J. H. Lee）。GT Repository：`dc.contributor.advisor | Tentzeris, Emmanouil M.`，author `Lee, Jong-Hoon`，Ph.D.，issued 2007-07-05。
2. **Stephen T. Kim → Manos M. Tentzeris，phd，GT，2011**（CV 余者 S. Kim 2011，与 Sangkil Kim 2014 非同一人）。GT Repository advisor Tentzeris，author `Kim, Stephen T.`，PhD，issued 2011-12-12，题名与 CV 条目一致。
3. **Hyun-Woong Kim → Manos M. Tentzeris，phd，GT，2012**（学位库新发现，不对应 CV 余者 H. Lee）。GT Repository advisor Tentzeris，author `Kim, Hyun-Woong`，PhD，issued 2012-03-28。
4. **Anya N. Traille → Manos M. Tentzeris，ms，GT，2009**。GT 硕士论文题名页：Anya N. Traille，MS，Georgia Institute of Technology，December 2009；批准页「Dr. Manos M. Tentzeris, Advisor」。仅入 MS 边；其后 LAAS-CNRS 博士共导（H. Aubert）学位机构与导师措辞仍未核到原文，不入博士边。

冲突不入：Ali Tawfiq Alreshaid 的 GT 记录页显示 Tentzeris + Mohammad S. Sharawi 双 advisor（2022），但存量已有 `Ali Alreshaid → Manos M. Tentzeris, phd, 2022`（非 co-advised，证据为 Tentzeris CV）。为免与存量口径冲突，本批不新增 Sharawi 共导边、不改存量；待合并时由维护者决定是否把存量改为 co-advised ×2。

仍缺原文：I.-K. Kim（Yonsei，共导 J.-G. Yook，CV 记 2006 毕业）、T. Wu（2011，题名 *Integrated Antennas for Communication and Sensing Applications*，CV 仅缩写、GT 学位库未检索到对应记录页）、H. Lee（2013）、Anya Traille 博士学位（LAAS-CNRS）。

### Gabriel Rebeiz：3 条边

均为 UCSD eScholarship 学位论文题名页「Committee in charge: Professor Gabriel (M.) Rebeiz, Chair」，本批逐条打开 PDF 原文复核：

1. **Mohammed Ahmed El-Tanani → Gabriel Rebeiz，phd，UCSD，2009**。
2. **Hyunchul Chung → Gabriel Rebeiz，phd，UCSD，2018**（致谢另称 adviser，与题名页一致）。
3. **Kerim Kibaroglu → Gabriel Rebeiz，phd，UCSD，2018**。

仍不入：Ramadan A. Alhalabi（2010）仅第三方镜像 PDF、无 eScholarship 原件；Carson R. White（2008）仅 scispace 镜像显示 Michigan 委员会 Sarabandi/Rebeiz 双 Co-Chair、无原始学位库页（找到 Michigan Deep Blue 原件后可入 co-advised ×2）；Yusuf Atesal、Ozgur Inac、Sang-Young Kim、Woorim Shin、Bon-Hyun Ku（postdoc）仅 UCSD 新闻称 worked with / PhD alumnus，无导师措辞；Steven Mollenkopf（MS）仅二手转引。

### Bruce Wooley：新增 0 条

Academic Tree 线索 16 人（全部 Unverified）逐人核后，余者仍无 advisor 原文：

- Hyunsik Park：Wooley 组研究页仅「Faculty: Bruce Wooley / Student: Hyunsik Park」+「Ph.D., Stanford, 2008」，无 advisor/supervisor/chair 明确措辞，且年份与线索 2009、IEEE bio 2009 年初「仍在攻读」冲突。按硬纪律不入（前批 Sang-Min Lee 的组页口径不扩大）。
- James Pan、David B. Barkin、Kambiz Kaviani 等本批定向检索只见学位年份、合著、组内成员信息，无 Primary Adviser 原文；Kaviani 合著页同时列 Khuri-Yakub 与 Wooley，导师归属不明，不入。
- Martin Krämer 致谢「coadvisers」措辞与签名页（Primary Adviser 为 Boris Murmann）不一致，维持前批 reader 排除；Drew Wingard 等 associate advisor/reader 继续排除；David K. Su、Brian P. Brandt、Sha Rabii 前批已查无导师措辞。
- 仍缺原文名单：Ali Tabatabaei、Dwight U. Thompson、James Pan、Katelijn Vleugels、Alireza Shirvani Mahdavi、Kambiz Kaviani、David B. Barkin、Lalitkumar Y. Nathawad、KiYoung Nam、Sotirios Limotyrakis、Scott D. Kulchycki、Amirpouya Kavousian、Hyunsik Park、Angel Abusleme（Razavi、Boser 已在存量）。

### Laskar 仍缺原文

Academic Tree 32 人线索中除存量与本批新增外，Anh-Vu Pham（仅学位证据）、Bevin Perumana（仅线索+共著）、Saikat Sarkar（仅二手转引）维持不入；Seungyup Yoo、Albert Sutono、Babak Matinpour、Daniela Staiculescu、Hongwei Liang、Yi-Jan E. Chen、Arvind Raghavan、Edward Gebara、Mekita F. Davis、Carl S. Chun、Moonkyun Maeng、Yunseo Park、Bhaskar Banerjee、Franklin Bien、Rajarshi Mukhopadhyay、Mi-Young Ahn、Soumya Chandramouli、Kyu H. An、Oh-Hyeon Lee 等早期（1999–2009）毕业生 GT 学位库记录不全，本批 `dc.contributor.advisor | Laskar, Joy` 检索未浮现其记录页，仍缺 advisor 原文。自述约 41 名 GT 博士毕业生与存量+本批合计仍有差距，早期毕业生是主要缺口。

## Kaiyuan Yang：入边 0（仍未找到 Chair 原文）

本批检索路径与结果：

1. 题名检索 `"Circuit Techniques for Low-Power and Secure Internet-of-Things Systems" Kaiyuan Yang dissertation chair`：只返回 Michigan ECE PhD Defenses 2017 页（答辩题与日期 2017-05-11，无导师）与 Rice 新闻，无学位论文原文。
2. `site:deepblue.lib.umich.edu Kaiyuan Yang dissertation`：无结果。Deep Blue 未检索到其学位论文记录页。
3. `"Kaiyuan Yang" advisor Sylvester Michigan PhD` 并打开 Michigan ECE Alumni in Academia 原文页：条目为「Kaiyuan Yang (PHD 2017; Dennis Sylvester)」，同页多数条目写作「Advisor: X」，此条目无 Advisor 措辞；页首「Doctoral students advised by our faculty」为全页说明，不能替代逐人明确措辞。搜索摘要中「Advisors: Richard Brown and Dennis Sylvester」属 Matthew R. Guthaus 条目，非 Kaiyuan Yang，勿误入。
4. Rice SIMS Lab 本人页：仅 Ph.D. Michigan 2017 学位信息，无导师措辞；其余为合著论文（与 Blaauw、Sylvester 合著不入边）。

结论：无明确 advisor/chair 原文，入边 0。后续若取得 Michigan 学位论文签名页/Deep Blue 记录或本人 CV 中导师字段，再入边（导师人选不预设）。

## 产出与校验

- `data/advisor_edges_phase3b_batchC.csv`：13 条边（Laskar 线 6 含共导伙伴 2、Tentzeris 4、Rebeiz 3、Wooley 0、Kaiyuan Yang 0），confidence 全 L1，status 全 verified。
- `data/name_zh_phase3b_batchC.csv`：只有表头，中文名新增 0。
- `data/field_tags_phase3b_batchC.csv`：12 人 `rf`（11 名新增学生 + Nan Marie Jokerst）。
- 本日志。未改其他文件、未合并、未推送。
