# 师承边核查日志（第二切片 B 线，2026-12-29）

## 口径与方法

- 只收公开学术信息；中性文案。搜索摘要不算证据，每条入边均打开原文页确认措辞。
- 入边标准：公开可达页面（学位论文记录/致谢、导师或实验室 alumni 名单、大学答辩公告、本人/大学 bio）明确写出 supervisor / advisor / promotor / chair / 指导关系，且机构与方向能对应到 PLL 圈本人（同名消歧）。仅合著、仅同实验室、仅团队负责人身份不入边。
- `data/advisor_edges_slice2.csv` 共 **35 条**已证实边，全部 `confidence=L1, status=verified`。分来源（同一边只计一次）：
  - 候选核实直接证实：6 条（Dartizio、Juyeop Kim、Yu Zhao、Zhao Zhang、Zhong Gao→Babaie、Li Wang）；
  - 候选证伪后得到的真实边及共同指导补充：5 条（Wanghua Wu→Long、Wanghua Wu→Staszewski、Rossoni→Lacaita、Dihang Yang→Abidi、Zhong Gao→Staszewski）；
  - 定向核查新增：23 条；
  - Wikidata 线索经原始页面核实：1 条（Hajimiri→Thomas H. Lee）。
- 收录范围：学生优先图中人物（`data/graph.json` persons）与任务指定的核心人物；整表页面（HKUST ICDC、Polimi DEIB）只收图中人物，不无边界全收。例外：Ali Hajimiri、Dongsheng Yang 不在当前图 persons 中，因属核心谱系/PLL 学位论文而收录并在此标注。
- 候选表中的消歧后缀（Yu Zhao 0056、Zhao Zhang 0004、Zheng Wang 0050）在 CSV 中用图中姓名（Yu Zhao、Zhao Zhang）。

## 23 条 L2 候选逐条结果

统计：**证实 6 / 证伪 3 / 无法证实 14**。

| # | 候选 | 结论 | 理由与查过的来源 |
|---|---|---|---|
| 1 | Hongzhuo Liu → Baoyong Chi | 无法证实 | 清华 PLL 方向、多篇合著属实；英文 bio、中文姓名+清华/池保勇/博士生搜索、清华学位论文指导列表均未找到写明导师的公开页。不入边。 |
| 2 | Simone Mattia Dartizio → Salvatore Levantino | 证实 | Polimi DEIB 答辩页 2023-05-02 明确 `Supervisor: Prof. Salvatore Levantino`。入边 phd/Politecnico di Milano/2023。 |
| 3 | Juyeop Kim → Jaehyouk Choi | 证实 | KAIST EE 新闻称 `Juyeop Kim from Prof. Jaehyouk Choi's Lab`（PhD candidate、SSCS Predoctoral Award），并向获奖者 `and their advisors` 致贺；ORCID 记录 PhD 至 2023-02-17、其后 postdoc。入边 phd/KAIST/2023。证据强度弱于学位论文记录，抽检时优先复核 KAIST 学位论文库。 |
| 4 | Yu Zhao → Behzad Razavi | 证实 | UCLA 博士论文 *Low Jitter Techniques for High-Speed Phase-Locked Loops*（2022）`Professor Behzad Razavi, Chair`，致谢 `my advisor, Professor Behzad Razavi`；Razavi 实验室 alumni 页列 Yu Zhao PhD 2022。消歧靠 PLL 论文题名与合著对应。 |
| 5 | Xinlin Geng → Zheng Wang | 无法证实 | 二人同在电子科技大学 PLL 组属实（非 Wikidata 中其他 Zheng Wang）；未找到学位论文/导师名单/bio 写明导师。 |
| 6 | Zhao Zhang → C. Patrick Yue | 证实 | HKUST ICDC alumni PhD Graduates 表 `Dr. Zhao ZHANG \| 2018 \| Prof. C. Patrick YUE`，现职中科院半导体所与图中机构吻合。 |
| 7 | Depeng Sun → Zhangming Zhu | 无法证实 | 西安电子科技大学主页显示工学博士、2022 入职、PLL 方向，朱樟明为所在团队实验室主任；主页未写博士导师，不以团队身份推断。 |
| 8 | Haoming Zhang → Tetsuya Iizuka | 无法证实 | 东京大学新闻称其为 Iizuka 组 graduate student；2024 论文 bio 显示当时攻读 M.S.，无正式 supervisor 页或毕业记录。 |
| 9 | Weichen Tao → Yizhe Hu | 无法证实 | ORCID/bio 显示 2025 年中国科学技术大学 PhD；与 Yizhe Hu、Staszewski 合著属实，未找到写明导师的公开页。 |
| 10 | Zhong Gao → Masoud Babaie | 证实（共同指导） | TU Delft Repository 博士论文记录（2023）同时列 `M. Babaie – Promotor` 与 `R.B. Staszewski – Promotor`，入两条 co-advised 边。 |
| 11 | Zunsong Yang → Rui Paulo Martins | 无法证实 | 2021 年澳门大学 ECE PhD 属实（ORCID/bio）；澳门期间论文作者序含 Yong Chen、Pui-In Mak、Rui P. Martins，未找到学位论文记录写明 supervisor，不推断主导师。 |
| 12 | Wanghua Wu → Thomas Byunghak Cho | 证伪 | TU Delft 个人页明确 PhD 2013 `Promotor: John Long, Bogdan Staszewski`；Cho 为后续工业界合作者。真实边两条 co-advised 入 CSV。 |
| 13 | Dongyi Liao → Fa Foster Dai | 无法证实 | Auburn University 与 Foster Dai 合著属实；MIT 核工程同名博士论文已排除；未找到 Auburn 学位论文/alumni 记录写明导师。 |
| 14 | Taeho Seong → Jaehyouk Choi | 无法证实 | UNIST B.S. 2015 / PhD 2022、2022 加入 Qualcomm 属实；Choi 2019 年转 KAIST，学位机构仍 UNIST，未找到 UNIST 学位论文记录写明 advisor。 |
| 15 | Jingcheng Tao → Chun-Huat Heng | 无法证实 | 新加坡国立大学同组 PLL 合著属实；未找到 NUS 学位论文记录或导师名单写明 supervisor。 |
| 16 | Xinyu Shen → Liyuan Liu | 无法证实 | 2025 论文 bio 显示在中科院半导体所攻读 PhD；无正式导师或毕业记录。 |
| 17 | Can Livanelioglu → Taekwang Jang | 无法证实 | ETH EECIS 新闻页只写硕士论文获 ETH Medal/Willi Studer Prize、将成为 EECIS 博士生，未写硕士或博士 supervisor；ORCID 显示 2021-09 起 ETH 博士在读。不入边。 |
| 18 | Dingxin Xu → Kenichi Okada | 无法证实 | 东京工业大学/东京科学大学 Okada 组 DPLL 合著属实；未找到正式 supervisor 页或毕业记录。 |
| 19 | Xiangjian Kong → Chunbing Guo | 无法证实 | 广东工业大学同组 PLL 合著属实；未找到学位/导师/毕业记录；化学方向同名者已排除。（Guo 本人导师为 Howard Cam Luong，见定向核查。） |
| 20 | Li Wang → C. Patrick Yue | 证实 | HKUST ICDC 表 `Dr. Li WANG \| 2021 \| Prof. C. Patrick YUE`；消歧靠 HKUST PLL/CDR 方向与合著对应。 |
| 21 | Michele Rossoni → Salvatore Levantino | 证伪 | Polimi DEIB 答辩页 2026-07-13 明确 `Supervisor: Prof. Andrea Leonardo Lacaita`。真实边入 CSV。 |
| 22 | Pietro Salvi → Salvatore Levantino | 无法证实 | 2023 年 Polimi M.Sc.、ARPLab 博士在读属实；无正式 supervisor 或毕业记录。 |
| 23 | Dihang Yang → Reed Parker | 证伪 | UCLA 博士论文（2019）`Professor Asad. A. Abidi, Chair`；Parker 为工业界合作者。真实边入 CSV。 |

## Wikidata（P184）结果

- 第一轮：从 `data/graph.json` 取论文数 ≥5 的 85 人，Python requests 调 `query.wikidata.org/sparql`（带 UA）按英文 label 批量查 `wdt:P184` 并取 educated at / occupation 消歧。返回 51 行，人工核对全部为同名异人（数学、统计、计算机、经济等方向），PLL 圈本人命中 **0 条**。
- 第二轮：核心人物定向查（Razavi、Abidi、Hajimiri、Staszewski、Samori、Levantino、Pui-In Mak、R. P. Martins、Jaehyouk Choi、Kenichi Okada、Tetsuya Iizuka、Baoyong Chi、Zhihua Wang、Bruce Wooley、C. Patrick Yue、Masoud Babaie、Taekwang Jang、Chun-Huat Heng、Foster Dai）。唯一相关 P184 命中：Ali Hajimiri（Q4724839）→ Thomas H. Lee；已用 Mathematics Genealogy Project 原始页核实后入边（该页作 evidence_url，Wikidata 只作线索）。其余核心人物条目无 P184，或只有同名异人条目（如 Zhihua Wang）。
- 结论：Wikidata 对本图覆盖极低，只作线索来源；直接以 Wikidata 为证据入边 0 条。

## 定向核查结果

已证实并入 CSV（23 条定向 + 1 条 Wikidata 线索核实）：

- 导师边：Razavi→Bruce A. Wooley（Stanford 1992，Caltech CHIC 谱系页）；Asad A. Abidi→Robert G. Meyer（UC Berkeley 1981，Berkeley EECS 博士论文名单页）；Ali Hajimiri→Thomas H. Lee（Stanford，MGP 页记 1999，个别 CV 记 1998，CSV 采用 MGP 年份并在 note 标注）；Jaehyouk Choi→Manos M. Tentzeris（Georgia Tech 2010，ECE 年报博士毕业生表）；Masoud Babaie→Robert Bogdan Staszewski（TU Delft 2016，学位论文库 promotor 记录）。
- Levantino 学生（Polimi DEIB 答辩公告整表核）：Luca Bertulessi、Mario Mercandelli、Alessio Santiccioli（2020）；Francesco Tesolin（2024）；Dmytro Cherniak、Luigi Grimaldi（2019）。同页 Buccoleri 的 supervisor 为 Lacaita，一并入边。
- HKUST ICDC alumni 整表核（只收图中人物）：Guang Zhu→Yue（2018）、Haikun Jia→Yue（2016）、Yan Lu→Yue（2013）、Quan Pan→Yue（2014）、Jun Yin→Howard Cam Luong（2013）、Zhiqiang Huang→Luong（2017）、Chunbing Guo→Luong（2001）、Xiaolong Liu→Luong（2020）、Yue Chao→Luong（2015）。
- Okada 学生（东京工业大学 T2R2 学位论文库）：Bangan Liu→Kenichi Okada（2019，`Supervised by Professor Kenichi Okada`）；Dongsheng Yang→Okada（主）/Akira Matsuzawa（副）共同指导（2017，synthesizable PLL 论文）。

查过但未证实、不入边：

- Staszewski、Samori、Levantino、Pui-In Mak、R. P. Martins、Baoyong Chi、Zhihua Wang、Kenichi Okada、Tetsuya Iizuka 本人的博士导师：学位机构/年份多可确认（见各人 CV/bio），但未找到写明导师的公开页；不以长期合著关系推断（如不推断 Chi→Zhihua Wang、Mak→Martins、Levantino→Samori/Lacaita）。
- Hajimiri 的知名学生（Donhee Ham、Ehsan Afshari 等）：公开 bio 只确认 Caltech 学位年份，未找到写明导师的学位论文/bio 原文；Wikipedia 的 doctoral students 栏不作证据。
- Razavi 实验室 alumni 页（UCLA Communication Circuits Laboratory）列多名 PhD 毕业生与论文题名，但页面本身不直接写 advisor 措辞；除 Yu Zhao 已用学位论文证实外，其余未逐条补学位论文 chair 证据前不整表入边。
- Abidi、Choi、Mak/Martins、Chi/Zhihua Wang、Iizuka 的学生名单未系统核完；已毕业学生整表页（实验室 alumni/学位论文库）是下一切片优先来源。

## 模型网关 考勤

- 按 模型网关派活流程 派线索整理：research 组 2 次、main 组 1 次，均返回 HTTP 504（网关未路由到任何 provider），实际模型无、token 0，延迟约 64s / 53s / 155s（本地调用日志有记录）。
- 因此本切片全部边均由本人打开公开页面核实，无模型说法入边。

## 抽检计划

1. 独立抽查 ≥30%（≥11 条）evidence_url：逐条打开原文，复核姓名消歧、学位机构/年份、共同指导关系、页面措辞与 CSV `evidence_note` 一致性；记录样本与通过率，失败边降级或删除。
2. 优先全查证据强度较弱者：Juyeop Kim（实验室归属+advisors 致贺措辞，待 KAIST 学位论文库复核）、Hajimiri 年份 1998/1999 口径、Razavi CHIC 页表格列义。
3. 整表来源（HKUST ICDC、Polimi DEIB）抽查时同时核对页面更新日期与行列对应，防止名单改版后行错位。
4. 后续切片补查顺序：澳门大学学位论文库（Zunsong Yang、Pui-In Mak）、UNIST 学位论文库（Taeho Seong）、Auburn ETD（Dongyi Liao）、NUS ScholarBank（Jingcheng Tao）、清华学位论文指导列表（Hongzhuo Liu、Baoyong Chi）、Okada/Iizuka/Choi 实验室 alumni 页。
