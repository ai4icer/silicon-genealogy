# 简介扩围 expand4 批次（有诨号、无简介高产作者）

日期：2026-12-31。只写新文件，未 build、未改主表、未 git 提交/推送。
产出：`data/bios_expand4.csv`（220 条，表头同 `data/bios.csv`：
`name,bio_zh,bio_en,evidence_url,evidence_note,field_suggest`）+ 本文档。

## 对象与排序口径

- 现有简介：`data/graph.json` 中带 `bio_zh` 者 1,801 人；
  `data/bios.csv` 实有 1,875 行（图未完全重建，含已合并未入图的批次）。
- 对象：图中有 `nickname_zh`（与 `data/nicknames.csv` 对应）且无
  `bio_zh` 者，并排除已出现在任何 `data/bios*.csv` 批次表中的姓名，
  避免与 expand3 等在途批次重复补写；合格候选 4,308 人。
- 排序：`paper_count` 降序、`weighted.score` 降序为次序，取前 220 人。
  第 1 名 Franco Maloberti（20 篇 / 38.4），第 220 名 Mir H. Mahmud
  （6 篇 / 22.6）；第 221 名 Haoran Wang（6 篇 / 22.6，加权分略低）
  未入本批。

## 简介规范

- `bio_zh` / `bio_en` 各 1–2 句：机构/职位（可证时）+ 领域 + 代表方向。
  代表方向关键词取自图内论文题名（如相控阵、SAR/Zoom ADC、SPAD
  LiDAR、存算一体、RISC-V、低温 CMOS），不凭模型印象添加。
- 不编造头衔、奖项、年份。同名常见或查不到可靠公开页者，只写图内
  可证信息（合著聚类、方向），`evidence_note` 标注 graph-only，
  现职机构与头衔明写「未核，不作推断」。
- `field_suggest` 为十二领域（pll/analog/rf/rfic/trx/adc/power/serdes/
  digital/eda/device/rfid）分号分隔，每人 1–4 个，建议合并时写入
  领域标签；本批分布：rf 139、trx 117、analog 97、digital 89、
  rfic 86、device 59、power 47、pll 46、adc 35、eda 27、serdes 11、
  rfid 1。

## 证据覆盖（220 条，evidence_url 覆盖 220/220）

按证据强度分两层，`evidence_note` 逐条标注所属层级，合并时请按层使用：

1. **A 公开页证据 32 人（14.5%）**：大学/实验室/IEEE/会议公开页检索
   核对，机构+职位（或公开页口径的身份）+方向均有据，`evidence_url`
   逐字取自检索结果的 Full URLs 列表，未猜测拼接。名单：
   Franco Maloberti（帕维亚荣休/澳门荣誉）、Harijot Singh Bindra 与
   Mark S. Oude Alink（特文特）、Niels Fakkel（TU Delft QuTech）、
   Berke Gungor（KU Leuven MICAS）、Gourab Barik（普渡）、
   Hesham Beshary（UC Berkeley BWRC 博士后）、Andrea Bilato（帕维亚）、
   Matteo Perotti（ETH IIS）、Kasidit Toprasertpong（东京大学）、
   Gianmarco Ottavi（博洛尼亚）、Indranil Chakraborty（普渡 Roy 组
   毕业生/Google）、Nick Van Helleputte（imec）、
   Benton H. Calhoun（弗吉尼亚大学）、Chris Van Hoof（imec/KU Leuven）、
   Chao-Hsin Chien（阳明交通大学）、Kea-Tiong Tang（新竹清华）、
   Francky Catthoor（imec/KU Leuven）、Aline Eid（密歇根大学）、
   Yogesh Singh Chauhan（IIT Kanpur）、Tsung-Yi Ho（香港中文大学）、
   Victor Kartsch（ETH IIS）、Benjamin Hershberg（Intel/前 imec）、
   Samir Nooshabadi（Caltech 博士生，注意非 Michigan Tech 的
   Saeid Nooshabadi）、Armagan Dascurcu（IBM）、Lorenzo Iotti（Nokia，
   2022 年公开口径）、Jahyun Koo（POSTECH，未与同名高丽大学页面合并）、
   Rabia Tugce Yazicigil（波士顿大学）、Priyanka Raina（斯坦福）、
   Daniele Jahier Pagliari（都灵理工）、Madhavan Swaminathan
   （宾州州立，2023 年起任系主任）、Atefeh Sohrabizadeh（UCLA VAST）。
   其中身份有时效性者（Fakkel、Perotti、Ottavi、Iotti、Koo、
   Chakraborty、Sohrabizadeh 等）简介已写明公开页口径，note 亦标注
   现职头衔未单独核实，合并时勿升级为现职断言。
2. **B2 聚类 + 代表论文 DOI / graph-only 188 人（85.5%）**：图内合著
   聚类指向明确合作者/团队（如澳门大学 Mak/Martins、清华 Chi/Deng/Jia、
   Yonsei 方向 Chae 团队、特文特 Nauta、TU Delft Babaie/Sebastiano、
   KU Leuven Reynaert、ETH/Bologna PULP、普渡 Sen、UC Berkeley
   Niknejad 等），或图内已有机构字段（12 人）；简介统一写「与 X 等
   合作的论文作者（图内合著聚类，现职机构与头衔未核）」，
   `evidence_url` 为图内代表论文 DOI，`evidence_note` 明写
   cluster affiliation 与
   「current institution/title graph-only, verify before merge」。
   **合并前建议抽核 DOI 页作者归属**，尤其已毕业/已跳槽者。
3. **C 纯 graph-only 0 人**：本批 220 人均有合著聚类或公开页，
   无完全无聚类者；但 B2 层 188 人的现职机构与头衔均为 graph-only
   口径（未核），计数上请按「带公开页证据 32 / 聚类+DOI 188 /
   纯 graph-only 0」理解，机构头衔未核合计 188 人。

## 方法

- 候选与排序由脚本对 `graph.json` + `nicknames.csv` + 全部
  `bios*.csv` 去重后确定；方向与 `field_suggest` 由图内论文题名
  关键词映射生成后逐类抽查。
- 公开页核查：浏览器检索 32 组（大学/实验室/IEEE/会议页），
  优先资深与姓名可识别者；证据 URL 均逐字取自检索结果，
  未核实者降为 B2 聚类，不采信模型印象（如 Samir/Saeid
  Nooshabadi 同姓不同人、Jahyun Koo 同名不同机构均已分开处理）。
- 本批未派 Magpie：身份核实须逐条对照公开页原文，模型线索仍需
  全量复核，往返成本高于直接检索核对。

## 校验

- CSV 220 行、姓名无重复、与排序前 220 名逐名同序；
  与现有 `data/bios.csv` 及其他 `data/bios*.csv` 无重名；
- `evidence_url` 非空 220/220；`field_suggest` 取值均在十二领域内；
- 中文简介长度 37–193 字（长者为图内机构全称）；
- 未改 `data/graph.json`、`data/bios.csv` 等主表，未 build、未提交。

## 合并建议

- A 层可直接合并（带时效口径者保留限定语）；
- B2 层建议按团队抽核 DOI 归属后再决定是否去掉聚类限定语，
  已毕业作者优先核现职；`field_suggest` 可直接作领域标签建议入表，
  rf/trx 占比高系收发类题名多，合并时可按主方向收窄至 1–2 个。
