# 机构归属扩围 Expand68（增量表待主线集成）

日期：2027-01-02。基线 6704f4a（Expand67 集成后）：机构归属覆盖
1,726/24,249（7.1%，294 个机构）。本轮产出确证增量表
`data/institutions_expand68.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool68 前段，共 40 位学者）

沿 Expand67 口径续采：pool68 未覆盖且姓名图内精确唯一者余 88 位
（另 Woonjae Lee 上轮存疑剔除、维持未覆盖，本轮不重采），
按出现顺序取前 40 位候选，间隔约 1.2 秒低频逐 DOI 查
`api.openalex.org/works/doi:{doi}` 的 authorships，无 key，
共涉及 11 篇论文 DOI。结果：11/11 请求返回 200、无 429；
11 篇论文作者总数与 pool 作者表逐篇一致，40/40 位候选作者
位序可定位且机构非空（样本非空率 100%），本轮无存疑剔除、
无需顺延补入。响应头 `x-ratelimit-remaining` 均为 0 但请求
未被拒，与 Expand65–67 实测一致；配额口径仍不明，批量采集前
仍应注册 key 并低频跑，429 硬停不绕。

样本说明：顺序取样使 40 人集中于 11 篇论文，非空率 100%
存在选样偏乐观，不替代既有学者口径样本 92.4%–94.7%，
署名路线期望估算不因此上调。

## 确证增量 40 人（pool68 署名 40）

增量表格式 `name,institution,evidence_url,source`，与
Expand67 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool68_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 8 人姓名为异写（Sangbum Kim、Tae-Hwang Kong、
Jun-Hyeok Yang 在 OpenAlex 为 Unicode 连字符分写；
Sungmin Yoo、Junhyun Bae 为连字符分写；Jin-Hyoung Kim、
Cheol-Ung Cha 为连写；Michael Choi 含中间名 Michael Jin Choi），
经作者位序确认同一作者位；其余 32 人精确一致。

存疑不并剔除 0 人。常见名（如 Minjae Kim、Minwoo Kim、
Michael Choi）仍有图内同名合并的固有风险；另 Sungmin Yoo 与
图内 Sung-Min Yoo、Kwon-Hong Lee 与图内 Kwonhong Lee 为异写
并存节点，疑似同一人双节点，本轮只给本节点归属、不合并节点，
集成时可复核，存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：3 人双署名按
raw affiliation 首列取主机构（Kwon-Hong Lee 取 Korea
Electronics Technology Institute、Jun Yeol An 取 Korea
University；Sangjun Hong 双署名 Samsung / Samsung
Electronics 同属三星，取 Samsung）；子单元 Samsung Advanced
Institute of Technology 归其所属 Samsung（Sangwook Kim）。
名称归一：Samsung Electronics Co., Ltd. (South Korea) →
Samsung（build canon 公司名，去国别括注同 Expand65–67 口径）；
Eindhoven University of Technology → TU Eindhoven（build
canon 名，避免同机构拆分）；Friedrich Miescher Institute
保留 OpenAlex 显示名（raw 为 Friedrich Miescher Institute
for Biomedical Research）。其余保留 OpenAlex 拼写；其中
TU Eindhoven、Friedrich Miescher Institute、Fondazione
Bruno Kessler、University of Trento、Korea Electronics
Technology Institute、Korea Institute of Science and
Technology 为机构表新增（其中 TU Eindhoven、University of
Trento、Korea Institute of Science and Technology canon
已有中文名，Friedrich Miescher Institute、
Fondazione Bruno Kessler、Korea Electronics Technology
Institute 尚无 canon 中文名，集成时可补），集成后机构数
预计 294 → 300。

机构分布（10 个）：Samsung 11、Korea University 7、
TU Eindhoven 4、Korea Electronics Technology Institute 4、
Delft University of Technology 3、University of Trento 3、
Seoul National University 2、Friedrich Miescher Institute 2、
Fondazione Bruno Kessler 2、Korea Institute of Science and
Technology 2。

集成后预计覆盖 1,766/24,249 = 7.3%（+40 人，+0.16 个百分点）。

pool68 未覆盖唯一姓名作者余 48 位未采（另 Woonjae Lee 存疑），
pool69 未覆盖唯一姓名作者 81 位、pool70 未覆盖唯一姓名作者
158 位，可下轮同法续采。

## 距 50% 判据差距

距 50% 判据（需 12,125 人）：基线差 10,399 人，集成后预计
差 10,359 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
