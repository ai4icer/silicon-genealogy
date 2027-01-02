# 机构归属扩围 Expand72（增量表待主线集成）

日期：2027-01-02。基线 dca896b（Expand71 集成后）：机构归属覆盖
1,887/25,181（7.5%，310 个机构）。本轮产出确证增量表
`data/institutions_expand72.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool70 实质学者续采，共 40 位学者）

沿 Expand71 口径在当前基线复算未覆盖（不在既有
`institutions_expand*.csv` 与图内机构归属中）且姓名图内精确唯一者：
pool68 5 位（其中 Woonjae Lee 为此前存疑剔除、维持未覆盖，
本轮不重采；其余 4 位非实质）、pool69 47 位（均非实质）、
pool70 116 位（其中实质 62 位）、pool71 307 位（实质 179 位）、
pool72 275 位（实质 128 位）、pool73 46 位（实质 30 位）、
pool74 188 位（实质 94 位，Expand71 新增 pool）。
pool71/73 较 Expand71 文档各少 1/3 位，为 Expand71 集成后学者与
简介变化所致。本轮按「无机构的实质学者/导师端点优先、pool 顺序」
续采：实质学者判据为论文≥2 或有简介或师承端点，Expand71 已取
pool70 实质学者续列 40 位，本轮自其后取 pool70 实质学者续列，
其中导师/学生端点 2 位（Muhammad Musab Farooq、Ajay Balankutty）。
间隔约 1.2 秒低频逐 DOI 查 `api.openalex.org/works/doi:{doi}` 的
authorships（polite mailto、无 key），共涉及 12 篇论文 DOI。
结果：12/12 请求返回 200、无 429；12 篇论文作者总数与 pool 作者表
逐篇一致，共核 42 位候选（首批 40 位中 2 位机构为空存疑剔除、
顺延补入其后 2 位），42/42 位候选作者位序可定位；OpenAlex
institutions 字段非空 39/42，raw 署名非空 40/42（Shruti Mehrotra
institutions 字段为空、raw 署名明示 GlobalFoundries，按 raw 确证）。
响应头 `x-ratelimit-remaining` 12 次均为 0，但请求未被拒，与
Expand65–71 实测一致；配额口径仍不明，批量采集前仍应注册 key
并低频跑，429 硬停不绕。

样本说明：实质学者优先选样使样本偏向有简介/多论文者，且 42 人
集中于 12 篇论文，非空率 40/42（95.2%）存在选样偏乐观，不替代
既有学者口径样本 92.4%–94.7%，署名路线期望估算不因此上调。

## 确证增量 40 人（pool70 署名 40）

增量表格式 `name,institution,evidence_url,source`，与
Expand71 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool70_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 3 人姓名为异写（Rajiv Joshi 在 OpenAlex 作 Rajiv V. Joshi；
Didac Gomez 带重音作 Dídac Gómez；Tali Warshavsky Grafi 缩作
Tali Warshavsky），经作者位序确认同一作者位；其余 37 人精确一致。

存疑不并剔除 2 人：Dinesh Kushwaha、Rajiv V. Joshi 在其 pool 首现
论文（ISCAS 2024，10.1109/iscas58744.2024.10558054）中 OpenAlex
institutions 与 raw 署名均为空，维持未覆盖、本轮不重采，已顺延
补入 Xiaolin Yang、Arvind Sharma。常见名（如 Neha Gupta、Wei An、
Abhishek Kumar、Jihwan Kim、Ariel Cohen、Xiaolin Yang、Yunzhu Chen）
仍有图内同名合并的固有风险；另 Rajiv Joshi 与图内 Rajiv V. Joshi、
Tali Warshavsky Grafi 与图内 Tali Warshavsky、Arvind Sharma 与图内
Arvind K. Sharma / Arvind Kumar Sharma 为异写并存节点，疑似同一人
多节点，本轮只给本节点归属、不合并节点，集成时可复核，存疑者应
剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：多署名按
raw affiliation 首列取主机构——Michele Caselli 取 KU Leuven
（raw 首列 KU Leuven，另 University of Parma、imec Leuven，
OpenAlex institutions 顺序与 raw 相反，按 raw 首列口径取
KU Leuven）；Yunzhu Chen 取 KU Leuven（raw 首列 ESAT,
Katholieke Universiteit Leuven，另 imec，institutions 顺序相反）；
Didac Gomez 取 imec（raw 首列 imec，次列为 now with MPS Spain
的事后去向，不作论文时归属）；Bernardo Tacca raw 单条作
imec - Holst Centre，按 canon 口径归 imec。其余多条 raw 署名
均同属一机构，无取舍歧义。
名称归一至 build canon 名：Indian Institute of Technology
Roorkee → IIT Roorkee、IMEC → imec、Massachusetts Institute of
Technology → MIT、Intel (India) 与 Intel (United States) → Intel、
NXP (Germany) → NXP（raw 署名为 NXP Semiconductors, Bangalore，
OpenAlex 国别标记与 raw 不符，按 canon 取无国别名）、
IBM Research - Thomas J. Watson Research Center → IBM、
National University of Ireland, Maynooth → Maynooth University
（raw 署名作 Maynooth University，与 canon 名一致）。其余保留
OpenAlex 拼写；其中 Brookhaven National Laboratory、
Maynooth University、GlobalFoundries、Lahore University of
Management Sciences 为机构表新增 4 个（canon 均已有中文名，
尚无成员），集成后机构数预计 310 → 314。

机构分布（12 个）：Intel 13、imec 9、IIT Roorkee 6、
Boston University 3、KU Leuven 2、NXP 1、
Brookhaven National Laboratory 1、IBM 1、MIT 1、
Maynooth University 1、GlobalFoundries 1、
Lahore University of Management Sciences 1。

集成后预计覆盖 1,927/25,181 = 7.7%（+40 人，+0.16 个百分点）。

未采余量：pool68 非实质 4 位（另 Woonjae Lee 存疑剔除不重采）、
pool69 非实质 47 位、pool70 76 位（其中实质 22 位，含本轮
机构为空剔除 2 位、未核实质 20 位）、pool71 307 位（实质
179 位）、pool72 275 位（实质 128 位）、pool73 46 位（实质
30 位）、pool74 188 位（实质 94 位），可下轮同法续采（实质优先
则自 pool70 实质余量起）。

## 距 50% 判据差距

距 50% 判据（需 12,591 人）：基线差 10,704 人，集成后预计
差 10,664 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
