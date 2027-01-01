# expand41 机构归属扩围评估（2027-01-01）

口径沿用 expand7–40：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。

本轮结果：机构归属覆盖 1,593/19,557（8.1%，机构 277 个，来源拆分 bio 1,126、affiliation 422、audit 42、bio-generic 3；以当前 HEAD `b80e452` 的 `site/inst-data.js` meta 实测为准，CANON 3,822 条，本批未改脚本与别名表），与 expand40 合并重建后数字完全一致。并行批次 `data/bios_expand41.csv` 截至本评估时尚未落盘（仓库工作区干净、无 expand41 数据文件），故无法实查该批是否为 graph-only「现职机构与头衔未核」模板；按 expand37–40 各 220 条均为该模板的先例预计合并后无增量，但须待落盘后复核，不预先下结论。`data/affiliation_audit.csv` 本批无增量（53 行）。存量复扫亦无可确证漏检：未覆盖且有非模板简介者 575 人，其中强现职措辞（现任/现为/任职于/currently 等）命中 11 人，全部为「曾任职于」过去式，正确排除；未覆盖者中带论文署名字段者仅 4 人，署名均为存疑裸名（`Institute of Microelectronics` 2 人、无校区 `University of California` 2 人），按口径不合并。故无可确证的新现职提及，未为凑数扩别名表或放宽口径，脚本 `scripts/build_institutions.py` 未改动。

距「机构归属 ≥50%」需覆盖 ≥9,779 人（按 19,557 分母），现差 8,186 人。量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions`，与通讯作者补采同源；免费额度/key 状态见通讯作者分项评估），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：确定性统计，模型线索不作证据。本文件只做评估，未改 graph/site 数据，未 build 线上数据、未 commit。
