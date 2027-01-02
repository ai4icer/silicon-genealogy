# 机构归属扩围 Expand66（增量表待主线集成）

日期：2027-01-02。基线 73d6ee2（Expand65 集成后）：机构归属覆盖
1,646/23,914（6.9%，283 个机构；来源 bio 1,139、
affiliation 422、paper-affiliation-collected 40、audit 42、
bio-generic 3）。本轮产出确证增量表
`data/institutions_expand66.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool67 剩余批次 40 位学者）

沿 Expand65 口径续采 pool67：Expand65 后 pool67 未覆盖且姓名
图内精确唯一者余 57 位，本轮按 pool67 出现顺序取下 40 位
（涉及 15 篇论文 DOI），间隔约 1.2 秒低频逐 DOI 查
`api.openalex.org/works/doi:{doi}` 的 authorships，无 key。
结果：15/15 请求返回 200、无 429；40/40 位学者作者位序与
pool67 作者表一致、机构非空（样本非空率 100%）。

样本说明：顺序取样使 40 人集中于 15 篇论文，非空率 100%
存在选样偏乐观，不替代既有学者口径样本 92.4%–94.7%，
署名路线期望估算不因此上调。响应头 `x-ratelimit-remaining`
多为 0 但请求未被拒，与 Expand65 实测一致；配额口径仍不明，
批量采集前仍应注册 key 并低频跑，429 硬停不绕。

## 确证增量 40 人（pool67 署名）

增量表格式 `name,institution,evidence_url,source`，与
Expand65 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool67_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 2 人 OpenAlex 姓名含中间名（Rong Sheng Lu、
Hao Chi Zhang），2 人含变音符号（Ayça Akkaya、Firat Çelik），
经作者位序确认同一作者位；其余 36 人精确一致。常见名
（如 Jing Wang、Hao Zhang、Dong Chen）仍有图内同名合并的
固有风险，集成时可复核，存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：子单元
State Key Laboratory of Millimeter Waves 归其所属
Southeast University；2 人双署名（Rong Lu、Xuan He：
Purple Mountain Laboratories + Southeast University），取
raw affiliation 首列 Purple Mountain Laboratories 为主机构。
Chuanchuan Wan、Hao Zhang 的 raw affiliation 首列为
Magnichip Company Ltd.，OpenAlex 未将其解析为机构、仅解析出
The 28th Research Institute of China Electronics Technology
Group Corporation，取已解析机构为主机构，集成时可复核。
名称归一：China Mobile Group Design Institute Co., Ltd.
(China) → China Mobile Group Design Institute Co., Ltd.
（去国别括注，同 Expand65 Nvidia 口径）；École Polytechnique
Fédérale de Lausanne、Polytechnique Montréal 保留 OpenAlex
拼写，build canon 已有对应别名（EPFL、Polytechnique Montréal）。

机构分布（10 个）：Southeast University 16、Ningbo University 5、
China Mobile Group Design Institute Co., Ltd. 4、
Nanjing Institute of Technology 4、China Mobile Research
Institute 2、Purple Mountain Laboratories 2、The 28th Research
Institute of China Electronics Technology Group Corporation 2、
École Polytechnique Fédérale de Lausanne 2、Xidian University 2、
Polytechnique Montréal 1。

集成后预计覆盖 1,686/23,914 = 7.1%（+40 人，+0.17 个百分点）。

pool67 未覆盖唯一姓名作者余 17 位（另 Chia-Tung Ho 姓名无
精确匹配，维持存疑不并）；pool68 未覆盖唯一姓名作者 113 位，
可下轮同法续采。

## 距 50% 判据差距

距 50% 判据（需 11,957 人）：基线差 10,311 人，集成后预计
差 10,271 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
