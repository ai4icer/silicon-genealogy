# 扩批4 师承边（+165 边，未合并）

日期：2026-12-31。产出 `data/advisor_edges_expand4.csv`（165 边，表头同 `advisor_edges.csv`），
只写新文件，未 build、未 push。合并前与主表（3,090 边）按学生-导师对去重：重复 0；
学生名与图内已有学生重名 0（剔除的同名异人见查无清单）。

口径：每条须公开页明文（Advisor 列 / Alumni (PhD) 整表 / Past EPFL PhD Students），
evidence_url 均亲自打开核措辞；合著不算证据；争议即隐藏。

## 来源整表

| 来源整表 | URL | 入边 | 措辞 |
|---|---|---|---|
| Texas A&M Analog and Mixed-Signal Center「Former PhD Students (2000-2016)」 | https://amsc.tamu.edu/phddissertation.html | 75（71 名学生，4 人双导师各拆 2 边） | 表头 Name / **Advisor** / Graduation Year / Dissertation，逐行明文 |
| Larry Pileggi 个人页「Alumni (PhD) – Larry Pileggi」 | https://users.ece.cmu.edu/~pileggi/alumni/ | 60（57 名学生 + 3 条 co-advisor 边） | 导师本人页 PhD alumni 整表（姓名+论文题+日期）；3 条明写「(Co-advised by Professor A. Strojwas / J. Rahmeh)」 |
| EPFL Christian Enz 个人页「Teaching & PhD」 | https://people.epfl.ch/105059?lang=en | 30（25 + codirector 5） | 「Past EPFL PhD Students」25 人、「Past EPFL PhD Students as codirector」5 人，均带年份；正文另有「supervising undergraduate and graduate students」 |

## 每导师条数

| 导师 | 边数 | 备注 |
|---|---|---|
| Larry Pileggi | 57 | 整表 59 人，剔同名异人 2（见下）；1997 年后学位机构记 Carnegie Mellon University，1992–1995 年 8 人机构留空（页未写明，Pileggi 1989–1995 在 UT Austin、1996 转 CMU，不推断） |
| Edgar Sanchez-Sinencio | 38 | 含 3 条 co-advised |
| Christian Enz | 30 | 25 phd + 5 co-advised（codirector） |
| Jose Silva-Martinez | 18 | 含 2 条 co-advised；其本人导师边（→Steyaert）主表已有 |
| Aydin Karsilayan | 7 | |
| Sherif H. K. Embabi | 5 | 含 1 条与 Franco Maloberti 共导 |
| Sebastian Hoyos | 3 | |
| Kamran Entesari | 2 | 1 phd + 1 co-advised；其本人导师边（→Rebeiz）主表已有 |
| Andrzej Strojwas | 2 | co-advised（页只写 A. Strojwas，全名经 CMU ECE 目录核） |
| Ugur Cilingiroglu | 1 | |
| Franco Maloberti | 1 | co-advised |
| Joseph T. Rahmeh | 1 | co-advised（页只写 J. Rahmeh，全名经 UT Austin 署名记录核） |
| **合计** | **165** | |

## 拼写修正（evidence_note 逐条标注）

- TAMU 表「Jinghhua Li」→ Jinghua Li（其 TAMU 期论文署名）；「Wenjun Shen」→ Wenjun Sheng
  （AMSC 学位论文致谢与 Telink 简介）；「Karman Entesari」→ Kamran Entesari。
- TAMU 表 4 人毕业年空白（Andreas Larsson、Yung-Chung Lo、Zhuizhuan Yu、Ahmed Helmy），degree_year 留空不猜。

## 查无 / 暂缓清单（不凑数）

- **Yang Xu（Pileggi，2004）**：与图内 Yang Xu（→Kinget，Columbia 2017）同名异人，按同名待消歧暂缓，未入。
- **Hui Zheng（Pileggi，2003）**：与图内 Hui Zheng（→Howard Cam Luong，HKUST 2007）同名异人，暂缓，未入。
- **Bram Nauta（Twente）**：查无带导师措辞的 alumni/毕业生整表（只有组介绍与招生页），未入。
- **Giovanni De Micheli（EPFL）**：查无毕业生整表，仅单点学生自述，未入。
- **Kaushik Roy（Purdue NRL）**：alumni 页存在但逐条措辞不一（部分条目无 guidance/advised 明文），
  本批未整表入，留后续逐条核。
- Sanchez-Sinencio 自述指导 58 名博士，TAMU 整表只覆盖 2000–2016 且含其他导师行；
  2000 年前与 2016 年后学生无整表源，未补。
