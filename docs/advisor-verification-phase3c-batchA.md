# 师承边核实日志 — 三期第三批 A 批（phase3c batchA）

日期：2026-12-30。范围：Rob Rutenbar CMU 期博士毕业生 + Martin D.F. Wong 余下学生。
只产出本批数据文件，未合并主表、未推送。

产出：
- `data/advisor_edges_phase3c_batchA.csv`：45 条边（Rutenbar 32 + Wong 13），全部 L1 / verified。
- `data/name_zh_phase3c_batchA.csv`：3 条中文名新增。
- `data/field_tags_phase3c_batchA.csv`：44 条 `eda` 标签（Wangyang Zhang 存量已有，不重复）。

证据纪律：每条边均打开公开原文页核措辞（alumni 整表 / 学位论文库
Director·Chair·Adviser 字段或论文扉页 / 本人 CV / 本人主页自述 / 官方获奖表 Advisor 列）。
Mathematics Genealogy Project（MGP）、Wikipedia、EDA family tree 与模型说法只作线索，不作证据；
仅合著、同实验室、致谢感谢不入边；争议未清者隐藏不入，见下「未入」。

存量查重（2026-12-30 实测）：主表 2,103 边。Wong 存量学生 13 人（三期第二批 A 批，
UIUC 期），Rutenbar 存量 6 条（UIUC 期，advisor 名作 `Rob Rutenbar`，本批沿用）。
本批 45 名学生中仅 Wangyang Zhang 存量已有边（清华硕士 2008，Wenjian Yu / Zeyi Wang
co-advised），其 CMU 博士边为新边；Ramesh Harjani 存量仅作他人导师出现。其余均无存量边。

## 1. Rob Rutenbar CMU 期 — 入 32 条

来源（整表）：本人组页 https://www.rutenbar.pitt.edu/about/group ，
「PhD Students, Postdocs, Group Alums」，逐条标注 (CMU)/(Illinois) 与 PhD 论文年份、题名。
CMU 期共 32 人，全部入边，学位机构 Carnegie Mellon University：

- phd 29 人：Jeffrey Johnston 2012、Patrick Bourke 2011、Kai Yu 2009、Amith Singhee 2008、
  Edward C. Lin 2007、James D. Ma 2006、Zhong Xiu 2006、Saurabh Tiwary 2006、
  Claire Fang 2005、Hongzhou Liu 2004、Hui Xu 2004、Prakash Krishnan 2003（原姓
  Gopalakrishnan）、Rodney Phelps 2001、Michael Krasnicki 2000、Pascal Meier 1999、
  Rony Kay 1999、Mehmet Aktuna 1999、Bulent Basaran 1997、Gary Ellis 1997、
  Sujoy Mitra 1995、Sudip Nag 1995、Emil Ochotta 1994、Balsha Robert Stanisic 1993、
  Rajeev Jayaraman 1991、John Cohn 1991、David Garrod 1991、Erik Carlson 1989、
  Ramesh Harjani 1989、Dorothy Setliff 1989。
- co-advised 3 人（组页明注联合指导）：Daniel McFarlin 2015（joint with Craig Zilles at
  Illinois）、Wangyang Zhang 2012（with Prof. Xin Li）、Saul Kravitz 1989（advised jointly
  with Randy Bryant）。对方导师的边不在本批范围。
- 每条 evidence_note 引组页所载论文题名与年份。

未入：Gi-Joon Nam 2001，组页标注 University of Michigan、joint with Karem Sakallah——
非 CMU 学位，不在本批口径内，留待后续批次按 Michigan 口径核。

## 2. Martin D.F. Wong — 入 13 条

背景：HKBU COMP 官方页载其 UT Austin CS 1987–2002、UIUC ECE 2002–2018、
CUHK 2019–2023、HKBU 2023-08 起，「supervised and graduated 65 PhD students」。
存量已入 13 人（UIUC 期）；MGP 线索表列 42 名学生，减存量 4 人（Lei Cheng、Lijuan Luo、
Yan Tan、Hongbo Zhang）余 38 名候选，另有 MGP 外候选（Chun-Xun Lin、Tsung-Wei Huang、
Chen Bai、Su Zheng、Chih-Shin Wang）。逐人定向检索（本人 CV/主页、学位论文扉页、
IDEALS 记录、官方获奖表）后入 13 条：

UIUC 期（IDEALS 记录或论文扉页 Chair/Adviser 字段）：
- Chun-Xun Lin 2020 phd：IDEALS items/116051，Director 与 Chair 均为 Wong。
- Liang Deng 2007、Yu Zhong 2008、Hua Xiang 2004、Muhammet Mustafa Ozdal 2005 phd：
  IDEALS 记录 Doctoral Committee Chair 为 Wong（无 Director 字段）。
- Hui Kong 2010 phd：论文 PDF 扉页 Committee Chair 为 Wong，致谢称 my advisor。
  IDEALS item 页本身无字段，evidence_url 用论文 PDF 直链。
- Tsung-Wei Huang 2017 phd：论文扉页 Committee Chair 为 Wong，致谢称 my adviser。
- Chih-Shin Wang 2023 ms：硕士论文扉页 Adviser 为 Wong。

UT Austin 期（本人 CV / 论文扉页 / 自述）：
- Yao-Wen Chang 1996 phd：本人 CV 明载 Dissertation advisor: Professor Martin D. F. Wong。
- Youxin Gao 2000 phd：UT CS 技术报告存档的论文扉页 Dissertation Committee:
  Martin D.F. Wong (Supervisor)。
- Hung-Ming Chen 2003 phd：本人 ISPD 2013 幻灯自述「I am Martin's student」，
  总结页点名 Prof. Martin Wong；学位机构与年份据本人 NYCU CV（Ph.D. UT Austin, Aug 2003）。
- Ruiqi Tian phd（年份留空）：EDAA Outstanding Dissertation Award 官方表（2004 年获奖、
  论文 2003 或 2002 年）Advisor 列为 Martin D. F. Wong；该表 University 列作 UIUC
  （导师当时机构），而 Pan & Wong 2005 年论文致谢称其为 UT Austin 前学生，
  故学位机构记 University of Texas at Austin、年份留空，待一手论文记录再补年份。

CUHK 期：
- Chen Bai 2024 co-advised：本人主页明载 under the supervision of Prof. Bei Yu and
  co-supervised by Prof. Martin D.F. Wong。Bei Yu 边不在本批范围。

## 3. Wong 未入名单与原因

争议隐藏（1）：
- Gang Xu：存量已有 David Z. Pan 2007（UT Austin）边，MGP 线索作 Wong 2007，
  定向检索未找到一手措辞澄清是否 co-advised，争议未清不入 Wong 边。

状态/年份未明（2）：
- Su Zheng（CUHK）：本人页称 Ph.D. under the supervision of Prof. Bei YU and
  Prof. Martin D.F. Wong since Fall 2022，但 Education 栏仍作 Aug/2022 – Now，
  毕业状态与年份矛盾，暂不入，待毕业信息明确。
- Hai Zhou（UT Austin 1999 线索）：本人 CV 检索摘要见「Advisor: Prof. Martin D. F. Wong」
  措辞，但本会话打开 CV 原文失败，摘要不算已核证据，暂不入，下批重试打开原文。

仅 MGP/合著线索、无一手导师措辞（本会话逐人定向检索未得）：
Chung-Ping Chen 1998、Evangeline F. Y. Young 1999、Wai-Kei Mak 1998、
Chris Chong-Nuen Chu 1999、Ting-Chi Wang（年份线索冲突 1993 vs '94）、Kai-Yuan Chao 1995、
Xiaoping Tang 2002、Muzhou Shao 2004、Li-Da Huang 2003、Minghorng Lai 2002、
Seokjin Lee 2003、Yongseok Cheon 2004、Huaizhi Wu 2007（UC Santa Cruz 线索）、
Honghua Yang 1995、Kai Zhu 1994、John Croix 2002、Yang Cai 1992、Shinichiro Haruyama 1990、
Kok Lee 2000、Huiqin Liu 1999、Glenn Lai 1995、Tsong-Wen Her 1994、Yung-Ming Fang 1996、
Yao-Ping Chen 1996、Mohankumar Guruswamy 1992、Khe-Sing The 1991、Shashidha Thakur 1996。
UT Austin 1990 年代论文多为 UMI/ProQuest 未开放；后续可行路径：逐人查本人 CV 的
advisor 措辞、Texas ScholarWorks 论文记录、EDAA/SIGDA 获奖表 Advisor 列。
注：Chung-Ping Chen 中文名陳中平已由台大电机系官方简传页核实，但其边未入，
中文名暂不单独入表，待边入时同步。

## 4. 中文名新增 3 条

- Martin D.F. Wong = 黃定發（native）：HKBU COMP 官方 profile 页标题「黃定發教授」，
  繁体原样。https://www.comp.hkbu.edu.hk/v1/?page=profile&id=mdfwong
- Yao-Wen Chang = 張耀文（native）：本人 CV 中文简传「張耀文簡傳」。
- Hung-Ming Chen = 陳宏明（native）：NYCU 机构典藏记录作者字段并列陳宏明 / Chen Hung-Ming。
其余本批学者未查到机构中文页或中文署名确证，未按拼音猜汉字。

## 5. field 标签

新入 45 名学生中 44 人新增 `eda`（Wangyang Zhang 存量已有）；Rob Rutenbar 与
Martin D.F. Wong 存量已有 `eda`，不重复。

## 6. 检索路径备忘

- Rutenbar：本人组页整表一次核全 CMU 期，避免逐人检索。
- Wong：MGP 学生表作候选线索 → 存量去重 → 逐人查 IDEALS（UIUC 期 Chair/Director 字段）、
  本人 CV/主页（UT Austin 与 CUHK 期）、论文扉页 PDF、EDAA/SIGDA 获奖表 Advisor 列；
  打开原文核措辞后才入边。
