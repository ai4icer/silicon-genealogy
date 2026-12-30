# 二期第二批 C 线核查日志：SerDes / 高速有线接口师承扩边

日期：2026-12-30。存量基线：`data/advisor_edges.csv` 796 条。
产出：`data/advisor_edges_phase2b_batchC.csv`（67 条）、`data/name_zh_phase2b_batchC.csv`（4 条）、`data/field_tags_phase2b_batchC.csv`（79 人，field=serdes 新标签）。
每条边均亲自打开公开页面核措辞；年份无证据留空；中文名无公开证据不填、不按拼音猜。

## 各组入边（共 67）

| 课题组 | 新增 | 证据源 |
|---|---|---|
| Toronto ISL（Anthony Chan Carusone） | 34（PhD 14 + M.A.Sc. 18 + postdoc 2） | ISL 首页「research group of Prof. Tony Chan Carusone」+ ISL People 整表（Position/Research 列）；Behzad Dehlaghi 2017、Shayan Shahramian 2016 年份据 DesignCon 作者 bio，其余年份该表未载、留空 |
| Carusone 本人 → David A. Johns | 1（phd 2002） | 其博士论文致谢「my supervisor and friend Prof. David A. Johns」 |
| Toronto（Ali Sheikholeslami） | 8（phd 3 + ms 5） | 学位论文致谢 supervisor 原文（van Ierssel 2007、Ting 2013、Sarvari 2010、Tahmoureszadeh 2010、Sharifymoghaddam 2015，Collections Canada/作者页 PDF）；Tyshchenko 2011 论文致谢（副本在 Scribd，未找到 TSpace 原件，日志披露）；Joshua Liang 据 U of T 新闻图注「his former PhD student Joshua Liang」（年份未载、留空）；Behrooz Abiri ms 2011 据其 Caltech 博士论文致谢「my Master's adviser, Prof. Ali Sheikholeslami」 |
| UCLA（Mau-Chung Frank Chang） | 3（phd） | eScholarship 论文摘要页 Chair 原文（Yuan Du 2016、ChunChen Liu 2017）；Jieqiong Du 2020 据 UCLA doctoral hooding 名单（Electrical Engineering / Mau-Chung Frank Chang，FDM wireline transceivers） |
| UIUC（Pavan Kumar Hanumolu） | 7（phd 6 + ms 1） | IDEALS 学位论文库 Director of Research/Advisor 字段逐条打开核对（Abdelrahman 2024、Yongxin Li 2024、Wooseok Choi 2017、Talegaonkar 2016、Guanghua Shu 2016、Saxena 2015、Andrew C. Ng M.S. 2024）；Choi 拼写用 IDEALS 的 Wooseok（Illinois alumni 页作 Woo-Seok） |
| USC（Mike Shuo-Wei Chen） | 8（phd） | 组 People 页「Principal Investigator: Mike Shuo-Wei Chen」+ Alumni 段整表（Mahapatra 2025、Ce Yang 2024、Qiaochu Zhang 2024、Juzheng Liu 2023、Hassanpourghadi 2022、Aoyang Zhang 2020、Tzu-Fan Wu 年份未载、Jaewon Nam 2019） |
| 复旦（任俊彦 Junyan Ren） | 5（phd 3 + co-advised 2） | CNKI 学位论文库导师字段（程龙 Long Cheng 2013 高速 DAC、陈诚 Cheng Chen 2005 千兆以太网高速 ADC、陆雯青 Wenqing Lu 2011 导师任俊彦+周晓方 co-advised 两条）；陈迟晓 Chixiao Chen 据复旦研究生院 2013 通知导师列（任俊彦），博士年 2015 据复旦 FICS bio |
| Berkeley 补边 | 1（co-advised） | EECS 2025 博士论文名单「Antroy Roy Chowdhury [advisor: Vladimir Stojanovic and Jun-Chau Chien]」；Stojanovic 边存量已有（记 phd），本批只补 Jun-Chau Chien co-advised 边 |

## 存量已有（不重复入）

- ISL 表中 Kentaro Yamamoto（PhD/M.A.Sc.）、Jeffrey Wang / Luke Wang / Mike Bichan 的 M.A.Sc. 条目（与本人 PhD 边同一 student+advisor，只入 PhD）。
- USC Alumni 中 Rezwan A Rasul 2024、Shiyu Su 2019、Cheng-Ru Ho 2017。
- Berkeley 2025 名单 Yi-Hsuan Shih（Alon/Stojanovic co-advised 两条）、Kunmo Kim（Niknejad）存量已有；Elad Alon、Nikolic 整表已有，未重复。
- Razavi、Frank Chang、Hanumolu、Kinget 存量学生（查重脚本逐条比对，见下）。

## 措辞核对要点 / 边界披露

- ISL People 表本身不写 advisor 措辞，证据为「ISL 首页明示为 Carusone 研究组 + People 表 Position/Research 条目」组合，evidence_note 已逐条写明；该表无毕业年份，除 Dehlaghi/Shahramian 有 bio 年份外一律留空。
- Shayan Shahramian：ISL 表归 Carusone 组且与 Carusone 合著 wireline 论文；Clifford Ting 致谢曾将其列入 Sheikholeslami 组学生名单（可能为早期阶段）。本批按 ISL 官方整表入 Carusone phd 2016，不另入 Sheikholeslami 边，争议点在此披露。
- missing-labs 所记 Toronto Carusone 图中三人无 supervisor 原文，未凑入；Ming Yang（ISL 相关、PhD 2024 bio）未找到 supervisor 原文且不在 ISL People 表，未入。
- Tyshchenko 证据源为 Scribd 托管的论文副本（致谢原文可读），未找到 TSpace/Collections Canada 原件，慎用标注已写进 evidence_note。
- 复旦任俊彦组入边为高速 DAC/ADC/基带方向（组研究方向含千兆以太网 SERDES）；field 标签只给陈诚（千兆以太网）打 serdes，其余不打，避免标签稀释。
- field=serdes 标签口径（79 人）：本批导师 12 人（含存量核心 Stojanovic、Alon、Razavi、Kinget）+ 本批论文/课题明确 wireline/optical/CDR/高速 I/O 的学生 + 存量 Stojanovic 线学生；ISL/USC 表中课题为无线/ADC/DPLL/LDPC 等非有线方向者入边但不打 serdes 标签。

## 未入及原因

- UCLA Razavi：wireline 学生（Tyagi、Manian、Atharav 等）存量已有；新查 Joseph Palackal Mathew ms 2012 为 SAR ADC、与 SerDes 相关性弱，未入。本批 Razavi 新增 0。
- Columbia Kinget：存量约 27 边，2023–2025 新毕业生未找到公开 alumni 整表，在读学生不入。新增 0。
- Georgia Tech：未找到 SerDes 方向 alumni 整表（Tentzeris/Laskar 属 RF/封装且前期已入部分），不凑名单。新增 0。
- Michigan：Flynn 组无 alumni 整表；Sunmin Jang 2018（beamforming receiver，相关性弱）、Dan Shi 2008（co-advised，仅 docslib 副本、证据弱）未入；WICS/Wentzloff 为无线方向未入。新增 0。
- 清华王志华：方向 RF/PLL/生物医学，无高速接口 alumni 整表证据，未入；复旦闵昊为 RFID/无线，非 SerDes 主线，未展开。
- USC Mostafa Ayesh：People 页表述矛盾（USC M.Sc. 2022 与 PhD 在读并存），MS 导师未明示，未入；在读 PhD 学生不入。
- Sheikholeslami 组 Ravi Shivnaraine（Masters 2012）：仅见组内名单与合著，无 supervisor 原文，未入。
- UIUC Hanumolu 非 SerDes 论文（Da Wei 2019 动态功耗、Seong Joong Kim 2016 DC-DC、Daniel Su MS 2024 graphene）未入。
- Texas A&M Samuel Palermo 有整表但不在本批候选清单，建议后续批次。

## 中文名（4 条，均有公开证据）

Long Cheng 程龙、Cheng Chen 陈诚、Wenqing Lu 陆雯青、Xiaofang Zhou 周晓方——证据均为 CNKI 学位论文记录（作者/导师字段）。Junyan Ren、Chixiao Chen、Mike Shuo-Wei Chen、Mau-Chung Frank Chang 存量已有，不重复。Yuan Du、Yongxin Li、Guanghua Shu、Ce Yang、Qiaochu Zhang、Juzheng Liu、Aoyang Zhang、ChunChen Liu、Jieqiong Du、Luke Wang 等未找到公开中文名证据，留空不猜。

## 查重

脚本归一化（去非字母数字、小写）比对 student+advisor：新边 67 条与存量 796 条交集 0，批内重复 0；name_zh 4 条与存量无重复；field_tags 79 人与存量 serdes 标签无重复（新标签）。只写本批四个文件，未改共享文件。
