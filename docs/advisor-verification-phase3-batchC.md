# 三期批次 C 核查日志：器件/工艺线（2026-12-30）

范围：Berkeley Chenming Hu 一脉、Stanford 器件组（Wong/Nishi/Saraswat）、MIT 器件组（del Alamo/Antoniadis/Palacios）、Purdue 器件组（Alam/Lundstrom/Klimeck/Ye）、Georgia Tech 器件组（Cressler/Khan）、中国北大/清华/中科院微电子器件组。全部页面于 2026-12-30 亲自打开核措辞后入边；以查到公开整表为准，不凑名单。

产出：`data/advisor_edges_phase3_batchC.csv`（274 条，phd 231 / co-advised 17 / ms 4 / postdoc 22）、`data/name_zh_phase3_batchC.csv`（10 条）、`data/field_tags_phase3_batchC.csv`（281 人 device）。未合并主表、未推送、未改 STATE/README。

## 1. Berkeley Chenming Hu 一脉（75 条）

- 证据页：https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/hu.html ——「Ph.D. Dissertations - Chenming Hu」整表 72 人（1982 Min-hwa Chi / Clifford I. Drowley 至 2025 Chien-Ting Tung），逐条以 phd、University of California, Berkeley、方括号年份入边。
- 共导补边 2 条：年份页原文「James E. Moon [advisor: Chenming Hu and Ping K. Ko]」（1990 页）、「Albert T.-T. Wu [advisor: Chenming Hu and Ping K. Ko]」（1987 页），补 Moon→Ping K. Ko、Wu→Ping K. Ko co-advised。Hu 整表本身不区分共导，其余 70 人未逐年核年份页共导标注，phd 边不排除另有共导师。
- 上溯 1 条：1973 年份页「Chenming Hu [advisor: John R. Whinnery]」，Hu→Whinnery phd 1973。
- BSIM 团队页（bsim.berkeley.edu/members）Alumni 名单无学位类型/年份，无法据此分类 relation，不单独入边；其毕业生与 Hu 博士论文整表重叠部分已由整表覆盖。

## 2. Stanford 器件组（75 条）

### H.-S. Philip Wong（72 条）
- 证据页：https://nano.stanford.edu/people ——页首「Faculty Advisor: Prof. H.-S. Philip Wong」；「Alumni - Graduated Students」表（姓名/论文题/毕业年月/去向）53 人以 phd、Stanford University、毕业年份入边（2007 Jie Deng 至 2026 Shuhan Liu；姓名去括号昵称，evidence_note 保留原文口径）。
- 共导降格 4 条：Haitong Li、Weier Wan 据 Stanford Accelerate Previous Students 页原文「(Co-advised with Philip Wong) - Graduated in 2022」记 co-advised；Chris Neumann、Xiangjin Wu 同列 Stanford PopLab Past Members PhD 名单（poplab.stanford.edu/people.html），双组归属记 co-advised 并在 evidence_note 披露，避免写成单一导师。
- 「Former Post-Doctoral Researchers」表 19 人中入 18 条 postdoc（年份留空）；Ethan Ahn 与毕业生 Chiyui (Ethan) Ahn 为同人（PhD 2015 后同组 postdoc），只保留 phd 边，不重复建边。Seunghyun Lee 同列 Visiting Faculty，只入 postdoc 一条。
- 在读 Current Students / Visiting Students 未入。

### Saraswat / Nishi / Plummer（Tejas Krishnamohan 单例，3 条新导师边）
- 两组均未找到公开 alumni 整表（Saraswat 主页仅称 supervised over 100 doctoral students，无名单）。
- 单例证据：Tejas Krishnamohan Stanford 博士论文（June 2006）签名页原文「Krishna C. Saraswat (Principal Advisor) / Yoshio Nishi (Co-advisor) / Hon-Sum Philip Wong (Co-advisor) / Jim Plummer (Co-advisor)」，入 Saraswat phd + Nishi/Wong/Plummer co-advised（Wong 边计入上节 72 条）。
- Eric Pop 组有整表（poplab.stanford.edu/people.html），但早期 PhD 涉 UIUC/Stanford 机构归属歧义且与 Wong 名单重叠 2 人，本批延期，未入。

## 3. MIT 器件组（20 条）

### Jesús A. del Alamo（19 条）
- 证据页：https://alamo.mit.edu/team/ ——Alumni 段学位与年份明确者入边：PhD 15 人（2000 Roxann Broughton-Blanchard 至 2023 Yanjie Shao）、SM 1 人（Sefa Demirtas 2009，记 ms；其后 MIT PhD 在读状态不入）、Postdoc 3 人（Dae-Hyun Kim / Tae Woo Kim / Chia-Yu Chen，年份留空）。
- 未入：Bryant Harrison 仅 MEng 2008（枚举无 MEng）；UROP/visiting/undergraduate；Samuel Mertens 之后一批 alumni 只有姓名无学位/年份（如 Murat Onen、Xin Zhao 等），无法分类 relation，未入。Yanjie Shao 同列 PhD 2023 与 Postdoc 2023-2026，只入 phd 边。

### Dimitri Antoniadis（1 条）
- 未找到 alumni 整表。单例：MIT News 2026 毕业典礼报道原文 Lisa Su「credited the mentorship of MIT electrical engineer Dimitri Antoniadis, one of her PhD advisors, in whose lab she worked as a doctoral candidate」，记 co-advised、MIT、年份留空（该页未载毕业年，不以检索片段填）。

### Tomás Palacios（0 条）
- alumni 页（tpalacios.mit.edu/alumni）抓取只显示字母序 A–C 前段，不入不完整整表，延期整表核查，避免字母序偏样本。

## 4. Purdue 器件组（26 条）

### Muhammad Ashraful Alam（21 条）+ 共导 5 条
- 证据页：https://nanohub.org/groups/ashraf_alam/group ——「Laboratory of Classical and Emerging Electronic Devices」（Alam's CEED group, Purdue ECE）Alumni 表（Name/Degree/Now at/Thesis topic）：PhD 19 人（2006 Sayed Hasan 至 2014 Ankit Jain / Sambit Palit）、MS/MSc 2 人（Dhanya Varghese 2009、Kainlu Low 2006，拼写照录），Purdue University。
- 论文题注「(with Prof. X)」作第二导师 co-advised 边（Alam 本人边记 phd）：Changwook Jeong / Shuaib Salamat / Sayed Hasan → Mark Lundstrom；Satish K. Singh → Jayathi Murthy；Kun Hyuk Kang → Kaushik Roy（全名据同页 Collaborators 表）。
- Jiaqi Yang 题注「(with Prof. J. Kang/Beijing University)」因 J. Kang 全名未在该页展开，不补第二边。

### Lundstrom / Klimeck / Ye（0 条整表）
- Mark Lundstrom 未找到公开 alumni 整表，仅由 Alam 表题注入 3 条 co-advised（见上）。
- Gerhard Klimeck 组有 alumni 页入口、Peide Ye people 页 alumni 混合 visiting/postdoc/MS/PhD 且多无年份；本批未逐条核学位字段，未展开，留待后续批次。

## 5. Georgia Tech 器件组（73 条）

### John D. Cressler（66 条）
- 证据页：https://cressler.ece.gatech.edu/research/people.html ——「Former Students and Degree」表 PhD 列 68 人中入 66 条；Amit Bavisi、Bhaskar Banerjee 原文标 (co-advised) 记 co-advised，其余 phd。
- 机构口径披露：该表只给姓名+两位年份，学位机构按任职年份推定并在每条 evidence_note 写明——1996–2000 记 Auburn University（5 人：David Richey、Alvin Joseph、Bill Ansley、Suraj Mathew、David Sheridan；页面奖项段亦称 Richey/Joseph/Sheridan 为 Auburn University PhD students），2004–2023 记 Georgia Institute of Technology。2002 年 Gang Zhang、Shiming Zhang 正值 Cressler 由 Auburn 转 Georgia Tech 之年，机构无法判定，跳过未入。
- Masters 列未入（多人后又在 PhD 列出现，避免同 student+advisor 重复及体积膨胀）；Post-Doctoral Fellows 段未入（多为已入 PhD 学生或年份区间）。

### Asif I. Khan（7 条）
- 证据页：https://aikhan123.github.io/khan-lab-website/people.html ——PI Asif I. Khan（Georgia Tech ECE）Alumni 段入 7 条：PhD 5 人（Nashrah Afroze 2026、Chinsung Park 2024、Nujhat Tasneem 2023、Sarah Lynch 2022、Zheng Wang 2022）、MS 1 人（Anthony Gaskell 2020）、postdoc 1 人（Dipjyoti Das 2022-2024，年份留空）。
- Zekai Wang 仅「B.S. and M.S. ECE, Georgia Tech」无年份且 MS 导师未明示，跳过；在读学生未入。

## 6. 中国器件组（北大 5 条；清华/中科院微电子无整表）

- 北大集成电路学院优秀博士学位论文整表（ic.pku.edu.cn，10 行：姓名/论文题目/导师姓名）取器件方向且英文拼音已核者 3 条，年份该表未载留空：Kaifeng Wang 王凯枫→Qianqian Huang 黄芊芊（隧穿晶体管）、Haozhang Yang 杨昊璋→Jinfeng Kang 康晋锋（电荷俘获型晶体管）、Linbo Shan 单林波→Yimao Cai 蔡一茂（忆阻神经形态器件），phd、Peking University。同表其余行方向为 ADC/SerDes/超表面/EDA/微流控/柔性电子或英文名歧义未核（杨振、项泽华），未入。
- 北京大学研究生院博士论文答辩名单（grs.pku.edu.cn，姓名/导师/专业/论文题目/答辩时间）取已打开页中黄如行 2 条：Puyang Cai 蔡溥阳→Ru Huang 黄如、Zhiyuan Fu 符芷源→Ru Huang 黄如，phd、Peking University、2024（答辩 2024-05-16）。该答辩库共 12186 条/610 页，本批只取已打开页切片，不冒充黄如组整表；同页李和倚→黄如因英文拼音未核未入。
- 英文拼音核对：各人英文署名见其北大论文作者行（TFET/电荷俘获晶体管/忆阻器/HfO2 铁电方向，机构 Peking University），拼音+机构+方向一致后才入。
- 清华任天令、吴华强/钱鹤课题组：只有新闻中毕业博士个例，导师字段不明确或多导师歧义，未找到 alumni 整表，不入。
- 中科院微电子所（朱慧珑等）：只有导师简介/招聘/团队介绍，未找到毕业生整表或学位论文导师字段整表，不入。
- 北大黄如/康晋锋组亦未找到 alumni 整表；中国边覆盖有限，如实披露。

## 7. 中文名（新增 10 条）

Chenming Hu 胡正明（天下杂志英文版明作「Chenming Hu (胡正明)」）、Ru Huang 黄如（北大校友网院士页+北大论文英文署名）、Jinfeng Kang 康晋锋（IEEE Fellow 名单明作「Jinfeng Kang 康晋锋，北京大学」）、Qianqian Huang 黄芊芊、Yimao Cai 蔡一茂、Kaifeng Wang 王凯枫、Haozhang Yang 杨昊璋、Linbo Shan 单林波（北大优秀博士论文表+北大论文英文署名）、Puyang Cai 蔡溥阳、Zhiyuan Fu 符芷源（北大答辩名单+北大论文英文署名）。其余华人姓名学生/导师（如 Shimeng Yu、Haitong Li、Lisa Su）未逐一核中文名证据，本批不填、不猜。

## 8. 查重与校验（脚本实测，2026-12-30）

- 新边 274 条与存量 `data/advisor_edges.csv` 1107 条按 student+advisor 归一化（去非字母数字、小写）比对，交集 0，批内重复 0；新边学生无一已在存量中以其他导师出现。
- name_zh 10 条与存量 385 条无重复；field_tags 281 人（本批边端点去重、排除存量 field_tags 671 人）全标 device，存量尚无 device 标签。
- CSV 校验：relation 枚举合法、confidence=L1、status=verified、evidence_url 非空、degree_institution 非空、degree_year 为空 26 条（postdoc 22 + Lisa Su + 北大优秀论文表 3），其余均为四位年份。
- 同名提示：Zheng Wang（Khan 组 PhD 2022）与存量导师 Zheng Wang（电子科技大学）为不同人，合并时勿并节点；Usha Gogineni 在 Cressler Masters 列（1999，未入）与 del Alamo PhD 名单（2010，已入）各出现一次，只入后者。
