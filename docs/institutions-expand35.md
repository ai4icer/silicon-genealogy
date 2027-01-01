# expand35 机构归属扩围（2027-01-01）

口径沿用 expand7–34：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。

本轮结果：机构归属覆盖 1,586/18,635（8.5%，机构 277 个，来源拆分 bio 1,119、affiliation 422、audit 42、bio-generic 3；基线 HEAD cec600b 现行 `site/inst-data.js` meta 实测，CANON 3,822 条与 meta 一致，本批未改脚本与别名表）。本轮并行新简介 `data/bios_expand35.csv` 220 条实测全部为 graph-only「现职机构与头衔未核」模板，含现任/教授/任职措辞 0 条、evidence_url 非空 0 条；`data/affiliation_audit.csv` 无增量。本批无新增论文署名字段。故无可确证的新现职提及，未为凑数扩别名表或放宽口径；简介现职措辞增量连续二十轮枯竭。并行批次合并后学者总数与覆盖以合并重建为准，按现模板预计覆盖人数不变。

两处机构锚建议核查：`docs/papers-pool37.md` 建议把 Broadcom 补入 Ahmed Elkholy 机构归属——**已入归属、无需补入**：其简介明示「后加入 Broadcom」，现行 inst-data 已将其归 Broadcom（博通），与 pool37 的 ISSCC 2026 Broadcom 署名证据互洽。`docs/papers-pool38.md` 建议把 Chungbuk National University 补入 Nam-Seog Kim 机构归属——**已入归属、无需补入**：其简介明示「忠北大学电气与计算机工程学院研究者」，现行 inst-data 已将其归 Chungbuk National University（忠北大学），与 pool38 两篇忠北署名+ORCID 一致证据互洽；图内机构锚仍为 Samsung Electronics（旧署名），简介现任优先于论文署名，合并 pool38 论文不会改变其归属。

距「机构归属 ≥50%」需覆盖 ≥9,318 人（按 18,635 分母），现差 7,732 人。量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions`，与通讯作者补采同源；2027-01-01 本轮探针单 DOI 查询 200 但 `X-RateLimit-Remaining: 0`、Reset 约 77,767 秒，共享 IP 免费日预算耗尽、无免费 key，未批量补采），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：确定性统计，模型线索不作证据。
