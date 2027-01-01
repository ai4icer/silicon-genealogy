# expand39 机构归属扩围评估（2027-01-01）

口径沿用 expand7–38：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。

本轮结果：机构归属覆盖 1,589/19,255（8.3%，机构 277 个，来源拆分 bio 1,122、affiliation 422、audit 42、bio-generic 3；以当前 HEAD `22f9c50` 的 `site/inst-data.js` meta 实测为准，CANON 3,822 条，本批未改脚本与别名表）。并行批次 `data/bios_expand39.csv` 已落盘但尚未合并入 graph，故数字为合并前基线，合并重建后须复核 meta 再更新口径；实查该批 220 条全部为 graph-only「现职机构与头衔未核」模板（与 expand37、expand38 各 220 条同），无新现职措辞，合并后覆盖预计不变（分母随并行论文批次扩容另计），简介现职措辞增量连续第二十四轮枯竭。`data/affiliation_audit.csv` 本批无增量（53 行，最近一次变更为审计第 2 轮 `4b07d33`）。存量复扫亦无可确证漏检：未覆盖且有非模板简介者 575 人，其中强现职措辞（现任/现为/任职于/currently 等）命中 11 人，全部为「曾任职于」过去式，正确排除；未覆盖者中带论文署名字段者仅 4 人，署名均为存疑裸名（`Institute of Microelectronics` 2 人、无校区 `University of California` 2 人），按口径不合并。故无可确证的新现职提及，未为凑数扩别名表或放宽口径，脚本 `scripts/build_institutions.py` 未改动；沙盒重跑现脚本（输出不入仓）meta 与仓内一致、1,589 人机构归属逐人一致，基线可复现。

距「机构归属 ≥50%」需覆盖 ≥9,628 人（按 19,255 分母），现差 8,039 人。量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions`，与通讯作者补采同源；2027-01-01 本轮探针单 DOI 查询 200、9 条 authorships 的 institutions 均非空，但 `X-RateLimit-Remaining: 0`、Reset 约 79,253 秒，共享 IP 免费日预算耗尽、无免费 key，未批量补采，详见 `docs/corresponding-expand39.md`），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：确定性统计，模型线索不作证据。本文件只做评估，未改 graph/site 数据，未 build 线上数据、未 commit。

合并重建后复核（2027-01-01）：机构归属覆盖 1,591/19,419（8.2%，机构 277 个，来源 bio 1,124、affiliation 422、audit 42、bio-generic 3；`site/inst-data.js` meta 实测），较基线覆盖 +2 人、分母 +164。距 ≥50% 需 ≥9,710 人，现差 8,119 人。
