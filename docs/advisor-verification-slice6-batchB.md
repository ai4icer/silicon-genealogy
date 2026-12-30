# 第六切片批次B核查日志 — 候选第 45–88 条（2026-12-30）

范围：`data/advisor_candidates.csv` 第 45–88 条数据行（不含表头，按文件顺序），共 44 条。
先与 `data/advisor_edges.csv` 现有 470 条按学生+导师比对（忽略 dblp 编号后缀与姓名变体），
已在库记 `already_verified` 不重复入。其余逐条查公开页面：措辞明确支持导师关系
（advisor / supervisor / 指导的博士生 / 毕业生名单等）才记证实；
仅合著、同实验室、同机构不算。找到真实导师为不同人记证伪，真实边按同样标准入边。
学位机构与年份无公开证据时留空，不推测；年份记录不一致时留空并标注。

产出：`data/advisor_edges_slice6_batchB.csv`，新增 **10 条**，confidence 全 L1、status 全 verified。
与现有 470 条按学生+导师去重：交集 **0**。未改 `data/advisor_edges.csv` 本体，未 commit/push。

## 分布计数

| 判定 | 条数 |
|---|---|
| already_verified | 5 |
| 证实 | 6 |
| 证伪 | 5 |
| 无法证实 | 28 |
| 合计 | 44 |

新增边 10 条：Dongseok Shin → Kwang-Jin Koh；Ye Zhang → Stefan Heinen；
Colin Weltin-Wu → Ian Galton（postdoc）、Yannis P. Tsividis（phd，核查中另行确认的博士导师）；
Yuanfeng Sun → Woogeun Rhee（co-advised，核查中另行确认，候选导师本身未证实）；
Liqun Feng → Woogeun Rhee（证伪后真实边）；Zonglin Ye → Zheng Wang；
Junjun Qiu → Kenichi Okada；Sachin Kalia → Ramesh Harjani（证伪后真实边）；
Dhon-Gue Lee → Patrick P. Mercier。

## 逐条判定

| # | 学生 | 候选导师 | 判定 | 理由 | 查过来源 |
|---|---|---|---|---|---|
| 45 | Romesh Kumar Nandwana | Pavan Kumar Hanumolu | already_verified | 同一学生+导师边已在库（phd, University of Illinois at Urbana-Champaign, 2017） | https://www.ideals.illinois.edu/items/102771 |
| 46 | Dongseok Shin | Kwang-Jin Koh | 证实 | Virginia Tech MICS 新闻明写「Dongseok Shin (advisor: Koh) successfully defended his Ph.D. dissertation」（2017-05-25） | https://www.mics.ece.vt.edu/News/News20170.html |
| 47 | Ye Zhang | Stefan Heinen | 证实 | RWTH Aachen 博士论文致谢明写「my adviser Prof. Dr.-Ing. Stefan Heinen」，口试日期 2016-12-13 | http://publications.rwth-aachen.de/record/684660/files/684660.pdf |
| 48 | Colin Weltin-Wu | Ian Galton | 证实 | UCSD Integrated Signal Processing Group 校友页列「Colin Weltin-Wu, Postdoctoral Fellow (2014–2015)」，该组 Principal Investigator 为 Ian Galton，入 postdoc 边、年份留空；另确认其博士导师为 Yannis P. Tsividis（学位论文记录 Thesis advisor 字段，Columbia University，年份记录 2011/2012 不一致故留空），一并入边 | https://ispg.ucsd.edu/group-alumni/ ; https://ispg.ucsd.edu/principal-investigator/ ; https://openlibrary.org/works/OL32847223W/Design_and_Optimization_of_Low-power_Level-crossing_ADCs |
| 49 | Luca Fanori | Pietro Andreani | 无法证实 | Fanori 博士学位来自 University of Pavia，其后在 Lund University 做博士后；与 Andreani 合著，且曾任他人 co-supervisor，未找到 Andreani 为其导师的明确措辞 | https://lucris.lub.lu.se/ws/files/34163537/Ahmed_Mahmoud_PhD_thesis.pdf |
| 50 | Wanghua Wu | John R. Long | already_verified | 已在库为 John Long（同一人姓名变体，co-advised, Delft University of Technology, 2013），不重复入边 | 候选证据 DOI 与在库边比对 |
| 51 | Te-Wen Liao | Chung-Chih Hung | 无法证实 | 作者简介称其 2008 年于 National Chiao Tung University 获 M.S.；机构典藏有其学位论文题名记录，未确认指导教授字段，未见明确导师措辞 | https://ir.lib.nycu.edu.tw:443/browse?type=author&value=Chung-Chih+Hung |
| 52 | Julie R. Hu | Brian P. Otis | 无法证实 | 仅见 University of Washington 合著，未找到学位论文或 advisor 措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 53 | Yuanfeng Sun | Zhihua Wang | 无法证实 | 清华同机构合著，未见 Zhihua Wang 为其导师的明确措辞；Woogeun Rhee 学生名单列「Yuanfeng Sun* (Ph.D. 2011)」，脚注 * 为 co-advising students，据此另入 co-advised 真实边一条，候选导师本身仍未证实 | https://www.sic.tsinghua.edu.cn/homepage_students_rhee.pdf ; https://icas.tsinghua-sz.edu.cn/WebPublications/PaperDetail/504?unit=1002 |
| 54 | Chao-Ching Hung | Shen-Iuan Liu | 无法证实 | 仅见 National Taiwan University 合著，未见明确导师措辞 | http://cc.ee.ntu.edu.tw/~ecl/Professor/Professor.htm |
| 55 | Kun-Seok Lee | Byeong-Ha Park | 无法证实 | 合著时均在 Samsung Electronics；另有来源称其 Ph.D. 为 Georgia Institute of Technology，真实导师未找到，不足以记证伪 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 56 | Can Livanelioglu | Taekwang Jang | 无法证实 | ETH 页面称其为该组博士生，同页对他人有 under the supervision of 措辞但未点名本人，未见明确导师措辞 | https://circuit.ee.ethz.ch/awards.html ; https://orcid.org/0000-0001-7123-5761 |
| 57 | Dingxin Xu | Kenichi Okada | 无法证实 | Okada Laboratory 毕业生页列 Dingxin Xu 博士毕业 2024/9，系新闻称其为 Okada Lab. 博士生；页面未写 advisor 措辞，未找到其学位论文指导教员记录，按既往口径不入边 | https://www.ssc.p.isct.ac.jp/en/people/ob/ ; https://educ.titech.ac.jp/ee/eng/news/2024_04/065835.html |
| 58 | Xiangjian Kong | Chunbing Guo | 无法证实 | 同在 Guangdong University of Technology 合著；Guo 主页泛称博士生导师，未点名 Kong | https://english.gdut.edu.cn/info/1025/1091.htm |
| 59 | Li Wang | C. Patrick Yue | already_verified | 同一学生+导师边已在库（phd, Hong Kong University of Science and Technology, 2021） | https://icdc.hkust.edu.hk/alumni |
| 60 | Michele Rossoni | Salvatore Levantino | 证伪 | Politecnico di Milano DEIB 答辩页列 Supervisor 为 Andrea Leonardo Lacaita，真实边已在库，无新增 | https://www.deib.polimi.it/eng/events/details/3519 |
| 61 | Stefano Gallucci | Salvatore Levantino | 无法证实 | ARPLab 页列其为 Ph.D. Students / Research Assistants，该实验室有多位教授，未点名导师 | https://arplab.deib.polimi.it/?page_id=7 |
| 62 | Dihang Yang | Reed Parker | 证伪 | 博士导师为 Asad A. Abidi（UCLA 页写「Dihang Yang (Advisor: Abidi)」），真实边已在库；Reed Parker 为合著者，无导师措辞 | https://www.ee.ucla.edu/2016-2017-broadcom-fellowship-recipients/ |
| 63 | Chawin Khongprasongsiri | Teerachot Siriburanon | 无法证实 | 仅见 University College Dublin 合著，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 64 | Ningyuan Zhang | Huailin Liao | 无法证实 | 北京大学新闻称其为廖怀林教授团队博士生、廖怀林为通讯作者，无「指导」点名措辞，按严格标准不入 | https://ic.pku.edu.cn/xwdt/c83a4b6947e244a79eae1daa0c22dcae.htm |
| 65 | Daxu Zhang | Kenichi Okada 0001 | 无法证实 | Okada Laboratory 成员页列其为 Doctor Course Students 之一，同实验室表述不算导师证据 | https://www.ssc.p.isct.ac.jp/en/people/ |
| 66 | Yongqi Hu | Xufeng Kou | 无法证实 | 仅见 ShanghaiTech University 合著，未见点名导师措辞 | https://sist.shanghaitech.edu.cn/kouxf_en/list.htm |
| 67 | Mahmoud A. Khalil | Pavan Kumar Hanumolu | 无法证实 | Illinois 课题组目录列 Hanumolu 为 Faculty、Khalil 为 Ph.D. Students，无 advisor 点名措辞 | https://icsg.csl.illinois.edu/members/mahmoud-khalil/ ; https://icsg.csl.illinois.edu/members/ |
| 68 | Seheon Jang | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介；KAIST 新闻的实验室归属措辞点名的是他人，未点名本人 | https://ee.kaist.ac.kr/en/presses/22886/ |
| 69 | Francesco Tesolin | Salvatore Levantino | already_verified | 同一学生+导师边已在库（phd, Politecnico di Milano, 2024） | https://www.deib.polimi.it/eng/events/details/2913 |
| 70 | Liqun Feng | Zhihua Wang 0001 | 证伪 | Woogeun Rhee 学生名单列 Liqun Feng 于 Ph.D. students 且无 co-advising 标记，Caltech 个人页确认其 Ph.D. 来自 Tsinghua University（2025）；未见 Zhihua Wang 导师措辞，入真实边 Liqun Feng → Woogeun Rhee | https://www.sic.tsinghua.edu.cn/homepage_students_rhee.pdf ; https://www.mics.caltech.edu/lab-member/liqun-feng/ |
| 71 | Zonglin Ye | Zheng Wang 0050 | 证实 | 电子科技大学新闻明写「王政教授指导的博士生叶宗霖、耿新林为共同第一作者，王政教授为通讯作者」，论文 DOI 与候选证据一致；学位年份未载，留空 | https://news.uestc.edu.cn/info/1005/6586.htm |
| 72 | Riccardo Moleri | Salvatore Levantino | 无法证实 | ARPLab 页列其为 Ph.D. Students / Research Assistants，该实验室有多位教授，未点名导师 | https://arplab.deib.polimi.it/?page_id=7 |
| 73 | Yiqing Xu | Liyuan Liu | 无法证实 | 仅见中国科学院半导体研究所合著；Liyuan Liu 主页确认其为博士生导师但未点名学生 | https://people.ucas.ac.cn/~0022130 |
| 74 | Yongwoo Jo | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介，未见明确导师措辞 | https://jicas.idec.or.kr/index.php/JICAS/article/view/213 |
| 75 | Junjun Qiu | Kenichi Okada 0001 | 证实 | Tokyo Institute of Technology 学位论文记录（授与日 2022-06-30）论文要旨表列「Student's Name QIU JUNJUN / Academic Supervisor (main) 岡田健一」 | https://t2r2.star.titech.ac.jp/rrws/file/CTT100869854/ATD100000413/ ; https://www.ssc.p.isct.ac.jp/en/people/ob/ |
| 76 | Zunsong Yang | Tetsuya Iizuka | 无法证实 | Ph.D. 来自 University of Macau（2021，导师 Yong Chen 与 Pui-In Mak 已在库），其后在 University of Tokyo 任博士后；未找到 Iizuka 为其博士后导师的明确措辞 | https://orcid.org/0000-0001-8539-8481 |
| 77 | Wen Chen | Xun Luo | 无法证实 | 仅见 University of Electronic Science and Technology of China / Shenzhen University 合著，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 78 | Yixi Li | Liyuan Liu | 无法证实 | 仅见中国科学院半导体研究所合著；Liyuan Liu 主页未点名学生 | https://people.ucas.ac.cn/~0022130 |
| 79 | Hyojun Kim | Deog-Kyoon Jeong | 无法证实 | 仅见 Seoul National University 合著，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 80 | Chanwoong Hwang | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 81 | Dihang Yang | Weiyu Leng | 证伪 | 博士导师为 Asad A. Abidi（博士论文委员会主席，UCLA 2019），真实边已在库；Weiyu Leng 为合著者，无导师措辞 | https://escholarship.org/content/qt9z61443s/qt9z61443s_noSplash_d8930c653c5a3e9fc8172d536c6d087a.pdf |
| 82 | Hangi Park | Jaehyouk Choi | 无法证实 | 仅见合著与在读学位简介，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 83 | Sachin Kalia | Swaminathan Sankaran | 证伪 | University of Minnesota 博士论文（2015）扉页列 PROF. RAMESH HARJANI，致谢称 Sankaran 为实习期间 Kilby Labs 的 senior；入真实边 Sachin Kalia → Ramesh Harjani | https://conservancy.umn.edu/server/api/core/bitstreams/a3677a36-96e3-4bbe-bff6-07f44a1730d1/content |
| 84 | Yeonggeun Song | Deog-Kyoon Jeong | 无法证实 | 仅见 Seoul National University 合著，未见明确导师措辞 | 候选证据 DOI 与公开检索（导师措辞无结果） |
| 85 | Enrique Alvarez-Fontecilla | Ian Galton | already_verified | 同一学生+导师边已在库（phd, University of California, San Diego, 2021） | https://ispg.ucsd.edu/uploads/2021/04/eaf_thesis2021.pdf |
| 86 | Dhon-Gue Lee | Patrick P. Mercier | 证实 | UC San Diego 博士论文（2019）委员会列「Professor Patrick P. Mercier, Chair」 | https://escholarship.org/content/qt0ww702v8/qt0ww702v8.pdf?t=pxps67 |
| 87 | Minseob Lee | Jae-Yoon Sim | 无法证实 | 仅见 POSTECH 合著与实验室出版物列表，未见明确导师措辞 | https://pics.postech.ac.kr/publication/international-journals/2019 |
| 88 | Feifan Hong | Teerachot Siriburanon | 无法证实 | 本人公开帖称 Siriburanon 与 Staszewski 为 mentors 并感谢 guidance，未用 supervisor 点名；同帖聚合内容中另有 supervisor 表述但上下文不清晰，不据此判定 | https://www.linkedin.com/posts/feifan-hong-549060261_vlsi-jssc-millimeterwave-activity-7414284613474381824-qWFj ; https://people.ucd.ie/teerachot.siriburanon/professional |

## 说明

- 第 50 条候选导师写作 John R. Long，在库边写作 John Long，为同一人姓名变体，
  计 already_verified，避免重复边。
- 第 48 条候选关系为博士后阶段：校友页列 Postdoctoral Fellow 时段、课题组
  Principal Investigator 页点名 Ian Galton，原文措辞已写入 CSV 的 evidence_note，
  便于后续复核；其博士导师边另有学位论文记录支持，年份记录不一致故留空。
- 第 53 条候选导师未证实，但核查中确认 Woogeun Rhee 为其 co-advising 导师之一，
  该真实边一并入 CSV 并在 evidence_note 中注明候选导师未获该来源支持。
- 第 57 条实验室毕业生页未写 advisor 措辞，与既往口径一致，未入边；
  后续如出现其学位论文指导教员记录，可再核。
- 无法证实条目均只见合著、同机构或同实验室证据，未入边；后续如出现学位论文库、
  实验室毕业生名单等明确措辞来源，可再核。
