# 机构扩围扫描 Expand48

日期：2027-01-01。基线 HEAD 5cb87ae。本批扫描并行简介批次
`data/bios_expand48.csv`（220 条）后合并重建，未改机构构建脚本，
无可并入的别名映射，故无对应 CSV。

口径不变：每位学者只归一个主机构，优先级为 `affiliation_audit`
现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，
存疑变体不合并，「与 X 相关」不计现职。

本轮扫描：`data/bios_expand48.csv` 220 条实查 220/220 均为
graph-only「现职机构与头衔未核」模板、`evidence_url` 非空 0 条、
强现职措辞（现任/目前任职/currently/is a professor/任职于/现为）
命中 0 条。合并重建后 `site/inst-data.js` meta 实测：覆盖
**1,598/21,111（7.6%）**（上轮 1,597/20,922，净增 1 人来自
新论文署名归一），机构 277 个，来源 bio 1,131 / affiliation 422 /
audit 42 / bio-generic 3，CANON 3,822 条，audit_excluded 11、
deceased_excluded 1。

距机构归属 ≥50% 需覆盖至少 10,556 人（ceil(0.5×21,111)），
现差 **8,958 人**。量级缺口靠简介逐人核查无法补齐，只能靠外部
署名采集：OpenAlex `authorships.institutions` 样本非空率
92.4%–94.7%（expand46/47 小批实测）显示路线可行；但落地仍需
作者身份对齐（同名大组防串人）、机构名归一与现职/署名口径
裁定，且无 key 共享预算不稳定，建议维护者注册 OpenAlex 免费
key 后先小批验证对齐准确率再批量。本批未用 Magpie：扫描为
确定性脚本复算，模型线索不作机构证据。
