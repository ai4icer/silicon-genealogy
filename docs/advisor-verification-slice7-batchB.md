# 第七切片批次B核查日志 — 候选 idx 47–91（2026-12-30）

范围：`/tmp/candidates91.tsv` 第 47–91 行，共 45 条。判定口径同第六切片批次B：
措辞明确支持导师关系（advisor / supervisor / promotor / 指导的博士生 / 毕业生名单等）才记证实；
仅合著、同实验室、同机构不算；真实导师为不同人记证伪，真实边按同样标准入边；争议即隐藏。
名单标记 `already_verified` 的 6 条直接记该判定不重复查；另有 3 条名单未标记但同边已在主库
（idx 50 姓名变体 John R. Long = John Long、idx 71、75），亦记 already_verified 不重复入边。
其余条目中与第六切片批次B重叠者沿用其已查来源与判定，本批对 idx 88–91 及重点未决条目
（56、57、67、68/74/80/82、79/84、87、91）做了新一轮公开检索，结论无变化者注明。

产出：`data/advisor_edges_slice7_batchB.csv`，新增 **4 条**，confidence 全 L1、status 全 verified。
未改 `data/advisor_edges.csv` 本体，未 commit/push。

## 分布计数

| 判定 | 条数 |
|---|---|
| already_verified | 9 |
| 证实 | 1 |
| 证伪 | 6 |
| 无法证实 | 29 |
| 合计 | 45 |

新增边 4 条：Xiang Gao → Bram Nauta（phd，证伪后真实边）、
Xiang Gao → Eric A. M. Klumperink（co-advised，核查中另行确认）；
Subhanshu Gupta → David J. Allstot（co-advised，证实）、
Subhanshu Gupta → Jacques C. Rudell（co-advised，核查中另行确认）。
其余证伪条目（60、62、70、81、83）的真实边均已在主库，无新增。

## 逐条判定

| idx | 学生 | 候选导师 | 判定 | 理由 | 查过来源 |
|---|---|---|---|---|---|
| 47 | Ye Zhang | Stefan Heinen | already_verified | 名单标记 already_verified，同边已在主库（phd, RWTH Aachen University, 2016），不重复查 | 主库比对 |
| 48 | Colin Weltin-Wu | Ian Galton | already_verified | 名单标记 already_verified，同边已在主库（postdoc, UC San Diego），不重复查 | 主库比对 |
| 49 | Luca Fanori | Pietro Andreani | 无法证实 | 博士学位来自 University of Pavia，其后在 Lund University 做博士后；与 Andreani 合著，未找到 Andreani 为其导师的明确措辞 | https://lucris.lub.lu.se/ws/files/34163537/Ahmed_Mahmoud_PhD_thesis.pdf |
| 50 | Wanghua Wu | John R. Long | already_verified | 名单未标记，但同边已在主库为 John Long（同一人姓名变体，co-advised, TU Delft, 2013），不重复入边 | 主库比对 |
| 51 | Te-Wen Liao | Chung-Chih Hung | 无法证实 | 作者简介称 2008 年于 National Chiao Tung University 获 M.S.；未确认学位论文指导教授字段，无明确导师措辞 | https://ir.lib.nycu.edu.tw:443/browse?type=author&value=Chung-Chih+Hung |
| 52 | Julie R. Hu | Brian P. Otis | 无法证实 | 仅见 University of Washington 合著，未找到学位论文或 advisor 措辞 | 公开检索（导师措辞无结果） |
| 53 | Yuanfeng Sun | Zhihua Wang | 无法证实 | 清华同机构合著，未见 Zhihua Wang 导师措辞；其 co-advised 导师 Woogeun Rhee 边已在主库 | https://www.sic.tsinghua.edu.cn/homepage_students_rhee.pdf |
| 54 | Chao-Ching Hung | Shen-Iuan Liu | 无法证实 | 仅见 National Taiwan University 合著，未见明确导师措辞 | http://cc.ee.ntu.edu.tw/~ecl/Professor/Professor.htm |
| 55 | Kun-Seok Lee | Byeong-Ha Park | 无法证实 | 合著时均在 Samsung Electronics；另有来源称其 Ph.D. 为 Georgia Institute of Technology，真实导师未找到，不足以记证伪 | 公开检索（导师措辞无结果） |
| 56 | Can Livanelioglu | Taekwang Jang | 无法证实 | ETH 页称其为 EECIS 组博士生/未来博士生，同页 under the supervision of 措辞点名的是他人，未点名本人 | https://circuit.ee.ethz.ch/awards.html |
| 57 | Dingxin Xu | Kenichi Okada | 无法证实 | Okada Laboratory 毕业生页列博士毕业 2024/9、系新闻称 Okada Lab. 博士生；无 advisor 点名措辞，未找到学位论文指导教员记录，按既往口径不入边 | https://www.ssc.p.isct.ac.jp/en/people/ob/ |
| 58 | Xiangjian Kong | Chunbing Guo | 无法证实 | 同在 Guangdong University of Technology 合著；Guo 主页泛称博士生导师，未点名 Kong | https://english.gdut.edu.cn/info/1025/1091.htm |
| 59 | Li Wang | C. Patrick Yue | already_verified | 名单标记 already_verified，同边已在主库（phd, HKUST, 2021），不重复查 | 主库比对 |
| 60 | Michele Rossoni | Salvatore Levantino | 证伪 | Politecnico di Milano DEIB 答辩页列 Supervisor 为 Andrea Leonardo Lacaita，真实边已在主库，无新增 | https://www.deib.polimi.it/eng/events/details/3519 |
| 61 | Stefano Gallucci | Salvatore Levantino | 无法证实 | ARPLab 页列其为 Ph.D. Students / Research Assistants，该实验室有多位教授，未点名导师 | https://arplab.deib.polimi.it/?page_id=7 |
| 62 | Dihang Yang | Reed Parker | 证伪 | 博士导师为 Asad A. Abidi（UCLA 页写 Advisor: Abidi），真实边已在主库；Reed Parker 为合著者 | https://www.ee.ucla.edu/2016-2017-broadcom-fellowship-recipients/ |
| 63 | Chawin Khongprasongsiri | Teerachot Siriburanon | 无法证实 | 仅见 University College Dublin 合著，未见明确导师措辞 | 公开检索（导师措辞无结果） |
| 64 | Ningyuan Zhang | Huailin Liao | 无法证实 | 北京大学新闻称其为廖怀林教授团队博士生、廖怀林为通讯作者，无「指导」点名措辞 | https://ic.pku.edu.cn/xwdt/c83a4b6947e244a79eae1daa0c22dcae.htm |
| 65 | Daxu Zhang | Kenichi Okada 0001 | 无法证实 | Okada Laboratory 成员页列其为 Doctor Course Students 之一，同实验室表述不算导师证据 | https://www.ssc.p.isct.ac.jp/en/people/ |
| 66 | Yongqi Hu | Xufeng Kou | 无法证实 | 仅见 ShanghaiTech University 合著，未见点名导师措辞 | https://sist.shanghaitech.edu.cn/kouxf_en/list.htm |
| 67 | Mahmoud A. Khalil | Pavan Kumar Hanumolu | 无法证实 | Illinois 课题组目录列 Hanumolu 为 Faculty、Khalil 为 Ph.D. Students，2025-11-18 Final Exam 公告亦未写导师，无 advisor 点名措辞 | https://icsg.csl.illinois.edu/members/ ; https://calendars.illinois.edu/detail/3946?eventId=33537680 |
| 68 | Seheon Jang | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介；KAIST 新闻实验室归属措辞未点名本人 | https://ee.kaist.ac.kr/en/presses/22886/ |
| 69 | Francesco Tesolin | Salvatore Levantino | already_verified | 名单标记 already_verified，同边已在主库（phd, Politecnico di Milano, 2024），不重复查 | 主库比对 |
| 70 | Liqun Feng | Zhihua Wang 0001 | 证伪 | Woogeun Rhee 学生名单列 Liqun Feng 于 Ph.D. students 且无 co-advising 标记，真实边已在主库；未见 Zhihua Wang 导师措辞 | https://www.sic.tsinghua.edu.cn/homepage_students_rhee.pdf |
| 71 | Zonglin Ye | Zheng Wang 0050 | already_verified | 名单未标记，但同边已在主库（phd, UESTC），不重复入边 | 主库比对 |
| 72 | Riccardo Moleri | Salvatore Levantino | 无法证实 | ARPLab 页列其为 Ph.D. Students / Research Assistants，该实验室有多位教授，未点名导师 | https://arplab.deib.polimi.it/?page_id=7 |
| 73 | Yiqing Xu | Liyuan Liu | 无法证实 | 仅见中国科学院半导体研究所合著；Liyuan Liu 主页未点名学生 | https://people.ucas.ac.cn/~0022130 |
| 74 | Yongwoo Jo | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介，未见明确导师措辞 | https://jicas.idec.or.kr/index.php/JICAS/article/view/213 |
| 75 | Junjun Qiu | Kenichi Okada 0001 | already_verified | 名单未标记，但同边已在主库（phd, Tokyo Institute of Technology, 2022），不重复入边 | 主库比对 |
| 76 | Zunsong Yang | Tetsuya Iizuka | 无法证实 | Ph.D. 来自 University of Macau（2021，导师 Yong Chen 与 Pui-In Mak 已在主库），其后在 University of Tokyo 任博士后；未找到 Iizuka 为其博士后导师的明确措辞 | https://orcid.org/0000-0001-8539-8481 |
| 77 | Wen Chen | Xun Luo | 无法证实 | 仅见 UESTC / Shenzhen University 合著，未见明确导师措辞 | 公开检索（导师措辞无结果） |
| 78 | Yixi Li | Liyuan Liu | 无法证实 | 仅见中国科学院半导体研究所合著；Liyuan Liu 主页未点名学生 | https://people.ucas.ac.cn/~0022130 |
| 79 | Hyojun Kim | Deog-Kyoon Jeong | 无法证实 | 仅见 Seoul National University 合著，未见明确导师措辞 | 公开检索（导师措辞无结果） |
| 80 | Chanwoong Hwang | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介，未见明确导师措辞 | 公开检索（导师措辞无结果） |
| 81 | Dihang Yang | Weiyu Leng | 证伪 | 博士导师为 Asad A. Abidi（博士论文委员会主席，UCLA 2019），真实边已在主库；Weiyu Leng 为合著者 | https://escholarship.org/content/qt9z61443s/qt9z61443s_noSplash_d8930c653c5a3e9fc8172d536c6d087a.pdf |
| 82 | Hangi Park | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介，未见明确导师措辞 | 公开检索（导师措辞无结果） |
| 83 | Sachin Kalia | Swaminathan Sankaran | 证伪 | University of Minnesota 博士论文（2015）扉页列 PROF. RAMESH HARJANI，真实边已在主库；Sankaran 为实习期间 senior | https://conservancy.umn.edu/server/api/core/bitstreams/a3677a36-96e3-4bbe-bff6-07f44a1730d1/content |
| 84 | Yeonggeun Song | Deog-Kyoon Jeong | 无法证实 | 仅见 Seoul National University 合著，未见明确导师措辞 | 公开检索（导师措辞无结果） |
| 85 | Enrique Alvarez-Fontecilla | Ian Galton | already_verified | 名单标记 already_verified，同边已在主库（phd, UC San Diego, 2021），不重复查 | 主库比对 |
| 86 | Dhon-Gue Lee | Patrick P. Mercier | already_verified | 名单标记 already_verified，同边已在主库（phd, UC San Diego, 2019），不重复查 | 主库比对 |
| 87 | Minseob Lee | Jae-Yoon Sim | 无法证实 | 仅见 POSTECH 合著与实验室出版物列表，未见明确导师措辞 | https://pics.postech.ac.kr/publication/international-journals/2019 |
| 88 | Xiang Gao 0028 | Li Lin 0009 | 证伪 | Xiang Gao 博士学位来自 University of Twente（2010），学位论文列 Promotor: B. Nauta、Assistant Promotor: E. A. M. Klumperink；Li Lin 为其 Marvell 时期工业界合著者。入真实边 Xiang Gao → Bram Nauta（phd）与 → Eric A. M. Klumperink（co-advised），消歧后缀已去掉 | https://ris.utwente.nl/ws/files/6036605/thesis_X_Gao.pdf |
| 89 | Sangwoo Han | Jongsun Kim | 无法证实 | Hongik University 同机构合著，2012 年论文标 Han 为学生会员、Kim 为通讯作者；其 2016 年学位论文记录未确认指导教授字段，无明确导师措辞 | https://dcoll.hongik.ac.kr/srch/srchResultListByLink?keyword=%ED%95%9C%EC%83%81%EC%9A%B0&field=creator_all |
| 90 | Subhanshu Gupta | David J. Allstot | 证实 | UW ECE 新闻称 Gupta 为 UW EE 近期毕业生，明写「Their work was co-advised by Profs. Dave Allstot and Chris Rudell」；作者简介记 Ph.D. University of Washington 2010。入 co-advised 边两条（Allstot 与 Jacques C. Rudell） | https://www.ece.uw.edu/spotlight/best-student-paper-award-to-uw-ee-students-at-rfic-2011/ |
| 91 | Feifan Hong | Teerachot Siriburanon | 无法证实 | 本人公开帖称 Siriburanon 与 Staszewski 为 mentors 并感谢 guidance，未用 supervisor 点名本人；同帖 supervisor 表述指向他人（Anding Zhu），上下文不清晰，不据此判定 | https://www.linkedin.com/posts/feifan-hong-549060261_vlsi-jssc-millimeterwave-activity-7414284613474381824-qWFj |

## 说明

- idx 88/90 为本批新确认边：Xiang Gao 学位论文 promotor/assistant promotor 措辞明确；
  Subhanshu Gupta 的 co-advised 措辞来自 UW ECE 官方新闻，原文已写入 CSV evidence_note 便于复核，
  学位年份 2010 据其作者简介（个别二手页作 2011，未采用）。
- idx 50、71、75 名单未标 already_verified 但主库已有同边，合并时注意勿重复入。
- 无法证实条目均只见合著、同机构或同实验室证据，未入边；后续如出现学位论文库、
  实验室毕业生名单等明确措辞来源，可再核。
