# 扩批 B — 中国 TRX 余者（邓伟/康凯/吴韵秋/刘深渊/Choi 余者）

只写批次文件，未合并主表、未 commit。产出：`data/advisor_edges_expand_batchB.csv` 57 边（博 39/硕 18）、
`data/bios_expand_batchB.csv` 45 条、`data/name_zh_expand_batchB.csv` 42 条、`data/field_tags_expand_batchB.csv` 78 条。
已与主表 `advisor_edges.csv`（2573 边）/`bios.csv`/`name_zh.csv`/`field_tags.csv` 查重，零重复；
与并行 expand batchA/C/D 亦零重叠。合著不入边；`Zhao Zhang→Yue` 争议边未入（本批无关，未触碰）。

口径更正：父任务写「刘深渊（东南）」，仓库 `docs/trx-batchC.md` 与公开证据均表明刘深渊（劉深淵，Shen-Iuan Liu）
在国立台湾大学（特聘教授、IEEE Fellow），本批按台大处理。东南大学与本批的关联仅为康凯学生郭开喆现任东南大学教授。

## 邓伟 Wei Deng（清华）— 入边 1（本人博士边），学生边 0

- 入：`Wei Deng → Kenichi Okada, phd, Tokyo Institute of Technology, 2012`。证据：Okada Laboratory OB/OG 页
  Graduated Students > Doctor Course Students 名单「Wei DENG, D: -2012/12」（图例 D = Doctor graduation
  Year.Month），条目链接指向清华 SIC 教师页。沿批次 C 以 OB 名单入 Okada 博士边的先例。
  待合并复核两点：①清华英文页作 2013 年博士，与 OB 页 2012/12 有年份口径差；②早期 Okada/Matsuzawa
  双指导可能（如 Siriburanon 为 co-advised 两边），主导师待 T2R2 学位论文扉页抽核，若为双导师应拆 co-advised。
- 查无：邓伟本人学生整表仍未找到（thurid 指导学位论文、CNKI/万方导师字段、清华新闻均无明确毕业生导师字段；
  清华教师页仅载招生信息「每年招收 4-5 名博士和硕士研究生」，不能入边）。
- 排除：吴奇修（清华博士，ISSCC 2023 新闻中邓伟为通讯作者）——thurid 池保勇整表显示其博士论文导师为池保勇
  （2024），不入邓伟边；杨宇蒙正式导师未核实，不入。清华美术学院摄影家邓伟为同名他人，已排除。
- 邓伟简介/中文名/标签主表已有（邓伟，trx），不重复补。

## 康凯 Kai Kang（电子科大）— 入边 1（硕）

- 入：`Kaizhe Guo 郭开喆 → Kai Kang, ms, UESTC, 2013`。证据：电子科大成电新闻原文「郭开喆同学
  （导师：康凯教授）」「2010 级电工学院研究生，在康凯教授团队主要从事毫米波频段功率放大器芯片的设计」，
  60-GHz PA 入选 ISSCC 2014 学生科研前瞻；硕士 2013 年、KU Leuven 博士 2020 年、现东南大学教授据本人
  ORCID 页（0000-0001-6509-3541）。补中文名郭开喆、简介、标签 trx/rfic。
- 已在图内不重复：张净植、余益明（及 Li Hao、Kingsford Sarkodie、Abdullah Mujeeb，共 5 边）。
- 查无：康凯新毕业生整表；CNKI/万方导师字段检索无可入新边。2026 届优硕名单中余益明为导师（其学生
  龚森浩），属下一代，不在本批目标内，未入。

## 吴韵秋 Yunqiu Wu（电子科大）— 入边 2（硕）

证据均为电子科大校优秀硕士学位论文名单（导师列），已打开 PDF 原文核对：

- 入：`Chi Xu 迟旭 → Yunqiu Wu, ms, UESTC, 2023`。2023 届名单（校研〔2023〕24 号）序号 24：
  迟旭《FinFET 器件温度特性及其建模研究》，电子科学与技术，导师吴韵秋。标签 device。
- 入：`Liu Yiwen 刘依玟 → Yunqiu Wu, ms, UESTC, 2026`。2026 届名单（校研〔2026〕24 号）序号 23：
  刘依玟《三维集成射频元件模型研究》，电子科学与技术，导师吴韵秋。标签 rfic/device。
- 罗马名为姓在前拼音转写（沿批次 C 清华硕士先例），中文原名在 note 与 name_zh 双记；刘依玟的「玟」非「雯」。
- 吴韵秋本人简介/中文名/trx 主表已有。查无博士毕业生整表；学生偏器件/元件建模，未无据标 trx。

## 刘深渊 Shen-Iuan Liu（台大）— 入边 51（博 36/硕 15）

主表此前仅 `I-Ting Lee → Shen-Iuan Liu, phd, 2013` 1 边。本批两类证据：

1. 学位论文库指导教授字段 23 边（博 8/硕 15）：NTU TDR 逐条打开核「指導教授/Advisor: 劉深淵(Shen-Iuan Liu)」、
   学位、出版年（高少谷、梁哲夫、林柏宇、謝長霖、高健凱、林元莆、廖可文、張亦安、陳先哲、周明翰、
   吳敏萱、翁子婷）；NDLTD 直开遇验证码，字段据检索索引原文（韓松融、蔡坤宏、謝正恩、傅冠霖、陳弘易、
   廖崑勛、張舜棋、蘇冠宇、錢源承、陳尉銘、吳昀達），note 中逐条明写此口径并附 DOI/ECL 校友表互证。
2. ECL 实验室校友整表博士 28 边：台大 Electronic Circuits Lab Members 页 Faculty 仅 Professor
   Shen-Iuan Liu 劉深淵，Alumni 整表逐条作姓名/中文名/Ph.D./毕业年月（蔡曜鴻 2025 … 楊清淵 2000）。
   此类边 note 明写「学位论文指导教授字段未逐条核，合并时建议抽核 NTU TDR/NDLTD」。
   其中 Chao-Ching Hung 洪兆慶此前仅合著无法证实，本批由 ECL 校友整表（Ph.D. May 2011）证实入边。

- 年份口径：以学位论文出版年为准；与 ECL 校友表毕业年月差一年者 note 已标注（蔡坤宏 2010/Jan.2011、
  謝長霖 2012/Dec.2011、張亦安 2017/June 2018）。
- 同名消歧：蔡坤宏非蔡昆宏；謝正恩同英文名謝承恩为他人；錢源承 NDLTD 作 YuanCheng Qian，student 名与
  主表既有 bio 一致作 Yuan Cheng Qian；周明翰与周军等同名者无关。
- 未入/暂缓：①ECL 校友表硕士整表约百人，本批只入论文库已核的 15 名硕士，其余硕士校友留作下一批池；
  在读 PhD/Master 名单不入。②刘深渊本人 1991 年博士论文指导教授吳靜雄、曹恆偉（NDLTD）——罗马名与
  co-advised 口径未核，暂缓，未入。③I-Ting Lee 已入不重复。
- 标签按论文方向标 analog/serdes/rf/rfic/adc/power，未一律标 trx（刘组以 PLL/CDR/ADC/SerDes 为主）；
  毫米波明确者（蔡坤宏、林柏宇）标 rf/rfic。刘深渊本人标签维持 serdes/adc/analog，未加 trx。
- 已有 bio 不重复补：梁哲夫、蔡坤宏、錢源承、管挺貴、洪兆慶、林韋名、卓聯洲、張湘輝、楊清淵；
  已有中文名不重复补 12 人（见生成脚本查重输出）。

## Choi 余者 Jaehyouk Choi（UNIST/KAIST）— 入边 2（博）

- 入：`Heein Yoon → Jaehyouk Choi, phd, UNIST, 2019`。UNIST 新闻原文「pursuing a doctoral degree
  under the guidance of Professor Jaehyouk Choi」，combined M.S./Ph.D. 2019，2022 年 3 月起 UNIST
  助理教授，方向 RF/analog-mixed IC/transceiver（6G）。标签 trx/rfic/analog；简介主表已有。
- 入：`Younghyun Lim → Jaehyouk Choi, phd, UNIST, 2021`。UNIST 新闻原文「under the supervision of
  Professor Jaehyouk Choi」、本人引言「my advisor, Professor Jaehyouk Choi」；学位年 2021 据庆熙大学
  ARCL 本人页（Ph.D. UNIST Mar. 2015–Feb. 2021，现庆熙大学助理教授）。标签 analog/power；简介主表已有。
- 查无/未入：Yoon-Seo Cho（Yoonseo Cho）、Ju-Eun Bang 仍只有 KAIST 2021 新闻载 PhD candidates
  （Integrated Circuits and System Lab, Prof. Jaehyouk Choi），毕业年份/学位授予未核实，按纪律不入边。
  Sun-Eui Park、Juyeop Kim、Yongsun Lee 已在图内不重复。
- 备注：Choi 轨迹 UNIST → KAIST（UNIST 新闻作「has now moved to KAIST」），后有 SNU 署名线索；
  本批不改主表简介。韩国学生不补中文名（无中文证据，不音译自创）。

## 校验

- 生成脚本断言：批内边无重复、与主表边零重叠；bios/name_zh/tags 均剔除主表已有者后落盘。
- 与并行 expand batchA（59 边）/C（28 边）/D（36 边）边、简介、中文名均零重叠。
- 主表未改动，未 commit；git status 仅新增本批 5 文件（及并行批次文件）。
