# 机构扩围扫描 Expand46

日期：2027-01-01。基线 HEAD 828eff8。本批只写本文，不改主表/graph/site 与机构构建脚本，未 build，未 commit；无可并入的别名映射，故无对应 CSV。扫描时点：并行批次 `data/bios_expand46.csv` 已落盘（220 条，未合并）后扫描。

口径不变：每位学者只归一个主机构，优先级为 `affiliation_audit` 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。当前 `site/inst-data.js` meta 实测：覆盖 **1,594/20,491（7.8%）**，机构 277 个，来源 bio 1,127 / affiliation 422 / audit 42 / bio-generic 3，CANON 3,822 条，audit_excluded 11、deceased_excluded 1。

本轮扫描：并行简介批次 `data/bios_expand46.csv` 220 条实查 220/220 均为 graph-only「现职机构与头衔未核」模板、`evidence_url` 非空 0 条、强现职措辞（现任/目前任职/currently/is a professor/任职于/现为）命中 0 条，预计合并后机构增量为 0。本批无新现职措辞来源（简介批次未合并且为未核模板，存量漏检上轮 expand45 已逐人核完、无可确证项），不硬凑别名映射。扫描日志在 goal hidden_files 的 `expand46_institutions_scan.log`（私有目录，未入仓）。

距机构归属 ≥50% 需覆盖至少 10,246 人（ceil(0.5×20,491)），现差 **8,652 人**。量级缺口靠简介逐人核查无法补齐，只能靠外部署名采集：本批通讯作者小批样本（20 篇、118 位作者）实测 OpenAlex `authorships.institutions` 非空 109/118（92.4%，见 `docs/corresponding-expand46.md`），署名机构填充率远高于 `is_corresponding` 的 15% 论文填充率，机构路线在数据源层面可行；但落地仍需作者身份对齐（同名大组防串人）、机构名归一与现职/署名口径裁定，且无 key 共享预算不稳定（Remaining 头 0/397 跳动），建议 Hill 注册 OpenAlex 免费 key 后先小批验证对齐准确率再批量。本批未用 Magpie：扫描为确定性脚本复算，模型线索不作机构证据。
