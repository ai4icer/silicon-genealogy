# 扩批 C 日志 — 欧洲余者（2026-12-30）

范围：ETH IDEAS（Hua Wang）/ ETH GEMS·模拟混合信号（Qiuting Huang）毕业生、Lund Mattisson 余者、Polimi Samori 余者。只写批次文件，未合并、未改主表、未 commit。

产出：`data/advisor_edges_expand_batchC.csv` 28 边、`data/bios_expand_batchC.csv` 25 条、`data/name_zh_expand_batchC.csv` 0 条（仅表头）、`data/field_tags_expand_batchC.csv` 52 行。

## ETH 口径（重要）

ETH Research Collection 的 `dc.contributor.supervisor` 字段同时列主考与副考，不能直接全入。本批只入有以下明文者：论文封面 `accepted on the recommendation of Prof. Dr. Qiuting Huang, examiner` 且他人为 `co-examiner/coexaminer`；或记录 notes `Ref.: Qiuting Huang`（Ref.=主导师，Korref.=副考）；或致谢明写 `my advisor/supervisor Prof. Qiuting Huang`。`Korref.` / `co-examiner` 一律排除；仅有记录页 Examiner 列表、无主副区分者排除（同组不推断）。ETH 语境下封面 examiner 即主导师（与副考 co-examiner 相对），入边依据是主导明文，不是答辩委员身份。

## ETH Hua Wang（IDEAS）：新增 0

- 查无：IDEAS 毕业生公开记录只找到 Basem Abdelaziz Abdelmagid（2026），主表已有 `Basem Abdelaziz Abdelmagid -> Hua Wang`，不重复；其 supervisor 字段另列 Studer/Klumperink/Mazzanti/Valenta/Burger，公开信息更像 examiner 列表，无共同指导明文，不新增 co-advised 边。
- 排除：Dongwon Lee（2025，Hua Wang 为 examiner 之一，生物传感器方向，TRX 批次 B 已排除）；Maiko Fukui（公开页明写 supervised by Hua Wang，但仍在读未毕业）；Filippo Svelto、Abdelrahman Elsayed、Zhuoran Li、Yizhou Xu 等为在读/硕士线索，无毕业 supervisor 明文。

## ETH Qiuting Huang：新增 15 边（13 博士 + Glaser 双 co-advised）

入边（phd）：Robert Rogenmoser 1996、Philipp Basedau 1999、Christoph Kuratli 1999、Paolo Giovanni Orsatti 2000、Pio Balmelli 2003、Christian Benkeser 2010、Christoph Roth 2015、Stefan Altorfer（年份未确证留空；非经济史学者 Stefan Altorfer-Ong）、Luca Bettini 2016、Schekeb Fateh 2016、Yijian Gong 2016（论文 2015，IEEE 作者简介给博士学位年 2016；EMF 剂量评估方向，形式主考 Huang）、Marie-Christine Gosselin（年份未确证留空；EMF 方向，形式主考 Huang）、Benjamin Sporrer 2017（致谢称 Prüssmann/Farine 为 coadvisors，但封面为 coexaminer，未拆 co-advised 边，note 已标注）。
入边（co-advised）：Florian Glaser 2022 -> Qiuting Huang 与 -> Luca Benini（致谢明写 both of my supervisors；Palermo 仅 co-examiner 不入）。

证据弱项：Schekeb Fateh 只找到 Scribd 上的 ETH 论文副本，未找到 ETH Research Collection 原始记录页，note 已明写，合并时复核。

排除（副考/Korref.）：Markus Helfenstein 1997（Moschytz Ref.）、Matthias Schefer 1997（Bächtold Ref.）、Carlos Azeredo Leme 1993（Baltes Ref.）、Pietro Nizzola 1998（Melchior Ref.）、Hanspeter Schmid 2000（Moschytz examiner）。
排除（仅 Examiner 列表、无主副明文）：Chiara Martelli 2006、Fritz Jürgen Hertle 2004、Ilian Kouchev 2006、David Tschopp 2005、René M. Blattmann 2016、Jürg Andreas Treichler 2010、Thomas Burger 2002（组织单位 Huang 组、主表已有简介，但无封面主副明文）、Yihui Chen 2009。
其他排除：Pirmin Vogel（supervisor 为 Luca Benini，Huang 只是此前项目 advisor）；Sha Hu（Huang 只是 2015 访问接待者）；Harald Kröll 等同组合著线索无 supervisor 明文不入。

## Lund Mattisson：新增 1 边

入边：Henrik Sjöland -> Sven Mattisson，phd，Lund University，1997。依据 Sjöland 书《Highly Linear Integrated Wideband Amplifiers》前言摘录「based on my Ph.D. thesis, which was published in November 1997… supervised by professor Sven Mattisson」；Lund/ELLIIT 页旁证 MSc 1994 / PhD 1997。证据弱项：supervisor 明文只找到该书前言摘录页（uindex.org），未找到 Springer/Lund 图书馆更权威页面，note 已标注合并时复核；未用合著论文作证据。
查无：Mattisson 其他博士毕业生整表/supervisor 明文未找到。
排除：Tobias Tired（仅 Licentiate，supervisor Andreani）；Mattias Andersson（supervisor Andreani，主表已有，与 Mattisson 合著不入边）。

## Polimi Samori：新增 12 边（硕士 11 + co-advised 1，博士 0）

POLItesi 按 Relatore（supervisor）浏览 SAMORI, CARLO 共 14 条：博士 2 条即主表已有（Michele Rocco 2026、Giovanni Marucci 2015），硕士 12 条。新增硕士边 11：Alessandro Truppi 2018、Davide Canavesi 2010、Luca Greco 2014（同名常见，note 标注仅为该论文作者）、Onur Aker 2019、Simone Mattia Dartizio 2019（主表已有其 Levantino 博士边，本条为硕士边，不冲突）、El Mehdi Messaoudi 2019、Jose Néstor Pardo Herrera 2021、Davide De Pasquale 2021、Bahaaldeen Salih Mahmoud Azzam 2023、Leonardo Airoldi 2025、Giordano-Bruno Aldeni 2025。Michele Rocco 硕士 2022 未入（主表已有同 student/advisor 博士边，查重口径冲突，暂缓）。
POLItesi 按 Correlatore（co-advisor）浏览共 1 条：Angelo Parisi -> Carlo Samori，co-advised，2022（主表已有 Parisi -> Lacaita phd 2022，本条补共同指导边）。
排除：DEIB 答辩公告中 Samori 为 PhD Committee 成员者（如 2025 Ricci、2020 Bertulessi/Mercandelli），committee 不入边。Levantino 不在本批。

## 简介 / 中文名 / field_tags

- 简介 25 条：Huang 组 13 人 + Florian Glaser + Luca Benini（主表原无）+ Samori 硕士 10 人（Dartizio 主表已有不重复；Sjöland、Parisi 主表已有不重复）。简介只写公开证据可核内容（论文题/学位/方向），证据 URL 逐条给出。
- 中文名 0 条：Hua Wang「王华」、Qiuting Huang「黄秋庭」主表已有；Yijian Gong 等无确证中文证据，不按拼音猜汉字。
- field_tags 52 行：按论文方向逐人标（trx/rf/rfic/analog/adc/digital/device/power/eda），与主表已有标签查重无重复（新端点主表原无标签）。

## 校验

- 与主表 `data/advisor_edges.csv`（2,573 边）按 (student, advisor) 查重：0 重复；批次内 0 重复。
- relation_type 仅 phd/ms/co-advised；evidence_url 全非空；年份无确证者留空（Altorfer、Gosselin）。
- 未改主表，未 commit。
