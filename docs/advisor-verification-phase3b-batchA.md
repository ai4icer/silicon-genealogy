# 三期第二批 A 批核查日志（数字/EDA 定向名单，2026-12-30）

口径：每条入边均打开公开原文页核措辞（advisor/supervisor/chair/导师/指导等明确学位指导措辞，或导师本人主页 students/alumni 名单）；仅合著/同实验室/致谢感谢不入；争议冲突隐藏或年份留空并注明；Mathematics Genealogy/Wikipedia/模型说法只作线索不作证据。入边前与 `data/advisor_edges.csv`（1,898 边）做姓名归一化（去音标/标点/大小写，含 Mark Horowitz↔Mark A. Horowitz 变体）查重：本批 74 条候选全部无重复，重复 0。存量已有 Song Han→Mark Horowitz、Bharadwaj S. Amrutur→Mark A. Horowitz、Deming Chen→Jason Cong 未重复入。

产出：`data/advisor_edges_phase3b_batchA.csv` 74 边；`data/name_zh_phase3b_batchA.csv` 2 条；`data/field_tags_phase3b_batchA.csv` 76 条。未合并、未推送、未改其他文件。

## 1. Stanford Mark Horowitz（入 27）

证据主源：本人组页 https://vlsiweb.stanford.edu/people/ （"Faculty advisor: Mark Horowitz"；Recent Alumni 栏链接 "Click here for full list of all Mark's alumni students"）→ 全 alumni 论文表 https://vlsiweb.stanford.edu/people/alum/ 。该表含合导/图形学等非数字方向者，故不整表入，只取数字/VLSI/体系结构方向且无已知他导师冲突者；已知合导者记 co-advised。关键条目另开签名页/SDR 记录核措辞。

入（alumni 论文表，evidence_url 同上，note 逐条引日期与论文题）：Qiaoyi Liu 2023、Daniel Stanley 2023、Ankita Nayak 2023、Keyi Zhang 2022、Sung-Jin Kim 2021、Steven Herbst 2021、Zain Asgar 2015、Andrew Danowitz 2014、Megan A. Wachs 2013（co-advised）、James Mao 2013、Sameh Galal 2012、Metha Jeeradit 2011、Ofer Shacham 2011（co-advised）、Omid Jalal Azizi 2010（co-advised）、Alexandre Solomatnikov 2008、Amin Firoozshahian 2008、Elad Alon 2006、Ken Mai 2005、Aparna Bhatnagar 2005（co-advised）、Daniel K. Weinlader 2001、William F. Ellersick 2001、Kun-Yung Chang 1999。

入（逐篇原文）：Sabrina Liao 2014、Mehmet Ozan Kabak 2015（Stanford Digital Repository "Primary advisor: Horowitz, Mark"）；Samuel Palermo 2007（论文签名页 "(Mark A. Horowitz) Principal Adviser"）；Vladimir Stojanović 2004（论文致谢 "my two advisors. Prof. Mark Horowitz…"，另一位为其本科论文导师，非博士共导；论文署期 2004-09）；Azita Emami-Neyestanak 2004 co-advised（签名页 "Mark A. Horowitz (Principal Adviser)"，致谢 "my co-advisor Professor David Miller"）。

未入及原因：Chih-Kong Ken Yang 1998（致谢称三位教授 supervision、Horowitz 为 "best research adviser"，签名页 principal 未核清，歧义隐藏）；Xiling Shen 2008（细胞周期生物建模，非本批数字/VLSI 范围）；alumni 表中图形学/成像/生物等方向者（如 Ren Ng、Bennett Wilburn、Jing Xiong 等）多为他导师合导或非数字方向，未入；在读学生未入。SearchWorks 按 degree supervisor 检索为线索，未单独作证据。

## 2. Stanford Kunle Olukotun（入 7）

PPL 主页 https://ppl.stanford.edu/ 已打开，为 publications 页，未见 PhD Alumni 栏（页内检索 Alumni 无命中），故逐人核原文。

入：Lance Stirling Hammond 2001（论文签名页 "Oyeunle Olukotun (Principal Advisor)"，拼写照原文）；Valeria Bertacco 2003（Michigan CSE "one of his well-known advisees is our own Prof. Valeria Bertacco"，学位年据 U-M bio Stanford PhD 2003）；Brian David Carlstrom 2008 co-advised（本人页 "principal advisor Prof. Kunle Olukotun and co-advisor Prof. Christos Kozyrakis"）；Nathan Bronson（CMU PDL bio "got his PhD at Stanford advised by Kunle Olukotun"，年份原文未明示留空）；Chris De Sa 2017 co-advised（本人 Cornell 页 "advised by Kunle Olukotun and by Chris Ré"）；Olivia Hsu 2026 co-advised（CMU ECE bio "advised by Kunle Olukotun and Fredrik Kjolstad"，Education PhD 2026）；Woongki Baek 2010 co-advised（论文签名页 "Oyekunle Olukotun, Co-Adviser"，Primary 为 Kozyrakis）。

未入/查无证据：Jared Casper（只有合著，未找到导师原文）；Sewook Wee（致谢称 "my advisors" 但签名页 Principal Adviser 为 Kozyrakis、Olukotun 仅 reader，歧义排除）；Austen McDonald（导师为 Christos Kozyrakis）；在读学生（Qizheng Zhang、Jungwoo Kim、Gina Sohn、Tushar Swamy 等）未入。

## 3. UIUC Deming Chen（入 20：PhD 19 + postdoc 1）

证据主源：本人页 https://dchen.ece.illinois.edu/people.html "Alumni from UIUC" 板块（Ph.D. Graduates / Postdocs 分列，合导有标注）。Keith Campbell 另开 IDEALS 记录复核（Director/Chair 均为 Chen, Deming，PhD 2017）。

入 PhD：Lei Cheng 2007（co-advised with Martin Wong）、Chen Dong 2010、Lu Wan 2012、Alex Papakonstantinou 2012、Yun Heo 2015、Ying-Yu Chen 2015、Sven Choden Konigsmark 2017（co-advised with Martin Wong）、Keith Campbell 2017、Chen-Hsuan Lin 2018、Di He 2019、Yi Liang 2019、Ashutosh Dhar 2021、Sitao Huang 2021（co-advised with Wen-Mei Hwu）、Xinheng Liu 2022、Xiaofan Zhang 2022、Anand Ramachandran（本人页作 2023、IDEALS 记录作 2024，冲突，年份留空）、Wei Zuo 2023、Yuhong Li 2024、Hanchen Ye 2025。入 postdoc：Cong Hao（页作 Cong (Callie) Hao, 2017-2020）。

未入：同页 M.S. Graduates 约 35 人本批未入（本批以 PhD/postdoc 为主，名单在原文页可后续批次核）；Singapore ARCS/ADSC alumni 非 UIUC 学位，未入。

## 4. UIUC Martin D.F. Wong（入 13）

HKBU 现主页与 Mathematics Genealogy 只作线索（其 bio 称 supervised/graduated 65 PhD，未见公开学生名单页）；逐人以 UIUC IDEALS 学位论文记录核 "Director of Research (if dissertation) or Advisor (if thesis)" 与 "Doctoral Committee Chair(s)" 字段。IDEALS ECE 合集（ideals.illinois.edu/collections/446）为检索入口线索。

入（IDEALS 逐条打开）：Pei-Ci Wu 2015、Daifeng Guo 2019、Lijuan Luo 2011、Guannan Guo 2023 co-advised（Director 另列 Tsung-Wei Huang）、Tin-Yin Lai 2023、Zigang Xiao 2015、Yuelin Du 2014、Yan Tan 2010（Graduation 2010-12）、Hongbo Zhang 2012、Qiang Ma 2012（Graduation 2012-12）、Ting Yu 2014。入（Deming Chen 本人页标注 co-advised with Prof. Martin Wong）：Lei Cheng 2007、Sven Choden Konigsmark 2017。

未入/待核：Tsung-Wei Huang 2017、Chun-Xun Lin 2020、Chih-Shin Wang 2023（ms）有线索（论文 Chair/adviser 措辞）但本批未逐页打开核对，未入，留待后续批次；其余约 50 名博士毕业生未逐人定向核，不整表推断。

## 5. UIUC Rob Rutenbar（入 6，仅 UIUC 期）

证据：本人组页 https://www.rutenbar.pitt.edu/about/group ，标题 "PhD Students, Postdocs, Group Alums"，逐条注 (Illinois)/(CMU) 与 PhD Thesis 年份。按本批口径只取 UIUC 期。

入 PhD：Adel Ejjeh 2022、Tianqi Gao 2020、Glenn Ko 2017、Jungwook Choi 2015、Abner Guzmán-Rivera 2014。入 postdoc：Sunwoong Kim（Illinois Post-Doc 2017-2019，年份留空）。

未入：同页 CMU 期学生约 30 人（如 Amith Singhee 2008、John Cohn 1991、Ramesh Harjani 1989、Wangyang Zhang 2012 与 Xin Li 共导等）已查到但超出本批 UIUC 口径；Daniel McFarlin (CMU, Joint with Craig Zilles at Illinois) 2015 学位机构为 CMU，未入；Gi-Joon Nam (U. Michigan, joint) 未入。

## 6. 复旦大学数字/EDA 组（入 1，中文名 2）

入：Chunxiao Hu 胡春晓 → Hongtao Xu 徐鸿涛，phd，Fudan University，年份留空。证据：复旦集成电路与微纳电子创新学院教学成果页 https://icmne.fudan.edu.cn/jxcg/list.htm 「徐鸿涛老师指导的胡春晓博士获得2025年度复旦大学优秀博士学位论文」（学位年份原文未明示，不以获奖年充学位年）；英文名对应：复旦重点实验室论文合集 https://sklics.fudan.edu.cn/info/1046/1236.htm 署名 "Chunxiao Hu, Yun Yin, Hongtao Xu" 数字发射机论文，拼音+机构+方向一致。中文名 Chunxiao Hu=胡春晓、Hongtao Xu=徐鸿涛 同步入 name_zh 表。

未入/查无学位措辞证据：曾璇（Xuan Zeng）组杨帆（Fan Yang）、陶俊（Jun Tao）仅见「受业于曾璇」非学位措辞，与三期第一批口径一致未入；「曾璇师承唐璞山」同理未入；童家榕、周电只有博导介绍与合著，无毕业生导师字段；徐鸿涛组其他学生只有合著/通讯作者信息，未入。

## 7. 东南大学数字/EDA 组（入 0，查无证据）

查无可入边：单伟伟（Weiwei Shan，导师主页有「毕业生介绍」栏目但无公开名单内容）、张川（Chuan Zhang，LEADS 主页只写培养研究生人数、无名单）、凌明（只有导师介绍）。「师从单伟伟/师从张川」「指导的博士」等定向检索均无学位指导措辞命中。按纪律不以合著/同实验室推断，记查无证据。

## 中文名与 field 标签

中文名新增 2：胡春晓、徐鸿涛（证据见 §6）。其余本批学者（Horowitz/Olukotun/Deming Chen/Martin D.F. Wong/Rutenbar 及学生）未找到机构中文页/中文署名确证，未按拼音猜汉字，未入。field_tags 新增 76：Wong/Rutenbar/Deming Chen 线学生与 Wong/Rutenbar 本人打 eda，Horowitz/Olukotun 线学生、Olukotun、徐鸿涛、胡春晓打 digital；存量已有标签者（如 Mark Horowitz、Deming Chen 的 digital）不重复打。
