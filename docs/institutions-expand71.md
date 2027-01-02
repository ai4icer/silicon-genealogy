# 机构归属扩围 Expand71（增量表待主线集成）

日期：2027-01-02。基线 2fe499d（Expand70 集成后）：机构归属覆盖
1,847/24,954（7.4%，309 个机构）。本轮产出确证增量表
`data/institutions_expand71.csv`（40 行），未改
inst-data/graph/site/README/STATE，未 build；合并由主线集成时处理，
下文覆盖率变化为集成后预计值。

## OpenAlex 无 key 续采（pool70 实质学者续采，共 40 位学者）

沿 Expand70 口径在当前基线复算未覆盖（不在既有
`institutions_expand*.csv` 与图内机构归属中）且姓名图内精确唯一者：
pool68 5 位（其中 Woonjae Lee 为上轮存疑剔除、维持未覆盖，
本轮不重采；其余 4 位非实质）、pool69 47 位（均非实质）、
pool70 156 位（其中实质 102 位）、pool71 308 位（实质 180 位）、
pool72 275 位（实质 128 位）、pool73 49 位（实质 33 位）。
pool71/72 较 Expand70 文档各多 1 位，为 Expand70 集成后学者与
简介变化所致。本轮按「无机构的实质学者/导师端点优先、pool 顺序」
续采：实质学者判据为论文≥2 或有简介或师承端点，Expand70 已取
pool70 实质学者前 2 位，本轮自其后取 pool70 实质学者续列 40 位，
其中导师/学生端点 2 位（Asif Islam Khan、Han Wang）。间隔约
1.2 秒低频逐 DOI 查 `api.openalex.org/works/doi:{doi}` 的
authorships（polite mailto、无 key），共涉及 8 篇论文 DOI。
结果：8/8 请求返回 200、无 429；8 篇论文作者总数与 pool 作者表
逐篇一致，40/40 位候选作者位序可定位且机构非空（样本非空率
100%），本轮无存疑剔除、无需顺延补入。响应头
`x-ratelimit-remaining` 8 次均为 0，但请求未被拒，与
Expand65–70 实测一致；配额口径仍不明，批量采集前仍应注册 key
并低频跑，429 硬停不绕。

样本说明：实质学者优先选样使样本偏向有简介/多论文者，且 40 人
集中于 8 篇论文，非空率 100% 存在选样偏乐观，不替代既有学者
口径样本 92.4%–94.7%，署名路线期望估算不因此上调。

## 确证增量 40 人（pool70 署名 40）

增量表格式 `name,institution,evidence_url,source`，与
Expand70 相同：evidence_url 为 OpenAlex work 页，source 标注
`openalex_authorship_pool70_doi:{doi}` 逐条可溯。入选判据：
未覆盖、姓名图内唯一、作者位序与 OpenAlex authorship 一致。
其中 11 人姓名为异写（Muriel Medard 在 OpenAlex 带重音作
Muriel Médard；I-Chih Ni、Ang-Sheng Chou、Chih-I Wu、
Ming-Yang Li、San-Lin Liew、Hung-Yu Chen、Hsin-Yuan Chiu、
Wei-Yen Woon、Wen-Hao Chang 共 9 人为 Unicode 连字符分写；
Szuya Liao 展开为 Szuya Sandy Liao），经作者位序确认同一
作者位；其余 29 人精确一致。

存疑不并剔除 0 人。常见名（如 Binbin Chen、Kai Ni、Ning Yang、
Han Wang、Wenjun Gong）仍有图内同名合并的固有风险；另
C.-J. Richard Shi 与图内 C. -J. Richard Shi、Asif Islam Khan
与图内 Asif I. Khan、Szuya Liao 与图内 Szuya Sandy Liao 为
异写并存节点，Yuxuan Cosmi Lin 与图内 Yuxuan Lin 疑似同类，
疑似同一人多节点，本轮只给本节点归属、不合并节点，集成时可
复核，存疑者应剔除而非猜测。

主机构取舍（一人一主机构，与 build 口径一致）：多署名按
raw affiliation 首列取主机构——Hsin-Yuan Chiu 取 TSMC
（raw 首列 Corporate Research, TSMC；另 NYCU Institute of
Electronics，OpenAlex institutions 顺序与 raw 相反，按 raw
首列口径取 TSMC）。Ken R. Duffy、Wen-Hao Chang 各有 2 条
raw 署名但同属一机构（Northeastern University、
National Yang Ming Chiao Tung University），无取舍歧义。
名称归一至 build canon 名：Massachusetts Institute of
Technology → MIT、Georgia Institute of Technology →
Georgia Tech、ETH Zurich → ETH Zürich、IMEC → imec、
Taiwan Semiconductor Manufacturing Company (Taiwan) 与
(United States) → TSMC、Indian Institute of Technology
Roorkee → IIT Roorkee。其余保留 OpenAlex 拼写；其中
IIT Roorkee 为机构表新增 1 个（canon 已有中文名，尚无成员），
集成后机构数预计 309 → 310。

机构分布（14 个）：TSMC 11、National Taiwan University 7、
imec 5、Fudan University 3、IIT Roorkee 3、Boston University 2、
Rochester Institute of Technology 2、MIT 1、
Northeastern University 1、East China Normal University 1、
University of Washington 1、ETH Zürich 1、Georgia Tech 1、
National Yang Ming Chiao Tung University 1。

集成后预计覆盖 1,887/24,954 = 7.6%（+40 人，+0.16 个百分点）。

未采余量：pool68 非实质 4 位（另 Woonjae Lee 存疑剔除不重采）、
pool69 非实质 47 位、pool70 116 位（其中实质 62 位）、
pool71 308 位（实质 180 位）、pool72 275 位（实质 128 位）、
pool73 49 位（实质 33 位），可下轮同法续采（实质优先则自
pool70 实质余量起）。

## 距 50% 判据差距

距 50% 判据（需 12,477 人）：基线差 10,630 人，集成后预计
差 10,590 人。逐圈 40 人量级无法闭合缺口，仍须在注册
OpenAlex key 后做批量署名采集（期望覆盖估算见 Expand65
文档，约 61%–63%，未扣同名歧义与存疑不并损耗）。

未用 Magpie：本轮为确定性脚本统计、作者位序逐条核对与
小批公开 API 采集，模型线索不作证据。
