# 简介扩围 expand3 批次C（有绰号、无简介高产作者）

日期：2026-12-31。只写批次文件，未改主表、未 git 提交。
产出：`data/bios_expand3_batchC.csv`（220 条）+ 本文档。

## 对象与排序口径

- 对象：`data/graph.json` 中有 `nickname_zh` 且无 `bio_zh` 者，共 4,274 人。
- 排序：`paper_count` 降序、`weighted.score` 降序为次序，取前 220 人。
  第 1 名 Huihua Liu（45 篇 / 93.7），第 220 名 Fei Tan（8 篇 / 54.1）；
  第 221 名 Haochen Zhang（8 篇 / 48.6）未入本批。
- 与现有 `data/bios.csv` 及其他 `data/bios*.csv` 批次表核对：本批 220 人
  均不在其中，无重复补写。

## 简介规范

- `bio_zh` / `bio_en` 各 1–2 句：机构/职位（可证时）+ 领域 + 代表方向。
  代表方向关键词取自图内论文题名（如相控阵、功率放大器、SAR 转换器、
  RRAM 存算、RISC-V），不凭模型印象添加。
- 不编造头衔、奖项、年份。同名常见或查不到可靠公开页者，只写图内
  可证信息（合著/师承聚类、方向），`evidence_note` 标注 graph-only，
  现职机构与头衔明写「未核，不作推断」。
- `field_suggest` 为十二领域（pll/analog/rf/rfic/trx/adc/power/serdes/
  digital/eda/device/rfid）分号分隔，每人 1–4 个；本批分布：
  rfic 107、rf 105、analog 84、digital 64、trx 58、adc 57、power 46、
  pll 44、eda 41、device 34、serdes 33、rfid 0。

## 证据覆盖（220 条，evidence_url 覆盖 220/220）

按证据强度分四层，`evidence_note` 逐条标注所属层级，合并时请按层使用：

1. **A 官方/简介页 23 人（10.5%）**：大学主页、实验室页、IEEE/学会
   简介页亲自打开检索核对，机构+职位+方向均有据。例：Guoxing Wang
   （上海交大实验室页）、Shanthi Pavan（IEEE SSCS）、Jianshi Tang
   （清华集成电路学院）、Sayeef Salahuddin（UC Berkeley）、
   Fadhel M. Ghannouchi（卡尔加里大学）、Subhasish Mitra（Stanford）、
   Lei He / Puneet Gupta（UCLA）、Andreia Cathelin（IEEE MTT-S）、
   Qinwen Fan（TU Delft）、Jason Thaine Stauth / Charles R. Sullivan
   （Dartmouth）、Azita Emami（Caltech）、Bei Yu / Yibo Lin / Keren Zhu
   相关页、Andrea Bonfanti（米兰理工）、Tsu-Jae King Liu（Berkeley）、
   Meng-Fan Chang（Georgia Tech 讲座页）、Youngcheol Chae（IEEE SSCS）、
   Yang Jiang / Ka-Meng Lei / Sai-Weng Sin（澳门大学）、
   Tianxiang Qu（ORCID 公开记录）。
2. **B 公开归属页 45 人（20.5%）**：公开论文/实验室/新闻页的作者
   归属行可证机构，简介只写机构归属+方向，现职头衔明写未核。
   例：东京科学大学 Okada 实验室新闻页（Sakai、Kunihiro、Zheng Li、
   Yi Zhang、Sena Kato、Dongfan Xu 等）、复旦集成芯片与系统全国
   重点实验室论文归属（Qinjing Pan、Yijie Li、Liheng Liu、Yuying Li）、
   ETH Hua Wang 页论文列表（Basem Abdelaziz Abdelmagid、
   Mohamed Eleraky、Yuqi Liu、Boce Lin 等）、清华电子工程系论文
   归属（Xingcun Li、Shuyang Li、Zhenghe Feng）、博洛尼亚大学
   PULP 文章归属（Davide Rossi、Francesco Conti、Angelo Garofalo、
   Giuseppe Tagliavini）、电子科技大学论文归属（Huihua Liu、Yiming Yu）。
3. **B2 聚类 + 代表论文 DOI 150 人（68.2%）**：图内合著/师承聚类
   指向明确团队（如澳门大学 Mak/Martins、清华 Wang/Jiang 与
   Chi/Deng、复旦 Hong/Xu、ETH Hua Wang、东京科学大学
   Okada/Shirane、UT Austin Pan/Nan Sun、TU Delft Makinwa/Fan、
   Purdue Sen、博洛尼亚/ETH PULP、Stanford Wong/Mitra、
   Texas A&M Palermo/Hoyos、SNU/POSTECH Sim、Georgia Tech
   Lim/Tentzeris 等），简介统一写「X 团队论文作者（图内合著/师承
   聚类，现职机构与头衔未核）」，`evidence_url` 为图内代表论文 DOI，
   `evidence_note` 明写 cluster affiliation 与
   「current institution/title graph-only, verify before merge」。
   **合并前建议抽核 DOI 页作者归属**，尤其已毕业/已跳槽者
   （如 Guohao Dai、Zhenhua Zhu 等清华团队作者现职可能已变）。
4. **C graph-only 2 人（0.9%）**：Hao Zhang、Jincheng Zhang，
   同名常见且聚类不足以消歧，只写图内合著与方向，
   `evidence_url` 为代表论文 DOI，note 标注 graph-only。

即：带公开页证据（A+B）68/220（30.9%），聚类+DOI 150/220（68.2%），
纯 graph-only 2/220（0.9%）；220 条均有 evidence_url。

## 方法与工具考勤

- 身份线索初筛派 Magpie 11 批（每批 20 人，姓名+合著者+代表题名）：
  第 1 批 research 组实际命中 auto/deepseek-v4-pro（119.4s，8,773 token），
  第 2–11 批 spread-evenly 组实际命中 group/group-2（每批 6–19s，
  合计约 41,315 token）。Magpie 输出只作线索，未直接采信：
  其机构/头衔说法经公开页检索核对后才写入 A/B 层，未核实者降为
  B2 聚类或 graph-only（如其称 Hiroyuki Sakai/Kazuaki Kunihiro 在
  NEC、Shanthi Pavan 机构不明，均未采信，按东京科学大学新闻页与
  IEEE SSCS 页更正）。
- 公开页核查：浏览器检索 20 余组（大学/实验室/IEEE 页），
  证据 URL 均逐字取自检索结果的 Full URLs 列表或图内 DOI，
  未猜测拼接 URL。

## 校验

- CSV 220 行、姓名无重复、与排序前 220 名逐名同序；
- `evidence_url` 非空 220/220；`field_suggest` 取值均在十二领域内；
- 中文简介长度 40–105 字；
- 未改 `data/graph.json`、`data/bios.csv` 等主表，未 git 提交。
  （工作区另有并行批次的 expand3 batchB 文件，非本批产出，未触碰。）

## 合并建议

- A 层可直接合并；B 层合并时保留「现职头衔未核」口径或抽核头衔；
- B2 层建议按团队抽核 DOI 归属后再决定是否去掉聚类限定语，
  已毕业作者优先核现职；
- C 层 2 人待消歧证据，暂勿认领机构。
