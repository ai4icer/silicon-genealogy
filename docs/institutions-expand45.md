# 机构扩围扫描 Expand45

日期：2027-01-01。基线 HEAD 0fdb90d。本批只写本文，不改主表/graph/site 与机构构建脚本，未 build，未 commit；无可并入的别名映射，故无对应 CSV。扫描时点：并行批次 `data/bios_expand45.csv` 已落盘（220 条）后扫描。

口径不变：每位学者只归一个主机构，优先级为 `affiliation_audit` 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职。当前 `site/inst-data.js` meta 实测：覆盖 **1,594/20,331（7.8%）**，机构 277 个，来源 bio 1,127 / affiliation 422 / audit 42 / bio-generic 3，CANON 3,822 条，audit_excluded 11、deceased_excluded 1（persons 计数含 3 个重复 stub id，唯一 id 20,328 个，分母口径沿 meta 不变）。

本轮扫描：`data/bios_expand45.csv` 220 条实查 220/220 均为 graph-only「现职机构与头衔未核」模板、`evidence_url` 非空 0 条、强现职措辞（现任/目前任职/currently/is a professor/任职于）命中 0 条；其中 143 条出现机构名均为师承/学位机构提及，按口径不计现职，预计合并后机构增量为 0。存量复扫无可确证漏检：未覆盖者中有非模板简介者 575 人，其中强现职措辞命中 15 人，逐人核对全部为过去式（「曾任职于/曾任」11 人）或逝者/简介注明应改过去式（4 人），按口径均不计现职；未覆盖者中带论文署名字段者仅 4 人，署名均为存疑裸名（`Institute of Microelectronics` 2 人、无校区 `University of California` 2 人），按存疑不合并口径不归一。无新增可确证现职提及，无可并入别名映射待合并者应用。

距机构归属 ≥50% 需覆盖至少 10,166 人，现差 **8,572 人**。量级缺口靠简介逐人核查无法补齐，只能靠 OpenAlex `authorships.institutions` 等外部署名采集（本批通讯作者探针 HTTP 429、无 key 额度 Remaining 为 0，见 `docs/corresponding-expand45.md`）；key/额度到位后机构与通讯作者可同源小批验证填充率再批量。本批未用 Magpie：扫描为确定性脚本复算与逐人措辞核对，模型线索不作机构证据。
