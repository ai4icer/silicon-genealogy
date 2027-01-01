# expand34 机构归属扩围（2027-01-01）

口径沿用 expand7–33：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。

本轮结果：机构归属覆盖 1,586/18,464（8.6%，机构 277 个，来源拆分 bio 1,119、affiliation 422、audit 42、bio-generic 3；基线 HEAD 6d8b73c 现行 `site/inst-data.js` meta 实测，CANON 3,822 条经脚本 AST 计数与 meta 一致，本批未 build、未改脚本与数据）。覆盖人数与 expand33 持平，学者总数较 expand33 的 18,263 增 201 人（并行批次合并所致），故覆盖率由 8.7% 微降至 8.6%。本轮并行新简介 `data/bios_expand34.csv` 已落盘（220 条，未跟踪、待合并），实测全部为 graph-only「现职机构与头衔未核」模板，含现任/教授/任职措辞 0 条、evidence_url 非空 0 条；`data/affiliation_audit.csv` 无增量（53 行不变，与 audit 来源 42 人 + 排除 11 人相符）；本批无新增论文署名字段。故无可确证的新现职提及，未为凑数扩别名表或放宽口径；简介现职措辞增量连续十九轮枯竭。并行批次合并后学者总数与覆盖以合并重建为准，按现模板预计覆盖人数不变。

`docs/papers-pool36.md` 两处机构锚核查：Dietmar Kissinger 的 Ulm University 建议**已入归属、无需补入**——图内 `institutions` 锚仍为 Technische Universitaet Berlin（旧署名），但其简介已明示「乌尔姆大学高频电路设计正教授、电子器件与电路研究所所长」，简介现任机构优先于论文署名，现行 inst-data 已将其归 Ulm University（乌尔姆大学，该机构现 1 人），与 pool36 的证据链（8 篇 Ulm 署名、ORCID 0000-0002-9698-4432 一致）互洽；合并 pool36 论文不会改变其归属。Min-Seong Choo 现归 Hanyang University（汉阳大学，现 2 人），依据简介「汉阳大学 ERICA 校区电气工程助理教授」；pool36 新增 3 篇 2026 年 Yonsei University 署名（ORCID 0000-0002-8638-6332 与其 Hanyang 署名论文一致，确证同一人）提示双聘或迁校，但无公开证据确证 Yonsei 为现任主机构、亦无迁校时点，按每人一主机构与存疑不并口径**维持 Hanyang、不切换、不双归**，待有现职页证据再议；两人均不在 affiliation_audit 中。

距「机构归属 ≥50%」需覆盖 ≥9,232 人，现差 7,646 人（较 expand33 的 7,546 人增 100 人，系分母增长而覆盖未增）。量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions`，与通讯作者补采同源；expand32 探针首请求 200/Remaining=248、紧接着一批 50 DOI 即 429/Remaining=0、无免费 key，本轮未重试以免空转），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：确定性统计，模型线索不作证据。
