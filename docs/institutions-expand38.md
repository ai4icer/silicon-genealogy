# expand38 机构归属扩围评估（2027-01-01）

口径沿用 expand7–37：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。

本轮结果：机构归属覆盖 1,589/19,255（8.3%，机构 277 个，来源拆分 bio 1,122、affiliation 422、audit 42、bio-generic 3；以合并重建后 `site/inst-data.js` meta 实测为准，CANON 3,822 条，本批未改脚本与别名表）。较 expand37 的 1,588/19,116 净增覆盖 1 人（bio 来源 +1），分母随学者扩容 +139。本轮新增简介 220 条均为 graph-only「现职机构与头衔未核」模板、无新现职措辞，简介现职措辞增量连续二十三轮枯竭；`data/affiliation_audit.csv` 本批无增量，pool41 新增论文无署名字段。故无可确证的新现职提及，未为凑数扩别名表或放宽口径。

距「机构归属 ≥50%」需覆盖 ≥9,628 人（按 19,255 分母），现差 8,039 人。量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions`，与通讯作者补采同源；2027-01-01 本轮探针单 DOI 查询 200 且 institutions 字段有值，但 `X-RateLimit-Remaining: 0`、Reset 约 66,676 秒，共享 IP 免费日预算耗尽、无免费 key，未批量补采，详见 `docs/corresponding-expand38.md`），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：确定性统计，模型线索不作证据。
